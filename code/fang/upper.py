"""Check arithmetic assembly only, optionally against the pinned archive.
See AUDIT.md for scope and the upstream replay commands."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from sys import argv
import json

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
here=Path(__file__).resolve().parent
info=json.loads((here/'components.json').read_text())
if len(argv)>1:
    repo=Path(argv[1])
    for entry in info["files"].values():
        raw=(repo/entry["path"]).read_bytes()
        assert sha256(raw).hexdigest()==entry["sha256"]
        data=json.loads(raw)
        for key,expected in entry["entries"].items():
            obj=data
            for token in key.split('/'):obj=obj[token]
            assert str(obj)==expected

def value(file,key):
    return F(info["files"][file]["entries"][key])

base=value('old','anchor_upper')
delta=value('old','exact_common_support_subtraction')
assert base==value('remainder','frozen_B20')==F(231831916327659047,262144000000000000)
assert delta==value('remainder','frozen_Delta1024')
reference=base-delta-F(81,10**10)
assert reference==value('old','final_upper')
remainder=base-value('remainder','B/upper') + value('remainder','D/lower')-delta
assert remainder==value('remainder','total_E/lower')
master=value('master','exact_total_gain_lower')
assert master==value('master_audit','exact_total_gain_lower')
single=value('splice','single_buyer_revenue_upper')
sqrt2=(single-F(4,9))*F(27,2)
assert sqrt2>0 and sqrt2**2>=2
excess=value('splice','opposing_price_excess_upper')
linear=value('splice','averaged_old_positive_part_lower')
splice=4*(linear-F(49,2000)*single-excess)
assert splice==value('splice','global_gain_lower')
bb=value('extra','exact_upper_decrease')
assert bb==F(4786305147,17179869184000000)
assert min(remainder,master,splice,bb)>0
U=reference-remainder-master-splice-bb
assert U==value('final','upper')
lb=F('0.882351585488796576205586892263')
assert lb < U < lb+F(1,10**30)
print("Exact assembly passed. Fang's stated U is in")
print("(0.882351585488796576205586892263, 0.882351585488796576205586892264).")
print("This only checks the combination of components, not their derivation.")
