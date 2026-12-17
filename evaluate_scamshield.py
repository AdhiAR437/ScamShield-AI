"""Compare ScamShield model predictions on held-out CSV or JSONL. Python 3.9+.
Prediction file: JSONL, one object per test row: {"row_id": 1, "response": "<raw model output>"}.
Row IDs are 1-based in the order of the original test export.
"""
import argparse
import csv
import json
from pathlib import Path
from collections import Counter

RISKS = ('HIGH', 'MEDIUM', 'LOW')
SCAMS = ('JOB_SCAM', 'UPI_FRAUD', 'BANKING_FRAUD', 'PHISHING', 'INVESTMENT_SCAM', 'DELIVERY_SCAM', 'LOTTERY_SCAM', 'GOVERNMENT_IMPERSONATION', 'LOAN_SCAM')
KINDS = SCAMS + ('NO_SCAM_DETECTED', 'UNVERIFIED')
KEYS = {'risk_level', 'scam_type', 'red_flags', 'recommended_action'}


def read_rows(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as f:
        if Path(path).suffix.lower() == '.csv':
            return list(csv.DictReader(f))
        if Path(path).suffix.lower() == '.jsonl':
            return [json.loads(s) for s in f if s.strip()]
    raise ValueError('Expected CSV or JSONL file: ' + str(path))


def field(row, *keys):
    return next((row[k] for k in keys if row.get(k) is not None and row[k] != ''), None)


def parse(value):
    try:
        obj = json.loads(value) if isinstance(value, str) else value
        return obj if isinstance(obj, dict) else None
    except (ValueError, TypeError):
        return None


def schema_ok(obj):
    if not obj or set(obj) != KEYS:
        return False
    risk, kind, flags, action = (obj[k] for k in ('risk_level', 'scam_type', 'red_flags', 'recommended_action'))
    if risk not in RISKS or kind not in KINDS or not isinstance(flags, list) or not all(isinstance(x, str) and x.strip() for x in flags) or not isinstance(action, str) or not action.strip():
        return False
    return ((risk == 'HIGH' and kind in SCAMS and bool(flags)) or
            (risk == 'MEDIUM' and kind == 'UNVERIFIED') or
            (risk == 'LOW' and kind == 'NO_SCAM_DETECTED' and not flags))


def ratio(a, b):
    return a / b if b else None


def evaluate(truth, path):
    pred = {}
    for row in read_rows(path):
        i = row.get('row_id')
        if type(i) is not int or not 1 <= i <= len(truth) or i in pred or 'response' not in row:
            raise ValueError(f'Invalid, repeated or out-of-range row_id: {i}')
        pred[i] = parse(row['response'])
    if len(pred) != len(truth):
        raise ValueError(f'{path}: expected {len(truth)} predictions, got {len(pred)}')
    n = len(truth)
    actual = [x['risk_level'] for x in truth]
    objs = [pred[i] for i in range(1, n + 1)]
    risks = [x['risk_level'] if schema_ok(x) else 'INVALID' for x in objs]
    kinds = [x['scam_type'] if schema_ok(x) else 'INVALID' for x in objs]
    cm = Counter(zip(actual, risks))
    high_tp = cm['HIGH', 'HIGH']
    pred_high = sum(p == 'HIGH' for p in risks)
    actual_high = actual.count('HIGH')
    f1 = {}
    for label in RISKS:
        tp = cm[label, label]
        fp = sum(p == label and a != label for a, p in zip(actual, risks))
        fn = sum(a == label and p != label for a, p in zip(actual, risks))
        f1[label] = ratio(2 * tp, 2 * tp + fp + fn)
    defined_f1 = [x for x in f1.values() if x is not None]
    # Invalid outputs count as incorrect classifications. Their rate is reported separately.
    return {
        'examples': n,
        'risk_accuracy': ratio(sum(a == p for a, p in zip(actual, risks)), n),
        'scam_category_accuracy': ratio(sum(t['scam_type'] == p for t, p in zip(truth, kinds)), n),
        'high_risk_precision': ratio(high_tp, pred_high),
        'high_risk_recall': ratio(high_tp, actual_high),
        'risk_macro_f1': ratio(sum(defined_f1), len(defined_f1)),
        'low_risk_false_positive_rate': ratio(cm['LOW', 'HIGH'], actual.count('LOW')),
        'valid_json_object_rate': ratio(sum(x is not None for x in objs), n),
        'valid_schema_rate': ratio(sum(schema_ok(x) for x in objs), n),
        'per_class_f1': f1,
        'confusion_matrix': {a: {p: cm[a, p] for p in RISKS + ('INVALID',)} for a in RISKS},
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--test', required=True)
    ap.add_argument('--prepare', help='Write prompt-only JSONL with row_id for inference')
    ap.add_argument('--base', help='Base predictions JSONL')
    ap.add_argument('--trained', help='Fine-tuned predictions JSONL')
    ap.add_argument('--output', default='evaluation_results.json')
    args = ap.parse_args()
    rows = read_rows(args.test)
    if not rows:
        ap.error('Test data is empty')
    truth = []
    prompts = []
    for i, row in enumerate(rows, 1):
        p = field(row, 'enhanced_prompt', 'prompt')
        c = parse(field(row, 'enhanced_completion', 'completion'))
        if not isinstance(p, str) or not p.strip() or not schema_ok(c):
            ap.error(f'Invalid test prompt or ground-truth schema at row {i}; review export first')
        truth.append(c)
        prompts.append({'row_id': i, 'prompt': p})
    if args.prepare:
        Path(args.prepare).write_text(''.join(json.dumps(x, ensure_ascii=False)+'\n' for x in prompts), encoding='utf-8')
        print(f'Wrote {len(prompts)} prompts without ground-truth answers to {args.prepare}')
    if args.base or args.trained:
        if not (args.base and args.trained):
            ap.error('Provide both --base and --trained for comparison')
        results = {'base': evaluate(truth, args.base), 'trained': evaluate(truth, args.trained)}
        results['change_percentage_points'] = {k: round(100*(results['trained'][k]-v), 3) for k,v in results['base'].items() if isinstance(v, float) and isinstance(results['trained'][k], float)}
        Path(args.output).write_text(json.dumps(results, indent=2), encoding='utf-8')
        print(json.dumps(results, indent=2))
    elif not args.prepare:
        ap.error('Specify --prepare or both prediction files')


if __name__ == '__main__':
    main()
