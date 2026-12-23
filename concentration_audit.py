"""Quantify long-only portfolio concentration by asset and disclosed groups with explicit HHI scale."""
import argparse
import json
import math
import sys
from datetime import date
from decimal import Decimal, InvalidOperation

def num(x):
    if isinstance(x, bool) or x is None:
        raise ValueError("expected a finite number")
    try:
        d = Decimal(str(x))
    except (InvalidOperation, ValueError):
        raise ValueError(f"invalid number: {x!r}") from None
    if not d.is_finite():
        raise ValueError("expected a finite number")
    return d

def iso(s):
    if not isinstance(s, str):
        raise ValueError("expected ISO calendar date (YYYY-MM-DD)")
    d = date.fromisoformat(s)
    if d.isoformat() != s:
        raise ValueError("expected ISO calendar date (YYYY-MM-DD)")
    return d

def unique_keys(mapping):
    out = {}
    for k, v in mapping:
        if k in out:
            raise ValueError(f"duplicate JSON key: {k}")
        out[k] = v
    return out

from collections import defaultdict

def analyze(data):
    rows=data["holdings"]
    if not rows:raise ValueError("holdings required")
    assets={}; groups=defaultdict(Decimal)
    for row in rows:
        asset=row["asset"]
        if not isinstance(asset,str) or not asset or asset in assets: raise ValueError("asset identifiers must be unique")
        v=num(row["value"]); group=row.get("group")
        if v<0:raise ValueError("long-only amounts required")
        if group is not None and (not isinstance(group,str) or not group):raise ValueError("group must be nonempty string or null")
        assets[asset]=v; groups[group]+=v
    total=sum(assets.values())
    if total<=0:raise ValueError("positive total required")
    n=data.get("top_n",3)
    if isinstance(n,bool) or not isinstance(n,int) or n<1:raise ValueError("top_n must be positive integer")
    threshold=num(data.get("alert_weight",".25"))
    if not 0<=threshold<=1:raise ValueError("alert weight must be in [0,1]")
    weights=sorted(((key,val/total) for key,val in assets.items()),key=lambda row:(-row[1],row[0]))
    hhi=sum(w*w for _,w in weights)
    group_rows=[{"group":g,"weight":v/total} for g,v in sorted(groups.items(),key=lambda kv:(kv[0] is None,kv[0] or ""))]
    # The missing classification bucket is reported but not treated as a single economic sector.
    known_group_hhi=sum(r["weight"]**2 for r in group_rows if r["group"] is not None)
    missing=sum((r["weight"] for r in group_rows if r["group"] is None),Decimal(0))
    return {"total_value":total,"holdings":[{"asset":a,"weight":w,"above_alert":w>threshold} for a,w in weights],
            "top_n":n,"top_n_weight":sum(w for _,w in weights[:n]),
            "asset_hhi_fraction":hhi,"asset_hhi_10000":hhi*10000,
            "effective_asset_count":1/hhi,"groups":group_rows,
            "unclassified_weight":missing,"known_group_hhi_fraction":known_group_hhi,
            "full_group_hhi_fraction":known_group_hhi if missing==0 else None,"alert_weight":threshold}

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.strip())
    p.add_argument("input", help="JSON path, or - for stdin")
    args = p.parse_args(argv)
    try:
        if args.input == "-":
            data = json.load(sys.stdin, object_pairs_hook=unique_keys)
        else:
            with open(args.input, encoding="utf-8") as f:
                data = json.load(f, object_pairs_hook=unique_keys)
        result = analyze(data)
        print(json.dumps(result, indent=2, sort_keys=True, default=str, allow_nan=False))
        return 0
    except (ValueError, KeyError, TypeError, AttributeError, IndexError, ArithmeticError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
