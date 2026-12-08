# Data Privacy and GDPR Compliance Guidelines
Effective Date: February 1, 2026
Version: 4.0
Classification: Legal & Compliance

## 1. Handling PII (Personally Identifiable Information)
- **Data Minimization:** Only collect and store customer PII that is strictly necessary for service delivery.
- **Anonymization in Staging:** Production databases containing real customer PII must never be synced directly to staging or development environments without rigorous data masking and anonymization scripts applied.
- **Data Retention:** Customer support tickets and chat logs containing PII must be automatically purged or anonymized after 180 days unless active legal holds apply.

## 2. Third-Party Vendor Data Sharing
- Sharing customer data with third-party SaaS vendors requires a signed Data Processing Agreement (DPA) and approval from the Data Protection Officer (DPO).
- Storing customer PII in unvetted AI tools or public LLM APIs without enterprise data-privacy addendums is a direct breach of GDPR article 28.
