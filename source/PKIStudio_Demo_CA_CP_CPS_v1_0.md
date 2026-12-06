# PKI Studio Policy Management Authority — Combined CP/CPS

Version 1.0
Effective Date: October 30, 2026

# 1. INTRODUCTION

## 1.1 Overview
This Combined Certificate Policy and Certification Practice Statement (CP/CPS) is authored and published by the PKI Studio Policy Management Authority (PMA), PKI Studio Inc., US, to govern the PKI Studio Demo Certification Authority hierarchy used for IETF RFC 3647 JSON (JCP/JCPS) interoperability validation.

## 1.2 Document Name and Identification
This document is identified by Policy OID 1.3.6.1.4.1.32473.1.1.1 (documentation enterprise number, RFC 5612) and conforms to the CA/Browser Forum TLS Baseline Requirements OID 2.23.140.1.2.1.

## 1.3 PKI Participants
The PKI Studio Policy Management Authority (PMA) operates the offline Root CA ("PKI Studio Demo Root CA G1") and online Issuing CA ("PKI Studio Demo TLS Issuing CA G1").

## 1.4 Certificate Usage
Certificates issued under this CP/CPS are intended for TLS server authentication and JWS policy document signing.

## 1.5 Policy Administration
Policy administration is performed by the PKI Studio Policy Management Authority (`pma@pki.example.com`). Problem reports may be submitted to `https://pki.example.com/security/report`.

# 2. PUBLICATION AND REPOSITORY RESPONSIBILITIES

## 2.1 Repositories
PKI Studio publishes this CP/CPS, CA certificates, and CRLs in its online repository at `https://repo.pki.example.com/` and at `https://pki.example.com/.well-known/pkix-cpcps.json`.

## 2.2 Publication of Certification Information
Certificate Revocation Lists are published at `http://crl.pki.example.com/root-g1.crl` and OCSP responses are served at `http://ocsp.pki.example.com`. Issuing CA certificates are published at `http://aia.pki.example.com/issuing-g1.cer`.

# 3. IDENTIFICATION AND AUTHENTICATION

## 3.1 Naming
All subscriber certificates include a non-empty Subject Distinguished Name and Subject Alternative Name extension.

## 3.2 Initial Identity Validation
Domain control validation is performed in accordance with CA/Browser Forum Baseline Requirements Section 3.2.2.4 using ACME HTTP-01 (`3.2.2.4.19`) or ACME DNS-01 (`3.2.2.4.7`). Validation data may be reused for no more than 398 days.

# 4. CERTIFICATE LIFE-CYCLE OPERATIONAL REQUIREMENTS

## 4.1 Certificate Application
Certificate signing requests are submitted via RFC 8555 ACME endpoints. CAA records are checked for the issuer domain `pki.example.com` within 8 hours prior to issuance.

## 4.9 Certificate Revocation and Suspension
PKI Studio revokes subscriber certificates within 24 hours of a confirmed key compromise and within 5 days (120 hours) for other revocation reasons. Certificate suspension is not permitted. CRLs are issued at least every 24 hours with a nextUpdate not exceeding 7 days (168 hours). OCSP responses have a maximum validity of 4 days (96 hours).

# 5. FACILITY, MANAGEMENT, AND OPERATIONAL CONTROLS

## 5.1 Physical Controls
Root CA systems are operated in a physically secure, air-gapped offline facility requiring multi-person access controls.

## 5.2 Procedural Controls
Cryptographic key ceremonies and sensitive CA operations require a minimum quorum of 3-of-5 trusted role personnel.

# 6. TECHNICAL SECURITY CONTROLS

## 6.1 Key Pair Generation and Installation
CA private keys are generated and stored within hardware security modules validated to FIPS 140-3 Level 3. PKI Studio does not support key escrow of CA or subscriber private keys. Supported algorithms include ECDSA P-384, RSA-3072, RSA-4096, and ML-DSA-87.

## 6.3 Other Aspects of Key Pair Management
Root CA certificates have a maximum validity period of 7300 days (20 years). Subordinate Issuing CA certificates have a maximum validity period of 1825 days (5 years). Subscriber TLS server certificates have a maximum validity period of 200 days.

# 7. CERTIFICATE, CRL, AND OCSP PROFILES

## 7.1 Certificate Profile
Certificates conform to RFC 5280 and include SHA-384 with ECDSA P-384 signatures, Authority Key Identifier, Subject Key Identifier, Key Usage, Extended Key Usage, and Certificate Policies extensions.

## 7.2 CRL Profile
Version 2 CRLs are issued in accordance with RFC 5280.

## 7.3 OCSP Profile
Version 1 OCSP responses are issued in accordance with RFC 6960.

# 8. COMPLIANCE AUDIT AND OTHER ASSESSMENTS

## 8.1 Frequency or Circumstances of Assessment
Annual WebTrust for Certification Authorities and WebTrust for CAs - SSL Baseline with Network Security audits are conducted by an independent qualified auditor. Quarterly self-audits sample at least 3 percent of issued certificates.

# 9. OTHER BUSINESS AND LEGAL MATTERS

## 9.1 Fees
No stipulation.

## 9.2 Financial Responsibility
PKI Studio maintains commercial general liability and professional liability insurance coverage.
