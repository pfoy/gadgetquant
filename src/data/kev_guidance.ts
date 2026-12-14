// Reviewed links only. Keep the product check in case CISA revises a label.
type Review = { vendor:string, product:string, url:string, checked:string, advice?:string };
export const guidance: Record<string, Review> = {
  'CVE-2026-140097': {
    vendor:'Vite', product:'Vite',
    url:'https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7', checked:'2026-12-14',
    advice:'Check the patched version for the Vite branch your project uses.',
  },
  'CVE-2026-0342': {
    vendor:'Palo Alto Networks', product:'PAN-OS',
    url:'https://security.paloaltonetworks.com/CVE-2026-0342', checked:'2026-12-14',
    advice:'Ask the network administrator to compare the installed PAN-OS release with the advisory table.',
  },
  'CVE-2026-23871': {
    vendor:'Meta Platforms', product:'WhatsApp',
    url:'https://www.whatsapp.com/security/advisories/2026', checked:'2026-12-14',
    advice:'WhatsApp lists WhatsApp and WhatsApp Business for Android before 2.26.17.4. Check the app edition and version separately from the Android version.',
  },
  'CVE-2026-144435': {
    vendor:'F5', product:'AI Guardrails and Red Team',
    url:'https://my.f5.com/manage/s/article/K000163962', checked:'2026-12-14',
  },
  'CVE-2026-87887': {
    vendor:'Acronis', product:'Acronis Backup',
    url:'https://security-advisory.acronis.com/advisories/SEC-12645', checked:'2026-12-14',
  },
  'CVE-2026-125160': {
    vendor:'TYPO3', product:'TYPO3 CMS',
    url:'https://news.typo3.com/security/advisory/typo3-core-sa-2026-029', checked:'2026-12-14',
    advice:'Compare your TYPO3 branch with the corresponding maintenance release in the solution table.',
  },
};
