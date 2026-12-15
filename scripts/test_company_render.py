from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
ledger=json.loads((root/'src/data/company_history.json').read_text())
assert len(ledger)==12
for ticker,years in ledger.items():
    page=(root/'dist/companies'/ticker.lower()/'index.html').read_text()
    assert page.count('data-period=')==5 and 'noindex' not in page
    for row in years:
        assert row['start'] in page and row['end'] in page
        for key in ['income','rd','revenue','operating']:
            if not row[key]:
                assert 'Unknown' in page
                continue
            for item in [row[key],*row[key]['previous']]:
                assert item['url'] in page and item['accn'] in page
                assert f"{item['val']:,}" in page and item['filed'] in page
print('60 fiscal periods and all current and revised figures rendered, index gates preserved')
