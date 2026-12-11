# IETF Internet-Draft: Machine-Readable Certificate Policy and Certification Practice Statement (JCP/JCPS)

[![CI Validation](https://github.com/Enersec/RFC-DRAFT/actions/workflows/validate.yml/badge.svg)](https://github.com/Enersec/RFC-DRAFT/actions/workflows/validate.yml)
[![IETF Datatracker](https://img.shields.io/badge/IETF%20Datatracker-draft--plevy--lamps--rfc3647--json--00-blue.svg)](https://datatracker.ietf.org/doc/draft-plevy-lamps-rfc3647-json/)
[![Media Type](https://img.shields.io/badge/Media%20Type-application%2Fpkix--cpcps%2Bjson-indigo.svg)](https://www.ietf.org/archive/id/draft-plevy-lamps-rfc3647-json-00.html)

This repository contains the standalone IETF Internet-Draft submission package, normative CDDL grammar, JSON Schemas, and reference test vectors for **RFC 3647 JSON (JCP/JCPS)**.

---

## Specification Overview

* **Document Name:** `draft-plevy-lamps-rfc3647-json-00` ([IETF Datatracker](https://datatracker.ietf.org/doc/draft-plevy-lamps-rfc3647-json/) | [HTML](https://www.ietf.org/archive/id/draft-plevy-lamps-rfc3647-json-00.html) | [TXT](https://www.ietf.org/archive/id/draft-plevy-lamps-rfc3647-json-00.txt))
* **Title:** JSON Representation for the Internet X.509 Public Key Infrastructure Certificate Policy and Certification Practices Framework (JCP/JCPS)
* **Target Working Group:** IETF LAMPS (`spasm@ietf.org` — [Discussion Thread](https://mailarchive.ietf.org/arch/msg/spasm/0sfRD0kP9kwPWHyCGO4xKQYmQk4/))
* **Intended Status:** Informational (Companion to RFC 3647)
* **Media Types:** `application/pkix-cpcps+json`, `application/pkix-cpcps+jws` (limited use), `application/pkix-cpcps-index+json`, `application/pkix-cpcps-index+jws` (limited use)
* **Well-Known URIs:** `/.well-known/pkix-cpcps.json`, `/.well-known/pkix-cpcps-index.json` (`https` only)
* **Canonicalization:** RFC 8785 JSON Canonicalization Scheme (JCS) over strict RFC 7493 I-JSON
* **Digital Signatures:** RFC 7515 JSON Web Signature (JWS) multi-signature envelope (`ES384` + NIST FIPS 204 / RFC 9964 `ML-DSA-87`)
* **License:** IETF BCP 78 / TLP 5.0 (`trust200902`) for specification prose; Revised BSD (`BSD-3-Clause`, TLP Section 4.c) for Code Components ([`LICENSE`](LICENSE))

---

## Repository Structure

```
├── draft-plevy-lamps-rfc3647-json-00.md     # Authoritative kramdown-rfc Internet-Draft source
├── LICENSE                                  # IETF BCP 78 / TLP 5.0 + Revised BSD (Code Components) + 3rd-party notices
├── schemas/
│   ├── jcp-jcps.schema.json                 # JSON Schema (Draft 2020-12, informative)
│   ├── jcp-jcps.cddl                        # Concise Data Definition Language (CDDL, RFC 8610, normative)
│   ├── jcp-jcps-index.schema.json           # Signed policy currency index schema (Schema 1.1.0+)
│   └── controls-registry.json               # IANA JCP/JCPS Control Keys snapshot (v1.1.0, 47 keys across §§1-9)
├── examples/
│   ├── 01-isrg-lets-encrypt-v6.2.jcps.json  # Let's Encrypt / ISRG CP/CPS (WebPKI / ACME)
│   ├── 02-digicert-public-trust-v7.09.jcps.json # DigiCert Global Public Trust CPS
│   ├── 03-google-trust-services-tls-v6.10.jcps.json # Google Trust Services (GTS) TLS CP/CPS
│   ├── 04-sslcom-cp-cps-v1.34-pqc.jcps.json  # SSL.com Quantum-Resilient PQC Hybrid CP/CPS
│   ├── 05-emudhra-india-pki-cps-v4.2.1.jcps.json # eMudhra Qualified Electronic Signatures (CCA India)
│   ├── 06-pkistudio-pma-signed-demo-v1.0.jcps.json # Dual-Signed PMA Demo Vector v1.0.0 (ES384 + ML-DSA-87)
│   ├── 06-pkistudio-pma-root-ca.pem         # PMA Root CA Trust Anchor Certificate (v1.0.0 Demo)
│   ├── 07-fpki-fbca-cert-policy-v3.9.jcps.json # US Federal PKI (FPKI) FBCA CP (Bridge CA)
│   ├── 08-example-pma-v1.1.jcps.json        # Dual-Signed Schema 1.1.0 Vector (ES384 + ML-DSA-87, AKI, lineage)
│   ├── 08-example-pma-v1.1-index.jcps-index.json # Dual-Signed Schema 1.1.0 Policy Index Vector
│   ├── 08-example-pma-v1.1-root-ca.pem      # Example PMA v1.1 Root CA Trust Anchor Certificate
│   └── SOURCE-MANIFEST.json                 # Cryptographic source hashes and JCS state digests
├── tests/
│   └── validate_jcs_and_signatures.py       # Automated Python test runner for I-JSON, JCS, schemas, CDDL, and JWS
├── scripts/
│   ├── fetch_sources.py                     # Cross-platform source SHA-256 verifier & upstream CA fetcher
│   └── fetch_sources.ps1                    # PowerShell source SHA-256 verifier & upstream CA fetcher
└── source/                                  # Pristine human-facing CP/CPS input corpus (PDF, HTML, MD)
```

---

## Test Vectors Summary

All test vectors under `examples/` validate against `schemas/jcp-jcps.schema.json` (and `schemas/jcp-jcps-index.schema.json`) and verify RFC 8785 canonical state digests (`state_digest_sha256`):

| Vector | Issuing Authority | Format / Focus | Distinct Controls | Signature Status |
|:---|:---|:---|:---:|:---:|
| `01` | Let's Encrypt (ISRG) | Markdown (ACME, 100-day TLS) | 18 | `invalidated` (third-party) |
| `02` | DigiCert | PDF (Global WebPKI, S/MIME, CS, DocSign) | 14 | `invalidated` (third-party) |
| `03` | Google Trust Services | HTML (CAA validation, WebPKI) | 15 | `invalidated` (third-party) |
| `04` | SSL.com | PDF (NIST FIPS PQC, Hybrid) | 18 | `invalidated` (third-party) |
| `05` | eMudhra | PDF (eIDAS / CCA India QES) | 7 | `invalidated` (third-party) |
| `06` | PKI Studio PMA Demo | Dual-Signed JWS v1.0.0 (`ES384` + `ML-DSA-87`) | 16 | **`HYBRID_TRUST_ANCHOR_VERIFIED`** |
| `07` | Federal PKI (FPKI) FBCA | PDF (Bridge CA, `STANDALONE_CP`) | 9 | `invalidated` (third-party) |
| `08` | Example PKI Authority | Dual-Signed v1.1.0 Document + Policy Index (All 9 Sections) | 42 | **`HYBRID_TRUST_ANCHOR_VERIFIED`** |

---

## Verifying & Re-Fetching Upstream CP/CPS Sources

Committed snapshots in `source/` guarantee deterministic offline `source_sha256` verification against [`examples/SOURCE-MANIFEST.json`](examples/SOURCE-MANIFEST.json). To verify local digests or download fresh upstream copies into `source/_fetched/` for comparison:

```bash
python scripts/fetch_sources.py
python scripts/fetch_sources.py --fetch
```

(On Windows PowerShell: `.\scripts\fetch_sources.ps1 -Fetch`.)

---

## Generating IETF Internet-Draft Outputs

To compile the RFCXML v3, TXT, and HTML versions using `kramdown-rfc` (`v: 3` frontmatter) and `xml2rfc`:

```bash
kramdown-rfc draft-plevy-lamps-rfc3647-json-00.md > draft-plevy-lamps-rfc3647-json-00.raw.xml
xml2rfc --v2v3 draft-plevy-lamps-rfc3647-json-00.raw.xml -o draft-plevy-lamps-rfc3647-json-00.xml
rm -f draft-plevy-lamps-rfc3647-json-00.raw.xml
xml2rfc --v3 --text --html draft-plevy-lamps-rfc3647-json-00.xml
```

---

## License & Attribution

* **Specification Prose (`draft-plevy-lamps-rfc3647-json-00.md`):** Subject to IETF BCP 78 (RFC 5378) and the IETF Trust Legal Provisions Relating to IETF Documents (TLP 5.0, `trust200902`).
* **Code Components (`schemas/*`, `tests/*`, `.github/workflows/*`, synthetic vectors `06` & `08`):** Licensed under the **Revised BSD License (`BSD-3-Clause`)** per IETF TLP Section 4.c.
* **Third-Party CP/CPS Corpus (`source/01..05,07` & derived vectors `01..05,07`):** Copyright remains with the respective issuing CAs/PMAs; included solely as non-authoritative interoperability examples with `"pma_signature": { "status": "invalidated", "needs_resigning": true, "reason": "..." }`.

See [`LICENSE`](LICENSE) for full legal text. Maintained by Enersec / PKI Studio.
