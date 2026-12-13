
from collections import Counter

def run(data):
    tables = []
    for label in ("reference","synthetic"):
        records = data[label]
        if not isinstance(records,list) or len(records)>20000:
            raise ValueError("records")
        counter = Counter()
        for row in records:
            if not isinstance(row,list) or len(row)!=2 or any(not isinstance(v,str) or not v for v in row):
                raise ValueError("pair")
            counter[tuple(row)] += 1
        tables.append(counter)
    original,new = tables
    return {"missing_pairs":[list(pair) for pair in sorted(original.keys()-new.keys())],
            "added_pairs":[list(pair) for pair in sorted(new.keys()-original.keys())],
            "changed_common_counts":[dict(pair=list(pair),reference=original[pair],synthetic=new[pair]) for pair in sorted(original.keys()&new.keys()) if original[pair]!=new[pair]]}
