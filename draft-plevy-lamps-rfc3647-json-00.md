---
title: "JSON Representation for the Internet X.509 Public Key Infrastructure Certificate Policy and Certification Practices Framework (JCP/JCPS)"
abbrev: "RFC 3647 JSON Format (JCP/JCPS)"
docname: draft-plevy-lamps-rfc3647-json-00
category: info
submissiontype: IETF
v: 3
ipr: trust200902
area: Security
wg: LAMPS
keyword:
  - PKIX
  - X.509
  - RFC 3647
  - Certificate Policy
  - Certification Practice Statement
  - JSON
  - JWS
  - Post-Quantum Cryptography
author:
  - ins: P. Levy
    name: Paul Levy
    org: Enersec / PKI Studio
    email: paul.levy@enersec.co.uk
normative:
  RFC2119:
  RFC3161:
  RFC3339:
  RFC3647:
  RFC3986:
  RFC4514:
  RFC4648:
  RFC5280:
  RFC6648:
  RFC6838:
  RFC6901:
  RFC7299:
  RFC7493:
  RFC7515:
  RFC7517:
  RFC7518:
  RFC7638:
  RFC7797:
  RFC8126:
  RFC8174:
  RFC8259:
  RFC8288:
  RFC8610:
  RFC8615:
  RFC8785:
  RFC9110:
  RFC9457:
  RFC9864:
  RFC9964:
  FIPS180-4:
    title: "Secure Hash Standard (SHS)"
    author:
      - org: National Institute of Standards and Technology
    date: 2015-08
    seriesinfo:
      FIPS: PUB 180-4
  FIPS186-5:
    title: "Digital Signature Standard (DSS)"
    author:
      - org: National Institute of Standards and Technology
    date: 2023-02
    seriesinfo:
      FIPS: PUB 186-5
  FIPS140-2:
    title: "Security Requirements for Cryptographic Modules"
    author:
      - org: National Institute of Standards and Technology
    date: 2001-05
    seriesinfo:
      FIPS: PUB 140-2
  FIPS140-3:
    title: "Security Requirements for Cryptographic Modules"
    author:
      - org: National Institute of Standards and Technology
    date: 2019-03
    seriesinfo:
      FIPS: PUB 140-3
  FIPS204:
    title: "Module-Lattice-Based Digital Signature Standard (ML-DSA)"
    author:
      - org: National Institute of Standards and Technology
    date: 2024-08
    seriesinfo:
      FIPS: PUB 204
  ISO3166-1:
    title: "Codes for the representation of names of countries and their subdivisions -- Part 1: Country code"
    author:
      - org: International Organization for Standardization
    date: 2020-08
    seriesinfo:
      ISO: "3166-1:2020"
  ISO3166-2:
    title: "Codes for the representation of names of countries and their subdivisions -- Part 2: Country subdivision code"
    author:
      - org: International Organization for Standardization
    date: 2020-08
    seriesinfo:
      ISO: "3166-2:2020"
informative:
  RFC5480:
  RFC5612:
  RFC5639:
  RFC6484:
  RFC6960:
  RFC6979:
  RFC7382:
  RFC7942:
  RFC8037:
  RFC8410:
  RFC8555:
  RFC8659:
  RFC8792:
  RFC9881:
  RFC9909:
  RFC9935:
  RFC10073:
  I-D.ietf-cose-sphincs-plus:
  I-D.ietf-jose-pq-composite-sigs:
  NIST-IR-8547:
    title: "Transition to Post-Quantum Cryptography Standards"
    author:
      - org: National Institute of Standards and Technology
    date: 2026-10
    seriesinfo:
      NIST: IR 8547
  CNSA-2.0:
    title: "Commercial National Security Algorithm Suite 2.0 (CNSA 2.0)"
    author:
      - org: National Security Agency
    date: 2022-09
  NIST-SP-800-53:
    title: "Security and Privacy Controls for Information Systems and Organizations, Revision 5"
    author:
      - org: National Institute of Standards and Technology
    date: 2020-09
    seriesinfo:
      NIST: SP 800-53 Rev. 5
  FIPS203:
    title: "Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM)"
    author:
      - org: National Institute of Standards and Technology
    date: 2024-08
    seriesinfo:
      FIPS: PUB 203
  FIPS205:
    title: "Stateless Hash-Based Digital Signature Standard (SLH-DSA)"
    author:
      - org: National Institute of Standards and Technology
    date: 2024-08
    seriesinfo:
      FIPS: PUB 205
  ISO27001:
    title: "Information security, cybersecurity and privacy protection -- Information security management systems -- Requirements"
    author:
      - org: International Organization for Standardization
    date: 2022-10
    seriesinfo:
      ISO/IEC: "27001:2022"
  ETSI-EN-319-411-1:
    title: "Electronic Signatures and Infrastructures (ESI); Policy and security requirements for Trust Service Providers issuing certificates; Part 1: General requirements"
    author:
      - org: European Telecommunications Standards Institute
    date: 2021-05
    seriesinfo:
      ETSI: EN 319 411-1
  ETSI-EN-319-411-2:
    title: "Electronic Signatures and Infrastructures (ESI); Policy and security requirements for Trust Service Providers issuing certificates; Part 2: Requirements for trust service providers issuing EU qualified certificates"
    author:
      - org: European Telecommunications Standards Institute
    date: 2021-05
    seriesinfo:
      ETSI: EN 319 411-2
  EIDAS:
    title: "Regulation (EU) No 910/2014 of the European Parliament and of the Council of 23 July 2014 on electronic identification and trust services for electronic transactions in the internal market"
    author:
      - org: European Union
    date: 2014-07
  WEBTRUST-CA:
    title: "Trust Services Principles and Criteria for Certification Authorities (WebTrust for CAs)"
    author:
      - org: Chartered Professional Accountants of Canada (CPA Canada)
    date: 2025
    target: https://www.cpacanada.ca/webtrust
  CCADB:
    title: "Common CA Database (CCADB) Policy"
    author:
      - org: CCADB Steering Committee
    date: 2026
    target: https://www.ccadb.org/
  CABF-BR:
    title: "Baseline Requirements for the Issuance and Management of Publicly-Trusted TLS Server Certificates, Version 2.3.2"
    author:
      - org: CA/Browser Forum
    date: 2026-12
    target: https://cabforum.org/working-groups/server/baseline-requirements/documents/
  JSON-SCHEMA-2020-12:
    title: "JSON Schema: A Media Type for Describing JSON Documents (Draft 2020-12)"
    author:
      - ins: A. Wright
      - ins: H. Andrews
      - ins: B. Hutton
      - ins: G. Dennis
    date: 2022-06
    target: https://json-schema.org/draft/2020-12/json-schema-core.html
  OSCAL:
    title: "Open Security Controls Assessment Language (OSCAL)"
    author:
      - org: National Institute of Standards and Technology
    date: 2024
    target: https://pages.nist.gov/OSCAL/
--- abstract

Certificate Policies (CP) and Certification Practice Statements (CPS) structured according to the Internet X.509 Public Key Infrastructure framework (RFC 3647) are traditionally published only as unstructured prose, preventing relying parties, auditors, root programs, and certificate linters from automatically verifying whether issued certificates and Certification Authority (CA) operations conform to declared policy commitments.

This document defines an Informational companion JSON representation (`application/pkix-cpcps+json`), JSON Certificate Policy / JSON Certification Practice Statement (JCP/JCPS), together with a signed policy currency index (`application/pkix-cpcps-index+json`). The human-readable CP or CPS remains the legally governing narrative document; JCP/JCPS complements that prose by preserving the canonical nine-section outline and four-state clause status while adding typed controls across cryptographic algorithms (including Post-Quantum Cryptography), hardware security modules, multi-person quorums, validity ceilings, revocation timelines, CA hierarchies, X.509v3 certificate profiles, canonical state digests, and Detached JSON Web Signature non-repudiation.

--- middle

# Introduction

For over two decades, {{RFC3647}} has served as the foundational governance template for Public Key Infrastructure (PKI). By standardizing a nine-section outline -- spanning Introduction (Outline Section 1) through Other Business and Legal Matters (Outline Section 9) -- {{RFC3647}} enabled Policy Management Authorities (PMAs), Certification Authorities (CAs), auditors, and relying parties to locate equivalent policy provisions across disparate trust domains.

However, because {{RFC3647}} predates modern infrastructure-as-code (IaC), short-lived automated issuance, and continuous compliance pipelines, its deliverables -- the Certificate Policy (CP) and Certification Practice Statement (CPS) -- have remained static, narrative-heavy prose documents.

## Problem Statement: The Prose Bottleneck

Relying solely on unstructured prose for CP and CPS deliverables creates four operational bottlenecks in modern PKI governance:

1. **Inability to Lint Certificates Against Issuing CPSs:** Open-source and enterprise certificate linters validate X.509 certificates ({{RFC5280}}) against global baseline profiles, but cannot automatically ingest a specific CA's CPS to verify during pre-issuance Registration Authority checks or Certificate Transparency monitoring that a certificate issued under a declared Policy Object Identifier (OID) complies with the stricter key sizes, validity ceilings, or Extended Key Usages (EKUs) promised in Sections 6 and 7 of that CA's own CPS.
2. **Manual Policy-Drift Auditing and Cryptographic Transition:** When a CA modifies its operational hierarchy -- such as introducing short-lived subscriber certificates under {{CABF-BR}}, phasing out legacy elliptic curves such as `ECDSA P-256` on CA signing tiers ahead of root-program cutoffs, aligning with {{NIST-IR-8547}} and {{CNSA-2.0}} transition schedules, or deploying pure ({{RFC9881}}, {{RFC9909}}, {{RFC9935}}) and composite ({{RFC10073}}) Post-Quantum Cryptography (PQC; {{FIPS203}}, {{FIPS204}}, {{FIPS205}}) -- Policy Management Authorities and external auditors must manually cross-reference hundreds of pages of prose to detect policy drift unless those commitments are machine-verifiable.
3. **Cross-Certification, Compliance Disclosure, and Cached Policy Evaluation:** Section 6(a) and Section 3.3.2 of {{RFC3647}} envisioned comparing two CPs to assess policy equivalence for cross-certification. Without a machine-readable representation and cryptographic non-repudiation, trust-store governance registries (such as {{CCADB}}), enterprise zero-trust or mutual-TLS gateways, and bridge PKIs cannot automatically evaluate peer policy guarantees using pre-fetched or locally cached policy state. (JCP/JCPS is designed for asynchronous ingestion, pre-issuance linting, audit pipelines, and cached gateway evaluation -- never for synchronous HTTP retrieval during latency- and privacy-sensitive public TLS handshakes.)
4. **Heuristic Parsing Fragility:** Compliance tools attempting to extract cryptographic parameters from published PDF or Markdown CP/CPS documents must rely on fragile regular expressions and layout heuristics, which break across vendor formatting conventions and table-of-contents structures.

## Scope and Relationship to RFC 3647

This document is an Informational companion to {{RFC3647}}. It does not replace the legal or narrative role of a human-readable CP or CPS, nor does it alter the nine-section outline established by {{RFC3647}}. Across {{RFC3647}}, roughly 60% of a policy's substantive clauses govern organizational, procedural, audit, and legal commitments (Sections 1-5, 8, and 9), while roughly 40% specify cryptographic and profile technology (Sections 6 and 7). Rather than modeling only cryptographic wire profiles, JCP/JCPS normalizes all nine sections into a standardized JSON serialization ({{RFC8259}}) for machine-to-machine (M2M) evaluation and multi-format publication that:

* Mirrors the nine-section structural hierarchy of {{RFC3647}} Section 4 and Section 6;
* Categorizes every section and subsection using an explicit four-state `normative_status` (`STATED`, `NO_STIPULATION`, `NOT_APPLICABLE`, or `DELEGATED_TO_CPS`);
* Supports both human-readable Markdown narrative (`narrative_markdown`) and strongly typed policy and technical control parameters (`controls`) across all nine sections;
* Represents CA hierarchy nodes (`ca_hierarchy`) and X.509v3 certificate profiles (`certificate_profiles`) as first-class JSON objects;
* Provides a Detached JSON Web Signature ({{RFC7515}}) non-repudiation block (`pma_signature`) over the {{RFC8785}} canonicalized policy state; and
* Complements the human-readable CP/CPS prose and enables deterministic policy linting, redline diffing, and structured multi-format rendering (PDF, HTML, Markdown, or word-processing documents) from a single policy source without claiming lossless bi-directional synthesis of free-form legal prose.

## Relationship to NIST OSCAL and Existing Registries

The National Institute of Standards and Technology (NIST) Open Security Controls Assessment Language ({{OSCAL}}) provides general-purpose schemas for security control catalogs and system security plans. While {{OSCAL}} is well suited for broad information security frameworks (such as NIST SP 800-53 {{NIST-SP-800-53}}), X.509 PKI governance requires domain-specific primitives -- including ASN.1 Object Identifiers (OIDs), X.509v3 Key Usage and Extended Key Usage constraints, Authority Information Access (AIA) and CRL Distribution Point (CDP) URIs, and cryptographic key/signature algorithm identifiers. JCP/JCPS provides a lightweight, domain-specific JSON representation tailored directly to {{RFC3647}} that can also be referenced as an external artifact within an {{OSCAL}} assessment package or Common CA Database ({{CCADB}}) disclosure.

## Requirements Language

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in BCP 14 {{RFC2119}} {{RFC8174}} when, and only when, they appear in all capitals, as shown here.

# Architecture and Governance Topologies

Enterprise and public trust CAs structure their {{RFC3647}} deliverables using distinct governance topologies depending on regulatory and operational boundaries. A JCP/JCPS document explicitly declares its document type and governance mode in its top-level envelope.

## Document Types (`document_type`)

A JCP/JCPS artifact MUST declare one of three document types:

* `CP`: A standalone Certificate Policy establishing high-level business, legal, and technical requirements across one or more CAs (analogous to {{RFC6484}}).
* `CPS`: A standalone Certification Practice Statement detailing how a specific CA or operational tier implements the requirements of a governing CP (analogous to {{RFC7382}}).
* `COMBINED_CP_CPS`: A consolidated CP/CPS document combining policy requirements and operational practice statements within a single {{RFC3647}} nine-section hierarchy.

## Governance Modes (`governance_mode`)

A JCP/JCPS artifact MUST declare one of four operational governance modes, conforming to the structural constraints below:

1. `UNIFIED_UMBRELLA`: A master `CPS` or `COMBINED_CP_CPS` (or enterprise `CP` with explicit CA tiers) governing a PKI estate, optionally supplemented by modular `technology_annexes` (e.g., Annex A for Offline Air-Gapped Root Vaults, Annex B for Hardware Security Modules, Annex C for Cloud/DevOps Issuing Engines). When `has_explicit_hierarchy` is `true`, `ca_hierarchy` MUST contain at least one entry.
2. `TIER_SPLIT_ROOT`: An isolated `CPS` or `COMBINED_CP_CPS` dedicated strictly to an offline, air-gapped Root CA tier with long-term immutability (`has_explicit_hierarchy` MUST be `true` and `ca_hierarchy` non-empty).
3. `TIER_SPLIT_ISSUING`: An agile `CPS` or `COMBINED_CP_CPS` dedicated to online subordinate Intermediate and Issuing CAs (`has_explicit_hierarchy` MUST be `true` and `ca_hierarchy` non-empty).
4. `STANDALONE_CP`: A pure Certificate Policy (`document_type` MUST be `"CP"`) that intentionally omits operational CA hierarchy details (`has_explicit_hierarchy` MUST be `false`, and `ca_hierarchy` and `certificate_profiles` MUST be omitted or empty `[]`), delegating operational stipulations to one or more external CPS documents via `delegated_cps_refs`.

## Deterministic State Digest (`state_digest_sha256`)

To support cryptographic version control, audit trail pinning, and automated Policy Management Authority (PMA) redline diffing, each JCP/JCPS document MUST include a `state_digest_sha256` field containing the lowercase hexadecimal SHA-256 ({{FIPS180-4}}) digest computed over the {{RFC8785}} JSON Canonicalization Scheme (JCS) representation of the document (excluding the `state_digest_sha256` and `pma_signature` fields).

The digest input is the received I-JSON ({{RFC7493}}) document with the root members `state_digest_sha256` and `pma_signature` removed and with no other transformation. Unknown members (such as members introduced by a higher minor schema version, as well as vendor extension keys inside `controls` and `control_provenance`) are covered. A verifier MUST reject any document containing duplicate JSON member names, non-finite numbers (`NaN` or `Infinity`), or unpaired UTF-16 surrogates ({{RFC7493}}, Section 2). Producers and verifiers MUST NOT recompute the digest from a typed projection that drops unknown members or invents members that were absent, including a clock-derived `effective_date`.

# Discovery and Transport Mechanisms {#sec-discovery}

JCP/JCPS documents can be discovered and retrieved without modifying X.509 certificate extensions ({{RFC5280}}). How a relying party recovers the revision in force at issuance, without a new certificate extension, is discussed in {{sec-issued-under}}. The mechanisms are:

1. **HTTP Content Negotiation on `id-qt-cps` (`cPSuri`):** When an X.509 certificate (or an Issuing/Subordinate CA certificate in its certification path) includes a `certificatePolicies` extension ({{RFC5280}}, Section 4.2.1.4) containing a CPS pointer qualifier (`id-qt-cps`), automated clients and linters MAY send an HTTP `GET` request to that URI with the header `Accept: application/pkix-cpcps+json`. A compliant repository server SHOULD return the JCP/JCPS document with `Content-Type: application/pkix-cpcps+json`. When `id-qt-cps` uses `http://` and redirects to `https://`, clients MUST preserve the `Accept` header across redirects and enforce a bounded redirect limit (at most 5 hops). Relying parties MUST NOT accept an unsigned or `invalidated` JCP/JCPS document retrieved over cleartext `http://`.
2. **Well-Known URI ({{RFC8615}}):** A CA repository MAY publish one authoritative JCP/JCPS document at `https://<repository-host>/.well-known/pkix-cpcps.json` (advertised in the document envelope via `repository_endpoints.well_known_jcp_uri`). Both well-known suffixes registered by this specification are restricted exclusively to the `https` URI scheme (`http`, `ws`, and `wss` MUST NOT be used, and `https` -> `http` redirect downgrades MUST be rejected); the `.json` suffix allows zero-configuration static file hosting on object stores and CDNs with deterministic media-type mapping. When an end-entity certificate omits `id-qt-cps` (as recommended for TLS leaf certificates by {{CABF-BR}}), `<repository-host>` is obtained from Subordinate CA `id-qt-cps` extensions, trust-store disclosures (such as {{CCADB}}), or local relying-party configuration. A repository that maintains more than one CP or CPS chooses one primary document for `/.well-known/pkix-cpcps.json` and exposes the full set via the policy index. Publication at `/.well-known/pkix-cpcps.json` is not evidence that no newer revision exists.
3. **Policy index:** A repository MAY publish one signed policy index at `https://<repository-host>/.well-known/pkix-cpcps-index.json` (advertised via `repository_endpoints.well_known_index_uri`). The representation uses the media type `application/pkix-cpcps-index+json` and the grammar `jcp-policy-index`. The index answers currency ("is there something newer?"). It does not decide whether a document is valid. A verifier that cannot obtain a verified index, including an offline verifier, can still verify a document and MUST report currency as `unknown`.
4. **Web Linking ({{RFC8288}}) for Multi-Format Repositories:** Because CA repositories routinely publish human-readable CP/CPS deliverables as static PDF, HTML, Markdown, or DOCX files on object stores or CDNs that do not perform `Accept`-based content negotiation, servers MAY emit an HTTP `Link` header pointing to the companion JCP/JCPS resource (`Link: <https://repository.example.com/cpcps.jcps.json>; rel="alternate"; type="application/pkix-cpcps+json"` per {{RFC8288}}), and HTML renderings MAY embed an equivalent `<link rel="alternate" type="application/pkix-cpcps+json" href="...">` element in `<head>`.

A server that publishes a JCP/JCPS document at `/.well-known/pkix-cpcps.json` or a policy index at `/.well-known/pkix-cpcps-index.json`, and a server offering `application/pkix-cpcps+json` via content negotiation at a `cPSuri`, MUST support `HEAD` wherever it supports `GET` ({{RFC9110}}, Section 9.3.2). The JSON representation is sent with `Content-Type: application/pkix-cpcps+json` or `Content-Type: application/pkix-cpcps-index+json` as appropriate, and with no `charset` parameter ({{RFC8259}}, Section 11). A server performing content negotiation on `cPSuri` MUST include `Vary: Accept` ({{RFC9110}}, Section 12.5.5) -- and `Vary: Accept-Encoding` whenever content-coding compression such as `gzip` or `br` is negotiated -- and MUST emit distinct strong `ETag` values per selected representation and content-coding ({{RFC9110}}, Section 8.8.3.3), such as `"<state_digest_sha256>"` for identity encoding and `"<state_digest_sha256>-gzip"` (or a weak validator `W/"<state_digest_sha256>"`) when compressed. The server SHOULD send `Last-Modified` as the HTTP-date of `effective_date` (00:00:00 UTC when that member is an {{RFC3339}} full-date, or the UTC instant when it is a date-time) or of `this_update` for an index, SHOULD send `Cache-Control` with an explicit `max-age`, and on public repositories SHOULD emit `Access-Control-Allow-Origin: *` and `Access-Control-Expose-Headers: ETag, Link, Last-Modified`. A conditional `GET` or `HEAD` whose `If-None-Match` evaluates to true under the weak comparison function mandated by {{RFC9110}} Section 13.1.2 MUST be answered with status `304` and no content. On the dedicated endpoints `/.well-known/pkix-cpcps.json` and `/.well-known/pkix-cpcps-index.json`, if an `Accept` header field is present and proactive content negotiation ({{RFC9110}}, Section 12.5.1) assigns a quality value of `0` (`q=0`) or finds no matching media range without unknown media-type parameters for the resource's media type, the server MUST respond with status `406` (sending an `application/problem+json` {{RFC9457}} body with `"type": "about:blank"` on `GET`, and headers with no content on `HEAD` per {{RFC9110}} Section 9.3.2). On a content-negotiated `cPSuri` resource that also serves human-readable formats (such as `text/html` or `application/pdf`), the server continues serving those formats when preferred by `Accept`, returns `406` only when none of its supported representations are acceptable, and uses `application/problem+json` for `4xx`/`5xx` error responses when the client's `Accept` header prefers `application/pkix-cpcps+json` or `application/problem+json`.

# The JCP/JCPS Data Model

## Top-Level Envelope

A conforming JCP/JCPS document is a JSON object ({{RFC8259}}) containing the following root members:

* `$schema` (OPTIONAL): Non-empty URI pointing to the JSON Schema ({{JSON-SCHEMA-2020-12}}) definition.
* `schema_version` (REQUIRED): `<major>.<minor>.<patch>` of this specification. `"1.0.0"` documents remain valid. `"1.1.0"` adds the lineage, currency, and time rules in this document. Forward compatibility is specified below.
* `media_type` (REQUIRED): Fixed string `"application/pkix-cpcps+json"`.
* `document_id` (REQUIRED): Identifier of this revision. A schema 1.1.0 producer MUST assign a new `document_id` whenever it signs a new revision. A schema 1.0.0 value was not defined as stable or per-revision, and a verifier MUST NOT infer a lineage from it.
* `lineage_id` (OPTIONAL on 1.0.0; REQUIRED on schema 1.1.0+): Stable non-empty identifier of the policy across revisions. It MUST be omitted on schema 1.0.0 documents and MUST NOT change across revisions of the same lineage.
* `sequence` (OPTIONAL on 1.0.0; REQUIRED on schema 1.1.0+): Positive integer (`>= 1`). MUST be omitted on schema 1.0.0 documents. Within one `lineage_id` it increases by at least one for each new signed revision. It orders revisions; the free-form `version` string does not.
* `document_type` (REQUIRED): One of `"CP"`, `"CPS"`, or `"COMBINED_CP_CPS"`.
* `governance_mode` (REQUIRED): One of `"UNIFIED_UMBRELLA"`, `"TIER_SPLIT_ROOT"`, `"TIER_SPLIT_ISSUING"`, or `"STANDALONE_CP"`.
* `title` (REQUIRED): Non-empty human-readable title of the CP, CPS, or Combined CP/CPS.
* `version` (REQUIRED): Non-empty human-readable document version string (e.g., `"6.2"` or `"2.4.0"`). Verifiers MUST NOT use it to decide which revision is newer.
* `effective_date` (REQUIRED): When this revision takes effect. Schema 1.0.0 uses an {{RFC3339}} `full-date` (`YYYY-MM-DD`), which a consumer reads as `T00:00:00Z` on that date. Schema 1.1.0+ producers MUST use an {{RFC3339}} UTC `date-time` with a `Z` suffix and no fractional seconds (`YYYY-MM-DDTHH:MM:SSZ`). A document whose `effective_date` is in the future is signed and not yet effective.
* `next_review` (OPTIONAL): Advisory UTC timestamp by which the PMA intends to review the document. Passing it does not invalidate the document and does not change currency.
* `end_of_life` (OPTIONAL): UTC timestamp (strictly later than `effective_date`) at or after which the document is not for new reliance. Historical signature verification is unchanged.
* `supersedes` (OPTIONAL): The predecessor or predecessors of this revision. See "Lineage and supersession" below.
* `state_digest_sha256` (REQUIRED): 64-character lowercase hexadecimal SHA-256 ({{FIPS180-4}}) digest of the canonical document state.
* `issuer_organization` (REQUIRED): Object specifying the administering organization (`legal_name`, optional `common_name`, optional `organizational_unit`, uppercase two-letter {{ISO3166-1}} alpha-2 `country`, optional `state_or_province`, optional `locality`, optional `postal_address`, optional `pma_contact_email`, optional `problem_reporting_uri`) corresponding to {{RFC3647}} Section 6 Outline clauses 1.5.1, 1.5.2, and 3.1.2.
* `policy_oids` (REQUIRED): Non-empty array of unique dot-separated ASN.1 Object Identifier strings (`>= 2` arcs per ITU-T X.660 / {{RFC5280}}) declared in {{RFC3647}} Section 6 Outline clauses 1.2 and 7.1.6.
* `parent_cp_oids` (OPTIONAL): Array of governing CP OIDs when a `CPS`, `COMBINED_CP_CPS`, or subordinate `CP` maps to upstream policies.
* `delegated_cps_refs` (OPTIONAL): Array of delegation descriptors (`title`, `uri`, non-empty `applicable_oids`, and optional pin fields `sha256_digest` and `digest_type`) linking a CP to companion CPS documents. `digest_type` MUST NOT appear without `sha256_digest`, and Schema 1.1.0 producers that emit `sha256_digest` MUST set `digest_type` to `"state_digest_sha256"`. Three cases apply at verification: (1) **Typed pin** (`sha256_digest` and `digest_type: "state_digest_sha256"` both present): `sha256_digest` is the target CPS document's JCS `state_digest_sha256` (not PDF/HTML/Markdown bytes); if the retrieved CPS has a different `state_digest_sha256`, the verifier accepts it only when its `supersedes` chain reaches `sha256_digest` and a verified policy index lists it as current for `applicable_oids`, and otherwise MUST reject the delegation as stale. (2) **Untyped legacy pin** (`sha256_digest` present, `digest_type` absent in a Schema 1.0.0 document): the pin target is ambiguous and a verifier MUST NOT automatically follow the delegation across revisions. (3) **Unpinned URI** (both `sha256_digest` and `digest_type` absent): a verifier MAY dereference `uri` (over `https://` only) only when the retrieved JCP/JCPS document verifies to `TRUST_ANCHOR_VERIFIED` under `pma_signature` and covers `applicable_oids`.
* `repository_endpoints` (REQUIRED): Object containing optional `cp_cps_repository_uri`, optional HTTPS `well_known_jcp_uri`, optional HTTPS `well_known_index_uri`, and arrays `crl_distribution_points`, `ocsp_responder_uris`, and `ca_issuers_aia_uris`.
* `has_explicit_hierarchy` (REQUIRED): Boolean indicating whether the document defines at least one concrete CA hierarchy node in `ca_hierarchy` (and optionally `certificate_profiles`), rather than delegating operational CA topology to external CPS documents.
* `ca_hierarchy` (OPTIONAL; REQUIRED and non-empty when `has_explicit_hierarchy` is `true`): Array of structured CA node descriptors (`ca_name`, `tier` among `Root`, `Policy`, `Intermediate`, `Issuing`, `issuer_ca_name`, {{RFC4514}} `subject_dn`, `common_name`, `organization`, optional `organizational_unit`, {{ISO3166-1}} `country`, optional `state_or_province`, optional `locality`, `key_algorithm`, optional `curve_or_parameter_set`, optional `signature_hash` naming the digest algorithm this CA uses when signing issued certificates and CRLs -- omitted for pure unparameterized schemes such as `ML-DSA-*`, `Ed25519`, and `Ed448` -- optional `max_validity_days`, optional `hsm_assurance`, `is_offline`, `is_pqc_ready`, and either legacy `policy_oid` or Schema 1.1.0 `policy_oids`, where `[]` on a `Root` node indicates `certificatePolicies` is omitted per {{RFC5280}} Section 4.2.1.4 and `"2.5.29.32.0"` denotes `anyPolicy`). Certificate linters MUST compare X.509 `Name` values against `subject_dn` using parsed Relative Distinguished Name (RDN) attribute matching ({{RFC5280}}, Section 7.1) rather than whitespace-sensitive string equality.
* `certificate_profiles` (OPTIONAL): Array of structured X.509v3 certificate profile descriptors (`profile_name`, `target_type` among `RootCA`, `SubCA`, `Server`, `Client`, `CodeSigning`, `DocumentSigning`, `Email`, `OCSP`, `Timestamp`, `PIV`, `CrossCA`, `IoT`, `EndEntity`, `issuing_ca_name`, either legacy `policy_oid` or non-empty `policy_oids`, `key_algorithm`, optional `bit_length` carrying decimal modulus bits for RSA or legacy 1.0.0 curve labels, optional `curve_or_parameter_set` for ECC/Edwards/PQC/composite parameter sets, `validity_days`, `key_usages`, `extended_key_usages`, plus optional {{RFC5280}} `critical_extensions` OIDs and `path_length_constraint`).
* `sections` (REQUIRED): Object containing keys `"1"` through `"9"` corresponding to the nine top-level outline sections of {{RFC3647}} Section 6.
* `technology_annexes` (OPTIONAL): Array of modular technology annex objects (`annex_id`, `title`, `target_platform`, `controls_narrative`) used when `governance_mode` is `"UNIFIED_UMBRELLA"`.
* `renderings` (OPTIONAL): Digests of companion PDF, HTML, Markdown, or DOCX renderings. The signed JSON object is the normative machine input when they disagree. Producers MUST NOT emit all-zero (`0` repeated 64 times) placeholder digests in `renderings` or `delegated_cps_refs`.
* `index_signing_delegation` (OPTIONAL): Object `{ "x5t_s256", "pq_kid" (optional), "not_before", "not_after" }` (`not_before < not_after`) naming a delegated index-signing certificate by the 43-character unpadded base64url ({{RFC4648}}, Section 5) SHA-256 thumbprint of its DER encoding (and optional post-quantum co-signer `kid`). Authorization rules are specified in {{sec-policy-index}}.
* `pma_signature` (OPTIONAL): Either an embedded Detached JWS wrapper object (`canonicalization`: `"RFC8785-JCS"`, `signed_digest_sha256`, `signatures`; see {{sec-pma-signature}}) or an unauthenticated `pma-signature-invalidated` notice (`status`: `"invalidated"`, `needs_resigning`: `true`, non-empty `reason`).

## Lineage and supersession

`supersedes` has two conforming shapes:

* A single 64-character lowercase hexadecimal string is the schema 1.0.0 shape. It is the predecessor's `state_digest_sha256` and nothing else. A verifier MUST NOT read a lineage out of it.
* An array of one or more predecessor objects is the schema 1.1.0+ shape. Each object MUST contain `state_digest_sha256`, the predecessor's {{RFC8785}} digest, and MAY contain `document_id`, `lineage_id`, `location` (an `https://` URI at which that predecessor was published), and `relationship`.

`relationship` is one of `"supersedes"`, `"split"`, or `"merge"`. Omitting it means `"supersedes"`.

* **Exclusive succession.** `relationship` omitted or `"supersedes"` claims this document is the only successor of that predecessor within the same `lineage_id` (and when both revisions are Schema 1.1.0+, `successor.lineage_id` MUST equal `predecessor.lineage_id` and `successor.sequence` MUST exceed `predecessor.sequence`). A verifier shown two or more documents making exclusive claims on the same predecessor digest MUST report a fork. A fork does not invalidate either document's signature; currency is decided by a verified policy index.
* **Split.** `relationship` `"split"` means the predecessor is replaced by multiple complementary successors (for example, `TIER_SPLIT_ROOT` and `TIER_SPLIT_ISSUING` CPSs with distinct `lineage_id` values). Each is current when the verified policy index lists its `(policy_oid, lineage_id)` binding.
* **Merge.** One document names multiple predecessors (`relationship` SHOULD be `"merge"` on each). A missing predecessor does not invalidate the successor.

A verifier traversing `supersedes` or `delegated_cps_refs` MUST maintain a visited-digest set (rejecting any cycle or self-supersession), MUST enforce a maximum traversal depth of 64 hops, and MUST restrict automated network retrieval of `location` and `delegated_cps_refs[].uri` to `https://` URIs resolving to globally routable IP addresses (blocking loopback, link-local, and private-address ranges against Server-Side Request Forgery). A client that has observed sequence `N` for `(trust_anchor_id, lineage_id)` in a verified policy index MUST treat a document of that lineage with sequence `< N` as currency `rollback`: historical signature verification remains valid, and currency is not `current`.

## Time

`effective_date`, `next_review`, and `end_of_life` are instants. Verifiers MUST reject syntactically matched dates or timestamps that are not valid {{RFC3339}} Gregorian calendar instants (such as `2026-02-30`), and MUST reject any document where `end_of_life` is present and `effective_date >= end_of_life`. A schema 1.0.0 `full-date` is the instant `T00:00:00Z` on that calendar date. A schema 1.1.0+ producer MUST emit UTC date-times so revisions taking effect on the same calendar date have a total order.

* Before `effective_date`, effectiveness is `not-yet-effective` (not current for new reliance).
* At or after `end_of_life`, effectiveness is `end-of-life` (historical verification unchanged; not current for new reliance).
* `next_review` is advisory to the PMA; consumers MUST NOT treat a passed `next_review` as expiry.

## Prose, renderings, and precedence

The human-readable CP or CPS remains the legally governing prose document. A machine consumer processes the signed JSON object as its normative machine input, because `state_digest_sha256` and `pma_signature` cover the JSON and do not cover post-signing layout edits in an external file. Inside the JSON, `controls` take precedence over `narrative_markdown` for automated M2M decisions; divergence between the JSON and the human-readable prose is a governance defect.

Each `renderings` entry contains `media_type`, `sha256_digest`, and optional `uri` and `digest_coverage`:

* `"entire-representation"` (DEFAULT when `digest_coverage` is omitted): SHA-256 over the exact octets of the standalone rendering file retrieved from `uri`. Any relying party can verify this digest directly without producer tooling.
* `"text-excluding-embed-and-state-digest"`: Optional producer reproducibility pin computed as follows: (1) decode UTF-8 (stripping any leading `U+FEFF` BOM) and normalize all `\r\n` and `\r` line endings to `\n` (`0x0A`); (2) for Markdown, remove the exact block `\n<!-- PKIX-CPCPS-CANONICAL:BEGIN -->\n...\n<!-- PKIX-CPCPS-CANONICAL:END -->` (including at most one additional immediately preceding `\n`), or for HTML, remove `<script type="application/pkix-cpcps+json">...</script>` (including up to two immediately preceding `\n` octets); (3) replace every case-insensitive occurrence of `state_digest_sha256` with 64 ASCII `'0'` (`0x30`) octets; (4) strip trailing ASCII `[ \t\n]` octets from the end of the file only (preserving per-line Markdown trailing spaces); and (5) compute SHA-256 over the resulting UTF-8 octets.
* `"pdf-excluding-attachment-and-state-digest"`: Optional producer build-reproducibility pin over the pre-attachment PDF rendered with `state_digest_sha256` set to 64 ASCII `'0'` characters. Because independent verifiers cannot recompute this mode from the delivered PDF alone, producers desiring independent verification SHOULD use `"entire-representation"` or embed the signed `application/pkix-cpcps+json` object as an Associated File (`/AF` `Filespec` with `/Subtype /application#2Fpkix-cpcps+json`) inside the PDF container.

A rendering digest mismatch is a warning and MUST NOT cause a verifier to reject a JSON document whose own `state_digest_sha256` and `pma_signature` verify.

## Schema version

`schema_version` has the form `<major>.<minor>.<patch>`:

* If `<major>` is 0 or greater than 1 (the major version of this specification), or if `schema_version` does not match `<major>.<minor>.<patch>`, the verifier MUST reject the document.
* If `<major>` is 1 and `<minor>` is `0` or `1` (`1.0.x` or `1.1.x`), the document is in the implemented range (`"1.0.0"` remains valid), and the verifier MUST reject unknown JSON object members anywhere outside `controls` and `control_provenance` (where collision-resistant `extension-key` members are permitted).
* If `<major>` is 1 and `<minor>` is greater than `1` (`1.2.0+`), the verifier MUST accept the document as forward compatible by (1) computing `state_digest_sha256` over the exact received I-JSON (retaining all `1.2+` members) and (2) ignoring unknown members on extensible objects while still enforcing closed maps on `jwk` and `signatures[].header` and never treating ignored members as satisfying unimplemented requirements.

Readers MUST accept a schema 1.0.0 document (`full-date` `effective_date`, string `supersedes`, no `lineage_id` or `sequence`, and `signing_time`/`signer_role` in the unprotected header). Schema `1.1.0` is the normative baseline for new producers. A 1.0.0 `supersedes` string MUST round-trip as a JSON string so `state_digest_sha256` is preserved.

## Canonical Nine-Section Map and Four-State `normative_status`

Section 4 of {{RFC3647}} ("Contents of a Set of Provisions", Sections 4.1 through 4.9) describes the purpose of each top-level component, while Section 6 of {{RFC3647}} ("Outline of a Set of Provisions", Outline Sections 1 through 9) defines the numbered clause hierarchy used inside CP and CPS documents (`rfc3647_reference` cites the descriptive {{RFC3647}} Section 4 clause such as `"RFC 3647 \u00a74.6"`, whereas subsection numbers and control registry clauses cite the {{RFC3647}} Section 6 Outline numbering such as `6.1.5`). In JCP/JCPS, `sections` MUST contain keys `"1"` through `"9"`, and for every key `k` in `"1".."9"`, `sections[k].section_number` MUST equal the integer `k`:

1. `"1"`: `INTRODUCTION` ({{RFC3647}}, Section 4.1)
2. `"2"`: `PUBLICATION AND REPOSITORY RESPONSIBILITIES` ({{RFC3647}}, Section 4.2)
3. `"3"`: `IDENTIFICATION AND AUTHENTICATION` ({{RFC3647}}, Section 4.3)
4. `"4"`: `CERTIFICATE LIFE-CYCLE OPERATIONAL REQUIREMENTS` ({{RFC3647}}, Section 4.4)
5. `"5"`: `FACILITY, MANAGEMENT, AND OPERATIONAL CONTROLS` ({{RFC3647}}, Section 4.5)
6. `"6"`: `TECHNICAL SECURITY CONTROLS` ({{RFC3647}}, Section 4.6)
7. `"7"`: `CERTIFICATE, CRL, AND OCSP PROFILES` ({{RFC3647}}, Section 4.7)
8. `"8"`: `COMPLIANCE AUDIT AND OTHER ASSESSMENTS` ({{RFC3647}}, Section 4.8)
9. `"9"`: `OTHER BUSINESS AND LEGAL MATTERS` ({{RFC3647}}, Section 4.9)

Multi-level subsections (`1.1`, `3.2.2`, `4.9.5`, etc.) are flattened in depth-first document order into `sections[k].subsections` with unique `number` values per section. Each section and subsection MUST declare `normative_status`:

* `"STATED"`: Establishes active policy or practice stipulations. If `sections[k].controls` is non-empty or any child entry in `sections[k].subsections` has `normative_status == "STATED"`, `sections[k].normative_status` MUST be `"STATED"`.
* `"NO_STIPULATION"`: Encodes {{RFC3647}} *"No stipulation"*. Its `controls` MUST be empty (`{}`) or omitted, and `control_provenance` MUST be omitted.
* `"NOT_APPLICABLE"`: Topic is not applicable. Its `controls` MUST be empty (`{}`) or omitted, and `control_provenance` MUST be omitted (explicit prohibition booleans such as `certificate_suspension_allowed: false` belong on a `"STATED"` clause).
* `"DELEGATED_TO_CPS"`: Operational details are deferred to `delegated_cps_refs`. MUST NOT be used when `document_type` is `"CPS"`, and its `controls` MUST be empty (`{}`) or omitted.

When a section contains populated `subsections`, the top-level section's `narrative_markdown` SHOULD contain only the introductory preamble preceding the first subsection (or `""`).

**Brownfield Ingestion Annotations (`extracted_*` and `compliance_badges`):** Legacy CP/CPS documents exist predominantly as unstructured PDF, HTML, or Markdown files. To support two-stage adoption -- automated ingestion followed by PMA review and signing -- a section MAY carry optional ingestion-hint arrays (`extracted_algorithms`, `extracted_key_lengths`, `extracted_validities`, `extracted_fips_levels`, `extracted_extensions`, `compliance_badges`). Because these fields are covered by `state_digest_sha256` when present, verifiers MUST retain them during JCS digest calculation and MUST NOT treat them as normative stipulations; producers SHOULD NOT emit them in newly authored Schema `1.1.0` documents unless preserving legacy ingestion metadata.

# Cryptographic Non-Repudiation and JWS Binding (`pma_signature`) {#sec-pma-signature}

## Rationale: Closing the Repository Trust Gap

In traditional X.509 deployments ({{RFC5280}}), `id-qt-cps` URIs frequently resolve over unauthenticated HTTP or via CDN leaf TLS certificates rather than a PMA's high-assurance governance key. Relying solely on transport TLS is insufficient for offline linters, air-gapped compliance engines, or cross-certification gateways. To provide end-to-end authenticity and non-repudiation while keeping the JSON directly readable without Base64URL decoding, `pma_signature` wraps a Detached JSON Web Signature ({{RFC7515}}, Section 7.2.1 and Appendix F) over the {{RFC8785}} document digest.

## Computing and Verifying `pma_signature` {#sec-pma-compute}

1. **Canonical Digest Calculation:** Construct the JCP/JCPS JSON object without `state_digest_sha256` and `pma_signature`, serialize per {{RFC8785}} JCS, and compute the lowercase hex SHA-256 ({{FIPS180-4}}) digest, placing it in both `state_digest_sha256` and `pma_signature.signed_digest_sha256` (verifiers MUST verify that both fields are identical and match the recomputed digest over the strict {{RFC7493}} I-JSON input).
2. **JWS Signing Input:** All base64url values MUST use unpadded base64url encoding ({{RFC4648}}, Section 5; {{RFC7515}}, Section 2), and verifiers MUST reject `=` padding, non-alphabet characters, or non-zero trailing pad bits. For each entry in `pma_signature.signatures`, the JWS Signing Input ({{RFC7515}}, Section 5.1) is:
   `ASCII(BASE64URL(UTF8(JWS Protected Header)) || '.' || BASE64URL(ASCII(signed_digest_sha256)))`
3. **Trust-Anchor Binding, PMA Authorization, and Header Disjointness (`x5c`, `x5t#S256`, `jwk`):** `x5c` ({{RFC7515}}, Section 4.1.6) carries standard Base64 ({{RFC4648}}, Section 4) DER certificates with the signing certificate at `x5c[0]`. `x5t#S256` ({{RFC7515}}, Section 4.1.8) is the unpadded base64url SHA-256 thumbprint of the DER-encoded `x5c[0]` certificate (never a raw key hash). Every classical JWS Protected Header MUST include `"alg"`, `"kid"`, `"typ": "pkix-cpcps+jws"` (or `"pkix-cpcps-index+jws"` on an `index_signature`), `"x5c"`, and `"x5t#S256"`. Verifiers MUST validate `x5c` via {{RFC5280}} Section 6 certification path validation to an out-of-band configured PMA trust anchor (never treating `ca_hierarchy` or `x5c` itself as a self-asserted trust anchor; a PMA trust anchor MAY be distinct from the subscriber-issuing Root CAs in `ca_hierarchy`, as required for `STANDALONE_CP` documents and WebPKI CAs). Every non-self-signed certificate in `x5c` MUST carry an `AuthorityKeyIdentifier` matching its issuer's `SubjectKeyIdentifier` ({{RFC5280}}, Section 4.2.1.1), every CA certificate in `x5c[1..]` MUST carry critical `BasicConstraints` (`cA=TRUE`) and critical `KeyUsage` (`keyCertSign`), and `x5c[0]` MUST carry: (a) critical `BasicConstraints` with `cA=FALSE`; (b) critical `KeyUsage` asserting `digitalSignature` or `contentCommitment` and NOT `keyCertSign` or `cRLSign`; and (c) no `ExtendedKeyUsage` (`2.5.29.37`) asserting `anyExtendedKeyUsage` (`2.5.29.37.0`) or subscriber/service leaf purposes (`id-kp-serverAuth`, `id-kp-clientAuth`, `id-kp-emailProtection`, `id-kp-codeSigning`, `id-kp-OCSPSigning`, `id-kp-timeStamping`). Furthermore, unless `x5c[0]` or a dedicated PMA-only trust anchor is directly pinned out of band for JCP/JCPS signing, `x5c[0]` MUST contain `ExtendedKeyUsage` asserting `id-kp-pkixCpCpsSigning` (`1.3.6.1.5.5.7.3.TBD1`, {{RFC7299}}; pre-RFC demonstration vectors MAY use documentation OID `1.3.6.1.4.1.32473.1.3.1` under {{RFC5612}}). When `x5c` is present in `protected`, verifiers extract the public key from the leaf certificate in `x5c`; if `header.jwk` is also present, verifiers MUST reject the signature if `header.jwk` differs from that leaf certificate or `protected` in key material or metadata. A certificate-less post-quantum signature MUST convey its public key in `header.jwk` ({{RFC7517}}, `kty: "AKP"` with required `alg` matching `protected.alg` and `pub` per {{RFC9964}}), set `protected.kid` to its {{RFC7638}} / {{RFC9964}} JWK thumbprint, include `"alg"`, `"kid"`, and `"typ"` in `protected`, and omit `x5t#S256`. Header parameter names in `protected` and `header` MUST be strictly disjoint ({{RFC7515}}, Section 7.2.1): if any parameter name appears in both `protected` and `header` (even with identical values), verifiers MUST reject the signature. Schema 1.1.0+ producers MUST place `"sig_role"` and `"sig_time"` ({{RFC3339}} UTC date-time) in `protected` and MUST NOT place `"sig_role"`, `"sig_time"`, `"cosig"`, or legacy `"signer_role"`/`"signing_time"` in `header`. Schema 1.0.0 documents MAY carry legacy `"signer_role"` and `"signing_time"` in `header` as unauthenticated metadata only.
4. **Algorithm Profiles, Curve Binding, and JOSE Constraints:** Schema 1.1.0+ PMAs SHOULD sign `pma_signature` and `index_signature` with `"ES384"` (`P-384` with SHA-384, {{RFC7518}}) or stronger alongside a post-quantum co-signature (`"ML-DSA-87"` or `"ML-DSA-65"` per {{RFC9964}} using {{FIPS204}}, parameter-specific SLH-DSA identifiers such as `"SLH-DSA-SHA2-128s"` / `"SLH-DSA-SHAKE-128s"` per {{I-D.ietf-cose-sphincs-plus}} using {{FIPS205}}, or JOSE PQ/T composite signatures per {{I-D.ietf-jose-pq-composite-sigs}}), and SHOULD NOT generate new PMA or index signatures with `"ES256"` (`P-256`). Where Edwards-curve signatures are used in private PKIs, Schema 1.1.0+ producers MUST use `"Ed25519"` or `"Ed448"` ({{RFC9864}}) and MUST NOT emit the deprecated polymorphic `"EdDSA"` identifier ({{RFC8037}}), which verifiers MUST reject on Schema 1.1.0+ documents. Verifiers MUST reject `"alg": "none"`, symmetric MACs (`"HS256"`, `"HS384"`, `"HS512"`), non-PKIX curves (`"ES256K"`), `"b64"` ({{RFC7797}}), and any `"crit"` header ({{RFC7515}}, Section 4.1.11) naming unsupported or standard parameters. Verifiers MUST enforce exact key-to-algorithm curve/parameter binding (`"ES256"` -> `P-256`, `"ES384"` -> `P-384`, `"ES512"` -> `P-521`, `"Ed25519"` -> `Ed25519`, `"Ed448"` -> `Ed448`, `"ML-DSA-*"` -> matching parameter set). JWS ECDSA signatures encode fixed-width IEEE P1363 `(R || S)` of `64`, `96`, or `132` octets ({{RFC7518}}, Section 3.4); verifiers MUST reject wrong lengths, scalars outside `[1, n-1]`, and off-curve keys ({{FIPS186-5}}), and Schema 1.1.0+ ECDSA signers SHOULD normalize `S` to `1 <= S <= (n - 1) / 2` and generate unbiased nonces per {{FIPS186-5}} (e.g., deterministic nonces per {{RFC6979}}).
5. **Validation Time:** For a live `jcp-policy-index` (`index_signature`), verifiers MUST evaluate `x5c` `notBefore` and `notAfter` at the verifier's current evaluation time `T_eval`; an expired certificate MUST NOT authenticate current index state. For `pma_signature`, verification past `notAfter` requires independent third-party proof of existence:
   (1) If `timestamp_token` is present, it MUST be the standard Base64 ({{RFC4648}}, Section 4) encoding of a DER {{RFC3161}} `TimeStampToken` (`id-ct-TSTInfo`). Verifiers MUST reject the signature (failing closed) if `timestamp_token` is malformed, uses a hash algorithm weaker than SHA-256 (SHA-256, SHA-384, and SHA-512 {{FIPS180-4}} MUST be supported; MD5 and SHA-1 MUST be rejected), has a `TSTInfo.messageImprint.hashedMessage` that does not match the digest of the raw decoded JWS `signature` octets, or fails CMS signature verification. When the TSA certificate path validates under {{RFC5280}} at `T_eval` to a configured TSA trust anchor, the TSA leaf certificate carries a critical `ExtendedKeyUsage` asserting exclusively `id-kp-timeStamping` (`1.3.6.1.5.5.7.3.8`) per {{RFC3161}} Section 2.3, and `TSTInfo.genTime` lies within `[notBefore, notAfter]` of the TSA leaf certificate, the validation time for `x5c` is `TSTInfo.genTime`. (Only the absence of a configured TSA trust anchor leaves a syntactically valid `timestamp_token` unevaluated.)
   (2) Otherwise, the verifier MUST evaluate `x5c` at `T_eval`; if protected `"sig_time"` is present, it MUST parse as a valid {{RFC3339}} UTC date-time, lie within the `notBefore` through `notAfter` validity interval of the leaf certificate in `x5c`, and satisfy `sig_time <= T_eval + 300s`. A self-asserted `"sig_time"` without a trusted {{RFC3161}} `timestamp_token` MUST NOT elevate an expired signing certificate to `TRUST_ANCHOR_VERIFIED` (verifiers MAY report `HISTORICAL_EXPIRED_UNATTESTED`, which is `Verified = false` for active reliance).
6. **Multi-Signature Evaluation and Co-Signer Binding (`cosig`):** When `signatures` contains multiple entries, a verifier MUST check header syntax on every entry and MUST cryptographically verify every entry whose `"alg"` it implements and whose key matches a configured trust anchor or pin; if any such entry fails verification, the entire envelope MUST be rejected. Classical-capable verifiers reach `TRUST_ANCHOR_VERIFIED` when at least one classical entry verifies to a configured PMA trust anchor; hybrid-enforcing verifiers reach `HYBRID_TRUST_ANCHOR_VERIFIED` only when both a classical entry and a post-quantum entry verify to configured trust anchors/pins. To prevent co-signature stripping or third-party signature injection (since `pma_signature` lies outside `state_digest_sha256`), dual-signing Schema 1.1.0+ producers SHOULD include protected header `"cosig"` containing the sorted array of `"kid"` values of all authorized co-signers in the bundle; when `"cosig"` is present on a trusted signature, verifiers MUST reject the envelope if any listed `"kid"` is missing or invalid, or if unlisted entries appear in `signatures`.

# Policy index and currency {#sec-policy-index}

The policy index (`application/pkix-cpcps-index+json`, Schema 1.1.0+) carries `state_digest_sha256` over its {{RFC8785}} JCS representation with `state_digest_sha256` and `index_signature` removed, and `index_signature` with protected `"typ": "pkix-cpcps-index+jws"`. Signer authorization is evaluated per target policy document `D` **only after** `D.pma_signature` itself verifies to `TRUST_ANCHOR_VERIFIED` (or `HYBRID_TRUST_ANCHOR_VERIFIED`): at least one trusted signature on `index_signature` MUST either verify under the same public key (SubjectPublicKeyInfo or {{RFC7638}} JWK thumbprint) as a trusted signature on `D.pma_signature`, or verify under `D.index_signing_delegation` provided all of the following hold at evaluation time `T_eval`: (a) `not_before < not_after`; (b) `not_before <= index.this_update <= T_eval <= not_after` (allowing up to 300 seconds clock skew on `this_update <= T_eval`); (c) `index.next_update + index.grace_period_seconds <= min(not_after, cert.notAfter)`; and (d) the delegated certificate matching `x5t_s256` satisfies `cert.notBefore <= T_eval <= cert.notAfter`, critical `BasicConstraints: cA=FALSE`, critical `KeyUsage: digitalSignature`, and no subscriber EKUs (and if `pq_kid` is present in `D.index_signing_delegation`, the index co-signature matches `pq_kid`).

The index carries:

* `sequence`, a positive integer increasing on each republication. Clients MUST key monotonic index `sequence` rollback state by `(trust_anchor_id, canonical_index_uri)` -- never by the free-form `issuer_organization` display string -- and reject for currency purposes any index with a lower `sequence` than already verified (reporting currency `unknown`).
* `this_update` and `next_update` (`this_update < next_update`; verifiers MUST reject `this_update >= next_update`), plus non-negative `grace_period_seconds`. After `next_update + grace_period_seconds`, currency is `unknown`.
* `policies`, one entry per current `(policy_oid, lineage_id)` binding (`policy_oid`, optional `document_type` and `governance_mode`, `lineage_id`, `document_id`, `state_digest_sha256`, `sequence`, optional `https://` `location`). Multiple entries MAY share `policy_oid` when complementary lineages coexist (such as a `STANDALONE_CP` alongside `TIER_SPLIT_ROOT` and `TIER_SPLIT_ISSUING` CPSs). Verifiers MUST reject an index containing duplicate `(policy_oid, lineage_id)` pairs or inconsistent `(document_id, state_digest_sha256, sequence)` across entries sharing a `lineage_id`.
* `archive`, the complete transitive closure of `supersedes` for all documents in `policies`. Each entry MUST include `policy_oids` (non-empty array), `state_digest_sha256`, `effective_date`, and `version`, and MAY include `document_id`, `lineage_id`, and `https://` `location`.

Currency of document `D` is `current` only when all of the following hold: `D.pma_signature` verifies to `TRUST_ANCHOR_VERIFIED` (or `HYBRID_TRUST_ANCHOR_VERIFIED`), `index_signature` verifies under the authorization rule above at `T_eval`, the index `sequence` is not a rollback, `T_eval <= next_update + grace_period_seconds`, `policies` lists `D`'s `(policy_oid, lineage_id)` with `D.document_id` and `D.state_digest_sha256`, `D.sequence >= entry.sequence`, and `D` is `effective` (`effective_date <= T_eval < end_of_life`). A document that verifies without an index remains usable with currency `unknown`.

# Machine-Verifiable Controls (`controls`) {#sec-controls}

Each `"STATED"` section and subsection carries a `controls` object whose registered keys come from the IANA JCP/JCPS Control Keys registry ({{sec-iana-controls}}). Version 1.1.0 (`controls-registry.json`) defines forty-seven initial keys across all nine {{RFC3647}} sections:

* Absence of a key means "not stated"; consumers MUST NOT substitute defaults.
* Quorum values are `{ "m": m, "n": n }` (where `1 <= m <= n <= 255`; verifiers MUST reject `m > n`) or `{ "min_persons": n }` (`1 <= n <= 255`).
* FIPS 140 assurance ({{FIPS140-2}}, {{FIPS140-3}}) is `{ "standard": "FIPS 140-2" | "FIPS 140-3", "level": 1..4 }`, or an array of `>= 2` unique pairs.
* Numeric durations and thresholds are integers with fixed registry units (`hours`, `days`, `years`, `bits`, `percent`), including {{RFC8659}} CAA domains (`caa_identifying_domains`), {{RFC6960}} OCSP update ceilings (`ocsp_update_max_hours`), and {{ISO3166-1}} / {{ISO3166-2}} jurisdiction codes (`governing_law_jurisdiction`).
* When `control_provenance` is present, every key in `control_provenance` MUST exist in the sibling `controls` object (verifiers MUST reject orphan provenance keys).
* Unregistered extension keys MUST be collision-resistant ({{RFC6648}}): either a multi-label reverse-DNS name (`>= 2`-char top-level label or `xn--` punycode) or an {{RFC3986}} Section 4.3 `absolute-URI` (no `#fragment`), and MUST NOT start with an `x-` or `X-` prefix.

Linters evaluate issued certificates against stated parameters:

* When subscriber validity follows a multi-phase date schedule (e.g., {{CABF-BR}}), `subscriber_max_validity_days` is omitted.
* When CA-tier and subscriber-tier algorithm rules diverge, producers SHOULD emit `ca_allowed_algorithms` and `subscriber_allowed_algorithms` (plus `algorithm_sunset_dates` with UTC `not_after`) and omit unscoped `allowed_algorithms`; if both scoped and unscoped lists are present, evaluators MUST apply the tier-scoped list for that tier.
* When CA and subscriber key-escrow rules differ, producers emit `ca_private_key_escrow_allowed` and `subscriber_private_key_escrow_allowed` and omit `private_key_escrow_allowed`.
* `audit_schemes` covers {{WEBTRUST-CA}}, {{ETSI-EN-319-411-1}}, {{ETSI-EN-319-411-2}}, {{EIDAS}}, {{ISO27001}}, SOC 2 Type II, FPKI, national root authority, and internal PMA audits.
* Stated `"N years"` ceilings map to `N * 365` days; `"N months"` map to `N * 365 / 12` days.
* `supported_key_types` covers `RSA`, `ECDSA`, `EdDSA`, `ECDH`, `XDH`, `ML-DSA` ({{FIPS204}} / {{RFC9881}}), `ML-KEM` ({{FIPS203}} / {{RFC9935}}), `SLH-DSA` ({{FIPS205}} / {{RFC9909}}), and `PQ-COMPOSITE` ({{RFC10073}}).

**Canonical Algorithm Vocabulary (`Schema 1.1.0`):** Schema 1.1.0+ producers MUST use identical canonical algorithm identifiers across `ca_hierarchy[].key_algorithm`, `certificate_profiles[].key_algorithm`, `allowed_algorithms`, `ca_allowed_algorithms`, `subscriber_allowed_algorithms`, `pqc_algorithms`, and `algorithm_sunset_dates[].algorithm`: `RSA-2048`, `RSA-3072`, `RSA-4096`; NIST curves (`ECDSA-P256`, `ECDSA-P384`, `ECDSA-P521`, `ECDH-P256`, `ECDH-P384`, `ECDH-P521` per {{FIPS186-5}} and {{RFC5480}}); CFRG curves (`Ed25519`, `Ed448`, `X25519`, `X448` per {{RFC8410}}); Brainpool curves (`ECDSA-brainpoolP256r1`, `ECDSA-brainpoolP384r1`, `ECDSA-brainpoolP512r1` per {{RFC5639}}); pure PQC (`ML-DSA-44`, `ML-DSA-65`, `ML-DSA-87`, `ML-KEM-512`, `ML-KEM-768`, `ML-KEM-1024`, `SLH-DSA-SHA2-128s`, `SLH-DSA-SHA2-192s`, `SLH-DSA-SHA2-256s`, `SLH-DSA-SHAKE-128s`, `SLH-DSA-SHAKE-192s`, `SLH-DSA-SHAKE-256s`); and {{RFC10073}} composites (`MLDSA44-ECDSA-P256-SHA256`, `MLDSA65-ECDSA-P256-SHA512`, `MLDSA65-ECDSA-P384-SHA512`, `MLDSA87-ECDSA-P384-SHA512`, `MLDSA44-Ed25519-SHA512`), without concatenating multiple algorithms via `" / "`. Verifiers reading Schema 1.0.0 documents SHOULD normalize legacy `"ECDSA P-"` prefixes to `"ECDSA-P"`.

**Section Placement, Subsection Scoping, and Conflict Resolution:** Top-level `sections[k].controls` states section-wide invariants across all `policy_oids` in the document. When a parameter varies by policy OID or certificate type without a dedicated scoped key, producers omit it from `sections[k].controls` and emit it on `subsections[i].controls` qualified by `applicable_oids` and/or `applicable_target_types`. Automated evaluators MUST reject any document in which the same registered key appears in two top-level `sections[*].controls` objects with unequal values, or in which a `subsections[i].controls` value is less restrictive than a present parent `sections[k].controls` value for the same key.

**Certificate Profile Key Usage and EKU Vocabularies:** Schema 1.1.0+ producers SHOULD encode `key_usages` using {{RFC5280}} ASN.1 bit names (`"digitalSignature"`, `"contentCommitment"`, `"keyEncipherment"`, `"keyCertSign"`, `"cRLSign"`), `extended_key_usages` using dotted OID strings (`"1.3.6.1.5.5.7.3.1"`), and `critical_extensions` using dotted extension OID strings (`"2.5.29.15"`, `"2.5.29.19"`); 1.0.0 readers SHOULD map legacy CamelCase names case-insensitively.

# Formal Syntax (CDDL) {#sec-cddl}

The following Concise Data Definition Language (CDDL) specification ({{RFC8610}}) normatively defines `application/pkix-cpcps+json` (`jcp-jcps-document`) and `application/pkix-cpcps-index+json` (`jcp-policy-index`). Where this CDDL and the accompanying JSON Schemas disagree, the CDDL is normative (in addition to the application-level invariants in Sections 4 through 7 such as `quorum` `m <= n`, Gregorian date validity, and `control_provenance` key membership). This CDDL grammar is a Code Component licensed under the Revised BSD License per Section 4.c of the IETF Trust's Legal Provisions Relating to IETF Documents (https://trustee.ietf.org/license-info).

`uri-str` is a non-empty text string validated against {{RFC3986}} by the application. `.regexp` controls use XSD regular expressions ({{RFC8610}}, Section 3.8.3), which are implicitly anchored without `^` or `$`.

{: sourcecode-markers="true" sourcecode-name="jcp-jcps.cddl"}
~~~cddl
; Concise Data Definition Language (CDDL - RFC 8610)
; Specification: draft-plevy-lamps-rfc3647-json-00
; Copyright (c) 2026 IETF Trust and the persons identified as
; authors of the code. All rights reserved.
; Redistribution and use in source and binary forms, with or without
; modification, is permitted pursuant to, and subject to the license
; terms contained in, the Revised BSD License set forth in Section
; 4.c of the IETF Trust's Legal Provisions Relating to IETF Documents
; (https://trustee.ietf.org/license-info).

jcp-artifact = jcp-jcps-document / jcp-policy-index

jcp-jcps-document = {
  jcp-common-members,
  (jcp-v1-0-members // jcp-v1-1-members // jcp-v1-future-members)
}

jcp-common-members = (
  ? "$schema": uri-str,
  media_type: "application/pkix-cpcps+json",
  document_id: non-empty-str,
  document_type: doc-type-enum,
  governance_mode: gov-mode-enum,
  title: non-empty-str,
  version: non-empty-str,
  ? next_review: utc-date-time,
  ? end_of_life: utc-date-time,
  state_digest_sha256: digest-sha256,
  issuer_organization: jcp-organization,
  policy_oids: [+ oid-str],
  ? parent_cp_oids: [* oid-str],
  ? delegated_cps_refs: [* delegated-ref],
  repository_endpoints: repository-uris,
  has_explicit_hierarchy: bool,
  ? ca_hierarchy: [* ca-node-descriptor],
  ? certificate_profiles: [* cert-profile-descriptor],
  sections: {
    "1": rfc3647-section<1>,
    "2": rfc3647-section<2>,
    "3": rfc3647-section<3>,
    "4": rfc3647-section<4>,
    "5": rfc3647-section<5>,
    "6": rfc3647-section<6>,
    "7": rfc3647-section<7>,
    "8": rfc3647-section<8>,
    "9": rfc3647-section<9>
  },
  ? technology_annexes: [* technology-annex],
  ? renderings: [* rendering],
  ? index_signing_delegation: index-signing-delegation
)

jcp-v1-0-members = (
  schema_version: schema-version-v1-0,
  effective_date: full-date,
  ? supersedes: digest-sha256,
  ? pma_signature: pma-jws-envelope-v1-0 / pma-signature-invalidated
)

jcp-v1-1-members = (
  schema_version: schema-version-v1-1,
  lineage_id: non-empty-str,
  sequence: uint .ge 1,
  effective_date: utc-date-time,
  ? supersedes: [+ predecessor],
  ? pma_signature: pma-jws-envelope-v1-1 / pma-signature-invalidated
)

jcp-v1-future-members = (
  schema_version: schema-version-future,
  lineage_id: non-empty-str,
  sequence: uint .ge 1,
  effective_date: utc-date-time,
  ? supersedes: [+ predecessor],
  ? pma_signature: pma-jws-envelope-v1-1 / pma-signature-invalidated,
  * tstr => any
)

doc-type-enum = "CP" / "CPS" / "COMBINED_CP_CPS"
gov-mode-enum = "UNIFIED_UMBRELLA" / "TIER_SPLIT_ROOT" /
                "TIER_SPLIT_ISSUING" / "STANDALONE_CP"

non-empty-str = tstr .ne ""
; <major>.<minor>.<patch> for major 1. Other majors are rejected.
schema-version-v1-0 = tstr .regexp "1\\.0\\.(0|[1-9][0-9]*)"
schema-version-v1-1 = tstr .regexp "1\\.1\\.(0|[1-9][0-9]*)"
schema-version-future =
  tstr .regexp "1\\.([2-9]|[1-9][0-9]+)\\.(0|[1-9][0-9]*)"

; Schema 1.0.0 used full-date (00:00:00Z). 1.1.0+: utc-date-time.
policy-time = full-date / utc-date-time
full-date =
  tstr .regexp "[0-9]{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])"
utc-date-part = tstr .regexp
  "[0-9]{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T.+"
utc-time-part = tstr .regexp
  ".+T([01][0-9]|2[0-3]):[0-5][0-9]:([0-5][0-9]|60)Z"
utc-date-time = utc-date-part .and utc-time-part

; Lowercase hex SHA-256 (64 chars) & base64url (RFC 7515 Sec. 2).
digest-sha256 = tstr .regexp "[0-9a-f]{64}"
b64url-str = tstr .regexp "[A-Za-z0-9_-]+"
b64url-sha256 =
  tstr .regexp "[A-Za-z0-9_-]{42}[AEIMQUYcgkosw048]"
b64-str = tstr .regexp "[A-Za-z0-9+/]+=*"

; ITU-T X.660 / X.690 ASN.1 OID (>= 2 arcs; arc2 <= 39 under 0/1).
oid-01 =
  tstr .regexp "[01]\\.([0-9]|[1-3][0-9])(\\.(0|[1-9][0-9]*))*"
oid-2 = tstr .regexp "2\\.(0|[1-9][0-9]*)(\\.(0|[1-9][0-9]*))*"
oid-str = oid-01 / oid-2
country-code = tstr .regexp "[A-Z]{2}"
jurisdiction-str = tstr .regexp "[A-Z]{2}(-[A-Z0-9]{1,3})?"

non-stated-status-enum = "NO_STIPULATION" / "NOT_APPLICABLE" /
                         "DELEGATED_TO_CPS"

pma-jws-envelope-v1-0 = {
  canonicalization: "RFC8785-JCS",
  signed_digest_sha256: digest-sha256,
  signatures: [+ jws-signature-entry-v1-0]
}

pma-jws-envelope-v1-1 = {
  canonicalization: "RFC8785-JCS",
  signed_digest_sha256: digest-sha256,
  signatures: [+ jws-signature-entry-v1-1]
}

; Not a JWS. Notes an unauthenticated or invalidated signature state.
pma-signature-invalidated = {
  status: "invalidated",
  needs_resigning: true,
  reason: non-empty-str
}

jws-signature-entry-v1-0 = {
  protected: b64url-str,
  ? header: {
    ? signer_role: non-empty-str,
    ? signing_time: utc-date-time,
    ? jwk: jwk-public
  },
  signature: b64url-str,
  ? timestamp_token: b64-str
}

jws-signature-entry-v1-1 = {
  protected: b64url-str,
  ? header: {
    ? jwk: jwk-public
  },
  signature: b64url-str,
  ? timestamp_token: b64-str
}

; Public JWK (RFC 7517 / RFC 7518 / RFC 8037 / RFC 9964).
; Closed maps exclude private key fields (d, p, q, priv, k).
jwk-common = (
  ? alg: non-empty-str,
  ? kid: non-empty-str,
  ? use: non-empty-str,
  ? key_ops: [+ non-empty-str],
  ? x5c: [+ b64-str],
  ? "x5t#S256": b64url-sha256
)
jwk-ec = {
  kty: "EC", crv: "P-256" / "P-384" / "P-521",
  x: b64url-str, y: b64url-str, jwk-common
}
jwk-okp = {
  kty: "OKP", crv: "Ed25519" / "Ed448", x: b64url-str, jwk-common
}
jwk-rsa = {
  kty: "RSA", n: b64url-str, e: b64url-str, jwk-common
}
jwk-akp = {
  kty: "AKP", alg: non-empty-str, pub: b64url-str,
  ? kid: non-empty-str, ? use: non-empty-str,
  ? key_ops: [+ non-empty-str]
}
jwk-public = jwk-ec / jwk-okp / jwk-rsa / jwk-akp

jcp-organization = {
  legal_name: non-empty-str,
  ? common_name: non-empty-str,
  ? organizational_unit: non-empty-str,
  country: country-code,
  ? state_or_province: non-empty-str,
  ? locality: non-empty-str,
  ? postal_address: non-empty-str,
  ? pma_contact_email: non-empty-str,
  ? problem_reporting_uri: uri-str
}

repository-uris = {
  ? cp_cps_repository_uri: uri-str,
  ? well_known_jcp_uri: https-uri,
  ? well_known_index_uri: https-uri,
  crl_distribution_points: [* uri-str],
  ocsp_responder_uris: [* uri-str],
  ca_issuers_aia_uris: [* uri-str]
}

delegated-ref = {
  title: non-empty-str,
  uri: uri-str,
  applicable_oids: [+ oid-str],
  ? (sha256_digest: digest-sha256,
     ? digest_type: "state_digest_sha256")
}

; Controls registry v1.1.0 (controls-registry.json), initial contents
; of the IANA JCP/JCPS Control Keys registry across Sections 1-9.
; Private-use keys are collision-resistant (RFC 6648): reverse-DNS or
; an absolute RFC 3986 URI without fragment or x- prefix.
extension-key = reverse-dns-name / absolute-uri
reverse-dns-name = rdns-alpha / rdns-punycode
rdns-alpha = tstr .regexp
  "[A-Za-z]{2,63}(\\.[A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?)+"
rdns-punycode = tstr .regexp
  "xn--[A-Za-z0-9]+(\\.[A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?)+"
uri-no-x-prefix = tstr .regexp
  "([A-WYZa-wyz].*|[Xx]:.*|[Xx][A-Za-z0-9+.].*)"
uri-valid-chars = tstr .regexp
  "[A-Za-z][A-Za-z0-9+.-]*:[A-Za-z0-9._~:/?\\[\\]@!$&'()*+,;=%-]+"
absolute-uri = uri-no-x-prefix .and uri-valid-chars

uri-str = non-empty-str
https-uri = tstr .regexp
  "https://[A-Za-z0-9._~:/?\\[\\]@!$&'()*+,;=%-]+"
cabf-dcv-method = tstr .regexp
  "3\\.2\\.2\\.[45]\\.[1-9][0-9]*(\\.[1-9][0-9]*)*"
cert-use-case = "server_auth" / "client_auth" / "code_signing" /
                "email_protection" / "time_stamping" /
                "ocsp_signing" / "document_signing" / "iot_device" /
                "piv_smartcard" / "ca_cross_certification"
repo-access-mode = "public" / "authenticated_relying_parties" /
                   "mixed"
proofing-method = "domain_control_automated" /
                  "organization_registry_verification" /
                  "in_person_attended" / "in_person_antecedent" /
                  "remote_biometric_or_video" /
                  "government_id_credential" /
                  "enterprise_directory_binding" /
                  "hardware_attestation"
frequency = "annual" / "semi-annual" / "quarterly" /
            "monthly" / "weekly" / "continuous"
; Application verifier also enforces 1 <= m <= n <= 255.
quorum = { m: 1..255, n: 1..255 } / { min_persons: 1..255 }
fips-level = {
  standard: "FIPS 140-2" / "FIPS 140-3",
  level: 1..4
}
audit-scheme = "WebTrust for CAs" /
               "WebTrust SSL Baseline" /
               "WebTrust Network Security" /
               "WebTrust SSL Baseline with Network Security" /
               "WebTrust Extended Validation SSL" /
               "WebTrust Code Signing Baseline" /
               "WebTrust S/MIME" /
               "WebTrust Mark Certificates" /
               "ETSI EN 319 411-1" /
               "ETSI EN 319 411-2" /
               "eIDAS Qualified Trust Service Provider" /
               "ISO/IEC 27001" /
               "SOC 2 Type II" /
               "FPKI Annual Compliance Audit" /
               "National Root Authority Compliance Audit" /
               "Internal PMA Compliance Audit"
key-type = "RSA" / "ECDSA" / "EdDSA" / "ECDH" / "XDH" /
           "ML-DSA" / "ML-KEM" / "SLH-DSA" / "PQ-COMPOSITE"
algorithm-sunset = {
  algorithm: non-empty-str,
  scope: "ca" / "subscriber" / "pma" / "all",
  not_after: utc-date-time,
  ? replacement: non-empty-str
}
; Colon member keys (:) imply a cut (^) per RFC 8610 Section 3.5.4,
; stopping registered keys from falling through to extension-key.
stated-controls = {
  ? applicable_certificate_uses: [+ cert-use-case],
  ? prohibited_certificate_uses: [+ non-empty-str],
  ? external_ra_delegation_allowed: bool,
  ? repository_publication_frequency_hours: uint .ge 1,
  ? repository_access_control: repo-access-mode,
  ? cabf_dcv_methods: [+ cabf-dcv-method],
  ? multi_perspective_corroboration: bool,
  ? subject_identity_proofing_methods: [+ proofing-method],
  ? organization_identity_validation_required: bool,
  ? rekey_proof_of_possession_required: bool,
  ? caa_identifying_domains: [+ non-empty-str],
  ? revocation_sla_hours: uint,               ; unit: hours
  ? certificate_suspension_allowed: bool,
  ? crl_issuance_max_hours: uint .ge 1,       ; unit: hours
  ? ocsp_update_max_hours: uint .ge 1,        ; unit: hours
  ? key_compromise_reporting_sla_hours: uint, ; unit: hours
  ? physical_access_quorum: quorum,
  ? trusted_role_quorum: quorum,
  ? background_checks_required: bool,
  ? security_training_frequency: frequency,
  ? audit_log_retention_days: uint .ge 1,     ; unit: days
  ? vulnerability_scan_frequency: frequency,
  ? records_archival_retention_years: uint .ge 1, ; unit: years
  ? disaster_recovery_rto_hours: uint .ge 1,      ; unit: hours
  ? fips_140_level: fips-level / [2* fips-level],
  ? key_ceremony_quorum_m_of_n: quorum,
  ? allowed_algorithms: [+ non-empty-str],
  ? ca_allowed_algorithms: [+ non-empty-str],
  ? subscriber_allowed_algorithms: [+ non-empty-str],
  ? algorithm_sunset_dates: [+ algorithm-sunset],
  ? pqc_algorithms: [+ non-empty-str],
  ? private_key_escrow_allowed: bool,
  ? ca_private_key_escrow_allowed: bool,
  ? subscriber_private_key_escrow_allowed: bool,
  ? supported_key_types: [+ key-type],
  ? csprng_serial_entropy_min_bits: uint .ge 1,   ; unit: bits
  ? root_ca_max_validity_days: uint .ge 1,        ; unit: days
  ? subordinate_ca_max_validity_days: uint .ge 1, ; unit: days
  ? subscriber_max_validity_days: uint .ge 1,     ; unit: days
  ? audit_schemes: [+ audit-scheme],
  ? audit_frequency: frequency,
  ? self_audit_sample_percent: 0..100,            ; unit: percent
  ? audit_deficiency_remediation_sla_days: uint .ge 1, ; unit: days
  ? professional_liability_insurance_maintained: bool,
  ? privacy_policy_uri: uri-str,
  ? policy_amendment_notice_days: uint,           ; unit: days
  ? governing_law_jurisdiction: jurisdiction-str,
  * extension-key => any
}
registered-control-key =
  "applicable_certificate_uses" / "prohibited_certificate_uses" /
  "external_ra_delegation_allowed" /
  "repository_publication_frequency_hours" /
  "repository_access_control" /
  "cabf_dcv_methods" / "multi_perspective_corroboration" /
  "subject_identity_proofing_methods" /
  "organization_identity_validation_required" /
  "rekey_proof_of_possession_required" /
  "caa_identifying_domains" / "revocation_sla_hours" /
  "certificate_suspension_allowed" / "crl_issuance_max_hours" /
  "ocsp_update_max_hours" / "key_compromise_reporting_sla_hours" /
  "physical_access_quorum" / "trusted_role_quorum" /
  "background_checks_required" / "security_training_frequency" /
  "audit_log_retention_days" / "vulnerability_scan_frequency" /
  "records_archival_retention_years" /
  "disaster_recovery_rto_hours" /
  "fips_140_level" / "key_ceremony_quorum_m_of_n" /
  "allowed_algorithms" / "ca_allowed_algorithms" /
  "subscriber_allowed_algorithms" / "algorithm_sunset_dates" /
  "pqc_algorithms" /
  "private_key_escrow_allowed" / "ca_private_key_escrow_allowed" /
  "subscriber_private_key_escrow_allowed" / "supported_key_types" /
  "csprng_serial_entropy_min_bits" / "root_ca_max_validity_days" /
  "subordinate_ca_max_validity_days" /
  "subscriber_max_validity_days" / "audit_schemes" /
  "audit_frequency" / "self_audit_sample_percent" /
  "audit_deficiency_remediation_sla_days" /
  "professional_liability_insurance_maintained" /
  "privacy_policy_uri" / "policy_amendment_notice_days" /
  "governing_law_jurisdiction"
control-provenance-entry = {
  subsection: non-empty-str,
  source_text: non-empty-str
}
control-provenance = {
  * (registered-control-key / extension-key) =>
      [+ control-provenance-entry]
}

empty-controls = {}

rfc3647-section<N> = {
  section_number: N,
  title: non-empty-str,
  rfc3647_reference: non-empty-str,
  narrative_markdown: tstr,
  ((normative_status: "STATED",
    controls: stated-controls,
    ? control_provenance: control-provenance) //
   (normative_status: non-stated-status-enum,
    controls: empty-controls)),
  subsections: [* rfc3647-subsection],
  ? extracted_algorithms: [* non-empty-str],
  ? extracted_key_lengths: [* non-empty-str],
  ? extracted_validities: [* non-empty-str],
  ? extracted_fips_levels: [* non-empty-str],
  ? extracted_extensions: [* non-empty-str],
  ? compliance_badges: [* non-empty-str]
}

rfc3647-subsection = {
  number: non-empty-str,
  title: non-empty-str,
  narrative_markdown: tstr,
  ? applicable_oids: [+ oid-str],
  ? applicable_target_types: [+ cert-target-type],
  ((normative_status: "STATED",
    ? controls: stated-controls,
    ? control_provenance: control-provenance) //
   (normative_status: non-stated-status-enum,
    ? controls: empty-controls))
}

ca-node-descriptor = {
  ca_name: non-empty-str,
  tier: "Root" / "Policy" / "Intermediate" / "Issuing",
  issuer_ca_name: non-empty-str,
  subject_dn: non-empty-str,
  common_name: non-empty-str,
  organization: non-empty-str,
  ? organizational_unit: non-empty-str,
  country: country-code,
  ? state_or_province: non-empty-str,
  ? locality: non-empty-str,
  key_algorithm: non-empty-str,
  ? curve_or_parameter_set: non-empty-str,
  ? signature_hash: non-empty-str,
  ? max_validity_days: uint .ge 1,
  ? hsm_assurance: non-empty-str,
  is_offline: bool,
  is_pqc_ready: bool,
  (policy_oid: oid-str // policy_oids: [* oid-str])
}

cert-target-type = "RootCA" / "SubCA" / "Server" / "Client" /
                   "CodeSigning" / "DocumentSigning" / "Email" /
                   "OCSP" / "Timestamp" / "PIV" / "CrossCA" /
                   "IoT" / "EndEntity"

cert-profile-descriptor = {
  profile_name: non-empty-str,
  target_type: cert-target-type,
  issuing_ca_name: non-empty-str,
  (policy_oid: oid-str // policy_oids: [+ oid-str]),
  key_algorithm: non-empty-str,
  ? bit_length: non-empty-str,
  ? curve_or_parameter_set: non-empty-str,
  validity_days: uint .ge 1,
  key_usages: [+ non-empty-str],
  extended_key_usages: [* non-empty-str],
  ? critical_extensions: [* oid-str],
  ? path_length_constraint: uint
}

technology-annex = {
  annex_id: non-empty-str,
  title: non-empty-str,
  target_platform: non-empty-str,
  controls_narrative: non-empty-str
}

; Predecessor of this revision. Bare digest-sha256 is schema 1.0.0.
; Omitted relationship means exclusive succession. split allows
; multiple successors. Multiple predecessors indicate a merge.
predecessor = {
  state_digest_sha256: digest-sha256,
  ? document_id: non-empty-str,
  ? lineage_id: non-empty-str,
  ? location: https-uri,
  ? relationship: "supersedes" / "split" / "merge"
}

; Digest of companion rendering. Verified against published files.
rendering = {
  media_type: non-empty-str,
  sha256_digest: digest-sha256,
  ? uri: uri-str,
  ? digest_coverage: "entire-representation" /
                     "text-excluding-embed-and-state-digest" /
                     "pdf-excluding-attachment-and-state-digest"
}

; Explicit delegation of the policy-index signing key. x5t_s256 is
; the base64url SHA-256 thumbprint of the DER index-signing cert.
index-signing-delegation = {
  x5t_s256: b64url-sha256,
  ? pq_kid: b64url-sha256,
  not_before: utc-date-time,
  not_after: utc-date-time
}

; Signed policy index (Schema 1.1.0+). Currency only; not validity.
jcp-policy-index = {
  ? "$schema": uri-str,
  media_type: "application/pkix-cpcps-index+json",
  (schema_version: schema-version-v1-1 //
   (schema_version: schema-version-future, * tstr => any)),
  issuer_organization: non-empty-str,
  sequence: uint .ge 1,
  this_update: utc-date-time,
  next_update: utc-date-time,
  grace_period_seconds: uint,
  policies: [+ policy-index-entry],
  archive: [* policy-archive-entry],
  state_digest_sha256: digest-sha256,
  index_signature: pma-jws-envelope-v1-1
}

policy-index-entry = {
  policy_oid: oid-str,
  ? document_type: doc-type-enum,
  ? governance_mode: gov-mode-enum,
  lineage_id: non-empty-str,
  document_id: non-empty-str,
  state_digest_sha256: digest-sha256,
  sequence: uint .ge 1,
  ? location: https-uri
}

; Archived revision on the transitive supersedes closure.
policy-archive-entry = {
  policy_oids: [+ oid-str],
  state_digest_sha256: digest-sha256,
  effective_date: policy-time,
  version: non-empty-str,
  ? document_id: non-empty-str,
  ? lineage_id: non-empty-str,
  ? location: https-uri
}
~~~

# IANA Considerations

## Media Type Registration {#sec-iana-media}

This document requests IANA to register four media types in the "Media Types" registry following {{RFC6838}}, Section 5.6. None defines a `version` parameter because `schema_version` inside the JSON body carries the specification version.

### application/pkix-cpcps+json

* **Type name:** application
* **Subtype name:** pkix-cpcps+json
* **Required parameters:** N/A
* **Optional parameters:** N/A
* **Encoding considerations:** binary
* **Security considerations:** See {{sec-security}}. Contains no active or executable content.
* **Interoperability considerations:** A single UTF-8 JSON object ({{RFC8259}}) conforming to `jcp-jcps-document` in {{sec-cddl}}.
* **Published specification:** This document.
* **Applications that use this media type:** PKI Policy Management Authorities, Certification Authorities, certificate linters, compliance auditors, cross-certification gateways, and trust-store registries.
* **Fragment identifier considerations:** Syntactic and semantic fragment resolution follows the URI Fragment Identifier Representation of JSON Pointer ({{RFC6901}}, Section 6), such as JSON Pointer `#/sections/6/controls`. A fragment identifier that does not resolve to an existing JSON value identifies no secondary resource.
* **Additional information:**
  * **Deprecated alias names for this type:** N/A
  * **Magic number(s):** N/A
  * **File extension(s):** .jcp.json, .jcps.json
  * **Macintosh file type code(s):** N/A
* **Person & email address to contact for further information:** Paul Levy <paul.levy@enersec.co.uk>
* **Intended usage:** COMMON
* **Restrictions on usage:** N/A
* **Author:** Paul Levy
* **Change controller:** IETF
* **Provisional registration? (standards tree only):** No

### application/pkix-cpcps+jws

The JWS Protected Header parameter `typ` ({{RFC7515}}, Section 4.1.9) on a `pma_signature.signatures[]` entry is `pkix-cpcps+jws` (short form of `application/pkix-cpcps+jws`), explicitly typing an embedded `pma_signature` Detached JWS whose payload is the 64-octet ASCII lowercase hexadecimal `state_digest_sha256` of an `application/pkix-cpcps+json` document.

* **Type name:** application
* **Subtype name:** pkix-cpcps+jws
* **Required parameters:** N/A
* **Optional parameters:** N/A
* **Encoding considerations:** binary
* **Security considerations:** See {{sec-security}} and {{RFC7515}}, Section 10. Contains no active or executable content.
* **Interoperability considerations:** Uses General JWS JSON Serialization ({{RFC7515}}, Section 7.2.1) with detached payload ({{RFC7515}}, Appendix F) and wrapper fields (`canonicalization`, `signed_digest_sha256`, optional `signatures[].timestamp_token`) inside `pma_signature` ({{sec-cddl}}). JWS Compact Serialization ({{RFC7515}}, Section 7.1) and Flattened JWS JSON Serialization ({{RFC7515}}, Section 7.2.2) are not used.
* **Published specification:** This document ({{sec-pma-signature}} and {{sec-cddl}}).
* **Applications that use this media type:** JCP/JCPS producers and verifiers processing `pma_signature` (exhaustive list).
* **Fragment identifier considerations:** N/A
* **Additional information:**
  * **Deprecated alias names for this type:** N/A
  * **Magic number(s):** N/A
  * **File extension(s):** N/A
  * **Macintosh file type code(s):** N/A
* **Person & email address to contact for further information:** Paul Levy <paul.levy@enersec.co.uk>
* **Intended usage:** LIMITED USE
* **Restrictions on usage:** Used solely via the JWS `typ` header parameter (`"pkix-cpcps+jws"`) to explicitly type embedded `pma_signature` structures inside `application/pkix-cpcps+json`; MUST NOT be used as a standalone HTTP `Content-Type` or MIME entity.
* **Author:** Paul Levy
* **Change controller:** IETF
* **Provisional registration? (standards tree only):** No

### application/pkix-cpcps-index+json

* **Type name:** application
* **Subtype name:** pkix-cpcps-index+json
* **Required parameters:** N/A
* **Optional parameters:** N/A
* **Encoding considerations:** binary
* **Security considerations:** See {{sec-security}}. Answers currency only; does not decide validity of a JCP/JCPS document. Contains no active or executable content.
* **Interoperability considerations:** A single UTF-8 JSON object ({{RFC8259}}) conforming to `jcp-policy-index` in {{sec-cddl}}.
* **Published specification:** This document ({{sec-policy-index}} and {{sec-cddl}}).
* **Applications that use this media type:** PKI Policy Management Authorities and relying-party clients checking CP/CPS currency.
* **Fragment identifier considerations:** Syntactic and semantic fragment resolution follows the URI Fragment Identifier Representation of JSON Pointer ({{RFC6901}}, Section 6). A fragment identifier that does not resolve to an existing JSON value identifies no secondary resource.
* **Additional information:**
  * **Deprecated alias names for this type:** N/A
  * **Magic number(s):** N/A
  * **File extension(s):** .jcps-index.json
  * **Macintosh file type code(s):** N/A
* **Person & email address to contact for further information:** Paul Levy <paul.levy@enersec.co.uk>
* **Intended usage:** COMMON
* **Restrictions on usage:** N/A
* **Author:** Paul Levy
* **Change controller:** IETF
* **Provisional registration? (standards tree only):** No

### application/pkix-cpcps-index+jws

The JWS Protected Header parameter `typ` on an `index_signature.signatures[]` entry is `pkix-cpcps-index+jws`, typing an embedded `index_signature` Detached JWS over the 64-octet ASCII lowercase hexadecimal `state_digest_sha256` of an `application/pkix-cpcps-index+json` object.

* **Type name:** application
* **Subtype name:** pkix-cpcps-index+jws
* **Required parameters:** N/A
* **Optional parameters:** N/A
* **Encoding considerations:** binary
* **Security considerations:** See {{sec-security}} and {{RFC7515}}, Section 10. Contains no active or executable content.
* **Interoperability considerations:** Uses General JWS JSON Serialization ({{RFC7515}}, Section 7.2.1) with detached payload ({{RFC7515}}, Appendix F) and wrapper fields (`canonicalization`, `signed_digest_sha256`, optional `signatures[].timestamp_token`) inside `index_signature` ({{sec-cddl}}). JWS Compact Serialization and Flattened JWS JSON Serialization are not used.
* **Published specification:** This document ({{sec-policy-index}} and {{sec-cddl}}).
* **Applications that use this media type:** Verifiers of `index_signature` in a JCP/JCPS policy index (exhaustive list).
* **Fragment identifier considerations:** N/A
* **Additional information:**
  * **Deprecated alias names for this type:** N/A
  * **Magic number(s):** N/A
  * **File extension(s):** N/A
  * **Macintosh file type code(s):** N/A
* **Person & email address to contact for further information:** Paul Levy <paul.levy@enersec.co.uk>
* **Intended usage:** LIMITED USE
* **Restrictions on usage:** Used solely via the JWS `typ` header parameter (`"pkix-cpcps-index+jws"`) to explicitly type embedded `index_signature` structures inside `application/pkix-cpcps-index+json`; MUST NOT be used as a standalone HTTP `Content-Type` or MIME entity.
* **Author:** Paul Levy
* **Change controller:** IETF
* **Provisional registration? (standards tree only):** No

## JSON Web Signature and Encryption Header Parameters Registration {#sec-iana-jws-headers}

This document requests IANA to register the following three parameters (all 8 characters or fewer per {{RFC7515}}, Section 9.1.1) in the "JSON Web Signature and Encryption Header Parameters" registry ({{RFC7515}}, Section 9.1):

* **Header Parameter Name:** `sig_role`
* **Header Parameter Description:** Human-readable organizational role or title asserted by the JWS signer
* **Header Parameter Usage Location(s):** JWS
* **Change Controller:** IESG
* **Specification Document(s):** This document ({{sec-pma-compute}}, {{sec-policy-index}}, and {{sec-cddl}})

* **Header Parameter Name:** `sig_time`
* **Header Parameter Description:** {{RFC3339}} UTC timestamp (`YYYY-MM-DDTHH:MM:SSZ`) asserting when the JWS signature was generated
* **Header Parameter Usage Location(s):** JWS
* **Change Controller:** IESG
* **Specification Document(s):** This document ({{sec-pma-compute}}, {{sec-policy-index}}, and {{sec-cddl}})

* **Header Parameter Name:** `cosig`
* **Header Parameter Description:** Sorted array of `kid` strings identifying all required co-signers in a multi-signature JWS bundle
* **Header Parameter Usage Location(s):** JWS
* **Change Controller:** IESG
* **Specification Document(s):** This document ({{sec-pma-compute}}, {{sec-policy-index}}, and {{sec-cddl}})

## Well-Known URI Registration {#sec-iana-well-known}

This document requests IANA to register the following two Well-Known URIs in the "Well-Known URIs" registry ({{RFC8615}}, Section 3.1). Both suffixes are restricted exclusively to the `https` URI scheme.

* **URI suffix:** pkix-cpcps.json
* **Change controller:** IETF
* **Specification document(s):** This document ({{sec-discovery}})
* **Status:** provisional
* **Related information:** Restricted to the `https` URI scheme. Dereferencing returns a single `application/pkix-cpcps+json` representation (with no `charset` parameter).

* **URI suffix:** pkix-cpcps-index.json
* **Change controller:** IETF
* **Specification document(s):** This document ({{sec-discovery}} and {{sec-policy-index}})
* **Status:** provisional
* **Related information:** Restricted to the `https` URI scheme. Dereferencing returns a single `application/pkix-cpcps-index+json` representation (with no `charset` parameter).

## JCP/JCPS Control Keys Registry {#sec-iana-controls}

This document requests IANA to create a new registry group named "Public Key Infrastructure JCP/JCPS Parameters" containing a registry named "JCP/JCPS Control Keys".

* **Registration policy:** Specification Required ({{RFC8126}}, Section 4.6).
* **Change controller:** IETF
* **Registry columns:** `Control Key` (lowercase ASCII `snake_case` starting with an ASCII lowercase letter followed by ASCII lowercase letters, digits, or underscores, max 64 characters), `Value Type` (JSON or CDDL value type), `Unit` (`hours`, `days`, `years`, `bits`, `percent`, or `N/A`), `RFC 3647 Clause` ({{RFC3647}} Section 6 Outline clause), `Change Controller`, and `Reference`. Private-use keys are not registered and use reverse-DNS names or {{RFC3986}} `absolute-URI`s without `x-` prefixes ({{RFC6648}}).
* **Guidance for Designated Experts:** Appointed by the IESG under {{RFC8126}}. When evaluating a registration request, the Designated Expert MUST verify that: (1) the specification is permanent and publicly available ({{RFC8126}}, Section 4.6); (2) the proposed `Control Key` uses clear `snake_case` naming and does not duplicate an existing registered key, `ca_hierarchy` field, or `certificate_profiles` field; (3) the value type is deterministically machine-evaluable (preferring booleans, integers, enumerations, or structured CDDL maps over free-form prose strings); (4) any numeric duration, retention period, or threshold fixes a single explicit unit in its key name and `Unit` column; and (5) updates to existing registrations preserve backward-compatible types and units.
* **Initial contents:** The forty-seven keys in the table below. For every initial entry, `Change Controller` is `IETF` and `Reference` is `This document` (full CDDL value types appear in `stated-controls` in {{sec-cddl}}, and `controls-registry.json` in the companion repository provides an informative JSON representation with validation facets):

| Control Key | Type | Unit | Clause |
|:---|:---|:---:|:---|
| `applicable_certificate_uses` | 1+ tstr | N/A | 1.4.1 |
| `prohibited_certificate_uses` | 1+ tstr | N/A | 1.4.2 |
| `external_ra_delegation_allowed` | bool | N/A | 1.3.2 |
| `repository_publication_frequency_hours` | uint | hours | 2.3 |
| `repository_access_control` | tstr | N/A | 2.4 |
| `cabf_dcv_methods` | 1+ tstr | N/A | 3.2.2 |
| `multi_perspective_corroboration` | bool | N/A | 3.2.2 |
| `subject_identity_proofing_methods` | 1+ tstr | N/A | 3.2.3 |
| `organization_identity_validation_required` | bool | N/A | 3.2.2 |
| `rekey_proof_of_possession_required` | bool | N/A | 3.3.1 |
| `caa_identifying_domains` | 1+ tstr | N/A | 4.2 |
| `revocation_sla_hours` | uint | hours | 4.9.5 / 4.9.1 / 4.9.1.1 |
| `certificate_suspension_allowed` | bool | N/A | 4.9.13 |
| `crl_issuance_max_hours` | uint | hours | 4.9.7 |
| `ocsp_update_max_hours` | uint | hours | 4.9.9 |
| `key_compromise_reporting_sla_hours` | uint | hours | 4.9.4 / 4.9.3 / 4.9.12 |
| `physical_access_quorum` | quorum | N/A | 5.1.2 |
| `trusted_role_quorum` | quorum | N/A | 5.2.2 |
| `background_checks_required` | bool | N/A | 5.3.2 |
| `security_training_frequency` | tstr | N/A | 5.3.4 / 5.3.3 |
| `audit_log_retention_days` | uint | days | 5.4.3 |
| `vulnerability_scan_frequency` | tstr | N/A | 5.4.8 / 6.7 |
| `records_archival_retention_years` | uint | years | 5.5.2 |
| `disaster_recovery_rto_hours` | uint | hours | 5.7.4 / 5.7.1 |
| `fips_140_level` | fips / 2+ fips | N/A | 6.2.1 |
| `key_ceremony_quorum_m_of_n` | quorum | N/A | 6.2.2 |
| `allowed_algorithms` | 1+ tstr | N/A | 6.1.5 |
| `ca_allowed_algorithms` | 1+ tstr | N/A | 6.1.5 |
| `subscriber_allowed_algorithms` | 1+ tstr | N/A | 6.1.5 |
| `algorithm_sunset_dates` | 1+ tstr | N/A | 6.1.5 |
| `pqc_algorithms` | 1+ tstr | N/A | 6.1.5 |
| `private_key_escrow_allowed` | bool | N/A | 6.2.3 / 4.12 |
| `ca_private_key_escrow_allowed` | bool | N/A | 6.2.3 |
| `subscriber_private_key_escrow_allowed` | bool | N/A | 6.2.3 |
| `supported_key_types` | 1+ tstr | N/A | 6.1.5 |
| `csprng_serial_entropy_min_bits` | uint | bits | 7.1 |
| `root_ca_max_validity_days` | uint | days | 7.1 / 6.3.2 / 5.6 |
| `subordinate_ca_max_validity_days` | uint | days | 7.1 / 6.3.2 / 5.6 |
| `subscriber_max_validity_days` | uint | days | 7.1 / 6.3.2 / 5.6 |
| `audit_schemes` | 1+ tstr | N/A | 8.4 |
| `audit_frequency` | tstr | N/A | 8.1 |
| `self_audit_sample_percent` | uint | percent | 8.1 / 8.7 |
| `audit_deficiency_remediation_sla_days` | uint | days | 8.5 |
| `professional_liability_insurance_maintained` | bool | N/A | 9.2.1 / 9.2 |
| `privacy_policy_uri` | uri | N/A | 9.4.1 / 9.4 |
| `policy_amendment_notice_days` | uint | days | 9.12.2 / 9.12 |
| `governing_law_jurisdiction` | tstr | N/A | 9.14 |

## SMI Security for PKIX Extended Key Purpose Registration {#sec-iana-eku}

This document requests IANA to register the following Extended Key Purpose Object Identifier in the "SMI Security for PKIX Extended Key Purpose" registry (`1.3.6.1.5.5.7.3`, {{RFC7299}}) under the Specification Required policy:

* **Decimal:** TBD1
* **Description:** id-kp-pkixCpCpsSigning
* **References:** This document ({{sec-pma-compute}})

# Implementation Status (RFC 7942)

*Note to RFC Editor: Please remove this section and the informative reference to {{RFC7942}} before final publication in accordance with {{RFC7942}}.*

This section records known implementations at the time of submission:

* **Organization:** Enersec / PKI Studio (`https://github.com/Enersec/RFC-DRAFT`)
* **Implementation Name:** PKI Studio Cloud -- RFC 3647 Dual-Mode Policy & Ingestion Engine (`v0.4.32`)
* **Description:** Implements structured JCP/JCPS policy serialization, direct Markdown rendering (`RenderJcpJcpsToMarkdown`), Detached JWS non-repudiation signing/verification (`pma_signature` and `index_signature`) over {{RFC8785}} JCS using classical (`ES384`) and Post-Quantum (`ML-DSA-87`, {{FIPS204}} / {{RFC9964}}) co-signatures with `"sig_time"`, `"sig_role"`, and `"cosig"`, Schema 1.1.0 lineage and currency (`lineage_id`, `sequence`, structured `supersedes`, signed policy index with `policy_oids`-scoped `archive` entries, and {{RFC3161}} timestamp verification), and automated ingestion across `UNIFIED_UMBRELLA`, `TIER_SPLIT_ROOT`, `TIER_SPLIT_ISSUING`, and `STANDALONE_CP` topologies.
* **Cross-CA & Multi-Format Interoperability Verification:** Six public third-party CP/CPS sources under `source/` were parsed into Schema `1.0.0` baseline vectors (`01` through `05` and `07`), emitting a control only when explicitly stated in the source:
  1. **ISRG / Let's Encrypt** Combined CP/CPS v6.2 (Markdown -- 273 subsections, 18 controls; ACME {{RFC8555}} CA). Subscriber ceiling 100 days, subordinate CA 1,098 days, root CA 3,660 days.
  2. **DigiCert, Inc.** Public Trust CP/CPS v7.09 (PDF -- 354 subsections, 14 controls). TLS validity follows a phased schedule ({{CABF-BR}}), so `subscriber_max_validity_days` is omitted. Names {{WEBTRUST-CA}} audit schemes.
  3. **Google Trust Services** TLS CP/CPS v6.10 (HTML -- 312 subsections, 15 controls). Leaf ceiling 93 days; root CA ceiling 9,132 days; two-person physical access quorum (`physical_access_quorum`) in Section 5.1.2.
  4. **SSL.com** CP/CPS v1.34 (PDF -- 426 subsections, 18 controls). Names ML-DSA ({{FIPS204}}) and ML-KEM ({{FIPS203}}). Root CA 9,125 days; subordinate CA 5,475 days. {{ETSI-EN-319-411-1}} is named as an eligible alternative for delegated parties rather than the CA's own primary audit, so it is not emitted.
  5. **eMudhra Limited** CPS v4.2.1 (PDF -- 257 subsections, 7 controls). Subordinate CA ceiling 3,650 days; certificate suspension permitted; two-person physical access quorum in Section 5.1.2.1. The earlier v1.0.0 corpus snapshot predated the v1.1.0 `National Root Authority Compliance Audit` enum value.
  6. **Federal Public Key Infrastructure Policy Authority (FPKIPA)** FBCA CP v3.9 (PDF -- 329 subsections, 9 controls). Pure `STANDALONE_CP` governing 12 policy OIDs with RSA and ECDSA keys, FIPS 140 Level 3 modules, 2-person trusted-role and key-ceremony quorums, and 10,950-day Root / 3,650-day Subordinate ceilings.
* **Level of Maturity:** Schema validation, `cddlc` syntax checks, {{RFC8785}} JCS digests, strict {{RFC7493}} I-JSON checks, `ES384` + `ML-DSA-87` signature verification, and `SOURCE-MANIFEST.json` bindings run continuously in [validate.yml](https://github.com/Enersec/RFC-DRAFT/blob/main/.github/workflows/validate.yml).

# Security Considerations {#sec-security}

An unsigned or `invalidated` JCP/JCPS document MUST NOT be treated as self-authenticating. Automated policy linters, relying-party gateways, compliance monitors, and cross-certification engines MUST verify `pma_signature` ({{RFC7515}}) and confirm that the recomputed {{RFC8785}} JCS SHA-256 digest matches both `state_digest_sha256` and `pma_signature.signed_digest_sha256`. Verifiers MUST distinguish deterministic verification states: `TRUST_ANCHOR_VERIFIED` (`Verified = true`), `HYBRID_TRUST_ANCHOR_VERIFIED` (`Verified = true`), `HISTORICAL_EXPIRED_UNATTESTED` (`Verified = false`), `SELF_ASSERTED` (`Verified = false`), `INVALIDATED` (`Verified = false`), `UNSIGNED` (`Verified = false`), and `SIGNATURE_INVALID` (`Verified = false`), rejecting any document with `Verified = false` unless operating in an explicit human authoring/preview mode.

* **Self-Asserted Public Keys (`jwk`):** An unprotected `header.jwk` ({{RFC7517}}) proves internal mathematical consistency only; an attacker modifying a document can generate a fresh keypair and re-sign. The unregistered name `public_key_jwk` MUST NOT be produced.
* **Trust-Anchor Binding, Privilege Separation, and Validation Time:** Verifiers MUST validate `x5c` to an out-of-band configured PMA trust anchor (never trusting `ca_hierarchy` or `x5c` as self-asserted anchors), enforce `BasicConstraints`, `KeyUsage`, `AuthorityKeyIdentifier`, subscriber-EKU exclusion, and `id-kp-pkixCpCpsSigning` as specified in {{sec-pma-compute}} so automated DV TLS or S/MIME subscriber certificates issued under the PKI cannot forge PMA governance signatures, and require a trusted {{RFC3161}} `timestamp_token` (rather than self-asserted `"sig_time"`) before accepting an expired signing certificate as `TRUST_ANCHOR_VERIFIED`. Third-party ingested documents generated without an authorized PMA signing key MUST emit `pma-signature-invalidated` (`{ "status": "invalidated", "needs_resigning": true, "reason": "..." }`) rather than signing with a throwaway key.
* **No Executable Content and Markdown Rendering Hygiene:** None of the `application/pkix-cpcps*` media types defines executable or active content, nor do they provide confidentiality (CP/CPS disclosures are public or relying-party governance artifacts; sensitive operational procedures belong in unpublished security documentation per {{RFC3647}}, Sections 3.4 and 3.6). Because `narrative_markdown`, `controls_narrative`, and text fields may carry untrusted Markdown prior to signature verification, applications rendering them to HTML or rich text MUST sanitize HTML/script constructs against cross-site scripting (XSS).
* **Demonstration Vector Out-of-Band Pins:** Vector `06` ({{sec-example-signed}}) publishes its PMA Root CA out of band (`examples/06-pkistudio-pma-root-ca.pem` in `https://github.com/Enersec/RFC-DRAFT`) and is dual-signed with `ES384` and `ML-DSA-87`. The DER SHA-256 thumbprint of `06-pkistudio-pma-root-ca.pem` (wrapped across two 16-octet groups) is `C9:40:05:08:2D:27:69:28:A0:DF:35:2E:B9:2D:AC:09:` `90:D5:54:25:E4:EC:5E:CA:03:99:65:C4:B9:9F:1E:7D`, and its `ML-DSA-87` co-signer `kid` pin ({{RFC7638}} / {{RFC9964}}) is `Jbh1phrn32HsZ0Lc7Gi1MG3Jagai1G_j6l4A2SerMbc`. A hybrid-enforcing verifier requires both pins to reach `HYBRID_TRUST_ANCHOR_VERIFIED`; a verifier given neither pin MUST return `SELF_ASSERTED`.
* **Elliptic-Curve Tier Separation, Nonce Hygiene, and Post-Quantum Transition Risk:** Long-lived policy signatures and Root/Subordinate CA keys face heightened exposure to cryptanalytic advances and root-program curve distrust cutoffs -- including {{NIST-IR-8547}} deprecation of classical ECC/RSA and {{CNSA-2.0}} exclusion of `P-256`. Relying parties SHOULD treat `ECDSA P-256` (`ES256`) as insufficient for newly issued PMA/index signatures and long-lived CA tiers, preferring `ES384` co-signed with `ML-DSA-87` ({{RFC9964}}) or JOSE PQ/T composite signatures ({{I-D.ietf-jose-pq-composite-sigs}}) on JWS envelopes, and pure `ML-DSA` ({{RFC9881}}) or X.509 PQ/T composite signatures ({{RFC10073}}) on CA tiers. ECDSA signers MUST generate unbiased per-signature nonces per {{FIPS186-5}} (for example, deterministic nonces as described in {{RFC6979}}), and linters enforcing `ca_allowed_algorithms` and `algorithm_sunset_dates` MUST evaluate CA-tier keys independently from short-lived subscriber profiles.

## Policy in force at issuance (informative) {#sec-issued-under}

This subsection is informative and allocates no X.509 extension OID. Given an end-entity certificate asserting a policy OID in `certificatePolicies` ({{RFC5280}}, Section 4.2.1.4) and `notBefore`, together with a verified policy index for the issuing repository (`/.well-known/pkix-cpcps-index.json`), a relying party identifies the current document for that OID in `policies` (reading its `effective_date` and `version`) and filters `archive` to entries whose `policy_oids` contains that policy OID. Because every conforming `archive` entry carries `policy_oids`, `state_digest_sha256`, `effective_date`, and `version`, the revision in force at issuance is the revision among the matching current document and matching `archive` entries whose `effective_date` is the latest instant at or before `notBefore` (`full-date` = `T00:00:00Z`), without fetching archived documents. If a non-conforming index omits a hop, walking `supersedes` via `https://` `location` links (verifying recomputed `state_digest_sha256` at each hop) detects the gap. A separate specification could optionally bind the issued-under digest into a non-critical X.509 extension (avoiding custom `certificatePolicies` qualifiers per {{RFC5280}}).

--- back

# Example Real-World JCP/JCPS Conversions {#sec-example-signed}

*Note on Third-Party Policy Ownership and `pma_signature` Status:* The six public CP/CPS documents in `source/` (`01` through `05` and `07`: ISRG / Let's Encrypt, DigiCert, Google Trust Services, SSL.com, eMudhra, and FPKIPA FBCA) are owned by their respective Certification Authorities and Policy Management Authorities and are included solely as non-authoritative interoperability inputs. All six carry `"pma_signature": { "status": "invalidated", "needs_resigning": true, "reason": "..." }` and omit `canonicalization`, `signed_digest_sha256`, and `signatures`. Alongside them, `06-pkistudio-pma-signed-demo-v1.0.jcps.json` (`06-pkistudio-pma-root-ca.pem`, policy OID `1.3.6.1.4.1.32473.1.1.1` under documentation enterprise number 32473 per {{RFC5612}}) demonstrates Schema `1.0.0` dual-signing (`ES384` + `ML-DSA-87` with unauthenticated `header.signing_time` `2026-10-31T13:40:00Z`, Root DER SHA-256 `C9:40:05:08:2D:27:69:28:A0:DF:35:2E:B9:2D:AC:09:` `90:D5:54:25:E4:EC:5E:CA:03:99:65:C4:B9:9F:1E:7D`, and `ML-DSA-87` `kid` `Jbh1phrn32HsZ0Lc7Gi1MG3Jagai1G_j6l4A2SerMbc`), while `08-example-pma-v1.1.jcps.json` and `08-example-pma-v1.1-index.jcps-index.json` (`08-example-pma-v1.1-root-ca.pem`, policy OID `1.3.6.1.4.1.32473.1.2.1`, `ML-DSA-87` `kid` `ggdv2xIFROjz0hAJvmxYLAWSwhc1jRS6O1eFMwtSr6s`) demonstrate Schema `1.1.0` dual-signed documents and policy indices with protected `sig_time`, `sig_role`, and `cosig`.

## ISRG / Let's Encrypt CP/CPS v6.2 Excerpt (Markdown Source)

The following partial fragment is excerpted from `examples/01-isrg-lets-encrypt-v6.2.jcps.json` (parsed from `source/01-isrg-lets-encrypt-v6.2.md`), folded per {{RFC8792}}. Four of six `ca_hierarchy` nodes, two of three `certificate_profiles`, duplicate `fips_140_level` provenance rows, Sections `1`-`5` and `8`-`9`, and unshown subsections in Sections `6` and `7` are elided for display; consequently, this snippet is an illustrative fragment (not a standalone schema-valid document), and `state_digest_sha256` below reflects the complete un-elided file in `examples/01-isrg-lets-encrypt-v6.2.jcps.json`.

~~~json
=============== NOTE: '\' line wrapping per RFC 8792 ===============

{
  "$schema": "https://raw.githubusercontent.com/Enersec/RFC-DRAFT/\
main/schemas/jcp-jcps.schema.json",
  "schema_version": "1.0.0",
  "media_type": "application/pkix-cpcps+json",
  "document_id": "cps-6b9d47618c07",
  "document_type": "COMBINED_CP_CPS",
  "governance_mode": "UNIFIED_UMBRELLA",
  "title": "ISRG Combined CP/CPS",
  "version": "6.2",
  "effective_date": "2026-08-12",
  "state_digest_sha256": \
"5a7f724b560bd8e95a9398e7f6d5cd2ecae63a4c869e4d8a889b6665de1381f7",
  "issuer_organization": {
    "legal_name": \
"Internet Security Research Group (ISRG) / Let's Encrypt",
    "common_name": \
"Internet Security Research Group (ISRG) / Let's Encrypt",
    "organizational_unit": "ISRG Root Authority",
    "country": "US",
    "state_or_province": "MN",
    "locality": "Minneapolis",
    "postal_address": \
"P.O. Box 18666, Minneapolis, MN 55418-0666, USA",
    "pma_contact_email": "cert-prob-reports@letsencrypt.org",
    "problem_reporting_uri": "https://github.com/letsencrypt/cp-cps"
  },
  "policy_oids": [
    "2.23.140.1.2.1",
    "1.3.6.1.4.1.44947.1.1.1"
  ],
  "repository_endpoints": {
    "cp_cps_repository_uri": "https://letsencrypt.org/repository/",
    "crl_distribution_points": ["http://x1.c.lencr.org/"],
    "ocsp_responder_uris": ["http://e1.o.lencr.org"],
    "ca_issuers_aia_uris": ["http://x1.i.lencr.org/"]
  },
  "has_explicit_hierarchy": true,
  "ca_hierarchy": [
    {
      "ca_name": "ISRG Root X1",
      "tier": "Root",
      "issuer_ca_name": "ISRG Root X1",
      "subject_dn": \
"CN=ISRG Root X1, O=Internet Security Research Group, C=US",
      "common_name": "ISRG Root X1",
      "organization": "Internet Security Research Group",
      "organizational_unit": "ISRG Root Authority",
      "country": "US",
      "state_or_province": "California",
      "locality": "San Jose",
      "key_algorithm": "RSA-4096",
      "signature_hash": "SHA-384",
      "max_validity_days": 3660,
      "hsm_assurance": \
"FIPS 140-2 Level 3 / FIPS 140-3 Level 3 (Offline)",
      "is_offline": true,
      "is_pqc_ready": false,
      "policy_oid": "2.23.140.1.2.1"
    },
    {
      "ca_name": "ISRG Root X2",
      "tier": "Root",
      "issuer_ca_name": "ISRG Root X2",
      "subject_dn": \
"CN=ISRG Root X2, O=Internet Security Research Group, C=US",
      "common_name": "ISRG Root X2",
      "organization": "Internet Security Research Group",
      "organizational_unit": "ISRG Root Authority",
      "country": "US",
      "state_or_province": "California",
      "locality": "San Jose",
      "key_algorithm": "ECDSA P-384",
      "signature_hash": "SHA-384",
      "max_validity_days": 3660,
      "hsm_assurance": \
"FIPS 140-2 Level 3 / FIPS 140-3 Level 3 (Offline)",
      "is_offline": true,
      "is_pqc_ready": false,
      "policy_oid": "2.23.140.1.2.1"
    }
  ],
  "certificate_profiles": [
    {
      "profile_name": \
"Let's Encrypt Subscriber (Server) Certificate Profile",
      "target_type": "Server",
      "issuing_ca_name": "Let's Encrypt TLS Subordinate CA",
      "policy_oid": "2.23.140.1.2.1",
      "key_algorithm": "ECDSA P-256",
      "bit_length": "P-256",
      "validity_days": 100,
      "key_usages": ["DigitalSignature"],
      "extended_key_usages": ["ServerAuth"]
    }
  ],
  "sections": {
    "6": {
      "section_number": 6,
      "title": "TECHNICAL SECURITY CONTROLS",
      "rfc3647_reference": "RFC 3647 \u00a74.6",
      "normative_status": "STATED",
      "narrative_markdown": "",
      "controls": {
        "fips_140_level": [
          { "standard": "FIPS 140-2", "level": 3 },
          { "standard": "FIPS 140-3", "level": 3 }
        ],
        "allowed_algorithms": [
          "RSA-4096",
          "RSA-3072",
          "RSA-2048",
          "ECDSA-P256",
          "ECDSA-P384",
          "ECDSA-P521"
        ],
        "supported_key_types": ["RSA", "ECDSA"],
        "private_key_escrow_allowed": false
      },
      "control_provenance": {
        "fips_140_level": [
          {
            "subsection": "6.2.1",
            "source_text": "standards and controls ISRG uses HSMs \
validated as meeting FIPS 140-2 level 3 or FIPS 140-3 level 3 \
(or higher) requirements. ### 6.2.2 Private key (n out of"
          }
        ],
        "allowed_algorithms": [
          {
            "subsection": "6.1.5",
            "source_text": "ISRG Root CA key pairs are either RSA \
keys whose encoded modulus size is 4096 bits, or ECDSA keys which \
are a valid point on the NIST P-384 elliptic curve. ISRG \
Subordinate CA key pairs are either RSA keys whose encoded modulus \
size is 2048"
          }
        ],
        "supported_key_types": [
          {
            "subsection": "6.1.5",
            "source_text": "ISRG Root CA key pairs are either RSA \
keys whose encoded modulus size is 4096 bits, or ECDSA keys which \
are a valid point on the NIST P-384 elliptic curve. ISRG \
Subordinate CA key pairs are either RSA keys whose encoded modulus \
size is 2048"
          }
        ],
        "private_key_escrow_allowed": [
          {
            "subsection": "6.2.3",
            "source_text": "backups, on-site or off-site. ### \
6.2.3 Private key escrow ISRG does not escrow CA Private Keys and \
does not provide such a service for Subscribers. ### 6.2.4 Private \
key backup Critical ISRG CA Private Keys are backed up both o"
          }
        ]
      },
      "subsections": [
        {
          "number": "6.1.5",
          "title": "Key sizes",
          "normative_status": "STATED",
          "narrative_markdown": "ISRG Root CA key pairs are \
either RSA keys whose encoded modulus size is 4096 bits, or \
ECDSA keys which are a valid point on the NIST P-384 \
elliptic curve..."
        },
        {
          "number": "6.4.3",
          "title": "Other aspects of activation data",
          "normative_status": "NO_STIPULATION",
          "narrative_markdown": "No stipulation."
        }
      ]
    },
    "7": {
      "section_number": 7,
      "title": "CERTIFICATE, CRL, AND OCSP PROFILES",
      "rfc3647_reference": "RFC 3647 \u00a74.7",
      "normative_status": "STATED",
      "narrative_markdown": "",
      "controls": {
        "csprng_serial_entropy_min_bits": 100,
        "root_ca_max_validity_days": 3660,
        "subordinate_ca_max_validity_days": 1098,
        "subscriber_max_validity_days": 100
      },
      "subsections": []
    }
  },
  "pma_signature": {
    "status": "invalidated",
    "needs_resigning": true,
    "reason": "Parsed from companion source/ corpus without access \
to the issuing Policy Management Authority signing key. This \
object is not a signature; the owning PMA must sign before this \
document is treated as authenticated."
  }
}
~~~

## SSL.com CP/CPS v1.34 Excerpt (Post-Quantum & SC-081 Validity Controls, {{CABF-BR}})

The following partial fragment is excerpted from `examples/04-sslcom-cp-cps-v1.34-pqc.jcps.json` (`source/04-sslcom-cp-cps-v1.34-pqc.pdf`), folded per {{RFC8792}}. Root envelope metadata, Sections `1`-`3`, `5`, and `8`-`9`, and section `control_provenance` and `subsections` arrays are elided for brevity; consequently, this snippet is an illustrative fragment and `state_digest_sha256` reflects the complete file in `examples/04-sslcom-cp-cps-v1.34-pqc.jcps.json`.

~~~json
=============== NOTE: '\' line wrapping per RFC 8792 ===============

{
  "document_id": "cps-08b38c989a1d",
  "title": \
"SSL.com Certificate Policy and Certification Practice \
Statement (CP/CPS)",
  "version": "1.34",
  "effective_date": "2026-10-05",
  "state_digest_sha256": \
"1f35dfafc514adc02e9a0035e0cedff13f83e267c1c2984f3b2c1e931a4a973e",
  "sections": {
    "4": {
      "section_number": 4,
      "title": "CERTIFICATE LIFE-CYCLE OPERATIONAL REQUIREMENTS",
      "rfc3647_reference": "RFC 3647 \u00a74.4",
      "normative_status": "STATED",
      "narrative_markdown": "",
      "controls": {
        "caa_identifying_domains": [
          "ssl.com",
          "sectigo.com",
          "trust-provider.com"
        ],
        "revocation_sla_hours": 24,
        "certificate_suspension_allowed": false,
        "private_key_escrow_allowed": false
      },
      "subsections": []
    },
    "6": {
      "section_number": 6,
      "title": "TECHNICAL SECURITY CONTROLS",
      "rfc3647_reference": "RFC 3647 \u00a74.6",
      "normative_status": "STATED",
      "narrative_markdown": "",
      "controls": {
        "fips_140_level": [
          { "standard": "FIPS 140-2", "level": 3 },
          { "standard": "FIPS 140-3", "level": 3 }
        ],
        "allowed_algorithms": [
          "RSA-4096",
          "RSA-3072",
          "RSA-2048",
          "ECDSA-P256",
          "ECDSA-P384",
          "ECDSA-P521",
          "Ed25519",
          "Ed448",
          "ML-DSA-44",
          "ML-DSA-65",
          "ML-DSA-87",
          "ML-KEM-512",
          "ML-KEM-768",
          "ML-KEM-1024"
        ],
        "supported_key_types": [
          "RSA",
          "ECDSA",
          "EdDSA",
          "ML-DSA",
          "ML-KEM"
        ],
        "pqc_algorithms": [
          "ML-DSA-44",
          "ML-DSA-65",
          "ML-DSA-87",
          "ML-KEM-512",
          "ML-KEM-768",
          "ML-KEM-1024"
        ]
      },
      "subsections": []
    },
    "7": {
      "section_number": 7,
      "title": "CERTIFICATE, CRL, AND OCSP PROFILES",
      "rfc3647_reference": "RFC 3647 \u00a74.7",
      "normative_status": "STATED",
      "narrative_markdown": "",
      "controls": {
        "csprng_serial_entropy_min_bits": 64,
        "root_ca_max_validity_days": 9125,
        "subordinate_ca_max_validity_days": 5475
      },
      "subsections": []
    }
  }
}
~~~
