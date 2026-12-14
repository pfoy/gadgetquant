export interface SecurityVendorMeta {
  slug: string;
  kevVendor: string;
  displayName: string;
  shortDesc: string;
  advisoryUrl: string;
  advisoryLabel: string;
  patchCadence: string;
  primarySurfaces: string[];
  remediationSteps: string[];
  relatedCompanySlug?: string;
}

export const SECURITY_VENDORS: SecurityVendorMeta[] = [
  {
    slug: 'apple',
    kevVendor: 'Apple',
    displayName: 'Apple',
    shortDesc: 'Live CISA Known Exploited Vulnerabilities (KEV) across iOS, iPadOS, macOS, Safari WebKit, and Apple Silicon.',
    advisoryUrl: 'https://support.apple.com/en-us/100100',
    advisoryLabel: 'Apple Security Releases Portal',
    patchCadence: 'Out-of-band emergency zero-day patches plus Rapid Security Responses (RSR) alongside point OS releases.',
    primarySurfaces: ['WebKit browser engine', 'iOS & macOS Kernel / XNU', 'CoreMedia & ImageIO parsers', 'Safari & Sandbox escapes'],
    remediationSteps: [
      'Enable Automatic Security Responses and System Files under Settings > General > Software Update on iOS, iPadOS, and macOS.',
      'Verify Safari and WebKit builds immediately after emergency Apple zero-day advisories, as WebKit is the primary vector for drive-by mobile exploits.',
      'Enable Lockdown Mode on high-risk executive or journalist iPhones and Macs to disable JIT JavaScript compilation and risky attachment previews.',
      'For managed Apple devices, compare the installed build with Apple security releases and check the applicable organizational deadline.',
    ],
    relatedCompanySlug: 'aapl',
  },
  {
    slug: 'microsoft',
    kevVendor: 'Microsoft',
    displayName: 'Microsoft',
    shortDesc: 'Live CISA Known Exploited Vulnerabilities (KEV) across Windows, Exchange Server, Office, SharePoint, IIS, and Azure.',
    advisoryUrl: 'https://msrc.microsoft.com/update-guide',
    advisoryLabel: 'Microsoft Security Update Guide (MSRC)',
    patchCadence: 'Monthly Patch Tuesday (second Tuesday of each month at 10:00 AM PT) plus occasional out-of-band emergency fixes.',
    primarySurfaces: ['Windows Kernel & Win32k privilege escalation', 'Microsoft Office & SmartScreen bypasses', 'Exchange, SharePoint & IIS servers', 'Active Directory & NTLM authentication'],
    remediationSteps: [
      'Prioritize CISA KEV-listed Windows and Exchange CVEs ahead of routine Patch Tuesday queues, especially ransomware-linked privilege escalation bugs.',
      'Enforce Attack Surface Reduction (ASR) rules and Microsoft Defender Exploit Guard on Windows 11 endpoints to block Office macro and script execution.',
      'Restrict internet exposure of RDP, SMB, IIS admin interfaces, and Exchange OWA behind MFA and VPN or zero-trust access gateways.',
      'Track Windows Update for Business or WSUS compliance rings against applicable federal remediation deadlines.',
    ],
  },
  {
    slug: 'google',
    kevVendor: 'Google',
    displayName: 'Google',
    shortDesc: 'Live CISA Known Exploited Vulnerabilities (KEV) across Chrome, Chromium V8, Android OS, and Pixel firmware.',
    advisoryUrl: 'https://chromereleases.googleblog.com/',
    advisoryLabel: 'Chrome Releases & Android Security Bulletins',
    patchCadence: 'Weekly Chrome security updates, emergency V8 zero-day hotfixes, and monthly Android/Pixel security patch levels.',
    primarySurfaces: ['Chromium V8 JavaScript engine', 'Blink & Skia rendering libraries', 'Android Kernel & Binder IPC', 'Pixel baseband & GPU drivers'],
    remediationSteps: [
      'Restart Chrome, Edge, Brave, and other Chromium-based browsers immediately when the Update indicator appears; downloaded patches do not activate until relaunch.',
      'Confirm Android devices run the current monthly Security Patch Level (Settings > Security & privacy > System & updates), paying close attention to Pixel-specific firmware fixes.',
      'Disable unnecessary browser extensions and enforce Chrome Enterprise automatic relaunch deadlines on managed workstations.',
      'Monitor Chromium V8 type-confusion and use-after-free CVEs, which account for the majority of Google entries in the CISA KEV catalog.',
    ],
  },
  {
    slug: 'cisco',
    kevVendor: 'Cisco',
    displayName: 'Cisco',
    shortDesc: 'Live CISA Known Exploited Vulnerabilities (KEV) across Cisco IOS XE, ASA, FTD, NX-OS, and enterprise network appliances.',
    advisoryUrl: 'https://sec.cloudapps.cisco.com/security/center/publicationListing.x',
    advisoryLabel: 'Cisco Security Advisories (PSIRT)',
    patchCadence: 'Semiannual IOS/IOS XE bundled advisories (March and September) plus immediate out-of-band PSIRT alerts for active exploits.',
    primarySurfaces: ['IOS XE Web UI & HTTP/HTTPS servers', 'ASA & Firepower Threat Defense (FTD) VPNs', 'IOS XR & NX-OS routing stacks', 'Unified Communications & Identity Services Engine'],
    remediationSteps: [
      'Disable the Cisco IOS XE HTTP/HTTPS Web UI on all internet-facing interfaces unless strictly isolated inside an out-of-band management VLAN.',
      'Audit ASA and FTD VPN gateways for unauthorized local accounts, modified WebVPN configs, or anomalous crash dumps after PSIRT zero-day notices.',
      'Subscribe to Cisco PSIRT OpenVuln feeds and map fixed software trains before CISA federal remediation deadlines.',
      'Segment network management planes with strict ACLs and hardware MFA for administrative SSH and TACACS+ sessions.',
    ],
  },
  {
    slug: 'fortinet',
    kevVendor: 'Fortinet',
    displayName: 'Fortinet',
    shortDesc: 'Live CISA Known Exploited Vulnerabilities (KEV) across FortiOS, FortiGate firewalls, FortiProxy, FortiManager, and FortiAnalyzer.',
    advisoryUrl: 'https://www.fortiguard.com/psirt',
    advisoryLabel: 'FortiGuard PSIRT Advisories',
    patchCadence: 'Monthly FortiGuard PSIRT patch releases (second Tuesday) plus urgent advisories for edge firewall zero-days.',
    primarySurfaces: ['FortiOS SSL-VPN portals', 'FortiManager & FortiAnalyzer management APIs', 'FortiProxy & FortiWeb gateways', 'FortiClient EMS servers'],
    remediationSteps: [
      'Remove FortiGate administrative HTTP/HTTPS and SSH interfaces from public WAN zones; restrict management strictly to dedicated internal or jump-host subnets.',
      'Migrate away from legacy FortiOS SSL-VPN toward IPsec IKEv2 with SAML MFA where feasible, as SSL-VPN endpoints are heavily targeted by ransomware groups.',
      'Apply FortiOS, FortiManager, and FortiAnalyzer firmware upgrades within 24 to 72 hours of CISA KEV listing, and rotate VPN/admin credentials afterward.',
      'Enable automated FortiOS firmware upgrade checks and forward syslog telemetry to an external SIEM to detect post-exploitation persistence.',
    ],
  },
  {
    slug: 'adobe',
    kevVendor: 'Adobe',
    displayName: 'Adobe',
    shortDesc: 'Live CISA Known Exploited Vulnerabilities (KEV) across Adobe ColdFusion, Acrobat, Reader, Commerce (Magento), and Experience Manager.',
    advisoryUrl: 'https://helpx.adobe.com/security.html',
    advisoryLabel: 'Adobe Security Bulletins (PSIRT)',
    patchCadence: 'Monthly Patch Tuesday security bulletins aligned with Microsoft plus out-of-band hotfixes for active ColdFusion and Acrobat exploits.',
    primarySurfaces: ['ColdFusion web application servers', 'Acrobat & Reader PDF parsers', 'Adobe Commerce / Magento e-commerce stacks', 'Legacy Flash Player runtime'],
    remediationSteps: [
      'Enable Protected View and Enhanced Security in Adobe Acrobat and Reader across all corporate endpoints to sandbox untrusted PDF scripts.',
      'Lock down Adobe ColdFusion Administrator endpoints behind internal VPNs or allowlisted IPs and apply cumulative hotfixes immediately upon release.',
      'Audit Adobe Commerce (Magento) deployments for unauthorized admin accounts and injected checkout skimmers after any unauthenticated RCE advisory.',
      'Remove legacy Flash Player remnants from older enterprise workstations and kiosk images.',
    ],
  },
  {
    slug: 'oracle',
    kevVendor: 'Oracle',
    displayName: 'Oracle',
    shortDesc: 'Live CISA Known Exploited Vulnerabilities (KEV) across Oracle WebLogic Server, Java SE, Fusion Middleware, E-Business Suite, and Solaris.',
    advisoryUrl: 'https://www.oracle.com/security-alerts/',
    advisoryLabel: 'Oracle Critical Patch Updates (CPU)',
    patchCadence: 'Quarterly Critical Patch Updates (January, April, July, October) plus rare Security Alerts for severe zero-day exploitation.',
    primarySurfaces: ['Oracle WebLogic Server T3/IIOP deserialization', 'Java SE runtime & JDK libraries', 'Fusion Middleware & Identity Manager', 'Oracle E-Business Suite & Agile PLM'],
    remediationSteps: [
      'Block external access to Oracle WebLogic T3, T3S, IIOP, and admin console ports (7001/7002) at perimeter firewalls.',
      'Inventory all embedded Java SE / JRE runtimes across internal applications and migrate to actively supported LTS releases patched on each quarterly CPU.',
      'Apply Oracle Security Alerts out-of-band ahead of quarterly patch windows whenever a CVE appears in the CISA KEV catalog.',
      'Enable WebLogic connection filters and monitor application server logs for unexpected JNDI or deserialization payloads.',
    ],
  },
  {
    slug: 'apache',
    kevVendor: 'Apache',
    displayName: 'Apache',
    shortDesc: 'Live CISA Known Exploited Vulnerabilities (KEV) across Apache Struts, Tomcat, HTTP Server, Log4j, OFBiz, and ActiveMQ.',
    advisoryUrl: 'https://www.apache.org/security/',
    advisoryLabel: 'Apache Software Foundation Security Advisories',
    patchCadence: 'Continuous project-level security releases published independently by each Apache PMC with CVE announcements on oss-security.',
    primarySurfaces: ['Apache Struts & OFBiz Java frameworks', 'Apache Tomcat & HTTP Server (httpd)', 'Apache ActiveMQ & Superset', 'Log4j & Commons Text libraries'],
    remediationSteps: [
      'Maintain a live Software Bill of Materials (SBOM) so transitive Java libraries such as Log4j, Struts, and Commons can be located within minutes of a KEV alert.',
      'Disable unused Apache HTTP Server modules, restrict server-status endpoints, and avoid exposing Tomcat Manager interfaces to the internet.',
      'Pin Apache Tomcat, ActiveMQ, and OFBiz container images to patched minor versions and automate rebuilds in CI/CD pipelines.',
      'Deploy WAF virtual patching rules as a short-term stopgap only while rolling out permanent upstream Apache upgrades.',
    ],
  },
  {
    slug: 'ivanti',
    kevVendor: 'Ivanti',
    displayName: 'Ivanti',
    shortDesc: 'Live CISA Known Exploited Vulnerabilities (KEV) across Ivanti Connect Secure (Pulse), Endpoint Manager Mobile (EPMM), Policy Secure, and Sentry.',
    advisoryUrl: 'https://www.ivanti.com/security',
    advisoryLabel: 'Ivanti Security Advisories & Trust Center',
    patchCadence: 'Monthly security updates plus frequent emergency XML mitigations and appliance patches for internet-facing VPN and MDM gateways.',
    primarySurfaces: ['Ivanti Connect Secure (ICS) SSL-VPN', 'Endpoint Manager Mobile (EPMM / MobileIron)', 'Ivanti Policy Secure & Neurons for ZTA', 'Ivanti Cloud Services Appliance (CSA)'],
    remediationSteps: [
      'Run the Ivanti external Integrity Checker Tool (ICT) before and after patching Connect Secure appliances to detect webshells or modified system files.',
      'When CISA issues an Emergency Directive for Ivanti gateways, factory-reset affected appliances before importing clean configurations and rotating all domain and local secrets.',
      'Revoke and reissue Kerberos TGTs, API tokens, and LDAP service account passwords whenever an edge VPN appliance is exposed to an unpatched auth bypass.',
      'Place EPMM and CSA management interfaces behind strict IP allowlists and continuous SIEM log forwarding.',
    ],
  },
  {
    slug: 'linux',
    kevVendor: 'Linux',
    displayName: 'Linux',
    shortDesc: 'Live CISA Known Exploited Vulnerabilities (KEV) in the Linux Kernel affecting servers, containers, Android devices, routers, and embedded hardware.',
    advisoryUrl: 'https://www.kernel.org/category/releases.html',
    advisoryLabel: 'Linux Kernel Releases & Distro Security Trackers',
    patchCadence: 'Continuous upstream stable/LTS point releases backported daily by Ubuntu, Red Hat (RHEL), Debian, SUSE, and Android kernel teams.',
    primarySurfaces: ['eBPF & cBPF verifier / reuseport subsystems', 'Netfilter (nf_tables) & io_uring', 'OverlayFS & local privilege escalation (LPE)', 'Memory management & use-after-free race conditions'],
    remediationSteps: [
      'Enable unattended security upgrades or live kernel patching (Canonical Livepatch, Red Hat kpatch, KernelCare) on production Linux hosts.',
      'Restrict unprivileged user namespaces and unprivileged eBPF (kernel.unprivileged_bpf_disabled=1) on multi-tenant servers and container nodes.',
      'Enforce seccomp-bpf profiles (such as Docker/Kubernetes default profiles) to block risky syscalls like io_uring inside untrusted containers.',
      'Reboot hosts or apply live patches before CISA KEV due dates, as most Linux KEV entries are actively used for local privilege escalation and container escapes.',
    ],
  },
];

export function getSecurityVendorBySlug(slug: string): SecurityVendorMeta | undefined {
  return SECURITY_VENDORS.find((v) => v.slug === slug);
}

export function getSecurityVendorByKevName(kevVendor: string): SecurityVendorMeta | undefined {
  return SECURITY_VENDORS.find((v) => v.kevVendor === kevVendor);
}
