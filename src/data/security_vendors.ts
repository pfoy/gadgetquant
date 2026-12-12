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
      'Audit managed Apple fleets via MDM declarative device management to enforce CISA KEV federal due dates within 72 hours.',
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
      'Track Windows Update for Business or WSUS compliance rings against CISA BOD 22-01 due dates.',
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
];

export function getSecurityVendorBySlug(slug: string): SecurityVendorMeta | undefined {
  return SECURITY_VENDORS.find((v) => v.slug === slug);
}

export function getSecurityVendorByKevName(kevVendor: string): SecurityVendorMeta | undefined {
  return SECURITY_VENDORS.find((v) => v.kevVendor === kevVendor);
}
