export type GlossaryCategory =
  | 'Display Tech'
  | 'Power & Batteries'
  | 'Connectivity & I/O'
  | 'Silicon & Memory'
  | 'Storage'
  | 'Security';

export interface GlossaryTerm {
  slug: string;
  term: string;
  shortName: string;
  category: GlossaryCategory;
  summary: string;
  keySpecs: { label: string; value: string }[];
  explanation: string[];
  comparisonTable?: {
    headers: string[];
    rows: string[][];
  };
  buyingTips: string[];
  relatedTermSlugs: string[];
  relatedCalcSlugs?: string[];
  relatedGuideSlugs?: string[];
}

export const GLOSSARY_CATEGORIES: GlossaryCategory[] = [
  'Display Tech',
  'Power & Batteries',
  'Connectivity & I/O',
  'Silicon & Memory',
  'Storage',
  'Security',
];

export const GLOSSARY_TERMS: GlossaryTerm[] = [
  {
    slug: 'oled-vs-mini-led',
    term: 'OLED vs. Mini-LED',
    shortName: 'OLED vs. Mini-LED',
    category: 'Display Tech',
    summary:
      'OLED uses self-emissive organic pixels for infinite contrast and near-instant response times, while Mini-LED pairs an LCD panel with thousands of tiny local-dimming LEDs for higher full-screen SDR/HDR brightness and zero burn-in.',
    keySpecs: [
      { label: 'OLED Contrast', value: 'Infinite (0.000 nit black)' },
      { label: 'Mini-LED Peak HDR', value: '1,500 to 4,000+ nits' },
      { label: 'OLED Pixel Response', value: '0.03 to 0.2 ms GtG' },
      { label: 'Burn-In Risk', value: 'Low-Moderate (OLED) / None (Mini-LED)' },
    ],
    explanation: [
      'Organic Light-Emitting Diode (OLED) panels illuminate each individual subpixel independently, allowing dark scenes to shut pixels completely off for true zero-nit blacks and zero blooming around bright UI elements or subtitles. Tandem OLED and QD-OLED stacks have pushed 10% window HDR highlights above 1,000 to 1,600 nits, though Automatic Brightness Limiter (ABL) circuits still throttle full-screen white luminance to manage heat and organic emitter wear.',
      'Mini-LED is an LCD architecture (typically IPS or VA) backlit by 500 to 5,000+ microscopic LEDs grouped into local dimming zones. Because Mini-LED uses inorganic gallium-nitride LEDs, it sustains much higher full-screen brightness in sunlit rooms and eliminates permanent static-element burn-in, at the trade-off of occasional haloing (blooming) when bright objects sit on a dark background.',
    ],
    comparisonTable: {
      headers: ['Metric', 'OLED / Tandem OLED / QD-OLED', 'Mini-LED LCD'],
      rows: [
        ['Light Emission', 'Per-pixel self-emissive (millions of zones)', 'Backlit LCD (500 to 5,000+ dimming zones)'],
        ['Native Contrast Ratio', 'Infinite (true 0 nit black)', '1,000:1 to 6,000:1 native; high with local dimming'],
        ['Full-Screen Brightness', '250 to 1,000 nits (Tandem OLED highest)', '600 to 1,600+ nits sustained'],
        ['Motion Response (GtG)', '0.03 to 0.2 ms (virtually zero ghosting)', '2 to 6 ms (panel-dependent overdrive)'],
        ['Static UI Burn-In Risk', 'Present over multi-year static desktop use', 'Effectively zero'],
      ],
    },
    buyingTips: [
      'Choose OLED or QD-OLED for dark-room cinema, competitive gaming (sub-millisecond motion clarity), and flagship smartphones.',
      'Choose Mini-LED for bright living rooms, daytime productivity with static spreadsheets/taskbars, or HDR mastering workflows requiring 1,000+ nit sustained full-screen luminance.',
      'Check subpixel layout on desktop OLED monitors (RWBG vs. triangular QD-OLED) if crisp text clarity at 100% Windows scaling is a priority.',
    ],
    relatedTermSlugs: ['pwm-dimming', 'ltpo-120hz'],
    relatedCalcSlugs: ['display-ppi'],
    relatedGuideSlugs: ['display-ppi-retina-viewing-distance-and-scaling-guide'],
  },
  {
    slug: 'pwm-dimming',
    term: 'PWM Dimming (Pulse-Width Modulation)',
    shortName: 'PWM Dimming',
    category: 'Display Tech',
    summary:
      'Pulse-Width Modulation (PWM) controls screen brightness by rapidly cycling the display on and off; low PWM frequencies (120 Hz to 480 Hz) can trigger eye strain or headaches in flicker-sensitive users.',
    keySpecs: [
      { label: 'Low-Frequency OLED PWM', value: '240 Hz to 480 Hz' },
      { label: 'High-Frequency OLED PWM', value: '1,920 Hz to 4,320 Hz' },
      { label: 'IEEE 1789 Low-Risk Band', value: '> 1,250 Hz (at high modulation)' },
      { label: 'Alternative Method', value: 'DC Dimming (voltage scaling)' },
    ],
    explanation: [
      'OLED panels struggle to maintain accurate color balance at very low electrical currents, so most smartphone and laptop manufacturers lower screen brightness by switching pixels on and off hundreds or thousands of times per second. The ratio of on-time to off-time (duty cycle) determines perceived luminance.',
      'Although the flicker is faster than conscious visual fusion, the human retina and visual cortex still process high-modulation-depth flicker below ~1,250 Hz. Modern flagship Android phones increasingly adopt 1,920 Hz to 4,320 Hz PWM or hybrid DC-like dimming above 30% brightness to reduce eye fatigue, whereas some 240 Hz to 480 Hz panels remain noticeable to sensitive viewers.',
    ],
    buyingTips: [
      'If you experience headaches or eye fatigue from OLED phones or laptops, look for panels rated at 1,920 Hz+ PWM or true DC-dimmed LCDs.',
      'Keep OLED brightness above the DC-to-PWM crossover threshold (often 30% to 50%) when reading in dim rooms, or use a software dark-mode filter sparingly.',
      'Check both PWM frequency (Hz) and modulation depth (%), because shallow brightness dips at 240 Hz are far less fatiguing than full 100% black-frame strobes.',
    ],
    relatedTermSlugs: ['oled-vs-mini-led', 'ltpo-120hz'],
    relatedCalcSlugs: ['display-ppi'],
    relatedGuideSlugs: ['display-ppi-retina-viewing-distance-and-scaling-guide'],
  },
  {
    slug: 'ltpo-120hz',
    term: 'LTPO 120Hz (Low-Temperature Polycrystalline Oxide)',
    shortName: 'LTPO 120Hz',
    category: 'Display Tech',
    summary:
      'LTPO is an OLED backplane transistor technology that dynamically scales refresh rates from 120 Hz down to 1 Hz, cutting display power draw by 15% to 25% during static reading and Always-On Display modes.',
    keySpecs: [
      { label: 'Refresh Rate Range', value: '1 Hz to 120 Hz (up to 144 Hz)' },
      { label: 'Typical Power Savings', value: '15% to 25% vs. LTPS 120Hz' },
      { label: 'Always-On Display Rate', value: '1 Hz low-leakage hold' },
      { label: 'Backplane Architecture', value: 'Hybrid LTPS + IGZO oxide TFT' },
    ],
    explanation: [
      'Traditional LTPS (Low-Temperature Polycrystalline Silicon) OLED backplanes leak charge too quickly to hold an image below 30 Hz or 60 Hz without visible flicker. LTPO combines fast LTPS driving transistors with ultra-low-leakage IGZO oxide switching transistors on the same substrate.',
      'Because the oxide transistors hold pixel voltage steadily for a full second, an LTPO smartphone or smartwatch can drop to 1 Hz while displaying a static web page, e-book, or Always-On clock, then ramp instantaneously to 120 Hz the moment a finger touches the glass for smooth scrolling.',
    ],
    buyingTips: [
      'Prefer LTPO over fixed-step LTPS 120Hz panels on smartphones and smartwatches if battery endurance and Always-On Display efficiency matter.',
      'Verify whether a device supports true 1 Hz scaling across general reading apps or restricts 1 Hz exclusively to the lock-screen Always-On Display.',
      'Note that minimum refresh rate often locks to 60 Hz or 120 Hz at very low screen brightness to keep gamma and color shifts invisible.',
    ],
    relatedTermSlugs: ['oled-vs-mini-led', 'pwm-dimming', 'silicon-carbon-battery'],
    relatedCalcSlugs: ['display-ppi', 'battery-charge-time'],
  },
  {
    slug: 'usb4-vs-thunderbolt-5',
    term: 'USB4 vs. Thunderbolt 5',
    shortName: 'USB4 vs. TB5',
    category: 'Connectivity & I/O',
    summary:
      'USB4 (v1 40 Gbps, v2 80 Gbps) is an open USB-IF specification with optional features, whereas Thunderbolt 5 mandates 80 Gbps bidirectional bandwidth, 120 Gbps asymmetric display Boost, PCIe Gen 4 tunneling, and up to 240 W charging.',
    keySpecs: [
      { label: 'USB4 v1 Bandwidth', value: '20 Gbps or 40 Gbps' },
      { label: 'Thunderbolt 5 Symmetric', value: '80 Gbps bidirectional' },
      { label: 'Thunderbolt 5 Boost', value: '120 Gbps TX / 40 Gbps RX' },
      { label: 'TB5 Minimum PCIe', value: '64 Gbps (PCIe Gen 4 x4)' },
    ],
    explanation: [
      'USB4 v2.0 and Thunderbolt 5 share the same underlying PAM3 (Pulse Amplitude Modulation 3-level) physical signaling over USB-C cables, doubling the raw lane speed of 40 Gbps USB4 v1 / Thunderbolt 4 to 80 Gbps bidirectional. Thunderbolt 5 also introduces Bandwidth Boost, reallocating three of the four high-speed lanes to transmit 120 Gbps toward multi-monitor setups (such as dual 6K or triple 4K 144 Hz displays).',
      'The practical difference for buyers is certification rigor. USB4 allows OEMs to ship 20 Gbps ports or omit PCIe tunneling, whereas Intel Thunderbolt 5 certification guarantees 80 Gbps symmetric throughput, 120 Gbps Bandwidth Boost, DisplayPort 2.1, mandatory 64 Gbps PCIe data tunneling for external GPUs and RAID NVMe enclosures, and at least 140 W (up to 240 W) USB-PD EPR charging.',
    ],
    comparisonTable: {
      headers: ['Feature', 'USB4 v1 (40 Gbps)', 'USB4 v2 (80 Gbps)', 'Thunderbolt 5'],
      rows: [
        ['Bidirectional Bandwidth', '20 or 40 Gbps', '80 Gbps (optional)', '80 Gbps mandatory'],
        ['Asymmetric Display Boost', 'No', '120 / 40 Gbps (optional)', '120 / 40 Gbps mandatory'],
        ['Minimum PCIe Tunneling', 'Optional (up to 32 Gbps)', 'Optional', '64 Gbps mandatory (PCIe 4.0 x4)'],
        ['DisplayPort Version', 'DP 1.4a', 'DP 2.1', 'DP 2.1 mandatory'],
        ['USB-PD EPR Charging', 'Optional', 'Up to 240 W (optional)', '140 W min, up to 240 W'],
      ],
    },
    buyingTips: [
      'Look for the Thunderbolt 5 lightning-5 icon or certified USB4 80Gbps 240W logo on cables; uncertified USB-C cables frequently fall back to USB 2.0 (480 Mbps).',
      'For external NVMe SSDs and eGPU docks, Thunderbolt 5 doubles real-world PCIe throughput from ~3,100 MB/s (TB4) to ~6,000+ MB/s.',
      'Existing passive 40 Gbps USB-C / Thunderbolt 4 cables up to 1 meter generally support 80 Gbps PAM3 signaling, though 240 W EPR charging requires an EPR-rated e-marker chip.',
    ],
    relatedTermSlugs: ['usb-pd-3-1-epr', 'pcie-5-0-lanes', 'nvme-dram-cache'],
    relatedCalcSlugs: ['storage-bitrate', 'battery-charge-time'],
    relatedGuideSlugs: ['usb-c-power-delivery-mah-to-wh-and-faa-airline-limits'],
  },
  {
    slug: 'usb-pd-3-1-epr',
    term: 'USB-PD 3.1 EPR (Extended Power Range)',
    shortName: 'USB-PD 3.1 EPR',
    category: 'Power & Batteries',
    summary:
      'USB Power Delivery 3.1 Extended Power Range raises the USB-C charging ceiling from 100 W (20 V / 5 A) to 240 W (48 V / 5 A) using 28 V, 36 V, and 48 V rails plus mandatory EPR e-marker cables.',
    keySpecs: [
      { label: 'Max Power Output', value: '240 W (48 V at 5 A)' },
      { label: 'New Fixed Voltages', value: '28 V (140 W), 36 V (180 W), 48 V (240 W)' },
      { label: 'Legacy SPR Limit', value: '100 W (20 V at 5 A)' },
      { label: 'Adjustable Voltage', value: 'AVS 15 V to 48 V in 100 mV steps' },
    ],
    explanation: [
      'Prior to USB-PD 3.1, USB-C Standard Power Range (SPR) capped charging at 100 W (20 V x 5 A), which forced workstation laptops and gaming notebooks to keep proprietary barrel plugs. USB-PD 3.1 EPR keeps current capped at 5 A to avoid thick copper conductors and instead steps voltage up to 28 V (140 W), 36 V (180 W), and 48 V (240 W).',
      'Safety at 28 V to 48 V requires active digital handshake verification. Both the charger and the receiving device query an e-marker microchip inside the USB-C cable; if the cable lacks EPR certification (240 W rating), the power supply automatically clamps output back to 100 W or 60 W to prevent connector arcing.',
    ],
    comparisonTable: {
      headers: ['PD Profile', 'Voltage', 'Max Current', 'Max Wattage', 'Typical Devices'],
      rows: [
        ['SPR 60W', '20 V', '3 A', '60 W', 'Ultrabooks, tablets, phones'],
        ['SPR 100W', '20 V', '5 A', '100 W', '14-inch laptops, power banks'],
        ['EPR 140W', '28 V', '5 A', '140 W', '16-inch MacBook Pro, flagship power banks'],
        ['EPR 180W', '36 V', '5 A', '180 W', 'Creator workstations, mini-PCs'],
        ['EPR 240W', '48 V', '5 A', '240 W', 'Gaming laptops, monitors, e-bikes'],
      ],
    },
    buyingTips: [
      'Buy 240 W USB-IF certified EPR cables even if you currently own a 140 W laptop; they cost nearly the same as 100 W cables and future-proof your bag.',
      'Remember that FAA airline rules cap individual lithium-ion power banks at 100 Wh (~27,000 mAh at 3.7 V) regardless of whether the bank outputs 140 W PD 3.1.',
      'Check multi-port GaN charger power-sharing tables, because a "140 W" charger often drops to 100 W + 35 W when two devices are plugged in.',
    ],
    relatedTermSlugs: ['usb4-vs-thunderbolt-5', 'silicon-carbon-battery'],
    relatedCalcSlugs: ['battery-charge-time'],
    relatedGuideSlugs: ['usb-c-power-delivery-mah-to-wh-and-faa-airline-limits'],
  },
  {
    slug: 'pcie-5-0-lanes',
    term: 'PCIe 5.0 Lanes (Peripheral Component Interconnect Express)',
    shortName: 'PCIe 5.0 Lanes',
    category: 'Connectivity & I/O',
    summary:
      'PCIe 5.0 doubles per-lane throughput over PCIe 4.0 to 32 GT/s (~3.94 GB/s per lane unidirectional), delivering ~15.75 GB/s on x4 NVMe SSDs and ~63 GB/s on x16 GPU slots.',
    keySpecs: [
      { label: 'Signaling Rate', value: '32 GT/s per lane' },
      { label: 'x4 NVMe Bandwidth', value: '~15.75 GB/s (up to ~14.5 GB/s real)' },
      { label: 'x16 GPU Bandwidth', value: '~63.0 GB/s unidirectional' },
      { label: 'Encoding Scheme', value: '128b/130b (1.54% overhead)' },
    ],
    explanation: [
      'Every PCIe generation doubles effective data rate per lane while preserving backward and forward slot compatibility. Modern desktop CPUs typically expose 20 to 28 direct PCIe 5.0 lanes: 16 lanes for the primary GPU slot, 4 lanes for the primary M.2 NVMe slot, and 4 to 8 lanes for additional NVMe storage or USB4 controllers.',
      'On consumer motherboards, installing a second PCIe 5.0 M.2 SSD sometimes bifurcates the primary x16 GPU slot down to x8. Because PCIe 5.0 x8 still delivers the exact same ~31.5 GB/s bandwidth as PCIe 4.0 x16, real-world gaming frame rates rarely drop, though AI training and workstation VRAM-to-host transfers benefit from keeping all 16 lanes intact.',
    ],
    comparisonTable: {
      headers: ['PCIe Generation', 'Transfer Rate', 'x1 Bandwidth', 'x4 (NVMe) Bandwidth', 'x16 (GPU) Bandwidth'],
      rows: [
        ['PCIe 3.0', '8 GT/s', '0.985 GB/s', '3.94 GB/s', '15.75 GB/s'],
        ['PCIe 4.0', '16 GT/s', '1.969 GB/s', '7.88 GB/s', '31.51 GB/s'],
        ['PCIe 5.0', '32 GT/s', '3.938 GB/s', '15.75 GB/s', '63.02 GB/s'],
      ],
    },
    buyingTips: [
      'Check your motherboard block diagram before populating every M.2 slot so you know whether a secondary Gen 5 SSD steals lanes from your GPU x16 slot.',
      'PCIe 5.0 NVMe SSD controllers draw 8 W to 12 W under sustained load and require a substantial motherboard heatsink to avoid thermal throttling.',
      'For everyday gaming and OS boot times, high-end PCIe 4.0 SSDs with DRAM cache match PCIe 5.0 drives closely at much lower cost and heat.',
    ],
    relatedTermSlugs: ['nvme-dram-cache', 'usb4-vs-thunderbolt-5', 'hbm3e-vram-bandwidth'],
    relatedCalcSlugs: ['storage-bitrate', 'pc-power-wattage'],
  },
  {
    slug: 'nvme-dram-cache',
    term: 'NVMe DRAM Cache & HMB (Host Memory Buffer)',
    shortName: 'NVMe DRAM Cache',
    category: 'Storage',
    summary:
      'On-board LPDDR4 DRAM cache on an NVMe SSD stores the Flash Translation Layer (FTL) mapping table at ~1,000x lower latency than NAND flash, preserving random IOPS and sustained write speeds when the drive fills up.',
    keySpecs: [
      { label: 'Typical DRAM Ratio', value: '1 GB DRAM per 1 TB NAND' },
      { label: 'DRAM-less Alternative', value: 'HMB (32 MB to 64 MB system RAM)' },
      { label: 'Primary Impact', value: '4K random IOPS & sustained writes' },
      { label: 'Endurance Effect', value: 'Lower write amplification (WAF)' },
    ],
    explanation: [
      'An SSD cannot overwrite NAND flash blocks in place; its controller maintains a constantly changing logical-to-physical map called the Flash Translation Layer (FTL). On flagship SSDs, a dedicated DRAM chip (typically 1 GB per 1 TB of capacity) keeps the entire FTL map in nanosecond-latency memory, enabling consistent random reads, fast OS responsiveness, and lower NAND wear.',
      'Budget and compact M.2 2230 DRAM-less SSDs rely on Host Memory Buffer (HMB), borrowing 32 MB to 64 MB of the PC system RAM over PCIe. HMB works well for light consumer workloads and game libraries, but under heavy database writes, 4K video scratch workloads, or when the drive is over 80% full, HMB drives experience steeper latency spikes than DRAM-equipped drives.',
    ],
    buyingTips: [
      'Always choose an NVMe SSD with dedicated DRAM cache for your primary OS drive, video editing scratch disk, or NAS cache.',
      'DRAM-less HMB drives (especially TLC NAND models) are cost-effective for secondary game storage and external USB-C enclosures, though note that USB-C bridges cannot use HMB.',
      'Avoid QLC DRAM-less drives for frequent multi-hundred-gigabyte writes, as post-SLC-cache speeds can drop below 200 MB/s.',
    ],
    relatedTermSlugs: ['pcie-5-0-lanes', 'usb4-vs-thunderbolt-5'],
    relatedCalcSlugs: ['storage-bitrate'],
    relatedGuideSlugs: ['decimal-gb-vs-binary-gib-and-4k-video-bitrate-math'],
  },
  {
    slug: 'atx-3-1-12v-2x6',
    term: 'ATX 3.1 & 12V-2x6 GPU Power Connector',
    shortName: 'ATX 3.1 / 12V-2x6',
    category: 'Power & Batteries',
    summary:
      'ATX 3.1 is the Intel power supply standard introducing the revised 12V-2x6 GPU connector (up to 600 W) with recessed sense pins and longer power terminals to prevent partially seated cable melting.',
    keySpecs: [
      { label: 'Max Single-Cable Power', value: '600 W (12 V / 50 A)' },
      { label: 'GPU Transient Excursion', value: 'Up to 200% rated power for 100 us' },
      { label: '12V-2x6 Safety Revision', value: '1.5 mm shorter sense pins, +0.25 mm power pins' },
      { label: 'ATX 3.1 Hold-Up Time', value: '12 ms min (vs. 17 ms in ATX 3.0)' },
    ],
    explanation: [
      'Modern flagship GPUs generate microsecond current spikes (transient excursions) up to 2x their rated TDP that tripped over-current protection on older ATX 2.x power supplies. Intel ATX 3.0 and 3.1 mandate that compliant PSUs survive 200% total-power spikes for 100 microseconds and 300% GPU-rail spikes without shutting down.',
      'ATX 3.1 specifically replaces the original 12VHPWR header with the mechanically safer 12V-2x6 specification. By recessing the four sideband sense pins by 1.5 mm and lengthening the twelve power conductors by 0.25 mm, a partially unplugged cable breaks the sense circuit before power terminals can arc or overheat.',
    ],
    buyingTips: [
      'Buy a native ATX 3.1 PSU with a direct 12V-2x6 cable for any RTX 4080/4090/5080/5090-class GPU rather than relying on multi-8-pin dongle adapters.',
      'Ensure the 12V-2x6 plug clicks flush into the GPU socket with zero visible gap and avoid tight bends within 35 mm of the connector.',
      'Size your PSU so peak system load sits near the 50% to 70% efficiency sweet spot using our PC PSU Wattage Calculator.',
    ],
    relatedTermSlugs: ['pcie-5-0-lanes', 'hbm3e-vram-bandwidth'],
    relatedCalcSlugs: ['pc-power-wattage'],
    relatedGuideSlugs: ['pc-psu-sizing-atx-31-transient-spikes-and-80-plus-efficiency'],
  },
  {
    slug: 'wifi-7-mlo',
    term: 'Wi-Fi 7 MLO (Multi-Link Operation)',
    shortName: 'Wi-Fi 7 MLO',
    category: 'Connectivity & I/O',
    summary:
      'Multi-Link Operation (MLO) is the headline feature of IEEE 802.11be (Wi-Fi 7), letting a client device simultaneously transmit and receive across 5 GHz and 6 GHz bands for lower latency and multi-gigabit throughput.',
    keySpecs: [
      { label: 'IEEE Standard', value: '802.11be (Wi-Fi 7)' },
      { label: 'Max Channel Width', value: '320 MHz (6 GHz band)' },
      { label: 'Modulation', value: '4096-QAM (+20% vs. Wi-Fi 6E)' },
      { label: 'MLO Modes', value: 'STR (Simultaneous) & eMLSR (Dynamic Switch)' },
    ],
    explanation: [
      'Earlier Wi-Fi generations forced phones and laptops to lock onto a single frequency band (2.4 GHz, 5 GHz, or 6 GHz) at a time. Wi-Fi 7 Multi-Link Operation aggregates two or three bands into a single logical link, allowing packets to flow concurrently over 5 GHz and 6 GHz (Simultaneous Transmit and Receive, STR) or instantaneously hop to whichever channel is least congested (eMLSR).',
      'Combined with 320 MHz channels on the 6 GHz spectrum, 4K-QAM modulation, and Multi-RU preamble puncturing (which routes around narrowband interference instead of dropping an entire wide channel), Wi-Fi 7 delivers real-world 2 to 5+ Gbps client speeds and near-Ethernet jitter for cloud gaming and wireless VR.',
    ],
    buyingTips: [
      'Confirm that a "Wi-Fi 7" router actually includes a 6 GHz radio; entry-level dual-band Wi-Fi 7 routers omit 6 GHz and cannot use 320 MHz channels.',
      'Pair a Wi-Fi 7 router with at least a 2.5 GbE or 10 GbE WAN/LAN port so wired backhaul does not bottleneck wireless MLO speeds.',
      'Check whether your laptop or phone supports full STR MLO (dual simultaneous radios) vs. eMLSR (single active radio switching), as STR delivers the biggest throughput jump.',
    ],
    relatedTermSlugs: ['usb4-vs-thunderbolt-5', 'pcie-5-0-lanes'],
    relatedCalcSlugs: ['storage-bitrate'],
  },
  {
    slug: 'silicon-carbon-battery',
    term: 'Si/C Silicon-Carbon Anode Batteries',
    shortName: 'Si/C Batteries',
    category: 'Power & Batteries',
    summary:
      'Silicon-carbon (Si/C) lithium-ion cells replace a fraction of the traditional graphite anode with nano-structured silicon, boosting volumetric energy density by 10% to 20% and enabling 6,000 to 7,500 mAh smartphone batteries without thicker chassis.',
    keySpecs: [
      { label: 'Theoretical Si Capacity', value: '3,579 mAh/g (vs. 372 mAh/g graphite)' },
      { label: 'Commercial Energy Gain', value: '+10% to +20% Wh/L density' },
      { label: 'Typical Si Content', value: '5% to 15% silicon-carbon composite' },
      { label: 'Cold-Weather Benefit', value: 'Lower voltage sag at -10 C to -20 C' },
    ],
    explanation: [
      'Conventional lithium-ion batteries store lithium ions inside graphite anodes, which have approached their theoretical 372 mAh/g limit. Silicon can theoretically absorb nearly ten times more lithium per gram, but pure silicon expands up to 300% during charging and fractures after a few cycles.',
      'Modern silicon-carbon composite anodes embed nanometer-scale silicon particles inside a porous carbon scaffold that absorbs expansion stress. This allows smartphone makers to pack 6,000 to 7,500 mAh cells into sub-8.5 mm phones while preserving 1,000+ charge cycles and better discharge stability in freezing temperatures.',
    ],
    buyingTips: [
      'Compare battery capacity in Watt-hours (Wh) rather than just mAh, because dual-cell Si/C designs sometimes quote combined or single-cell mAh ratings.',
      'Remember that single-cell lithium-ion batteries over 20 Wh trigger stricter international air-freight shipping rules, which is why many global flagship phones split 6,000+ mAh packs into two smaller cells.',
      'Avoid sustained 45 C+ charging heat on any lithium-ion chemistry (graphite or Si/C) to maximize multi-year cycle longevity.',
    ],
    relatedTermSlugs: ['usb-pd-3-1-epr', 'ltpo-120hz'],
    relatedCalcSlugs: ['battery-charge-time', 'device-tco'],
    relatedGuideSlugs: ['usb-c-power-delivery-mah-to-wh-and-faa-airline-limits'],
  },
  {
    slug: 'npu-tops',
    term: 'NPU TOPS (Trillions of Operations Per Second)',
    shortName: 'NPU TOPS',
    category: 'Silicon & Memory',
    summary:
      'NPU TOPS measures the peak INT8 or INT4 matrix-math throughput of a dedicated Neural Processing Unit, though real-world local AI speed is often bottlenecked by unified memory bandwidth rather than peak TOPS.',
    keySpecs: [
      { label: 'Copilot+ PC Threshold', value: '40+ TOPS (INT8 NPU)' },
      { label: 'Typical Laptop NPU', value: '45 to 80 TOPS at 5 to 15 W' },
      { label: 'Discrete GPU Comparison', value: '400 to 3,000+ TOPS (FP4/INT8)' },
      { label: 'Real LLM Bottleneck', value: 'Memory Bandwidth (GB/s)' },
    ],
    explanation: [
      'A Neural Processing Unit (NPU) is a low-power matrix accelerator built into modern laptop and smartphone SoCs (Apple Silicon, Snapdragon X, AMD Ryzen AI, Intel Core Ultra) to run background vision, audio transcription, and small quantized AI models at 3 W to 15 W instead of waking a 100 W+ GPU.',
      'However, peak TOPS figures are marketing ceilings that vary by numeric precision (INT4 doubles the headline TOPS of INT8) and sparsity tricks. For autoregressive Large Language Models (LLMs), token generation speed (tokens/sec) is strictly memory-bandwidth bound: a 45 TOPS laptop with 120 GB/s LPDDR5X RAM will generate text noticeably slower than a system with 273 GB/s or 546 GB/s unified memory.',
    ],
    buyingTips: [
      'Always verify the numeric precision behind a TOPS claim (dense INT8 vs. sparse INT4) before comparing two laptop chips.',
      'For running local 7B to 70B LLMs, prioritize total unified RAM capacity (24 GB to 64 GB+) and memory bandwidth (GB/s) over NPU TOPS alone.',
      'Use the NPU for always-on low-power tasks (live captions, webcam framing, noise suppression, on-device summarization) where battery efficiency matters most.',
    ],
    relatedTermSlugs: ['hbm3e-vram-bandwidth', 'pcie-5-0-lanes'],
    relatedCalcSlugs: ['pc-power-wattage', 'device-tco'],
  },
  {
    slug: 'cvss-vs-kev',
    term: 'CVSS vs. CISA KEV (Vulnerability Prioritization)',
    shortName: 'CVSS vs. CISA KEV',
    category: 'Security',
    summary:
      'CVSS scores theoretical vulnerability severity from 0.0 to 10.0, whereas the CISA Known Exploited Vulnerabilities (KEV) catalog flags the roughly 1% of CVEs confirmed to be actively exploited in the wild.',
    keySpecs: [
      { label: 'CVSS Scale', value: '0.0 to 10.0 (Theoretical Severity)' },
      { label: 'CISA KEV Share', value: '~0.7% to 1.0% of all published CVEs' },
      { label: 'Federal Mandate', value: 'CISA BOD 22-01 (14 to 21 day SLA)' },
      { label: 'Best Practice', value: 'Patch KEV first, then high EPSS + CVSS' },
    ],
    explanation: [
      'The Common Vulnerability Scoring System (CVSS v3.1 / v4.0) estimates how severe a flaw would be if exploited, based on attack vector, privileges required, and impact on confidentiality, integrity, and availability. Because tens of thousands of CVEs are disclosed every year, patching strictly by CVSS >= 7.0 overwhelms IT and consumer security workflows.',
      'The CISA Known Exploited Vulnerabilities (KEV) catalog cuts through the noise by listing only vulnerabilities with confirmed real-world exploitation evidence and a clear vendor remediation action. Many KEV entries carry moderate CVSS scores (6.5 to 7.8) yet are actively chained by ransomware gangs and spyware operators.',
    ],
    comparisonTable: {
      headers: ['Dimension', 'CVSS Score (0.0 to 10.0)', 'CISA KEV Catalog'],
      rows: [
        ['What It Measures', 'Theoretical impact & exploitability', 'Confirmed active exploitation in the wild'],
        ['Volume', '250,000+ total CVEs (~40,000/yr)', '~1,800+ total KEVs (~300 to 350/yr)'],
        ['Ransomware Signal', 'Not tracked natively', 'Explicitly tags Known ransomware campaigns'],
        ['Remediation Deadline', 'None (informational)', 'Mandatory federal due date (BOD 22-01)'],
      ],
    },
    buyingTips: [
      'Treat any CISA KEV entry affecting your phone, browser, router, or firewall as an immediate emergency patch regardless of its CVSS score.',
      'Track vendor-specific CISA KEV patch hubs (Apple, Microsoft, Google, Cisco, Fortinet) to see which products are most frequently targeted.',
      'Combine CISA KEV with EPSS (Exploit Prediction Scoring System) to prioritize unexploited CVEs before attackers weaponize them.',
    ],
    relatedTermSlugs: ['wifi-7-mlo'],
    relatedGuideSlugs: ['cisa-kev-vs-cvss-how-to-prioritize-device-security-patches'],
  },
  {
    slug: 'hbm3e-vram-bandwidth',
    term: 'HBM3E & GPU VRAM Bandwidth',
    shortName: 'HBM3E & VRAM',
    category: 'Silicon & Memory',
    summary:
      'GPU VRAM bandwidth (measured in GB/s or TB/s) equals memory bus width multiplied by effective transfer rate; HBM3E stacks vertical 3D DRAM dies on ultra-wide 1,024-bit interfaces to deliver 4.8 to 8+ TB/s on AI accelerators.',
    keySpecs: [
      { label: 'Bandwidth Formula', value: '(Bus Width / 8) x Data Rate (GT/s)' },
      { label: 'GDDR7 Consumer GPU', value: '28 to 32 Gbps/pin (up to ~1.8 TB/s)' },
      { label: 'HBM3E Per Stack', value: '1.2 TB/s over 1,024-bit bus' },
      { label: 'AI Rack Accelerator', value: '4.8 TB/s to 8.0+ TB/s aggregate' },
    ],
    explanation: [
      'High-Bandwidth Memory (HBM3E) vertically stacks 8 to 12 DRAM dies connected by microscopic Through-Silicon Vias (TSVs) and mounts them directly next to the GPU die on a silicon interposer (such as TSMC CoWoS). Instead of pushing extreme clock speeds over narrow 32-bit GDDR channels, each HBM3E stack uses a massive 1,024-bit bus at moderate voltage, achieving multi-terabyte-per-second throughput at a fraction of the power per bit.',
      'On consumer gaming and workstation GPUs, GDDR6X and GDDR7 balance cost and speed using 128-bit to 512-bit buses. For 4K gaming with ray tracing and local AI inference, VRAM capacity determines whether a model or texture pool fits on-card, while VRAM bandwidth governs frame times and LLM tokens per second.',
    ],
    comparisonTable: {
      headers: ['Memory Type', 'Typical Bus Width', 'Per-Pin Data Rate', 'Peak Bandwidth', 'Primary Use Case'],
      rows: [
        ['LPDDR5X (Laptop Unified)', '128-bit to 512-bit', '7.5 to 9.6 Gbps', '120 to 546 GB/s', 'Thin laptops, Apple Silicon / AI PCs'],
        ['GDDR6X / GDDR7', '128-bit to 512-bit', '21 to 32 Gbps', '336 GB/s to 1.8 TB/s', 'Desktop & mobile discrete GPUs'],
        ['HBM3E (6 to 8 stacks)', '6,144-bit to 8,192-bit', '9.2 to 9.6 Gbps', '4.8 TB/s to 8.0 TB/s', 'Data center AI training & inference'],
      ],
    },
    buyingTips: [
      'Compute real memory bandwidth yourself: a 256-bit GDDR7 GPU at 28 Gbps delivers (256 / 8) x 28 = 896 GB/s.',
      'For 1440p/4K gaming and local AI models, prioritize at least 16 GB VRAM on a 256-bit bus over higher clock speeds on a narrow 128-bit card.',
      'In data center silicon economics, HBM3E supply and CoWoS packaging capacity are the primary drivers behind NVIDIA and AMD gross margins.',
    ],
    relatedTermSlugs: ['npu-tops', 'pcie-5-0-lanes', 'atx-3-1-12v-2x6'],
    relatedCalcSlugs: ['pc-power-wattage'],
    relatedGuideSlugs: ['how-to-read-semiconductor-and-hardware-sec-10k-filings'],
  },
];

export function getGlossaryTerm(slug: string): GlossaryTerm | undefined {
  return GLOSSARY_TERMS.find((t) => t.slug === slug);
}
