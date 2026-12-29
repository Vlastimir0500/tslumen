import json
from heracles import ql
m = ql.SelectedInstantVector
def show(name, f):
    try: print(f"{name:42} {f()}")
    except Exception as e: print(f"{name:42} {type(e).__name__}: {e}")
a, b = m(name="requests"), m(name="scale")
show('(a * b).on().group_left()', lambda: (a * b).on().group_left().render())
show('(a * b).on("x").group_left()', lambda: (a * b).on("x").group_left().render())
show('sum(a).without()', lambda: ql.sum(a).without().render())
show('sum(a).by()', lambda: ql.sum(a).by().render())
q = (a * b).on().group_left().render()
def t(expr, samples):
    return {"expr": expr, "eval_time": "1m", "exp_samples": samples}
s = [{"labels": '{instance="i1"}', "value": 20}, {"labels": '{instance="i2"}', "value": 40}]
import sys
which = sys.argv[1]
tests = {"on": [t("requests * on () group_left () scale", s)], "generated": [t(q, s)], "without": [t("sum(requests) without ()", [{"labels": '{instance="i1"}', "value": 2}, {"labels": '{instance="i2"}', "value": 4}])]}[which]
json.dump({"rule_files": [], "evaluation_interval": "1m", "tests": [{"interval": "1m", "input_series": [
  {"series": 'requests{instance="i1"}', "values": "2 2 2"}, {"series": 'requests{instance="i2"}', "values": "4 4 4"}, {"series": 'scale{job="config"}', "values": "10 10 10"}], "promql_expr_test": tests}]}, open(f"{which}.yml", "w"))
