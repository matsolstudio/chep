import csv
import sys
from decimal import Decimal
from pathlib import Path

def read(path):
    with open(path, newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

seen = set()
totals = {}
for row in read(Path(__file__).with_name('sales.csv')):
    if row['id'] in seen:
        continue
    seen.add(row['id'])
    if row['status'] == 'paid':
        city = row['city']
        totals[city] = totals.get(city, 0) + Decimal(row['qty']) * Decimal(row['price'])
expected = sorted(totals.items(), key=lambda item: -item[1])
if len(sys.argv) != 2:
    sys.exit('Usage: python check.py result.csv')
rows = read(sys.argv[1])
if not rows or any(list(r) != ['city', 'total'] for r in rows):
    sys.exit('Expected columns city,total')
if [(r['city'], Decimal(r['total'])) for r in rows] != expected:
    sys.exit('Wrong rows, order or totals')
print('OK', sum(totals.values()))
