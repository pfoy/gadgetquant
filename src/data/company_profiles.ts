export interface CompanyProfileMeta {
  ticker: string;
  slug: string;
  hq: string;
  founded: number;
  manufacturingModel: string;
  coreProducts: string[];
  rdFocus: string;
  marginAnalysis: string;
  peerTickers: string[];
  relatedSecuritySlug?: string;
  relatedCalcSlugs: string[];
}

export const COMPANY_PROFILES: Record<string, CompanyProfileMeta> = {
  AAPL: {
    ticker: 'AAPL',
    slug: 'aapl',
    hq: 'Cupertino, California',
    founded: 1976,
    manufacturingModel: 'Fabless custom silicon (TSMC leading-edge nodes) with contract final assembly',
    coreProducts: ['iPhone', 'Mac (M-series Apple Silicon)', 'iPad', 'Apple Watch & AirPods', 'Services'],
    rdFocus:
      'Apple concentrates its multi-billion-dollar R&D budget on vertically integrated Arm-based M-series and A-series SoCs, custom cellular modems, camera sensor pipelines, on-device neural engines, and operating system engineering across iOS and macOS.',
    marginAnalysis:
      'Vertically integrated silicon plus high-margin recurring Services revenue allows Apple to maintain net margins well above traditional consumer hardware OEMs while converting over 100% of net income into operating cash flow.',
    peerTickers: ['NVDA', 'QCOM', 'DELL', 'GRMN'],
    relatedSecuritySlug: 'apple',
    relatedCalcSlugs: ['device-tco', 'display-ppi', 'battery-charge-time'],
  },
  NVDA: {
    ticker: 'NVDA',
    slug: 'nvda',
    hq: 'Santa Clara, California',
    founded: 1993,
    manufacturingModel: 'Fabless semiconductor designer (TSMC advanced nodes and CoWoS packaging)',
    coreProducts: ['Data Center AI Accelerators', 'GeForce RTX Gaming GPUs', 'CUDA Software Stack', 'InfiniBand & Spectrum-X Networking'],
    rdFocus:
      'NVIDIA directs R&D toward rack-scale AI GPU architectures, high-bandwidth memory (HBM) interconnects, NVLink fabrics, ray-tracing and neural rendering silicon, and the CUDA compiler and inference ecosystem.',
    marginAnalysis:
      'Data center AI accelerator pricing power and software-ecosystem lock-in give NVIDIA the highest net margin in the 12-company hardware scoreboard, generating massive free cash flow even while scaling annual R&D investment.',
    peerTickers: ['AMD', 'INTC', 'QCOM', 'AAPL'],
    relatedCalcSlugs: ['pc-power-wattage', 'display-ppi', 'storage-bitrate'],
  },
  DELL: {
    ticker: 'DELL',
    slug: 'dell',
    hq: 'Round Rock, Texas',
    founded: 1984,
    manufacturingModel: 'Global ODM/EMS assembly and configure-to-order enterprise server integration',
    coreProducts: ['AI & Enterprise PowerEdge Servers', 'Enterprise Storage Arrays', 'Commercial Latitude & XPS PCs', 'UltraSharp Monitors'],
    rdFocus:
      'Dell focuses R&D on high-density liquid-cooled AI server chassis, enterprise storage firmware, thermal management for multi-kilowatt racks, and commercial PC fleet manageability.',
    marginAnalysis:
      'As a high-volume system integrator sourcing CPUs, GPUs, and DRAM from merchant silicon vendors, Dell operates at structurally lower net margins than fabless chipmakers, relying on working-capital discipline and enterprise support attach rates.',
    peerTickers: ['HPQ', 'NVDA', 'AAPL', 'LOGI'],
    relatedCalcSlugs: ['pc-power-wattage', 'display-ppi', 'device-tco'],
  },
  HPQ: {
    ticker: 'HPQ',
    slug: 'hpq',
    hq: 'Palo Alto, California',
    founded: 1939,
    manufacturingModel: 'Outsourced ODM notebook/desktop assembly with proprietary print-supplies manufacturing',
    coreProducts: ['Commercial & Consumer PCs', 'Workstations', 'LaserJet & InkJet Printers', 'Instant Ink & Poly Peripherals'],
    rdFocus:
      'HP allocates R&D to commercial notebook security firmware, AI PC power management, thermal-inkjet printhead microfluidics, and industrial 3D printing systems.',
    marginAnalysis:
      'HP balances thin-margin personal systems hardware with higher-margin printing supplies and commercial fleet subscriptions, keeping R&D intensity under 3% of revenue while prioritizing steady cash flow.',
    peerTickers: ['DELL', 'LOGI', 'AAPL', 'BBY'],
    relatedCalcSlugs: ['device-tco', 'display-ppi', 'pc-power-wattage'],
  },
  INTC: {
    ticker: 'INTC',
    slug: 'intc',
    hq: 'Santa Clara, California',
    founded: 1968,
    manufacturingModel: 'Integrated Device Manufacturer (IDM) operating internal leading-edge fabs plus selective TSMC tiles',
    coreProducts: ['Core Ultra Client CPUs', 'Xeon Data Center Processors', 'Intel Foundry Wafer & Packaging Services', 'Arc GPUs'],
    rdFocus:
      'Intel carries the highest R&D-to-revenue ratio in the scoreboard, funding simultaneous angstrom-era lithography process nodes (RibbonFET, PowerVia backside power delivery) alongside x86 CPU and chiplet packaging architectures.',
    marginAnalysis:
      'Operating capital-intensive semiconductor fabs while defending client and server CPU share compresses net margins compared to fabless rivals, making node yield execution and external foundry utilization the primary profitability levers.',
    peerTickers: ['AMD', 'NVDA', 'QCOM', 'DELL'],
    relatedCalcSlugs: ['pc-power-wattage', 'storage-bitrate', 'device-tco'],
  },
  QCOM: {
    ticker: 'QCOM',
    slug: 'qcom',
    hq: 'San Diego, California',
    founded: 1985,
    manufacturingModel: 'Fabless semiconductor designer (TSMC/Samsung Foundry) plus wireless IP licensing',
    coreProducts: ['Snapdragon Mobile & PC SoCs', '5G Modems & RF Front-End', 'Automotive Digital Chassis', 'QTL Patent Licensing'],
    rdFocus:
      'Qualcomm invests over one-fifth of annual revenue in R&D spanning 5G/6G cellular standards, custom Oryon Arm CPU cores, mobile Adreno GPUs, low-power Hexagon NPUs, and automotive ADAS compute platforms.',
    marginAnalysis:
      'High-margin cellular standard-essential patent licensing (QTL) combined with flagship Android and automotive silicon yields strong net margins and cash generation despite heavy multi-generation R&D spend.',
    peerTickers: ['AAPL', 'AMD', 'NVDA', 'INTC'],
    relatedCalcSlugs: ['battery-charge-time', 'device-tco', 'display-ppi'],
  },
  BBY: {
    ticker: 'BBY',
    slug: 'bby',
    hq: 'Richfield, Minnesota',
    founded: 1966,
    manufacturingModel: 'Omnichannel consumer electronics retailer and Geek Squad services operator',
    coreProducts: ['Computing & Mobile Retail', 'Home Theater & OLED TVs', 'Appliances & Gaming', 'Geek Squad & My Best Buy Memberships'],
    rdFocus:
      'Unlike silicon and hardware OEMs, Best Buy does not report standalone hardware R&D in its SEC 10-K; capital is instead directed toward supply-chain automation, store-as-fulfillment-hub logistics, and digital commerce software.',
    marginAnalysis:
      'Retail electronics distribution carries structurally thin net margins in the 2% to 4% band, making inventory turn velocity, vendor promotional funding, and paid warranty memberships critical to operating cash flow.',
    peerTickers: ['DELL', 'HPQ', 'LOGI', 'SONO'],
    relatedCalcSlugs: ['device-tco', 'display-ppi', 'battery-charge-time'],
  },
  AMD: {
    ticker: 'AMD',
    slug: 'amd',
    hq: 'Santa Clara, California',
    founded: 1969,
    manufacturingModel: 'Fabless semiconductor designer (TSMC advanced logic and 3D V-Cache packaging)',
    coreProducts: ['EPYC Server CPUs', 'Instinct AI Accelerators', 'Ryzen Desktop & Mobile CPUs', 'Radeon GPUs & Adaptive FPGAs'],
    rdFocus:
      'AMD reinvests nearly a quarter of revenue into chiplet-based Zen CPU microarchitectures, CDNA/RDNA GPU designs, ROCm open software stacks, and Xilinx adaptive computing silicon.',
    marginAnalysis:
      'Data center EPYC CPU share gains and Instinct accelerator ramps have lifted AMD profitability relative to legacy PC cycles, though amortization from the Xilinx acquisition and intense AI software R&D keep GAAP net margins below NVIDIA.',
    peerTickers: ['NVDA', 'INTC', 'QCOM', 'AAPL'],
    relatedCalcSlugs: ['pc-power-wattage', 'storage-bitrate', 'display-ppi'],
  },
  GRMN: {
    ticker: 'GRMN',
    slug: 'grmn',
    hq: 'Schaffhausen, Switzerland (US operational HQ: Olathe, Kansas)',
    founded: 1989,
    manufacturingModel: 'Vertically integrated in-house manufacturing (primarily Taiwan and US facilities)',
    coreProducts: ['Fenix & Forerunner GPS Wearables', 'Aviation Glass Cockpits', 'Marine Chartplotters & Sonar', 'Cycling & Outdoor Navigators'],
    rdFocus:
      'Garmin maintains high R&D intensity across multi-band GNSS receivers, ultra-low-power biometric optical sensors, solar-charging display lenses, and FAA-certified avionics flight decks.',
    marginAnalysis:
      'Owning specialized vertical niches in endurance wearables, marine electronics, and general aviation gives Garmin software-like net margins above 20% with zero reliance on commodity smartphone subsidy cycles.',
    peerTickers: ['AAPL', 'LOGI', 'SONO', 'GPRO'],
    relatedCalcSlugs: ['battery-charge-time', 'device-tco', 'display-ppi'],
  },
  LOGI: {
    ticker: 'LOGI',
    slug: 'logi',
    hq: 'Lausanne, Switzerland and San Jose, California',
    founded: 1981,
    manufacturingModel: 'Hybrid in-house Suzhou factory and Southeast Asia contract manufacturing',
    coreProducts: ['MX Series Keyboards & Mice', 'Logitech G Gaming Peripherals', 'B2B Video Conferencing Bars', 'Webcams & Microphones'],
    rdFocus:
      'Logitech focuses engineering spend on low-latency wireless protocols (Lightspeed), optical-mechanical switches, high-DPI Hero sensors, and AI-framed enterprise conference room cameras.',
    marginAnalysis:
      'Strong brand pricing power in ergonomic productivity and esports peripherals supports mid-teens net margins and high cash conversion with relatively modest R&D intensity compared to semiconductor designers.',
    peerTickers: ['GRMN', 'HPQ', 'DELL', 'SONO'],
    relatedCalcSlugs: ['device-tco', 'display-ppi', 'pc-power-wattage'],
  },
  SONO: {
    ticker: 'SONO',
    slug: 'sono',
    hq: 'Santa Barbara, California',
    founded: 2002,
    manufacturingModel: 'Outsourced contract manufacturing across Malaysia, Vietnam, and China',
    coreProducts: ['Era & Five Smart Speakers', 'Arc & Beam Dolby Atmos Soundbars', 'Sonos Ace Headphones', 'Architectural Install Amps'],
    rdFocus:
      'Sonos invests heavily in acoustic transducer engineering, room-correction DSP (Trueplay), low-latency multi-room Wi-Fi audio synchronization, and cross-platform mobile controller software.',
    marginAnalysis:
      'Premium consumer audio commands solid gross margins, but high fixed R&D overhead on a ~$1.5B revenue base makes annual operating profitability sensitive to discretionary home-audio upgrade cycles.',
    peerTickers: ['LOGI', 'GRMN', 'GPRO', 'AAPL'],
    relatedCalcSlugs: ['device-tco', 'battery-charge-time'],
  },
  GPRO: {
    ticker: 'GPRO',
    slug: 'gpro',
    hq: 'San Mateo, California',
    founded: 2002,
    manufacturingModel: 'Outsourced ODM camera manufacturing (Jabil and regional assembly partners)',
    coreProducts: ['HERO Action Cameras', 'MAX 360 Cameras', 'GoPro Subscription & Cloud Backup', 'Quik Editing Software'],
    rdFocus:
      'GoPro allocates almost one-fifth of revenue to custom GP-series image signal processors, electronic stabilization algorithms (HyperSmooth), ruggedized waterproof thermal designs, and 360-degree optics.',
    marginAnalysis:
      'Intense competition from Chinese action-camera rivals and flagship smartphones has compressed unit volumes, leaving GoPro with negative net margins despite high-margin cloud subscription attach rates.',
    peerTickers: ['SONO', 'GRMN', 'LOGI', 'AAPL'],
    relatedCalcSlugs: ['storage-bitrate', 'battery-charge-time', 'device-tco'],
  },
};
