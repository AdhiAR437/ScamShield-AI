"""Validate Adaption CSV/JSONL exports. Python 3.9+, standard library only."""
import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path

RISKS = {'HIGH', 'MEDIUM', 'LOW'}
SCAMS = {'JOB_SCAM', 'UPI_FRAUD', 'BANKING_FRAUD', 'PHISHING', 'INVESTMENT_SCAM', 'DELIVERY_SCAM', 'LOTTERY_SCAM', 'GOVERNMENT_IMPERSONATION', 'LOAN_SCAM'}
KEYS = {'risk_level', 'scam_type', 'red_flags', 'recommended_action'}


def read_rows(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as f:
        if Path(path).suffix.lower() == '.csv':
            return list(csv.DictReader(f))
        if Path(path).suffix.lower() == '.jsonl':
            return [json.loads(line) for line in f if line.strip()]
    raise ValueError('Use a CSV or JSONL export.')


def field(row, *names):
    return next((row[k] for k in names if k in row and row[k] is not None), None)


def validate(path):
    rows = read_rows(path)
    seen = set()
    risks, categories, problems = Counter(), Counter(), Counter()
    bad = set()
    for i, row in enumerate(rows, 1):
        def issue(message):
            problems[message] += 1
            bad.add(i)
        p = field(row, 'enhanced_prompt', 'prompt')
        c = field(row, 'enhanced_completion', 'completion')
        if not isinstance(p, str) or not p.strip():
            issue('missing/non-text prompt')
        else:
            key = re.sub(r'\s+', ' ', p.strip()).casefold()
            if key in seen:
                issue('duplicate normalized prompt')
            seen.add(key)
        try:
            obj = json.loads(c) if isinstance(c, str) else c
            if not isinstance(obj, dict):
                raise ValueError('not an object')
        except (ValueError, TypeError):
            issue('invalid JSON object')
            continue
        if set(obj) != KEYS:
            issue('unexpected or missing JSON keys')
        risk, kind = obj.get('risk_level'), obj.get('scam_type')
        flags, action = obj.get('red_flags'), obj.get('recommended_action')
        if not isinstance(risk, str) or risk not in RISKS:
            issue('invalid risk level')
        else:
            risks[risk] += 1
        if not isinstance(kind, str) or kind not in SCAMS | {'NO_SCAM_DETECTED', 'UNVERIFIED'}:
            issue('invalid scam category')
        else:
            categories[kind] += 1
        if not isinstance(flags, list) or any(not isinstance(x, str) or not x.strip() for x in flags):
            issue('invalid red_flags')
        if not isinstance(action, str) or not action.strip():
            issue('invalid recommended_action')
        if risk == 'LOW' and (kind != 'NO_SCAM_DETECTED' or flags != []):
            issue('inconsistent LOW label')
        if risk == 'MEDIUM' and kind != 'UNVERIFIED':
            issue('inconsistent MEDIUM label')
        if risk == 'HIGH' and (not isinstance(kind, str) or kind not in SCAMS or not flags):
            issue('inconsistent HIGH label')
    print(f'\n{path}: {len(rows)} rows; {len(bad)} rows flagged')
    print('Risk distribution:', dict(risks))
    print('Scam categories:', dict(categories))
    print('Issues:', dict(problems) or 'None detected')
    if bad:
        print('Flagged data row numbers (first 30):', sorted(bad)[:30])
    return seen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--train', required=True)
    parser.add_argument('--test')
    args = parser.parse_args()
    train = validate(args.train)
    if args.test:
        test = validate(args.test)
        print('\nIdentical normalized prompts across train/test:', len(train & test))
    print('\nManual checks still required: label correctness, language quality, near-duplicates, evidence-grounded flags and safe advice.')

if __name__ == '__main__':
    main()
