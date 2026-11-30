"""Require a reviewed source approval for every published curriculum."""
import csv
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]

def validate_sources():
    items = json.loads((ROOT / 'main/data/curriculums.json').read_text())
    with (ROOT / 'scripts/curriculum-source-audit.csv').open() as handle:
        records = list(csv.DictReader(handle))
    approvals = {row['slug']: row for row in records}
    assert len(approvals) == len(records), 'Duplicate source approval'
    assert set(approvals) == {item['slug'] for item in items}, 'Missing or stale source approval'
    for item in items:
        row = approvals[item['slug']]
        assert item['sourceUrl'] == row['source_url'], f'Source changed; review required: {item["slug"]}'
        url = urlparse(row['source_url'])
        assert url.scheme == 'https' and url.netloc, f'Missing source: {item["slug"]}'
        if row['status'] == 'Papers.xlsx':
            assert row['spreadsheet_rows'] and row['evidence'], 'Spreadsheet provenance is required'
            assert all(part.strip().isdigit() for part in row['spreadsheet_rows'].split(';'))
        elif row['status'] == 'Harvard C-CHANGE':
            assert url.hostname == 'hsph.harvard.edu'
            assert url.path.startswith(('/research/climate-health-c-change/', '/climate-health-c-change/')), 'General Harvard sources are not approved'
        elif row['status'] == 'Creative Commons':
            # Only explicitly reviewed adaptation-permitting licenses qualify.
            assert row['license_url'] in {'https://creativecommons.org/licenses/by/4.0/', 'https://creativecommons.org/licenses/by-sa/4.0/'}
            assert row['evidence'].startswith('https://'), 'License evidence is required'
        else:
            raise ValueError(f'Unapproved source: {item["slug"]}')
    return len(items)

if __name__ == '__main__':
    print(f'Validated reviewed source approvals for {validate_sources()} curricula.')
