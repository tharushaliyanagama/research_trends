"""Collect final test RSE/RAE/CORR (best-validation model) from the three original-LSTNet logs."""
import glob, os, re, statistics as st
here = os.path.dirname(os.path.abspath(__file__)); rows = []
for f in sorted(glob.glob(os.path.join(here, "log_seed*.txt"))):
    txt = open(f).read(); seed = re.search(r"seed(\d+)", f).group(1)
    rse, rae, corr = map(float, re.findall(r"test rse ([\d.]+) \| test rae ([\d.]+) \| test corr ([\d.]+)", txt)[-1])
    secs = sum(float(x) for x in re.findall(r"time:\s*([\d.]+)s", txt))
    rows.append((seed, rse, rae, corr, round(secs / 60, 1)))
with open(os.path.join(here, "results_per_seed.csv"), "w") as fh:
    fh.write("seed,test_RSE,test_RAE,test_CORR,train_minutes\n")
    for r in rows: fh.write(",".join(map(str, r)) + "\n")
m = lambda i: (st.mean(r[i] for r in rows), st.stdev(r[i] for r in rows))
with open(os.path.join(here, "summary.csv"), "w") as fh:
    fh.write("source,RSE,RSE_sd,CORR,CORR_sd,runs\n")
    fh.write("paper Table 2 LSTNet-Skip Electricity h=24,0.1007,,0.9119,,1\n")
    fh.write("re-run (3 seeds),%.4f,%.4f,%.4f,%.4f,%d\n" % (*m(1), *m(3), len(rows)))
for r in rows: print(r)
print("mean RSE %.4f +/- %.4f   CORR %.4f +/- %.4f" % (*m(1), *m(3)))
