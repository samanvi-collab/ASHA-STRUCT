"""Usage: python score.py asha_test_50.csv predictions.csv
predictions.csv columns: note, prediction (raw model text)."""
import csv, json, re, sys
from collections import Counter

FIELDS = ["name","age","pregnancy_month","bp","weight_kg","medicine_given","next_visit"]
INTS = {"age","pregnancy_month"}

def num(v): return isinstance(v,(int,float)) and not isinstance(v,bool)

def valid(o):
    if not isinstance(o,dict) or set(o) != set(FIELDS+["needs_check"]): return False
    nc = o["needs_check"]
    if not isinstance(nc,list) or any(x not in FIELDS for x in nc): return False
    if any(o[x] is not None for x in nc): return False
    for k in FIELDS:
        v = o[k]
        if v is None: continue
        if k in INTS:
            if not (num(v) and v == int(v)): return False
        elif k == "weight_kg":
            if not num(v): return False
        elif not isinstance(v,str) or not v.strip(): return False
        elif k == "bp" and not re.fullmatch(r"\d{2,3}/\d{2,3}", v): return False
    return True

def parse(text, lenient):
    if lenient:
        m = re.search(r"\{.*\}", text, re.S)
        text = m.group(0) if m else text
    try: o = json.loads(text)
    except ValueError: return None
    return o if valid(o) else None

def norm(v):
    if isinstance(v,str): return " ".join(v.lower().split())
    return float(v) if num(v) else v

def score(gold_rows, preds, lenient):
    c = Counter(); field = Counter(); cat = Counter(); total = Counter()
    for r in gold_rows:
        g = json.loads(r["output"]); p = parse(preds.get(r["note"],""), lenient)
        total[r["category"]] += 1
        c["valid"] += p is not None
        ok = p is not None
        for k in FIELDS:
            gv = norm(g[k]); pv = norm(p[k]) if p else None
            right = p is not None and gv == pv
            ok &= right
            if not right: field[k] += 1
            if gv is not None:
                c["tp" if right else "fn"] += 1
            if p is not None:
                if pv is not None and pv != gv: c["fp"] += 1
                if gv is None:
                    c["gold_null"] += 1; c["invented"] += pv is not None
        ok &= p is not None and set(p["needs_check"]) == set(g["needs_check"])
        gn, pn = set(g["needs_check"]), set(p["needs_check"]) if p else set()
        c["nc_tp"] += len(gn&pn); c["nc_fp"] += len(pn-gn); c["nc_fn"] += len(gn-pn)
        c["exact"] += ok; cat[r["category"]] += ok
    div = lambda a,b: f"{a/b:.3f} ({a}/{b})" if b else "n/a"
    P = c["tp"]/(c["tp"]+c["fp"] or 1); R = c["tp"]/(c["tp"]+c["fn"] or 1)
    n = len(gold_rows)
    print(f"\n== {'lenient' if lenient else 'strict'} ==")
    print("valid JSON + schema:", div(c["valid"],n))
    print(f"field precision {P:.3f}  recall {R:.3f}  F1 {2*P*R/(P+R or 1):.3f}")
    print("full record exact:", div(c["exact"],n))
    print("invented values (valid outputs only):", div(c["invented"],c["gold_null"]))
    print("needs_check precision:", div(c["nc_tp"],c["nc_tp"]+c["nc_fp"]),
          " recall:", div(c["nc_tp"],c["nc_tp"]+c["nc_fn"]))
    print("exact by category:", {k: f"{cat[k]}/{total[k]}" for k in total})
    print("errors by field:", dict(field.most_common()))

def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f: return list(csv.DictReader(f))

if __name__ == "__main__":
    gold = read(sys.argv[1])
    preds = {r["note"]: r["prediction"] for r in read(sys.argv[2])}
    missing = sum(r["note"] not in preds for r in gold)
    if missing: print(f"WARNING: {missing} test notes have no prediction")
    for lenient in (False, True): score(gold, preds, lenient)
