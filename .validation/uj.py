import os, sys, time, tempfile, datetime as dt, operator
import uberjob
from uberjob.stores import JsonFileStore
UTC = dt.timezone.utc
def run(zone, source_time, derived_time, fresh_time=None):
    os.environ["TZ"] = zone; time.tzset()
    with tempfile.TemporaryDirectory() as d:
        a, b = JsonFileStore(d + "/a.json"), JsonFileStore(d + "/b.json")
        a.write(1); b.write("old")
        for s, t in ((a, source_time), (b, derived_time)): os.utime(s.path, (t.timestamp(),) * 2)
        plan, registry = uberjob.Plan(), uberjob.Registry()
        x = registry.source(plan, a); y = plan.call(operator.add, x, 1); registry.add(y, b)
        uberjob.run(plan, registry=registry, fresh_time=fresh_time, progress=False)
        return "recomputed" if b.read() == 2 else "kept"
h = lambda n: dt.timedelta(hours=n)
now = dt.datetime.now(UTC)
u = lambda *a: dt.datetime(*a, tzinfo=UTC)
for z in ("UTC", "America/New_York", "Asia/Tokyo"):
    print(z)
    print("  source changed 20 min after derived, 2025-11-02 (expect recomputed):", run(z, u(2025,11,2,6,10), u(2025,11,2,5,50)))
    print("  derived 5 h old, fresh_time 1 h ago, aware UTC (expect recomputed):", run(z, now-h(9), now-h(5), now-h(1)))
    print("  derived 5 min old, fresh_time 1 h ago, aware UTC (expect kept):", run(z, now-h(9), now-h(1/12), now-h(1)))
    os.environ["TZ"] = z; time.tzset(); local = dt.datetime.now()
    print("  derived 5 h old, fresh_time datetime.now() - 1 h, naive (expect recomputed):", run(z, now-h(9), now-h(5), local-h(1)))
    print("  derived 5 min old, fresh_time datetime.now() - 1 h, naive (expect kept):", run(z, now-h(9), now-h(1/12), local-h(1)))
