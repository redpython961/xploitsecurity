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

# Approved on-page keyword plan and exact-length metadata.
META = {'': ('Cyber Security Services Dubai: IT & OT Security | Xploit Security',
      'Explore cyber security services in Dubai, from IT/OT consulting to vCISO, compliance and security platforms that strengthen '
      'resilience.'),
 'about/': ('Cybersecurity Company in Dubai: About Our Team | Xploit Security',
            'Meet a cybersecurity company in Dubai providing IT, OT consulting, compliance and software for enterprises and critical '
            'infrastructure.'),
 'faq/': ('Cyber Security Questions: Services & Products | Xploit Security',
          'Get answers to key cyber security questions about vCISO, IT and OT assessments, compliance, SafeMind SAT, PRISM GRC and XFSA '
          'platforms.'),
 'contact/': ('Cybersecurity Consultation & Demo Requests | Xploit Security',
              'Request a cybersecurity consultation with our team in Dubai, or arrange an XFSA free trial, SafeMind SAT or PRISM GRC proof '
              'of concept.'),
 'services/': ('Cyber Security Services UAE: IT & OT Consulting | Xploit Security',
               'Explore cyber security services in the UAE, with vCISO, penetration testing, industrial security, audits, compliance and '
               'PQC readiness.'),
 'services/cybersecurity-consulting/': ('Cybersecurity Consulting Services & Risk Advice | Xploit Security',
                                        'Cybersecurity consulting services cover strategy, governance, data privacy, cloud design reviews '
                                        'and risk management for organizations.'),
 'services/vciso/': ('vCISO Services: Fractional Security Leadership | Xploit Security',
                     'Get vCISO services for fractional security leadership, board reporting, governance and compliance with ISO 27001, '
                     'SOC 2 and CMMC rules.'),
 'services/it-cybersecurity/': ('IT Security Services: Pen Tests & Cloud Audits | Xploit Security',
                                'Explore IT security services covering web, mobile, IoT and API penetration testing, cloud security audits '
                                'and vulnerability management.'),
 'services/ot-industrial-cybersecurity/': ('OT Cybersecurity for Industrial & SCADA Systems | Xploit Security',
                                           'Protect industrial plants with OT cybersecurity, ICS and SCADA assessments, OT penetration '
                                           'testing and IEC 62443 or NCA OTCC readiness.'),
 'services/compliance-risk-management/': ('Cybersecurity Compliance Services & Risk Advice | Xploit Security',
                                          'Discover cybersecurity compliance services for ISO 27001, SOC 2, CMMC and PCI DSS, with risk '
                                          'management for UAE and Saudi requirements.'),
 'services/security-assessments-audits/': ('Cyber Security Audit & Risk Assessment Services | Xploit Security',
                                           'Plan a cyber security audit with gap assessments, internal audits and security reviews across '
                                           'IT, cloud and OT, all tracked to closure.'),
 'services/post-quantum-cryptography-assessment/': ('Quantum Safe Encryption: PQC Readiness Review | Xploit Security',
                                                    'Prepare for quantum safe encryption with cryptographic discovery, quantum risk '
                                                    'assessments and a migration roadmap for your IT systems.'),
 'products/': ('Cyber Security Products for IT & Industrial OT | Xploit Security',
               'Explore cyber security products for IT/OT, with SafeMind SAT, PRISM GRC, XFSA firewall auditing, SCADA Simulator and free '
               'OT scenarios.'),
 'products/safemind/': ('Security Awareness Training Software: SafeMind | Xploit Security',
                        'SafeMind SAT security awareness training software offers microlearning, phishing simulations and IT tips via '
                        'Microsoft Teams and Slack.'),
 'products/prism-grc/': ('PRISM GRC Software for Governance & Compliance | Xploit Security',
                         'PRISM GRC software unifies risk, compliance, audits and evidence for 40+ frameworks, with opt-in AI and SaaS or '
                         'on-premises deployment.'),
 'products/firewall-security-analyzer/': ('Firewall Audit Software: XFSA Security Analyzer | Xploit Security',
                                          'XFSA firewall audit software checks configs for vulnerable firmware, risky rules, hardening '
                                          'gaps and compliance on your infrastructure.'),
 'products/ot-attack-scenarios/': ('OT Incident Response: Free Security Scenarios | Xploit Security',
                                   'Practice OT incident response with ten free ICS and SCADA attack scenarios. Make decisions, learn from '
                                   'outcomes and earn a certificate.'),
 'products/scada-simulator/': ('SCADA Software & Simulator for OT Training | Xploit Security',
                               'Test defenses and train staff with SCADA software simulation, authentic PLCs and a miniature plant replica '
                               'tailored to your operations.')}

KEYWORDS = {'': ['cyber security services dubai',
      'IT and OT cybersecurity consulting',
      'cybersecurity consulting Dubai',
      'enterprise and industrial cybersecurity'],
 'about/': ['cybersecurity company in dubai',
            'Dubai cybersecurity company',
            'IT and OT security company',
            'cybersecurity specialists in UAE'],
 'faq/': ['cyber security questions', 'cybersecurity faq', 'Xploit Security FAQs', 'cybersecurity services FAQs'],
 'contact/': ['cybersecurity consultation',
              'contact Xploit Security',
              'request a cybersecurity consultation',
              'contact cybersecurity consultants'],
 'services/': ['cyber security services uae',
               'enterprise cybersecurity services',
               'IT and OT security services',
               'cybersecurity service provider'],
 'services/cybersecurity-consulting/': ['cybersecurity consulting services',
                                        'cybersecurity advisory services',
                                        'security program consulting',
                                        'cyber risk advisory'],
 'services/vciso/': ['vciso services', 'virtual CISO services', 'fractional CISO services', 'outsourced cybersecurity leadership'],
 'services/it-cybersecurity/': ['it security services', 'IT cybersecurity services', 'enterprise IT security', 'cloud security assessment'],
 'services/ot-industrial-cybersecurity/': ['ot cybersecurity',
                                           'industrial cybersecurity services',
                                           'OT cybersecurity services',
                                           'ICS SCADA security'],
 'services/compliance-risk-management/': ['cybersecurity compliance services',
                                          'ISO 27001 consulting',
                                          'SOC 2 compliance consulting',
                                          'CMMC compliance consulting'],
 'services/security-assessments-audits/': ['cyber security audit',
                                           'cybersecurity risk assessment',
                                           'cybersecurity audit services',
                                           'information security audits'],
 'services/post-quantum-cryptography-assessment/': ['quantum safe encryption',
                                                    'post-quantum cryptography assessment',
                                                    'PQC readiness assessment',
                                                    'quantum readiness assessment'],
 'products/': ['cyber security products',
               'cybersecurity software solutions',
               'enterprise cybersecurity platforms',
               'IT and OT security software'],
 'products/safemind/': ['security awareness training software',
                        'phishing simulation software',
                        'employee cybersecurity awareness software',
                        'security awareness platform'],
 'products/prism-grc/': ['grc software', 'GRC platform', 'governance risk and compliance software', 'on-premises GRC software'],
 'products/firewall-security-analyzer/': ['firewall audit software',
                                          'firewall security analyzer',
                                          'firewall configuration audit tool',
                                          'firewall rule analysis'],
 'products/ot-attack-scenarios/': ['ot incident response',
                                   'OT cybersecurity attack scenarios',
                                   'interactive OT incident scenarios',
                                   'OT incident response simulations'],
 'products/scada-simulator/': ['scada software', 'SCADA simulator', 'industrial cyber range', 'OT cyber range simulator']}

LEADS = {'': 'From cyber security services in Dubai and enterprise regulatory compliance to industrial OT security and intelligent SaaS platforms, Xploit Security '
     'helps organizations identify risks, strengthen defenses, and build cyber resilience.',
 'about/': 'As a cybersecurity company in Dubai, we deliver IT and OT security services that protect critical infrastructure, enterprise applications and '
           'government organizations, and build the platforms that keep those programs running.',
 'faq/': "Find answers to common cyber security questions about Xploit Security, our services and our products. Can't find what you're looking for? Contact "
         'us.',
 'contact/': 'Request a cybersecurity consultation with our team, an XFSA free trial, or a SafeMind SAT or PRISM GRC proof of concept. Our team replies from '
             'hello@xploit-security.com, usually within one business day.',
 'services/': 'We deliver proactive, trusted cyber security services in the UAE that protect critical infrastructure, enterprise applications and government '
              'organizations, designed to strengthen digital resilience and compliance in an evolving threat landscape.',
 'services/cybersecurity-consulting/': 'Independent, practitioner-led cybersecurity consulting services for enterprises, critical infrastructure and '
                                       'government organizations: from security strategy and governance to data privacy and awareness.',
 'services/vciso/': 'Our vCISO services provide fractional, senior security leadership for startups, scale-ups and enterprises that need a credible security '
                    'program now, without waiting for a full-time hire.',
 'services/it-cybersecurity/': 'IT security services including penetration testing, cloud security audits and vulnerability management for the applications, '
                               'infrastructure and cloud platforms your business runs on.',
 'services/ot-industrial-cybersecurity/': 'OT cybersecurity for power, water, oil and gas, manufacturing and smart-city operators, including ICS and SCADA '
                                          'security aligned with IEC 62443 and NCA OTCC and built around safety and uptime.',
 'services/compliance-risk-management/': 'Cybersecurity compliance services for ISO 27001, SOC 2, CMMC and PCI DSS implementation and certification readiness, '
                                         'plus deep experience with Saudi and UAE regulators, backed by practical risk management.',
 'services/security-assessments-audits/': 'Plan a cyber security audit with gap assessments, internal audits and security reviews across IT, cloud and OT, '
                                          'delivered by certified auditors with findings tracked through to closure.',
 'services/post-quantum-cryptography-assessment/': 'A gap assessment and readiness review for quantum-safe encryption that maps your cryptography, flags '
                                                   'quantum-vulnerable algorithms and delivers a prioritized migration roadmap.',
 'products/': 'Cyber security products, including commercial SaaS and practical industrial cybersecurity solutions, built by the same practitioners who '
              'deliver our services.',
 'products/safemind/': 'Build real defensive reflexes across your workforce with security awareness training software combining microlearning, realistic '
                       'phishing simulations and tips delivered in Microsoft Teams and Slack.',
 'products/prism-grc/': 'GRC software for a smarter, simpler way to manage cybersecurity governance, risk, compliance and security frameworks from one '
                        'centralized platform, with optional AI features that your organization controls. Available as SaaS or deployed on-premises.',
 'products/firewall-security-analyzer/': 'Automated, evidence-based firewall audit software in a desktop application that runs on your own infrastructure, so '
                                         'your configurations never leave your control. XFSA finds vulnerable firmware, risky rules and hardening gaps, scores '
                                         'compliance, and tells you exactly how to fix each issue.',
 'products/ot-attack-scenarios/': 'A free OT cybersecurity awareness and attack-scenario platform for practicing OT incident response. Work through ten '
                                  'immersive OT/ICS incidents drawn from real attack patterns, make the calls, see the consequences, and earn your '
                                  'certificate.',
 'products/scada-simulator/': 'Train your team and test your defenses on a tailor-made OT cyber range with SCADA software simulation, authentic PLCs and a '
                              'miniature replica of your plant.'}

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

# Descriptions of reviewed local image assets (decorative tracking pixels excluded).
IMAGE_ALT = {'grc-approval-workflows': 'PRISM GRC workflows and approvals dashboard with workflow cards and approval status',
 'grc-asset-inventory': 'PRISM GRC asset inventory table with IT and OT asset types, owners, criticality and status',
 'grc-bia': 'PRISM GRC business impact analysis showing an impact matrix by time and business function',
 'grc-checklist-focus': 'PRISM GRC checklist focus view showing assessment progress and a physical access control question',
 'grc-checklist-studio': 'PRISM GRC checklist studio showing checklist statistics and template cards',
 'grc-compliance-assessments': 'PRISM GRC compliance assessment workspace with ISO 27001 progress and control results',
 'grc-dashboard': 'PRISM GRC CISO dashboard with posture index, compliance progress, risk levels and a heatmap',
 'grc-data-privacy': 'PRISM GRC privacy overview with processing activity tables, status indicators and a ring chart',
 'grc-findings': 'PRISM GRC findings register with severity, assignment, due date and remediation status',
 'grc-framework-library': 'PRISM GRC framework library with searchable compliance framework cards and controls',
 'grc-my-work': 'PRISM GRC My Work dashboard with assigned tasks, upcoming work and status indicators',
 'grc-reports': 'PRISM GRC reports screen with report templates, saved reports and export controls',
 'grc-risk-heatmap': 'PRISM GRC risk heatmap plotting likelihood and impact alongside top risks',
 'grc-risk-scoring': 'PRISM GRC risk assessment screen with likelihood-impact matrix and risk scoring controls',
 'grc-sso': 'PRISM GRC integrations and security screen with identity and single sign-on provider cards',
 'grc-task-board': 'PRISM GRC Kanban task board showing remediation tasks grouped by workflow status',
 'grc-third-party': 'PRISM GRC third-party register with supplier names, risk ratings and status',
 'safemind-admin-overview': 'SafeMind SAT learning path overview with training status and result ring charts',
 'safemind-learner-dashboard': 'SafeMind SAT learner dashboard with course cards, progress and phishing results',
 'safemind-slack': 'SafeMind SAT Slack channel illustration with passphrase and QR code phishing tips',
 'safemind-teams': 'SafeMind SAT Microsoft Teams chat illustration with a lookalike domain security tip',
 'scada-cabinet': 'Line drawing of the SCADA Simulator cabinet holding a miniature industrial plant model',
 'scada-config-transfer': 'SCADA Simulator diagram showing configuration transfer from production to simulation systems',
 'scada-network-traffic': 'SCADA Simulator diagram of network traffic paths between two systems',
 'scada-plc-level0': 'SCADA Simulator schematic linking a PLC rack to Level 0 devices on a miniature plant',
 'scada-server-rack': 'Line drawing of the SCADA Simulator server rack with stacked equipment',
 'scada-workstations': 'SCADA Simulator workstation illustrations showing a process diagram, controls and trend chart',
 'xfsa-compliance-status': 'XFSA firewall report compliance status chart and table of failed controls by standard',
 'xfsa-executive-summary': 'XFSA firewall assessment executive summary with overall score, findings by severity and key weaknesses',
 'xfsa-finding-detail': 'XFSA firewall assessment finding detail with configuration evidence, risk, impact and remediation',
 'xfsa-findings-table': 'XFSA detailed firewall findings table showing severity, score, control mapping and CVE information',
 'xfsa-firewall-info': 'XFSA firewall information report showing configuration and parser coverage details',
 'xfsa-report-cover': 'XFSA firewall security assessment report cover with overall risk score',
 'xploit-mark': 'Xploit Security red and white X logo'}
