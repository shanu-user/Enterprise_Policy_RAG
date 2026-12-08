# IT Security and Access Control Policy
Effective Date: January 1, 2026
Version: 3.2
Classification: Internal / Corporate

## 1. Scope and Applicability
This policy applies to all employees, contractors, interns, and third-party vendors accessing company networks, cloud infrastructure, source code repositories, and customer databases.

## 2. Device Security and BYOD (Bring Your Own Device)
- **Approved Hardware:** Company-issued laptops are mandatory for accessing core production environments and customer databases. Personal devices (BYOD) are strictly prohibited from connecting to production Kubernetes clusters or databases containing PII (Personally Identifiable Information).
- **Disk Encryption:** All devices used for company work must have full-disk encryption enabled (BitLocker for Windows, FileVault for macOS).
- **Screen Lock:** Automatic screen locking after 5 minutes of inactivity is required on all workstations.
- **Unauthorized Software:** Installing unauthorized peer-to-peer file sharing, unvetted VPNs, or cracked software on work-related devices is a severe security violation.

## 3. Remote Work and Network Access
- **Secure Wi-Fi:** Connecting to corporate resources via unsecured public Wi-Fi without using the official corporate VPN (`NexusSecureVPN`) is strictly prohibited.
- **Multi-Factor Authentication (MFA):** Hardware-backed MFA (YubiKey or authenticator app) is mandatory for all access to GitHub, AWS/GCP cloud consoles, and internal JIRA/Confluence.
- **Password Management:** Sharing passwords or storing them in plain text files is forbidden. All credentials must be managed via the corporate password manager.

## 4. Incident Response and Reporting
- Any suspected security breach, phishing attempt, or lost device must be reported to the IT Security Incident Response Team (security@nexuscorp.internal) within 1 hour of discovery.
