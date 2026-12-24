"""Generate the static finder from reviewed CPSC evidence, independently of newsroom refreshes."""
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlparse

from recall_history import ROOT, check, digest, load_records, plain, validate

BASE = Path(__file__).resolve().parents[1]
TARGET = BASE/'src/data/power_bank_notices.json'
SCOPES = {'power bank', 'mixed power bank notice', 'battery pack', 'bundled pack'}
PHOTO_NOTICES = {'27131','25011','25466','26418','26011','25437','26610','25227','25338','25248'}
REVERSE = {'expands':'expanded by','reannounces':'reannounced by','shares codes':'shares codes'}
# Public label identifiers reviewed against CPSC pages on December 15, 2026.
# Preserve the agency's identifier types. Never add serials or serial prefixes.
# The directory export flattens the color table. Preserve its row boundaries
# using the API description and check each pair against both sources.
BEAD_LANDING = [
    ('Black', '545929', '191518582543'),
    ('Cream', '545930', '191518582550'),
    ('Blush Pink', '545931', '191518582567'),
    ('Iridescent Blue', '545932', '191518582574'),
]
LABELS = {
    '07101': ('JAKKS Pacific', 'Item number', 'Above the barcode on the packaging', ['73904', '73906']),
    '07118': ('Lenovo', 'Part number', 'On the nine-cell battery label, next to FRU P/N', ['92P1131']),
    '07219': ('Gateway', 'Part number', 'On the underside of the battery pack, alongside “made by SMP”', ['6500760', '6500761']),
    '18096': ('Fujitsu', 'Product number', 'On the white battery sticker', ['CP556150-03', 'CP579060-01', 'CP629458-03']),
    '18138': ('Digipower', 'Item number', 'On the bottom of the charging station', ['RF-TRIP']),
    '10169': ('Tumi', 'Style number', 'On the packaging', ['14362']),
    '18728': ('AmazonBasics', 'Product ID', 'On the back of the unit',
              ['B00LRK8EVO', 'B00LRK8HJ8', 'B00LRK8I7O', 'B00LRK8IV0', 'B00LRK8JDC', 'B00ZQ4JQAA']),
    '20058': ('Spare', 'PO number', 'On the back of the power bank', ['1813582']),
}
NOTES = {
    '07101':'73904 identifies the pack with charger and 73906 the bundle with the XPV toy. The exchange covers the battery pack only.',
    '07118':'Check the nine-cell extended-life pack against the ThinkPad models listed by CPSC.',
    '07219':'Check the SMP marking and Gateway 400VTX or 450ROG series in the notice.',
    '18096':'Only selected serial ranges qualify. Compare the first and last seven characters privately against the CPSC table for this product number.',
    '12702':'CPSC reports that the firm is out of business and a remedy is no longer available. Check the notice for disposal instructions.',
    '16197':'The CPSC data feed lists VGP-BPS26. The original webpage omits the code. Check the Sony expansion for the part numbers.',
    '09221':'CPSC added models to the table. Check both later HP notices as well.',
    '25355':'Stop using recalled packs immediately. The 62 V LiPRO recall covers 5.0 Ah packs and excludes 2.5 Ah packs. DR Power offers an age-based refund for the battery only.',
    '26418':'Casely reannounced its April 2025 recall. The earlier units overlap.',
    '25011':'The later Anker notice lists different output ratings for A1647 and A1652. Check both notices.',
}


def clean(value):
    return plain(value).replace('—','–').replace('consumers.Casely', 'consumers. Casely')


def images(number, source):
    if number not in PHOTO_NOTICES:
        return []
    photos = source['api']['Images'] if source['api'] else source['supplementalImages']
    check(photos, f'No photos for {number}')
    result = []
    for i,photo in enumerate(photos):
        url = urlparse(photo['URL'])
        suffix = Path(url.path).suffix.lower()
        check(url.hostname in {'www.cpsc.gov','cpsc.gov'} and suffix in {'.png','.jpg','.gif'}, 'Image origin')
        path = f'/images/recalls/{number}-{i}{suffix}'
        content = (BASE/'public'/path[1:]).read_bytes()
        result.append(dict(path=path,caption=clean(photo['Caption']),sha256=hashlib.sha256(content).hexdigest()))
    return result


def make_row(number, item):
    s, v = item['source'], item['review']
    check(v['version']==digest(s) and s['date'], f'Review required for {number}')
    check(re.fullmatch(r'https://www.cpsc.gov/Recalls/\S+',s['url']), 'Invalid notice URL')
    validate(v,s)
    api, record = s['api'] or {}, s['directory']
    def names(group, key='Name'):
        return ' '.join(clean(x.get(key)) for x in api.get(group,[]))
    title = clean(record['Recall Heading'])
    product = clean(record['Name of product']) or names('Products') or title
    photos = images(number,s)
    # Distribute photos only with the corresponding CPSC notice, never as standalone artwork.
    fields = {}
    if photos:
        for field in ('Description','Remedy','Sold At','Manufacturers','Distributors','Importers','Manufactured In'):
            if record[field]:
                fields[field] = clean(record[field])
        if api.get('ConsumerContact'):
            fields['Consumer contact'] = clean(api['ConsumerContact'])
    company = ' '.join(names(g) for g in ('Manufacturers','Importers','Distributors'))
    if not company:
        company = ' '.join(clean(record[k]) for k in ('Manufacturers','Importers','Distributors'))
    # Legacy pages can describe an action in prose without a structured remedy.
    remedy = clean(record['Remedy Type']) or names('RemedyOptions','Option')
    if number == '08297' and 'free replacement battery pack' in names('Remedies'):
        remedy = 'Replace'
    if number == '12702':
        remedy = 'No longer available'
    return dict(number=s['number'],date=s['date'],title=title,product=product,company=company.strip(),
                url=s['url'],scope=v['scope'],brand=v.get('brand',''),models=v['models'],
                note=NOTES.get(number,v.get('scopeNote','')),dateCodes=v.get('dateCodes',{}),
                units=clean(record['Units']) or names('Products','NumberOfUnits'),
                hazard=clean(record['Hazard Description']) or names('Hazards'),
                incidents=clean(record['Incidents']) or names('Injuries'),
                remedy=remedy,
                fields=fields,photos=photos,related=[],action='Recall')


def hi_capacity_label(source):
    # Transcribed from CPSC 05-204. Empty part cells continue the prior row.
    # Preserve the duplicated line for source comparison, then collapse it.
    table = [
        ('B-5301', '10198', '04O'),
        ('B-5333', '10098', '07N 08N 09N 10N 11N 12N 01O 02O 03O 04O'),
        ('', '10198', '07N 08N 09N 10N 11N'),
        ('B-5340', '10198', '07N 08N 09N 10N 11N 12N 01O'),
        ('B-5341', '10198', '04O'),
        ('B-5342', '10098', '01O 02O 03O 04O'),
        ('B-5344', '10198', '11N 12N 01O 02O'),
        ('B-5345', '10198', '08N 09N 03O'),
        ('B-5346', '10098', '01O 02O 03O 04O'),
        ('B-5346', '10098', '01O 02O 03O 04O'),
        ('', '10198', '08N 09N 10N'),
        ('B-5461', '10230', '01N 02N 03N 04N 05N 06N 07N 08N 09N 10N 11N 12N'),
        ('B-5615', '10198', '10N 11N 12N 01O 02O'),
        ('B-5896', '10198', '02O'),
        ('B-5933', '10230', '01N 02N 03N 04N 05N 06N 07N 08N 09N'),
        ('B-5942/LI', '10198', '03O 040 05O'),
    ]
    expected = ''.join(part + lot + ','.join(dates.split()) for part, lot, dates in table)
    for feed in ('api', 'directory'):
        description = clean(source[feed]['Description'])
        intro, separator, body = description.partition('Digit Date Code')
        check(separator and 'B5461' in intro and 'B-5933' not in intro and
              ''.join(body.split()) == expected, f'Review 05-204 {feed} table')
    lots = {}
    for part, lot, dates in table:
        if part:
            current = part
        existing = lots.setdefault(current, {}).setdefault(lot, dates.split())
        check(existing == dates.split(), 'Conflicting dates in 05-204')
    return dict(kind='Part number', location='On the main battery label', codes=list(lots),
                lots=lots, proseCode='B5461', reviewed='2026-12-15')


def acer_label(source):
    # CPSC 07-167 has two notebook columns followed by a part and three
    # week-code columns. The API loses empty cells. Check their positions
    # separately against the preserved directory export.
    locations = ['Within the barcode', 'In front of the barcode', 'On the red sticker']
    rows = [
        ('321x', '', 'BT00604001', 2, '0521-0545'),
        ('', '980x', 'BT00804016', 1, '63V, 63W, 63X, 63Y'),
        ('242x 330x', '556x', 'BT00604005', 0, '601-626'),
        ('561x', '930x 941x', 'BT00807010', 0, '614-630'),
        ('C20x', '', 'BT00604002', 1, '5BR-5BZ; 5C1-5C9; 5CA-5CZ; 611-619; 621-629; 62A'),
        ('422x 467x', '560x 567x', 'BT00804011', 2, '0551-0626'),
        ('320x', '', 'BTT4807001', 0, '418-552'),
    ]
    weeks, api, directory = {}, [], []
    for travel, aspire, code, column, printed in rows:
        series = ['TravelMate '+v for v in travel.split()] + ['Aspire '+v for v in aspire.split()]
        cells = [', '.join('TravelMate '+v for v in travel.split()),
                 ', '.join('Aspire '+v for v in aspire.split()), code, '', '', '']
        cells[3+column] = printed
        # The source merges TravelMate-only cells across the notebook columns.
        directory.extend(cell or '&nbsp;' for j,cell in enumerate(cells) if j!=1 or cell)
        api.extend(cell for cell in cells if cell)
        check(code not in weeks, 'Duplicate Acer pack')
        weeks[code] = dict(series=series, position=locations[column], printed=printed)
    check(source['api']['Description'].split('Red Sticker ')[-1] == ' '.join(api),
          'Review Acer week codes in API')
    check(source['directory']['Description'].split('Red Sticker')[-1].split('Sold through:')[0] == ''.join(directory),
          'Review Acer week code columns')
    return dict(kind='Part number', location='Battery pack number in the barcode',
                codes=list(weeks), weeks=weeks, reviewed='2026-12-15')


def bose_label(source):
    prefixes = ['083723', '078352', '084105', '078591', '078592', '084106', '086409']
    for feed in ('api', 'directory'):
        text = source[feed]['Description']
        check(re.findall(r'\b[0-9]{6}\b', text) == prefixes
              and 'S1 Pro and S1 Pro+' in text and 'following six digits' in text
              and '17-digit serial number for the battery pack' in text
              and 'bottom of the battery pack' in text and 'sold separately' in text,
              f'Review Bose battery prefix scope in {feed}')
    return dict(kind='Battery serial prefix', location='Below the barcode on the bottom of the battery pack',
                codes=prefixes, bose=dict(systems='S1 Pro and S1 Pro+',
                url='https://www.bose.com/support/s1-battery-recall'), reviewed='2026-12-18')


def speaker_label(source):
    audio = {
        'A3102': dict(name='Soundcore speaker (black)', models=['A3102016'],
                      url='https://us.soundcore.com/pages/a3102-recall'),
        'A3302': dict(name='PowerConf S3 speakerphone', models=['A3302011', 'A3302031'],
                      url='https://us.ankerwork.com/pages/a3302-recall'),
    }
    models = [m for item in audio.values() for m in item['models']]
    for feed in ('api', 'directory'):
        text = source[feed]['Description']
        check(re.findall(r'\bA[0-9]{7}\b', text) == models and 'SN Code' in text and 'underside' in text,
              f'Review Anker speaker models in {feed}')
    for family, item in audio.items():
        check(family in source['directory']['Name of product'] and item['url'] in source['directory']['Description']
              and all(m.startswith(family) for m in item['models']), 'Review Anker speaker checker')
    return dict(kind='Speaker model', location='On the underside of the device',
                codes=[*audio, *models], audio=audio, reviewed='2026-12-17')


def sprayer_label(source):
    groups = [
        ('Victory Innovations', 'green and white', ['VP-20A','VP-20B'], '6-85203AM.png'),
        ('Protexus', 'black and white', ['PX20A','PX20B'], '10-85236AM.png'),
    ]
    photos = {item['URL']:item['Caption'] for item in source['api']['Images']}
    base = 'https://www.cpsc.gov/s3fs-public/'
    case_photo = base+'7-85213AM.png'
    features = 'visible screw heads and a case with no parting lines'
    check(features in photos.get(case_photo,''), 'Review sprayer case photo')
    packs = {}
    for brand, color, codes, photo in groups:
        models = ' or '.join(codes)
        for feed in ('api','directory'):
            text = clean(source[feed]['Description'])
            check(f'{brand} logo appears on the front or the side of the {color} sprayers and model {models}' in text
                  and features in text, f'Review sprayer scope in {feed}')
        caption = photos.get(base+photo,'')
        check(brand in caption and models in caption, 'Review sprayer label photo')
        for code in codes:
            packs[code] = dict(brand=brand, color=color, photo=base+photo)
    return dict(kind='Battery model', location='On the sprayer battery label',
                codes=list(packs), sprayers=packs, casePhoto=case_photo, reviewed='2026-12-17')


def dr_power_label(source):
    equipment = ['524340','SB11022XEN','T4X3026XEN','T4X3062XENR','CE75021XEN0','CE77021XEN0']
    standalone, marking, caption = '414240', '41424', 'T4X3062XEN'
    for feed in ('api','directory'):
        text = clean(source[feed]['Description']).replace('“','"').replace('”','"')
        check('62-volt 5.0 Ah LiPRO' in text and
              f'stand-alone battery packs with model number {standalone},' in text and
              f'battery pack ("{marking}")' in text and
              'items with model numbers '+', '.join(equipment[:-1])+' and '+equipment[-1]+'.' in text,
              f'Review DR Power scope in {feed}')
    check(any('Model '+caption+',' in image['Caption'] for image in source['api']['Images']),
          'Review DR Power caption')
    campaign = 'https://www.drpower.com/5AHB-recall'
    check(any(campaign in r['Name'] for r in source['api']['Remedies']), 'Review DR Power remedy')
    kinds = {standalone:'Standalone pack', marking:'Battery label',
             **{code:'Equipment model' for code in equipment}}
    return dict(kind='DR Power identifiers', location='Check the capacity on the battery pack',
                codes=list(kinds), proseCode=caption, reviewed='2026-12-17',
                drPower=dict(kinds=kinds, campaign=campaign, standalone=standalone, marking=marking,
                             equipment=equipment, rates=[['0–2',100],['2–3',75],['3–4',60],['4–5',40],['5+',25]]))


def vivi_label(source):
    # Preserve the table's printed spellings for comparison with both exports.
    shared = 'EB360808L, 36V-8AH-300WH, 36V-8AH-288WH, WT0260, SKD036008009A, ZBL-36V8AH, ZBL-36V8AH ZK, ZBL10SP36V8AH'
    rows = {
        'C26':'WT0261, 36V-8AH-288WH, ZBL-36V8AH ZK, SKD015, EB3608C0B',
        'MT20':'WT0261, SKD014, ZBL-36V10.4Ah LH',
        'Z3':'TCRFD111005YY',
        'M026SH':'36V-8Ah-288Wh, ZBL-36V8Ah288Wh, ZBL-36V8Ah288Wh ZK, EB360817E, SKD036008016A',
        'H6':'EB3610D0B, ZBL-36V10Ah, SKD011, 36V-10.4AH-374.4Wh, SKD036010003A',
        'H7':'EB3610C5B, 36V-10.4AH-374.4Wh',
        'MT26H':'ZBL-36V8Ah ZK',
        '26LGB':shared, 'M026TGB':shared, 'MT26G':shared,
        'FM20':'WT0289, EB3608B2S, 36V-8AH-288WH',
        'F20':'36V-8AH-288WH, EB3608B4S',
        'S3':'TCRFD021004006, TCRFD031004006, TTTT07F01, TCRFD181004JB, TCRFD011004JB, TC-TT011005B',
        'Z1':'TT09F01', 'Z2':'TT09F01',
    }
    for feed, sep in [('api',' '), ('directory','')]:
        table = clean(source[feed]['Description']).partition('Recalled Battery Model Number')[2].strip()
        check(table==sep.join(bike+sep+labels for bike, labels in rows.items()),
              f'Review VIVI pairings in {feed}')
    bikes = {bike:labels.upper().split(', ') for bike, labels in rows.items()}
    batteries = sorted({code for codes in bikes.values() for code in codes})
    check(not set(bikes).intersection(batteries), 'Ambiguous VIVI code')
    return dict(kind='E-bike or battery model', location='Check the sales order or frame and the label on the battery',
                codes=[*bikes,*batteries], bikes=bikes, reviewed='2026-12-17')


def rowenta_label(source):
    appliances = {'RH99A2U1':'X-Force Flex 14.60 Animal', 'RH99F2U1':'X-Force Flex 15.60 Animal'}
    battery = 'ZR0097U2'
    prefixes = ['23','24']
    campaign = 'https://www.rowentausa.com/recall-campaign-xforce'
    for feed in ('directory','api'):
        description = clean(source[feed]['Description'])
        for code, name in appliances.items():
            check(f'{name}, model number {code}' in description, 'Review Rowenta vacuum models')
        scope = f"battery model number is {battery} with a date code that begins with either {' or '.join(prefixes)}."
        check(scope in description and 'sold separately or with the vacuum cleaners' in description,
              'Review Rowenta battery scope')
    check(any(campaign in r['Name'] for r in source['api']['Remedies']), 'Review Rowenta campaign')
    return dict(kind='Vacuum or battery model', location='Check the back of the battery',
                codes=[*appliances,battery], applianceCheck=dict(appliances=appliances,
                battery=battery, prefixes=prefixes, campaign=campaign), reviewed='2026-12-16')


def sony_label(source):
    # CPSC 07-011. The two lists in a manufacturer row have no positional
    # correspondence. Retain the printed group boundaries in both exports.
    rows = [
        ('Fujitsu', ['LifeBook: P1510, P1510D, P7120, P7120D, S7020, S7020D, C1320D, Q2010, T4210'],
         'CP229720-01, CP229725-01, CP234003-01, CP234019-01, CP255100-01, CP255108-01, CP267910-01, CP267915-01, CP283030-01, CP293420-01'),
        ('Gateway', ['Gateway: CX200, CX210, E100M, M250, M255, M280, M285, M465, M685, MP8708, NX260, NX510, NX560, NX860, NX100, MX1025, MX6918b, and MX1020j'],
         '916C4610F, 916C4720F, 916C4730F, 916C5010F, W230'),
        ('Sony', ['Sony VAIO: VGN-FE550G, VGN-FE570G, VGN-T240P, VGN-T250, VGN-T250P, VGN-T260P, VGN-T270P, VGN-T340P, VGN-T350, VGN-T350P, VGN-T360P, VGN-T370P'],
         'VGP-BPS3A, VGP-BPS2B'),
        ('Toshiba', ['Portege: M300, M400/M405, S100/S105', 'Qosmio: G35',
                     'Satellite: R10/R15', 'Tecra: A2, M3, M4, M5, M6, and S3'],
         'PA3191U-4BRS, PA3356U-2BRS, PA3475U-1BRS, PA3191U-5BRS, PA3356U-3BRS, PA3476U-1BRS'),
    ]
    cells, groups, codes = [], {}, []
    for maker, lines, batteries in rows:
        cells.extend([maker, *lines, batteries])
        notebooks = []
        for line in lines:
            family, models = line.split(': ')
            for model in models.replace(', and ', ', ').split(', '):
                notebooks.extend(family+' '+variant for variant in model.split('/'))
        parts = batteries.split(', ')
        groups[maker] = dict(notebooks=notebooks, batteries=parts)
        codes.extend(parts)
    for feed, separator in [('api', ' '), ('directory', '')]:
        description = source[feed]['Description']
        body = description.partition('Battery Model')[2].partition('The battery model can be found')[0]
        check(body.strip() == separator.join(cells), f'Review Sony manufacturer groups in {feed}')
    check(len(codes)==len(set(codes)), 'Review shared Sony battery codes')
    return dict(kind='Battery model', location='On the battery label', codes=codes,
                groups=groups, reviewed='2026-12-15')


def generate(root=ROOT):
    ledger = load_records(root)
    decisions = json.loads((root/'reviews.json').read_text())
    check({n:r['review'] for n,r in ledger.items()}==decisions,'Regenerate the reviewed ledger first')
    rows = {n:make_row(n,r) for n,r in ledger.items() if r['review']['scope'] in SCOPES}
    check(PHOTO_NOTICES <= rows.keys(), 'Missing photo notice')
    for number, (brand, kind, location, codes) in LABELS.items():
        row = rows[number]
        description = clean(ledger[number]['source']['directory']['Description'])
        check(brand in description and kind.lower() in description.lower(), f'Check identifier type for {number}')
        for code in codes:
            check(re.search(r'\b'+re.escape(code)+r'\b',description), f'Check label {code}')
        row.update(brand=brand, label=dict(kind=kind, location=location, codes=codes, reviewed='2026-12-15'))
    quad = ledger['25035']['source']['api']
    check('Quad Lock MAG Battery Pack' in quad['Description'] and
          [i['URL'] for i in quad['Images']] == [f'https://www.cpsc.gov/s3fs-public/MAG-{i}.png' for i in (1,2)],
          'Review Quad Lock identification photos')
    rows['25035'].update(brand='Quad Lock', identification=[i['URL'] for i in quad['Images']],
        note='Look for the Quad Lock logo on the front and a model stamp on the back of the black MAG Battery Pack. '
             'Stop using it immediately. Photograph the pack for your claim before arranging local disposal for recalled lithium-ion batteries.')
    rows['27065'].update(brand='Bose', label=bose_label(ledger['27065']['source']),
        note='Check the first six digits of the 17-digit battery serial, including on separately purchased packs. '
             'Stop using affected packs immediately. Follow Bose removal instructions and request a free replacement.')
    rows['25056'].update(brand='Anker', label=speaker_label(ledger['25056']['source']),
        note='Stop using recalled speakers immediately. Power them off and disconnect all chargers and external power. '
             'Confirm the SN Code with Anker for a free replacement.')
    rows['21073'].update(brand='Victory Innovations and Protexus', label=sprayer_label(ledger['21073']['source']),
        note='Recalled packs have exposed screw heads and no parting lines on the case. '
             'Stop using recalled sprayers immediately and contact Victory Innovations about a replacement.')
    rows['25355'].update(brand='DR Power', label=dr_power_label(ledger['25355']['source']))
    rows['25391'].update(brand='VIVI', label=vivi_label(ledger['25391']['source']),
        note='Stop using e-bikes with recalled batteries immediately. Contact VIVI before disposal to confirm eligibility and learn what disposal proof you need for a free battery and charger.')
    rows['26595'].update(brand='Rowenta', label=rowenta_label(ledger['26595']['source']),
        note='Stop using the recalled vacuum immediately. Batteries were also sold separately. '
             'Rowenta verifies the battery label before providing a free replacement.')
    rows['07011'].update(brand='Sony cells', label=sony_label(ledger['07011']['source']),
        note='CPSC groups notebooks and batteries by manufacturer without pairing individual models. '
             'Ask the notebook manufacturer to confirm coverage and current remedy availability.')
    rows['07167'].update(brand='Acer', label=acer_label(ledger['07167']['source']),
        note='Check the notebook series, pack number and week code together. Use the code location in the CPSC table. Confirm current remedy availability with Acer.')
    rows['05204'].update(brand='Hi-Capacity', label=hi_capacity_label(ledger['05204']['source']),
        note='Check all three codes. CPSC lists B-5461 in the table and B5461 in the summary. '
             'B-5933 appears only in the table. The B-5942/LI row prints 040 with a final zero. '
             'Confirm unclear markings and current remedy availability with CPSC.')
    source = ledger['20013']['source']
    table = clean(source['api']['Description'])
    directory = clean(source['directory']['Description'])
    codes = {}
    for color, sku, upc in BEAD_LANDING:
        check(f'{color} {sku} {upc}' in table and f'{color}{sku} {upc}' in directory,
              f'Check Bead Landing pair for {color}')
        check(len(upc)==12 and upc.isdigit() and
              sum(int(d)*(3 if i%2==0 else 1) for i,d in enumerate(upc))%10==0, 'Invalid UPC')
        codes[sku] = dict(kind='SKU', color=color, other=upc)
        codes[upc] = dict(kind='UPC', color=color, other=sku)
    check(len(codes)==2*len(BEAD_LANDING), 'Duplicate Bead Landing code')
    rows['20013'].update(brand='Bead Landing', label=dict(
        kind='SKU and UPC', location='Match the color and both codes in the CPSC table',
        codes=list(codes), pairs=codes, reviewed='2026-12-15'))
    def connect(n,target,relation):
        other = rows[target]
        rows[n]['related'].append(dict(number=other['number'],date=other['date'],
                                       url=other['url'],relation=relation))
    for n,row in rows.items():
        for target,relation in decisions[n].get('relationships',{}).items():
            check(target in rows and relation in REVERSE, f'Review relationship {n}')
            connect(n,target,relation)
            connect(target,n,REVERSE[relation])
            if relation=='expands':
                row['action']='Expansion'
            if relation=='reannounces':
                row['action']='Reannouncement'
    sources = json.loads((root/'manifest.json').read_text())['sources']
    as_of = min(sources[k]['fileTimeUTC'][:10] for k in ('all.json','recalls.csv'))
    notices = sorted(rows.values(),key=lambda r:(r['date'],r['number']),reverse=True)
    check(notices[0]['date'] <= as_of,'Future notice')
    return dict(asOf=as_of,notices=notices)


def validate_refresh(old, new):
    check(new['asOf'] >= old['asOf'], 'Older finder snapshot')
    missing = {r['number'] for r in old['notices']} - {r['number'] for r in new['notices']}
    check(not missing, f'Review removed notices {missing}')


def install(target=TARGET, root=ROOT):
    from recall_snapshots import replace
    content = (json.dumps(generate(root),ensure_ascii=False,indent=2)+'\n').encode()
    replace(target, content, validate=validate_refresh)


if __name__ == '__main__':
    import sys
    output = json.dumps(generate(),ensure_ascii=False,indent=2)+'\n'
    if '--check' in sys.argv:
        check(TARGET.read_text()==output, 'Public data differs from ledger')
    else:
        install()
