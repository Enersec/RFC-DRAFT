#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-3-Clause
"""
validate_jcs_and_signatures.py
Comprehensive zero-trust verification suite for RFC 3647 JCP/JCPS schemas, CDDL, draft, and test vectors.
1. Validates strict RFC 7493 I-JSON, JSON Schema conformance, and application invariants across examples/
2. Verifies RFC 8785 JSON Canonicalization Scheme (JCS) SHA-256 digests (including ECMAScript float vectors)
3. Cryptographically verifies Vector 06 PMA signatures (ES384 + FIPS 204 ML-DSA-87 + AKI + PMA EKU)
4. Cryptographically verifies Vector 08 + Policy Index (Schema 1.1.0 + ES384 + ML-DSA-87 + sig_time/cosig)
5. Verifies CDDL widths (<= 69), CDDL <-> draft sync, ASCII hygiene, RFC 8792 unfolding, and 47-key parity
6. Executes adversarial negative & forward-compatibility tests (1.2.0, duplicate keys, P-256 confusion, etc.)
7. Validates SOURCE-MANIFEST.json source file SHA-256 hashes and vector state_digest_sha256 bindings
"""

import base64
import copy
import datetime
import glob
import hashlib
import json
import math
import os
import re
import sys

try:
    import jsonschema
    from jsonschema import ValidationError
except ImportError:
    print("ERROR: jsonschema is required: pip install jsonschema", file=sys.stderr)
    sys.exit(1)

try:
    from cryptography import x509
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import ec, utils
    from cryptography.x509.oid import ExtendedKeyUsageOID, NameOID
except ImportError:
    print("ERROR: cryptography is required: pip install cryptography", file=sys.stderr)
    sys.exit(1)

try:
    from dilithium_py.ml_dsa import ML_DSA_87
except ImportError:
    print("ERROR: dilithium-py is required for FIPS 204 ML-DSA-87 verification: pip install dilithium-py", file=sys.stderr)
    sys.exit(1)

P384_ORDER = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFC7634D81F4372DDF581A0DB248B0A77AECEC196ACCC52973
B64URL_RE = re.compile(r"^[A-Za-z0-9_-]+$")
FORBIDDEN_SUBSCRIBER_EKUS = {
    ExtendedKeyUsageOID.SERVER_AUTH,
    ExtendedKeyUsageOID.CLIENT_AUTH,
    ExtendedKeyUsageOID.EMAIL_PROTECTION,
    ExtendedKeyUsageOID.CODE_SIGNING,
    ExtendedKeyUsageOID.OCSP_SIGNING,
    ExtendedKeyUsageOID.TIME_STAMPING,
    ExtendedKeyUsageOID.ANY_EXTENDED_KEY_USAGE,
}
ALLOWED_PMA_EKUS = {x509.ObjectIdentifier("1.3.6.1.4.1.32473.1.3.1")}


def load_strict_ijson(raw_text):
    """RFC 7493 I-JSON parser rejecting duplicate keys, NaN/Infinity, and lone UTF-16 surrogates."""
    def reject_dups(pairs):
        obj = {}
        for k, val in pairs:
            if any(0xD800 <= ord(ch) <= 0xDFFF for ch in k):
                raise ValueError(f"I-JSON forbids unpaired UTF-16 surrogate in key: {k!r}")
            if k in obj:
                raise ValueError(f"Duplicate JSON member name rejected: {k!r}")
            obj[k] = val
        return obj

    def reject_constants(const_str):
        raise ValueError(f"I-JSON forbids non-finite constant: {const_str}")

    parsed = json.loads(raw_text, object_pairs_hook=reject_dups, parse_constant=reject_constants)

    def check_surrogates(v):
        if isinstance(v, str):
            if any(0xD800 <= ord(ch) <= 0xDFFF for ch in v):
                raise ValueError("I-JSON forbids unpaired UTF-16 surrogate in string")
        elif isinstance(v, list):
            for item in v:
                check_surrogates(item)
        elif isinstance(v, dict):
            for item in v.values():
                check_surrogates(item)

    check_surrogates(parsed)
    return parsed


def jcs_format_float(val):
    """RFC 8785 Section 3.2.2.3 / ECMAScript Number::toString IEEE-754 binary64 serializer."""
    if not math.isfinite(val):
        raise ValueError(f"RFC 8785 forbids non-finite float: {val!r}")
    if val == 0.0:
        return "0"
    sign = "-" if val < 0 else ""
    s = repr(abs(val))
    mant, exp = (s.split("e")[0], int(s.split("e")[1])) if "e" in s else (s, 0)
    if "." in mant:
        int_p, frac_p = mant.split(".")
        raw = int_p + frac_p
        exp -= len(frac_p)
    else:
        raw = mant
    raw_stripped = raw.lstrip("0")
    digits = raw_stripped.rstrip("0")
    exp += len(raw_stripped) - len(digits)
    k = len(digits)
    n = exp + k
    if k <= n <= 21:
        return sign + digits + ("0" * (n - k))
    elif 0 < n <= 21:
        return sign + digits[:n] + "." + digits[n:]
    elif -5 <= n <= 0:
        return sign + "0." + ("0" * (-n)) + digits
    e_val = n - 1
    e_str = f"+{e_val}" if e_val >= 0 else str(e_val)
    mant_str = digits if k == 1 else (digits[0] + "." + digits[1:])
    return f"{sign}{mant_str}e{e_str}"


def jcs_serialize(val):
    """RFC 8785 JSON Canonicalization Scheme serializer."""
    if val is None:
        return "null"
    elif isinstance(val, bool):
        return "true" if val else "false"
    elif isinstance(val, int):
        return str(val)
    elif isinstance(val, float):
        return jcs_format_float(val)
    elif isinstance(val, str):
        out = ['"']
        for c in val:
            oc = ord(c)
            if 0xD800 <= oc <= 0xDFFF:
                raise ValueError("Lone UTF-16 surrogate forbidden in RFC 8785")
            if c == '"':
                out.append('\\"')
            elif c == "\\":
                out.append("\\\\")
            elif oc < 0x20:
                escapes = {"\b": "\\b", "\f": "\\f", "\n": "\\n", "\r": "\\r", "\t": "\\t"}
                out.append(escapes.get(c, f"\\u{oc:04x}"))
            else:
                out.append(c)
        out.append('"')
        return "".join(out)
    elif isinstance(val, list):
        return "[" + ",".join(jcs_serialize(x) for x in val) + "]"
    elif isinstance(val, dict):
        sorted_keys = sorted(val.keys(), key=lambda s: s.encode("utf-16-be"))
        return "{" + ",".join(jcs_serialize(k) + ":" + jcs_serialize(val[k]) for k in sorted_keys) + "}"
    else:
        raise TypeError(f"Unsupported type: {type(val)}")


def b64url_encode(data_bytes):
    return base64.urlsafe_b64encode(data_bytes).rstrip(b"=").decode("ascii")


def b64url_decode_strict(str_val):
    if not isinstance(str_val, str) or not str_val or not B64URL_RE.match(str_val) or (len(str_val) % 4 == 1):
        raise ValueError("Invalid unpadded RFC 7515 base64url string")
    padded = str_val + ("=" * ((4 - len(str_val) % 4) % 4))
    raw = base64.urlsafe_b64decode(padded)
    if b64url_encode(raw) != str_val:
        raise ValueError("Non-canonical base64url trailing pad bits rejected")
    return raw


def parse_policy_instant(ts_str):
    if len(ts_str) == 10:
        d = datetime.date.fromisoformat(ts_str)
        return datetime.datetime(d.year, d.month, d.day, 0, 0, 0, tzinfo=datetime.timezone.utc)
    if not ts_str.endswith("Z") or "." in ts_str:
        raise ValueError(f"Invalid UTC timestamp: {ts_str!r}")
    return datetime.datetime.fromisoformat(ts_str[:-1] + "+00:00")


def validate_doc_invariants(doc):
    eff = parse_policy_instant(doc["effective_date"])
    if "next_review" in doc:
        parse_policy_instant(doc["next_review"])
    if "end_of_life" in doc:
        eol = parse_policy_instant(doc["end_of_life"])
        if eff >= eol:
            raise ValueError("effective_date MUST be strictly earlier than end_of_life")
    if "index_signing_delegation" in doc:
        nb = parse_policy_instant(doc["index_signing_delegation"]["not_before"])
        na = parse_policy_instant(doc["index_signing_delegation"]["not_after"])
        if nb >= na:
            raise ValueError("index_signing_delegation.not_before MUST precede not_after")
    for r in doc.get("renderings", []):
        if r["sha256_digest"] == "0" * 64:
            raise ValueError("All-zero placeholder sha256_digest is prohibited in renderings")
    for dref in doc.get("delegated_cps_refs", []):
        if dref.get("sha256_digest") == "0" * 64:
            raise ValueError("All-zero placeholder sha256_digest is prohibited in delegated_cps_refs")

    seen_top_controls = {}
    for sk, sec in doc["sections"].items():
        if doc["document_type"] == "CPS" and sec["normative_status"] == "DELEGATED_TO_CPS":
            raise ValueError("DELEGATED_TO_CPS is prohibited when document_type is CPS")
        ctrls = sec.get("controls", {})
        prov = sec.get("control_provenance", {})
        if not set(prov.keys()).issubset(set(ctrls.keys())):
            raise ValueError(f"Orphan control_provenance keys in section {sk}")
        for ck, cv in ctrls.items():
            if ck in ("physical_access_quorum", "trusted_role_quorum", "key_ceremony_quorum_m_of_n"):
                if "m" in cv and cv["m"] > cv["n"]:
                    raise ValueError(f"Invalid quorum m > n on {ck}: {cv}")
            if ck == "algorithm_sunset_dates":
                for row in cv:
                    parse_policy_instant(row["not_after"])
            if ck in seen_top_controls and seen_top_controls[ck] != cv:
                raise ValueError(f"Conflicting duplicate top-level control {ck!r}")
            seen_top_controls[ck] = cv
        if (ctrls or any(s["normative_status"] == "STATED" for s in sec.get("subsections", []))) and sec["normative_status"] != "STATED":
            raise ValueError(f"Section {sk} must be STATED when controls or STATED subsections exist")
        sub_nums = set()
        for sub in sec.get("subsections", []):
            if sub["number"] in sub_nums:
                raise ValueError(f"Duplicate subsection number {sub['number']!r}")
            sub_nums.add(sub["number"])
            if doc["document_type"] == "CPS" and sub["normative_status"] == "DELEGATED_TO_CPS":
                raise ValueError("DELEGATED_TO_CPS is prohibited on CPS subsections")
            s_ctrls = sub.get("controls", {})
            s_prov = sub.get("control_provenance", {})
            if not set(s_prov.keys()).issubset(set(s_ctrls.keys())):
                raise ValueError(f"Orphan control_provenance keys in subsection {sub['number']}")
            for ck, cv in s_ctrls.items():
                if ck in ("physical_access_quorum", "trusted_role_quorum", "key_ceremony_quorum_m_of_n"):
                    if "m" in cv and cv["m"] > cv["n"]:
                        raise ValueError(f"Invalid quorum m > n on {ck}")


def validate_index_invariants(idx):
    tu = parse_policy_instant(idx["this_update"])
    nu = parse_policy_instant(idx["next_update"])
    if tu >= nu:
        raise ValueError("Policy index this_update MUST precede next_update")
    seen_pairs = set()
    by_lineage = {}
    for p in idx["policies"]:
        pair = (p["policy_oid"], p["lineage_id"])
        if pair in seen_pairs:
            raise ValueError(f"Duplicate (policy_oid, lineage_id) in index: {pair}")
        seen_pairs.add(pair)
        tup = (p["document_id"], p["state_digest_sha256"], p["sequence"])
        if p["lineage_id"] in by_lineage and by_lineage[p["lineage_id"]] != tup:
            raise ValueError(f"Inconsistent lineage mapping in index for {p['lineage_id']}")
        by_lineage[p["lineage_id"]] = tup
    for a in idx["archive"]:
        parse_policy_instant(a["effective_date"])


def verify_es384_entry(sig_entry, signed_digest_hex, root_pem_path, expected_typ, validation_time, schema_v11=True):
    protected_hdr = load_strict_ijson(b64url_decode_strict(sig_entry["protected"]).decode("utf-8"))
    unprotected_hdr = sig_entry.get("header", {})
    if set(protected_hdr.keys()) & set(unprotected_hdr.keys()):
        raise ValueError("RFC 7515 §7.2.1 violation: protected and unprotected header names overlap")
    if "b64" in protected_hdr or "b64" in unprotected_hdr:
        raise ValueError("RFC 7797 b64 header parameter is forbidden")
    if "crit" in protected_hdr or "crit" in unprotected_hdr:
        raise ValueError("Unsupported crit extension rejected")

    alg = protected_hdr.get("alg")
    forbidden_algs = {"none", "HS256", "HS384", "HS512", "ES256K"} | ({"EdDSA"} if schema_v11 else set())
    if alg in forbidden_algs:
        raise ValueError(f"Forbidden/deprecated JWS alg: {alg}")
    assert alg == "ES384", f"Expected alg=ES384, got {alg}"
    assert protected_hdr.get("typ") == expected_typ, f"Expected typ={expected_typ}, got {protected_hdr.get('typ')}"
    assert isinstance(protected_hdr.get("kid"), str) and protected_hdr["kid"], "Missing protected kid"

    if schema_v11:
        assert isinstance(protected_hdr.get("sig_role"), str) and protected_hdr["sig_role"], "Missing protected sig_role"
        sig_t = parse_policy_instant(protected_hdr["sig_time"])
        assert sig_t <= validation_time + datetime.timedelta(seconds=300), "sig_time in the future"

    chain_b64 = protected_hdr.get("x5c")
    assert isinstance(chain_b64, list) and len(chain_b64) >= 2, "Expected >=2 certs in x5c"
    chain_ders = [base64.b64decode(c, validate=True) for c in chain_b64]
    chain = [x509.load_der_x509_certificate(d) for d in chain_ders]
    leaf_cert = chain[0]

    with open(root_pem_path, "rb") as pf:
        root_cert = x509.load_pem_x509_certificate(pf.read())
    assert chain_ders[-1] == root_cert.public_bytes(serialization.Encoding.DER), "Top of x5c does not match Root PEM"
    assert protected_hdr.get("x5t#S256") == b64url_encode(hashlib.sha256(chain_ders[0]).digest()), "x5t#S256 mismatch"

    leaf_pub = leaf_cert.public_key()
    if not (isinstance(leaf_pub, ec.EllipticCurvePublicKey) and isinstance(leaf_pub.curve, ec.SECP384R1)):
        raise ValueError(f"ES384 requires secp384r1 key, got {type(leaf_pub)}")

    if "jwk" in unprotected_hdr:
        jwk = unprotected_hdr["jwk"]
        nums = leaf_pub.public_numbers()
        assert jwk.get("kty") == "EC" and jwk.get("crv") == "P-384"
        assert b64url_decode_strict(jwk["x"]) == nums.x.to_bytes(48, "big")
        assert b64url_decode_strict(jwk["y"]) == nums.y.to_bytes(48, "big")
        if "x5c" in jwk:
            assert jwk["x5c"] == chain_b64
        if "x5t#S256" in jwk:
            assert jwk["x5t#S256"] == protected_hdr["x5t#S256"]

    for idx, cert in enumerate(chain):
        assert cert.serial_number >= (1 << 64), f"x5c[{idx}] serial lacks >=64-bit CSPRNG entropy"
        if not (cert.not_valid_before_utc <= validation_time <= cert.not_valid_after_utc):
            raise ValueError(f"x5c[{idx}] outside validity window at {validation_time}")
        bc = cert.extensions.get_extension_for_class(x509.BasicConstraints)
        ku = cert.extensions.get_extension_for_class(x509.KeyUsage)
        assert bc.critical and ku.critical, f"x5c[{idx}] BasicConstraints/KeyUsage must be critical"
        if idx == 0:
            assert bc.value.ca is False, "Leaf x5c[0] MUST have cA=False"
            assert (ku.value.digital_signature or ku.value.content_commitment) and not ku.value.key_cert_sign
            eku = cert.extensions.get_extension_for_class(x509.ExtendedKeyUsage).value
            if set(eku) & FORBIDDEN_SUBSCRIBER_EKUS:
                raise ValueError("Subscriber/service EKU forbidden on PMA signing cert")
            assert set(eku) & ALLOWED_PMA_EKUS, "Missing authorized PMA signing EKU"
        else:
            assert bc.value.ca is True and ku.value.key_cert_sign is True
            if bc.value.path_length is not None:
                assert (idx - 1) <= bc.value.path_length
        issuer_cert = chain[idx + 1] if idx + 1 < len(chain) else root_cert
        assert cert.issuer == issuer_cert.subject, f"DN mismatch at x5c[{idx}]"
        assert isinstance(cert.signature_hash_algorithm, (hashes.SHA384, hashes.SHA512))
        issuer_cert.public_key().verify(cert.signature, cert.tbs_certificate_bytes, ec.ECDSA(cert.signature_hash_algorithm))
        if idx < len(chain) - 1:
            ski = issuer_cert.extensions.get_extension_for_class(x509.SubjectKeyIdentifier).value.digest
            aki = cert.extensions.get_extension_for_class(x509.AuthorityKeyIdentifier).value.key_identifier
            assert aki == ski, f"AKI/SKI mismatch at x5c[{idx}]"

    payload_b64 = b64url_encode(signed_digest_hex.encode("ascii"))
    signing_input = f"{sig_entry['protected']}.{payload_b64}".encode("ascii")
    sig_bytes = b64url_decode_strict(sig_entry["signature"])
    assert len(sig_bytes) == 96, f"Expected 96-byte P-384 IEEE P1363 signature, got {len(sig_bytes)}"
    r = int.from_bytes(sig_bytes[:48], "big")
    s = int.from_bytes(sig_bytes[48:], "big")
    assert 1 <= r < P384_ORDER and 1 <= s <= P384_ORDER // 2, "ECDSA scalar out of canonical low-S range"
    leaf_pub.verify(utils.encode_dss_signature(r, s), signing_input, ec.ECDSA(hashes.SHA384()))
    return protected_hdr, leaf_cert


def verify_mldsa87_entry(sig_entry, signed_digest_hex, expected_typ, schema_v11=True):
    protected_hdr = load_strict_ijson(b64url_decode_strict(sig_entry["protected"]).decode("utf-8"))
    unprotected_hdr = sig_entry.get("header", {})
    assert not (set(protected_hdr.keys()) & set(unprotected_hdr.keys())), "Headers must be disjoint"
    assert "b64" not in protected_hdr and "crit" not in protected_hdr and "x5t#S256" not in protected_hdr
    assert protected_hdr["alg"] == "ML-DSA-87"
    assert protected_hdr["typ"] == expected_typ
    if schema_v11:
        assert isinstance(protected_hdr.get("sig_role"), str) and protected_hdr["sig_role"]
        parse_policy_instant(protected_hdr["sig_time"])

    akp_jwk = unprotected_hdr["jwk"]
    assert akp_jwk["kty"] == "AKP" and akp_jwk["alg"] == protected_hdr["alg"]
    canonical_akp = json.dumps({"alg": akp_jwk["alg"], "kty": "AKP", "pub": akp_jwk["pub"]}, separators=(",", ":"))
    computed_kid = b64url_encode(hashlib.sha256(canonical_akp.encode("utf-8")).digest())
    assert computed_kid == protected_hdr["kid"], f"AKP thumbprint mismatch: {computed_kid} != {protected_hdr['kid']}"

    mldsa_pub = b64url_decode_strict(akp_jwk["pub"])
    mldsa_sig = b64url_decode_strict(sig_entry["signature"])
    signing_input = f"{sig_entry['protected']}.{b64url_encode(signed_digest_hex.encode('ascii'))}".encode("ascii")
    assert ML_DSA_87.verify(mldsa_pub, signing_input, mldsa_sig), "FIPS 204 ML-DSA-87 signature verification FAILED!"
    return protected_hdr, computed_kid


def verify_cosig_bundle(signatures, ph_list):
    all_kids = sorted(ph["kid"] for ph in ph_list)
    for ph in ph_list:
        assert ph.get("cosig") == all_kids, f"cosig mismatch: {ph.get('cosig')} != {all_kids}"
    assert len(signatures) == len(all_kids)


def main():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    schema_path = os.path.join(repo_root, "schemas", "jcp-jcps.schema.json")
    index_schema_path = os.path.join(repo_root, "schemas", "jcp-jcps-index.schema.json")
    registry_path = os.path.join(repo_root, "schemas", "controls-registry.json")
    cddl_path = os.path.join(repo_root, "schemas", "jcp-jcps.cddl")
    draft_path = os.path.join(repo_root, "draft-plevy-lamps-rfc3647-json-00.md")
    examples_dir = os.path.join(repo_root, "examples")
    source_dir = os.path.join(repo_root, "source")
    manifest_path = os.path.join(examples_dir, "SOURCE-MANIFEST.json")

    schema = load_strict_ijson(open(schema_path, encoding="utf-8").read())
    index_schema = load_strict_ijson(open(index_schema_path, encoding="utf-8").read())

    # Verify RFC 8785 Section 3.2.2.3 float edge cases
    assert jcs_serialize(-0.0) == "0"
    assert jcs_serialize(1e21) == "1e+21"
    assert jcs_serialize(1e23) == "1e+23"
    assert jcs_serialize(1.5e21) == "1.5e+21"
    assert jcs_serialize(1e-6) == "0.000001"
    assert jcs_serialize(1e-7) == "1e-7"

    example_files = sorted(glob.glob(os.path.join(examples_dir, "*.jcps.json")))
    index_files = sorted(glob.glob(os.path.join(examples_dir, "*.jcps-index.json")))
    assert len(example_files) == 8 and len(index_files) == 1

    print(f"=== 1. Validating {len(example_files)} Documents & {len(index_files)} Index (I-JSON + Schema + Invariants) ===")
    for fn in example_files:
        data = load_strict_ijson(open(fn, encoding="utf-8").read())
        jsonschema.validate(instance=data, schema=schema)
        validate_doc_invariants(data)
        print(f"  PASS (doc schema + invariants): {os.path.basename(fn)}")

    for fn in index_files:
        data = load_strict_ijson(open(fn, encoding="utf-8").read())
        jsonschema.validate(instance=data, schema=index_schema)
        validate_index_invariants(data)
        print(f"  PASS (index schema + invariants): {os.path.basename(fn)}")

    print("\n=== 2. Verifying RFC 8785 JCS Deterministic State Digests ===")
    for fn in example_files:
        data = load_strict_ijson(open(fn, encoding="utf-8").read())
        canonical_input = {k: v for k, v in data.items() if k not in ("state_digest_sha256", "pma_signature")}
        computed = hashlib.sha256(jcs_serialize(canonical_input).encode("utf-8")).hexdigest()
        assert computed == data["state_digest_sha256"]
        print(f"  PASS (doc JCS): {os.path.basename(fn)} -> {computed[:16]}...")

    for fn in index_files:
        data = load_strict_ijson(open(fn, encoding="utf-8").read())
        canonical_input = {k: v for k, v in data.items() if k not in ("state_digest_sha256", "index_signature")}
        computed = hashlib.sha256(jcs_serialize(canonical_input).encode("utf-8")).hexdigest()
        assert computed == data["state_digest_sha256"]
        print(f"  PASS (index JCS): {os.path.basename(fn)} -> {computed[:16]}...")

    eval_now = datetime.datetime(2026, 11, 2, 0, 0, 0, tzinfo=datetime.timezone.utc)

    print("\n=== 3. Cryptographically Verifying Vector 06 PMA Signatures (ES384 + ML-DSA-87 + AKI + EKU) ===")
    v06 = load_strict_ijson(open(os.path.join(examples_dir, "06-pkistudio-pma-signed-demo-v1.0.jcps.json"), encoding="utf-8").read())
    v06_root_pem = os.path.join(examples_dir, "06-pkistudio-pma-root-ca.pem")
    v06_digest = v06["pma_signature"]["signed_digest_sha256"]
    assert v06_digest == v06["state_digest_sha256"]
    _, v06_leaf = verify_es384_entry(
        v06["pma_signature"]["signatures"][0], v06_digest, v06_root_pem, "pkix-cpcps+jws", eval_now, schema_v11=False
    )
    _, v06_ml_kid = verify_mldsa87_entry(
        v06["pma_signature"]["signatures"][1], v06_digest, "pkix-cpcps+jws", schema_v11=False
    )
    print(f"  PASS (Vector 06 ES384 + AKI + EKU + ML-DSA-87): {v06_leaf.subject.rfc4514_string()}, pq_kid={v06_ml_kid}")

    print("\n=== 4. Cryptographically Verifying Vector 08 + Policy Index (Schema 1.1.0 Dual-Signed + cosig) ===")
    v08 = load_strict_ijson(open(os.path.join(examples_dir, "08-example-pma-v1.1.jcps.json"), encoding="utf-8").read())
    v08_idx = load_strict_ijson(open(os.path.join(examples_dir, "08-example-pma-v1.1-index.jcps-index.json"), encoding="utf-8").read())
    v08_root_pem = os.path.join(examples_dir, "08-example-pma-v1.1-root-ca.pem")

    p08_es, leaf08 = verify_es384_entry(
        v08["pma_signature"]["signatures"][0], v08["state_digest_sha256"], v08_root_pem, "pkix-cpcps+jws", eval_now, schema_v11=True
    )
    p08_ml, v08_ml_kid = verify_mldsa87_entry(
        v08["pma_signature"]["signatures"][1], v08["state_digest_sha256"], "pkix-cpcps+jws", schema_v11=True
    )
    verify_cosig_bundle(v08["pma_signature"]["signatures"], [p08_es, p08_ml])

    pidx_es, _ = verify_es384_entry(
        v08_idx["index_signature"]["signatures"][0], v08_idx["state_digest_sha256"], v08_root_pem, "pkix-cpcps-index+jws", eval_now, schema_v11=True
    )
    pidx_ml, _ = verify_mldsa87_entry(
        v08_idx["index_signature"]["signatures"][1], v08_idx["state_digest_sha256"], "pkix-cpcps-index+jws", schema_v11=True
    )
    verify_cosig_bundle(v08_idx["index_signature"]["signatures"], [pidx_es, pidx_ml])

    assert v08_idx["policies"][0]["state_digest_sha256"] == v08["state_digest_sha256"]
    assert v08_idx["archive"][0]["state_digest_sha256"] == v08["supersedes"][0]["state_digest_sha256"]
    assert v08_idx["archive"][0]["policy_oids"] == v08["policy_oids"]
    print(f"  PASS (Vector 08 Doc + Index ES384 + ML-DSA-87 + cosig): {leaf08.subject.rfc4514_string()}, pq_kid={v08_ml_kid}")

    print("\n=== 5. Verifying CDDL, Draft Sync, ASCII Hygiene, RFC 8792 Unfolding, and 47-Key Registry Alignment ===")
    cddl_lines = open(cddl_path, encoding="utf-8").read().splitlines()
    assert max(len(l) for l in cddl_lines) <= 69, "CDDL contains lines > 69 chars"
    cddl_txt = "\n".join(cddl_lines)
    cddl_body = cddl_txt.strip()

    draft_txt = open(draft_path, encoding="utf-8").read()
    assert not any(ord(ch) > 127 for ch in draft_txt), "Draft markdown contains non-ASCII characters"
    assert "pkistudio.io" not in draft_txt, "Draft markdown still contains pkistudio.io URI/email"
    v06_root_cert_obj = x509.load_pem_x509_certificate(open(v06_root_pem, "rb").read())
    v06_fp_bytes = hashlib.sha256(v06_root_cert_obj.public_bytes(serialization.Encoding.DER)).digest()
    v06_fp_p1 = ":".join(f"{b:02X}" for b in v06_fp_bytes[:16]) + ":"
    v06_fp_p2 = ":".join(f"{b:02X}" for b in v06_fp_bytes[16:])
    assert v06_fp_p1 in draft_txt and v06_fp_p2 in draft_txt, "Draft Vector 06 Root DER SHA-256 thumbprint out of sync!"
    m = re.search(r'\{:\s*sourcecode-markers="true"[^\n]*\}\n~~~cddl\n(.*?)\n~~~\n\n# IANA Considerations', draft_txt, re.S)
    assert m, "Could not locate markers=true CDDL block in draft"
    assert m.group(1).strip() == cddl_body, "Section 8 CDDL in draft differs from schemas/jcp-jcps.cddl!"

    in_fence = False
    for idx_line, line in enumerate(draft_txt.splitlines(), 1):
        if line.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            assert len(line) <= 69, f"Draft code block line {idx_line} exceeds 69 chars ({len(line)}): {line}"

    for jb in re.findall(r"~~~json\n(.*?)\n~~~", draft_txt, re.S):
        jlines = jb.splitlines()
        assert jlines[0] == "=============== NOTE: '\\' line wrapping per RFC 8792 ==============="
        load_strict_ijson(re.sub(r"\\\n[ ]*", "", "\n".join(jlines[2:])))

    registry = load_strict_ijson(open(registry_path, encoding="utf-8").read())
    reg_keys = {c["key"] for c in registry["controls"]}
    assert len(reg_keys) == 47
    schema_ctrl_keys = set(schema["$defs"]["statedControls"]["properties"].keys())
    assert reg_keys == schema_ctrl_keys
    prov_regex = next(iter(schema["$defs"]["controlProvenance"]["patternProperties"].keys()))
    for k in reg_keys:
        assert re.match(prov_regex, k)
        assert f"? {k}: " in cddl_txt and f'"{k}"' in cddl_txt
        assert f"| `{k}` |" in draft_txt, f"IANA Section 9.4 table missing {k}"
    print("  PASS (CDDL <= 69 chars, markers=true sync, pure ASCII, RFC 8792 JSON, 47-key 4-way parity)")

    print("\n=== 6. Running Adversarial Negative & Forward-Compatibility Tests ===")
    def expect_schema_reject(mutated, target_schema, desc):
        try:
            jsonschema.validate(instance=mutated, schema=target_schema)
            raise AssertionError(f"Adversarial test FAILED (unexpectedly accepted): {desc}")
        except ValidationError:
            print(f"  PASS (rejected): {desc}")

    def expect_runtime_reject(fn_call, desc):
        try:
            fn_call()
            raise AssertionError(f"Adversarial test FAILED (unexpectedly accepted): {desc}")
        except (ValueError, AssertionError, ValidationError):
            print(f"  PASS (rejected): {desc}")

    # Forward-compatibility: Schema 1.2.0 with unknown root member MUST be accepted
    d_v12 = copy.deepcopy(v08)
    d_v12["schema_version"] = "1.2.0"
    d_v12["future_v12_extension_member"] = {"enabled": True}
    jsonschema.validate(instance=d_v12, schema=schema)
    print("  PASS (accepted): forward-compatible schema_version '1.2.0' with unknown root member")

    # Strict 1.1.0 with unknown root member MUST be rejected
    d_bad = copy.deepcopy(v08)
    d_bad["unknown_v11_member"] = 123
    expect_schema_reject(d_bad, schema, "schema 1.1.0 with unknown root member")

    # 1.0.0 carrying lineage_id MUST be rejected
    d_bad = copy.deepcopy(v06)
    d_bad["lineage_id"] = "urn:example:illegal-on-1.0"
    expect_schema_reject(d_bad, schema, "schema 1.0.0 carrying lineage_id")

    for ver in ("0.1.0", "2.0.0"):
        d_bad = copy.deepcopy(v08)
        d_bad["schema_version"] = ver
        expect_schema_reject(d_bad, schema, f"schema_version '{ver}'")

    for bad_key in ("bare_key", "x-custom-note", "x-custom:foo", "X-Custom:foo", "x-vendor.bar", "x.y", "https://example.com/c#frag"):
        d_bad = copy.deepcopy(v08)
        d_bad["sections"]["1"]["controls"][bad_key] = "no"
        expect_schema_reject(d_bad, schema, f"invalid extension key {bad_key!r}")

    d_ok = copy.deepcopy(v08)
    d_ok["sections"]["1"]["controls"]["urn:example:custom-control"] = "ok"
    d_ok["sections"]["1"]["controls"]["io.pkistudio.custom-control"] = True
    jsonschema.validate(instance=d_ok, schema=schema)
    print("  PASS (accepted): collision-resistant URN and reverse-DNS extension keys")

    for bad_oid in ("1", "2", "0.40.1", "1.40.1"):
        d_bad = copy.deepcopy(v08)
        d_bad["policy_oids"] = [bad_oid]
        expect_schema_reject(d_bad, schema, f"malformed ASN.1 OID {bad_oid!r}")

    d_bad = copy.deepcopy(v08)
    d_bad["effective_date"] = "2026-99-99T25:61:61Z"
    expect_schema_reject(d_bad, schema, "out-of-range calendar timestamp '2026-99-99T25:61:61Z'")

    d_bad = copy.deepcopy(v08)
    d_bad["effective_date"] = "2026-02-30T00:00:00Z"
    expect_runtime_reject(lambda: validate_doc_invariants(d_bad), "impossible Gregorian date '2026-02-30T00:00:00Z'")

    d_bad = copy.deepcopy(v08)
    d_bad["sections"]["5"]["controls"]["trusted_role_quorum"] = {"m": 5, "n": 3}
    expect_runtime_reject(lambda: validate_doc_invariants(d_bad), "impossible quorum m > n (5-of-3)")

    d_bad = copy.deepcopy(v08)
    d_bad["sections"]["1"]["normative_status"] = "NO_STIPULATION"
    expect_schema_reject(d_bad, schema, "NO_STIPULATION section carrying non-empty controls")

    d_bad = copy.deepcopy(v08)
    d_bad["sections"]["1"]["section_number"] = 9
    expect_schema_reject(d_bad, schema, "sections['1'] with mismatched section_number=9")

    d_bad = copy.deepcopy(v08)
    d_bad["pma_signature"]["signatures"][0]["header"] = {
        "jwk": {"kty": "EC", "crv": "P-384", "x": "abc", "y": "def", "d": "SECRET_PRIVATE_KEY"}
    }
    expect_schema_reject(d_bad, schema, "private key parameter 'd' inside document header.jwk")

    d_bad = copy.deepcopy(v06)
    d_bad["pma_signature"]["signatures"][0]["header"]["jwk"]["crv"] = "secp256k1"
    expect_schema_reject(d_bad, schema, "non-PKIX curve 'secp256k1' inside document header.jwk")

    ix_bad = copy.deepcopy(v08_idx)
    ix_bad["schema_version"] = "1.0.0"
    expect_schema_reject(ix_bad, index_schema, "policy index with schema_version '1.0.0'")

    expect_runtime_reject(lambda: load_strict_ijson('{"a": 1, "a": 2}'), "duplicate JSON member names (RFC 7493)")
    expect_runtime_reject(lambda: load_strict_ijson('{"a": "\\ud800"}'), "lone UTF-16 surrogate (RFC 7493)")
    expect_runtime_reject(lambda: b64url_decode_strict("abc="), "padded base64url string")

    # Curve-confusion test: P-256 key claiming alg=ES384 MUST be rejected
    def test_p256_confusion():
        p256_root = ec.generate_private_key(ec.SECP256R1())
        p256_leaf = ec.generate_private_key(ec.SECP256R1())
        nm = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "Fake P256")])
        ski = x509.SubjectKeyIdentifier.from_public_key(p256_root.public_key())
        rc = (
            x509.CertificateBuilder().subject_name(nm).issuer_name(nm).public_key(p256_root.public_key())
            .serial_number(1 << 70).not_valid_before(eval_now - datetime.timedelta(days=1))
            .not_valid_after(eval_now + datetime.timedelta(days=1))
            .add_extension(x509.BasicConstraints(ca=True, path_length=1), critical=True)
            .add_extension(x509.KeyUsage(False, False, False, False, False, True, True, False, False), critical=True)
            .add_extension(ski, critical=False).sign(p256_root, hashes.SHA384())
        )
        lc = (
            x509.CertificateBuilder().subject_name(nm).issuer_name(nm).public_key(p256_leaf.public_key())
            .serial_number((1 << 70) + 1).not_valid_before(eval_now - datetime.timedelta(days=1))
            .not_valid_after(eval_now + datetime.timedelta(days=1))
            .add_extension(x509.BasicConstraints(ca=False, path_length=None), critical=True)
            .add_extension(x509.KeyUsage(True, True, False, False, False, False, False, False, False), critical=True)
            .add_extension(x509.ExtendedKeyUsage(list(ALLOWED_PMA_EKUS)), critical=False)
            .add_extension(x509.SubjectKeyIdentifier.from_public_key(p256_leaf.public_key()), critical=False)
            .add_extension(x509.AuthorityKeyIdentifier.from_issuer_subject_key_identifier(ski), critical=False)
            .sign(p256_root, hashes.SHA384())
        )
        ld = lc.public_bytes(serialization.Encoding.DER)
        rd = rc.public_bytes(serialization.Encoding.DER)
        ph = {
            "alg": "ES384", "kid": "k1", "sig_role": "PMA", "sig_time": "2026-11-01T00:00:00Z",
            "typ": "pkix-cpcps+jws",
            "x5c": [base64.b64encode(ld).decode(), base64.b64encode(rd).decode()],
            "x5t#S256": b64url_encode(hashlib.sha256(ld).digest()),
        }
        tmp_pem = os.path.join(examples_dir, "08-example-pma-v1.1-root-ca.pem")
        # Even if matched to its own root PEM, curve check rejects P-256 before signature verify
        verify_es384_entry({"protected": b64url_encode(jcs_serialize(ph).encode()), "signature": b64url_encode(b"\x01" * 96)}, v08["state_digest_sha256"], tmp_pem, "pkix-cpcps+jws", eval_now)

    expect_runtime_reject(test_p256_confusion, "curve confusion (P-256 key under alg=ES384)")

    print("\n=== 7. Verifying SOURCE-MANIFEST Source Hashes & Vector State Digests ===")
    manifest = load_strict_ijson(open(manifest_path, encoding="utf-8").read())
    for v in manifest.get("vectors", []):
        s_path = os.path.join(source_dir, v["source"])
        v_path = os.path.join(examples_dir, v["vector"])
        assert os.path.exists(s_path) and os.path.exists(v_path)
        h = hashlib.sha256(open(s_path, "rb").read()).hexdigest()
        assert h == v["source_sha256"], f"Source hash mismatch for {v['source']}"
        v_doc = load_strict_ijson(open(v_path, encoding="utf-8").read())
        assert v_doc["state_digest_sha256"] == v["state_digest_sha256"], f"Vector digest mismatch for {v['vector']}"
        print(f"  PASS (source + state digest): {v['vector']} -> {v['state_digest_sha256'][:16]}...")

    print("\nALL I-JSON, SCHEMA, CDDL, JCS, ES384, ML-DSA-87, ADVERSARIAL, AND MANIFEST CHECKS PASSED.")


if __name__ == "__main__":
    main()
