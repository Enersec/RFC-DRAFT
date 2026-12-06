# IETF Datatracker `-00` Submission Checklist (`draft-plevy-lamps-rfc3647-json-00`)

This checklist matches [`draft-plevy-lamps-rfc3647-json-00.md`](draft-plevy-lamps-rfc3647-json-00.md) as committed in this package. The draft names **Paul Levy** (`paul.levy@enersec.co.uk`, `Enersec / PKI Studio`) in the front matter, targets the **LAMPS** Working Group (`wg: LAMPS`), and sets `submissiontype: IETF`, `category: info`, and `ipr: trust200902`.

1. **Zero invented defaults.** A control key is emitted only when the source CP/CPS states it (with `control_provenance`) or a PMA operator confirms it. Unstated `well_known_jcp_uri` and contact fields are omitted on third-party corpus vectors (`01`–`05` and `07`).
2. **Third-party vectors.** Vectors `01` through `05` and `07` carry `pma_signature` of `{ "status": "invalidated", "needs_resigning": true, "reason": "..." }` and omit `canonicalization`, `signed_digest_sha256`, and `signatures`.
3. **Dual-signed demonstration vectors (`06` and `08`).**
   - `examples/06-pkistudio-pma-signed-demo-v1.0.jcps.json` demonstrates backward-compatible Schema `1.0.0`, dual-signed with `ES384` (low-`S`, RFC 5280 `AuthorityKeyIdentifier`, >=64-bit CSPRNG serials, and demonstration PMA EKU `1.3.6.1.4.1.32473.1.3.1`) and `ML-DSA-87` (with legacy unprotected `header.signing_time` `2026-10-31T13:40:00Z`).
   - `examples/08-example-pma-v1.1.jcps.json` and `examples/08-example-pma-v1.1-index.jcps-index.json` demonstrate Schema `1.1.0` (`lineage_id`, `sequence`, UTC `effective_date`, same-authority structured `supersedes`, `policy_oids`-scoped `archive` entries, dual `ES384` + `ML-DSA-87` signatures with protected `sig_time`, `sig_role`, and `cosig`, `renderings`, and all 9 RFC 3647 sections).
4. **Out-of-band pins for Vector `06` and Vector `08`.**
   - Vector `06`: DER SHA-256 thumbprint of `examples/06-pkistudio-pma-root-ca.pem` is `C9:40:05:08:2D:27:69:28:A0:DF:35:2E:B9:2D:AC:09:90:D5:54:25:E4:EC:5E:CA:03:99:65:C4:B9:9F:1E:7D`, and its `ML-DSA-87` co-signer `kid` pin is `Jbh1phrn32HsZ0Lc7Gi1MG3Jagai1G_j6l4A2SerMbc`.
   - Vector `08`: Anchored by `examples/08-example-pma-v1.1-root-ca.pem` and `ML-DSA-87` `kid` pin `ggdv2xIFROjz0hAJvmxYLAWSwhc1jRS6O1eFMwtSr6s`.
5. **Demonstration OIDs (RFC 5612 PEN `32473`).** Policy OIDs `1.3.6.1.4.1.32473.1.1.1` and `1.3.6.1.4.1.32473.1.2.1`, plus pre-IANA demonstration PMA-signing EKU `1.3.6.1.4.1.32473.1.3.1` (avoiding squatting on unassigned `1.3.6.1.5.5.7.3.TBD1` integers prior to IANA allocation under RFC 7299).
6. **Source binding.** `examples/SOURCE-MANIFEST.json` records, for each of the seven corpus vectors (`01`–`07`), the source filename, the SHA-256 of the source bytes, and the vector's `state_digest_sha256`. `tests/validate_jcs_and_signatures.py` verifies both hashes alongside strict RFC 7493 I-JSON parsing, schema/CDDL parity, 47-key registry alignment, RFC 8785 JCS digests, `ES384`, and `ML-DSA-87` signatures in CI (`.github/workflows/validate.yml`).
7. **References & IANA Templates.** All 69 declared references (`36` normative, `33` informative) are cited with zero unused entries and zero Standards-Track DOWNREF traps (`RFC 6979` kept informative). Media types use `LIMITED USE` on embedded `+jws` `typ` tags; JWS headers (`sig_role`, `sig_time`, `cosig`) satisfy RFC 7515 §9.1.1 (`<= 8` chars); `.well-known` URIs request `provisional` status for `-00` (`Informational`) per RFC 8615 §3.1; Section 9.4 provides full RFC 8126 §4.6 Designated Expert criteria and a 47-row table; and Section 9.5 requests `id-kp-pkixCpCpsSigning` under RFC 7299.
8. **CDDL and JSON Schema.** `schemas/jcp-jcps.cddl` (marked with `<CODE BEGINS>` / `<CODE ENDS>` via `markers="true"` in Section 8 per IETF TLP 5.0 §4.b) is normative and `<= 69` columns on every line.
9. **Licensing & IPR (BCP 78 / TLP 5.0 & BCP 79).**
   - `ipr: trust200902` in frontmatter emits the mandatory IETF BCP 78 (RFC 5378) Copyright & Legal Provisions boilerplate inside compiled XML/TXT/HTML outputs.
   - Root [`LICENSE`](LICENSE) uses verbatim TLP 5.0 §6.b.i and §4.c copyright legends (**Revised BSD / `BSD-3-Clause`**) for Code Components and explicit third-party copyright notices for `source/01..05,07` (verify redistribution terms for commercial PDFs `02`–`05` before switching GitHub visibility to Public).
   - Under **BCP 79 (RFC 8179)**, if Paul Levy or Enersec knows of any patents or patent applications covering technology in this draft, file an IPR disclosure at https://datatracker.ietf.org/ipr/new-specific/ upon submission (no filing is required if none apply).

---

## End-to-End IETF Datatracker & LAMPS Submission Procedure

1. **Pre-flight Git History, Public Repository Visibility & Credential Hygiene:**
   - Remove any plaintext PAT from local `.git/config` (`git remote set-url origin https://github.com/Enersec/RFC-DRAFT.git` + `gh auth setup-git`) and create a clean single-commit orphan `main` branch authored by `Paul Levy <paul.levy@enersec.co.uk>`.
   - Switch `https://github.com/Enersec/RFC-DRAFT` from Private to **Public** so all `$schema` (`raw.githubusercontent.com/Enersec/RFC-DRAFT/main/schemas/...`), trust-anchor, and RFC 7942 `Implementation Status` links resolve with anonymous **HTTP 200** (all synthetic example URIs use RFC 2606 `example.com`, so no `pkistudio.io` app changes are required).
2. **Retrieve Verified RFCXML v3 & Run Final `idnits` Check:**
   - Download the `draft-plevy-lamps-rfc3647-json-00-build` artifact (`draft-plevy-lamps-rfc3647-json-00.xml`, `.txt`, `.html`) from the latest green GitHub Actions run of `.github/workflows/validate.yml` (verifies `version="3"`, zero `xml2rfc` warnings/errors, all lines `<= 72` characters, and `idnits`).
3. **Upload to IETF Datatracker (`/submit/`):**
   - Navigate to https://datatracker.ietf.org/submit/ and upload **`draft-plevy-lamps-rfc3647-json-00.xml`**.
   - Confirm parsed metadata: Document Name `draft-plevy-lamps-rfc3647-json-00`, Stream `IETF`, Intended Status `Informational`, Author `Paul Levy <paul.levy@enersec.co.uk>`.
   - Click **Post** and complete Datatracker confirmation.
4. **BCP 79 IPR Disclosure Check:**
   - If applicable, submit a declaration at https://datatracker.ietf.org/ipr/new-specific/ referencing `draft-plevy-lamps-rfc3647-json`.
5. **Announce to the LAMPS Working Group (`spasm@ietf.org`):**
   - Send a concise introduction email to `spasm@ietf.org` summarizing the problem statement (machine-readable RFC 3647 JSON companion across Sections 1–9, 47-key control taxonomy, JCS/JWS + `ES384` / `ML-DSA-87` co-signing, and cached/asynchronous linting & cross-certification workflows), linking `https://datatracker.ietf.org/doc/draft-plevy-lamps-rfc3647-json/` and `https://github.com/Enersec/RFC-DRAFT`, and requesting WG review and a 10-minute presentation slot at the next IETF meeting.
