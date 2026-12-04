import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

returns_data = pd.read_csv("data/problem2_returns.csv", index_col=0, parse_dates=True)
ASSETS = [c for c in returns_data.columns if c not in ("P", "Mkt", "RF")]
excess = pd.DataFrame({"mkt_excess": returns_data["Mkt"] - returns_data["RF"]})
rows = []
for name in ASSETS + ["P"]:
    excess[name] = returns_data[name] - returns_data["RF"]
    fit = smf.ols(f"Q('{name}') ~ mkt_excess", data=excess).fit()
    rows.append({
        "Alpha (annualized)": fit.params["Intercept"] * 12,
        "Beta": fit.params["mkt_excess"],
    })
capm = pd.DataFrame(rows, index=ASSETS + ["P"])

nb = json.load(open("main.ipynb", encoding="utf-8"))
src = "".join(nb["cells"][13]["source"])
src = src.replace("plt.show()", "fig.savefig('_sml_check.png', dpi=120)")
# Drop the styler; it needs a notebook display hook.
src = src.split("# Same three numbers")[0]
exec(src, globals())
print(capm_return)
print(avg_annual[focus] - capm_return)
