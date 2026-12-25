"""Central SEO configuration: meta overrides, profile links and descriptive link labels.

Edit here, then run `python3 tools/build.py`.
"""

# Public profiles that go into Organization.sameAs. Add the real URLs (LinkedIn company page,
# TikTok, YouTube, X, ...). Only add profiles you actually own. Empty entries are ignored.
SOCIAL_PROFILES = [
    "https://www.linkedin.com/company/xploita-security/",
    "https://www.youtube.com/@xploitacademy",
    "https://www.tiktok.com/@xploit_cyber_security",
]

# path -> (title or None to keep, meta description of 110-160 characters)
META = {
    "": ("IT & OT Cybersecurity Consulting, vCISO & Compliance | Xploit Security",
         "IT and OT cybersecurity consulting, vCISO and IEC 62443 compliance from Dubai, UAE, plus the SafeMind SAT, PRISM GRC and XFSA security platforms."),
    "about/": (None, "Xploit Security is a Dubai, UAE cybersecurity company delivering IT and OT security consulting, compliance and the SafeMind SAT, PRISM GRC and XFSA platforms."),
    "contact/": (None, "Contact Xploit Security in Dubai: request a cybersecurity consultation, an XFSA free trial or a SafeMind SAT or PRISM GRC proof of concept."),
    "faq/": (None, "Answers on vCISO, ISO 27001, SOC 2, CMMC, IT and OT assessments and the SafeMind SAT, PRISM GRC, XFSA and SCADA Simulator platforms from Xploit Security."),
    "services/": (None, "IT and OT cybersecurity services in Dubai, UAE: consulting, vCISO, penetration testing, ICS/SCADA security, compliance, audits and post-quantum readiness."),
    "services/cybersecurity-consulting/": (None, "Cybersecurity consulting in Dubai, UAE: security strategy, policies and governance, data privacy (GDPR, UAE and Saudi PDPL), cloud reviews and risk management."),
    "services/vciso/": (None, "Virtual CISO (vCISO) services in Dubai, UAE: fractional security leadership, board reporting and ownership of ISO 27001, SOC 2 and CMMC compliance."),
    "services/it-cybersecurity/": (None, "IT cybersecurity services from Dubai, UAE: web, mobile, IoT and API penetration testing, AWS, Azure and GCP security audits and vulnerability management."),
    "services/ot-industrial-cybersecurity/": (None, "OT and industrial cybersecurity for utilities and industry: ICS/SCADA assessments, OT pen testing, IEC 62443 and NCA OTCC readiness from Dubai, UAE."),
    "services/compliance-risk-management/": (None, "Compliance and risk management in the UAE and Near Middle East: ISO 27001, SOC 2, CMMC, PCI DSS, NCA ECC, SAMA, NESA, CBUAE, ADGM, VARA and DIFC."),
    "services/security-assessments-audits/": (None, "Cybersecurity assessments and audits in Dubai, UAE: gap assessments, ISO 27001 internal audits and IT, cloud and OT/ICS reviews tracked to closure."),
    "services/post-quantum-cryptography-assessment/": ("Post-Quantum Cryptography Assessment & PQC Readiness",
        "PQC gap assessment and readiness in Dubai, UAE: cryptographic discovery, quantum-risk scoring and a migration roadmap to NIST FIPS 203, 204 and 205."),
    "products/": (None, "Cybersecurity products from Dubai: SafeMind SAT awareness SaaS, PRISM GRC, XFSA firewall audits, the SCADA Simulator OT cyber range and free OT scenarios."),
    "products/safemind/": (None, "SafeMind SAT security awareness training SaaS: 100+ microlearning lessons, unlimited phishing simulations and tips in Microsoft Teams and Slack. Request a POC."),
    "products/prism-grc/": (None, "PRISM GRC: cybersecurity GRC software, SaaS or on-premises, with 40+ frameworks, risk registers, audits, evidence and client-controlled AI features."),
    "products/firewall-security-analyzer/": (None, "Xploit Firewall Security Analyzer (XFSA): desktop firewall configuration audits with CVE detection, risky-rule checks and NIST and PCI DSS scoring. Free trial."),
    "products/scada-simulator/": (None, "The Xploit SCADA Simulator: an OT cyber range with authentic PLCs and a miniature plant replica for OT security awareness training and attack testing."),
    "products/ot-attack-scenarios/": (None, "Free OT cybersecurity attack scenarios: ten browser-based ICS/SCADA incident simulations covering USB drops and PLC tampering, with a certification exam."),
}

# Descriptive anchor text for cards that link to a page (replaces a bare "Learn more").
LINK_LABELS = {
    "services/cybersecurity-consulting/": "Explore cybersecurity consulting",
    "services/vciso/": "Explore vCISO services",
    "services/it-cybersecurity/": "Explore IT security and pen testing",
    "services/ot-industrial-cybersecurity/": "Explore OT security services",
    "services/compliance-risk-management/": "Explore compliance services",
    "services/security-assessments-audits/": "Explore security assessments",
    "services/post-quantum-cryptography-assessment/": "Explore PQC readiness assessment",
    "products/safemind/": "See SafeMind SAT awareness training",
    "products/prism-grc/": "See PRISM GRC software",
    "products/firewall-security-analyzer/": "See the XFSA firewall analyzer",
    "products/scada-simulator/": "See the SCADA Simulator",
    "products/ot-attack-scenarios/": "Try the free OT attack scenarios",
    "about/": "About Xploit Security",
    "contact/": "Contact Xploit Security",
}
