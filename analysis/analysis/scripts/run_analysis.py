"""e-SHE adoption study - analysis pipeline (mirrors syntax/*.sps).
Run from analysis/:  python scripts/run_analysis.py
"""
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import statsmodels.api as sm
from scipy import stats
from statsmodels.stats.outliers_influence import variance_inflation_factor as vif
from statsmodels.stats.stattools import durbin_watson
from statsmodels.stats.diagnostic import het_breuschpagan

S = pd.read_csv("data/clean/students_clean.csv", encoding="utf-8-sig")
I = pd.read_csv("data/clean/instructors_clean.csv", encoding="utf-8-sig")
T = "tables/"; F = "figures/"
log = []

# ---------- 1. Preparation checks ----------
qs = [f"Q0{i}" for i in range(1, 10)]
chk = {
 "students n": len(S), "instructors n": len(I),
 "duplicate IDs": int(S.respondent_id.duplicated().sum() + I.respondent_id.duplicated().sum()),
 "Likert items outside 1-5 (students)": int(((S[qs + ["intention", "recommend"]] < 1) | (S[qs + ["intention", "recommend"]] > 5)).sum().sum()),
 "missing Likert (students)": int(S[qs + ["intention", "recommend"]].isna().sum().sum()),
 "non-users flagged (students)": int((S.flag_non_user == "Yes").sum()),
}
pd.Series(chk, name="value").to_frame().to_csv(T + "T0_data_checks.csv")

# composites (UTAUT-style mapping - ASSUMPTION, confirm against proposal)
def add_scores(d, fc_items):
    d["PE"] = d[["Q01", "Q02", "Q03"]].mean(axis=1)      # performance expectancy / usefulness
    d["EE"] = d["Q04"]                                   # effort expectancy / ease (single item)
    d["SI"] = d[["Q06", "Q09"]].mean(axis=1)             # social & institutional influence
    d["FC"] = d[fc_items].mean(axis=1)                   # facilitating conditions
    return d
S = add_scores(S, ["Q05", "Q07", "Q08"])
I = add_scores(I, ["Q05", "Q07", "Q08", "Q10"])
S.to_csv("data/clean/students_scored.csv", index=False)

def alpha(df):
    k = df.shape[1]; v = df.var(ddof=1).sum(); t = df.sum(axis=1).var(ddof=1)
    return k / (k - 1) * (1 - v / t)
rel = pd.DataFrame({
 "Scale": ["PE (Q01-Q03)", "FC (Q05,Q07,Q08) - rejected", "SI (Q06,Q09) - rejected"],
 "items": [3, 3, 2],
 "Cronbach alpha": [alpha(S[["Q01", "Q02", "Q03"]]), alpha(S[["Q05", "Q07", "Q08"]]), alpha(S[["Q06", "Q09"]])]}).round(2)
rel["Decision"] = ["Keep as composite (alpha >= .70)", "Alpha < 0: use items separately", "Alpha < 0: use items separately"]
rel.to_csv(T + "T1_reliability.csv", index=False)

# ---------- 2. Descriptives ----------
def freq(d, col, order=None):
    c = d[col].value_counts(dropna=False)
    if order: c = c.reindex([o for o in order if o in c.index])
    return pd.DataFrame({"Variable": col, "Category": c.index.astype(str), "n": c.values,
                         "%": (c.values / len(d) * 100).round(1)})
cat = pd.concat([freq(S, "gender"), freq(S, "program_level"), freq(S, "campus"),
    freq(S, "training_received"), freq(S, "used_eshe"),
    freq(S, "learned_via"),
    freq(S, "duration_used", ["Never", "Less than 3 months", "3–6 months"]),
    freq(S, "login_freq", ["Never", "A few times per semester", "Monthly", "Weekly"])])
cat.to_csv(T + "T2_frequencies_students.csv", index=False)

def desc(d, cols):
    r = d[cols].agg(["count", "mean", "std", "min", "max"]).T
    r.columns = ["n", "M", "SD", "Min", "Max"]; return r.round(2)
labels = {"PE": "PE composite (Q01-Q03)", "Q01": "Improves learning performance", "Q02": "Complete tasks faster", "Q03": "Overall useful",
  "Q04": "Easy to find what I need", "Q05": "Reliable internet/device", "Q06": "Others find it useful",
  "Q07": "Adequate training", "Q08": "Technical support available", "Q09": "Dept encourages use",
  "intention": "Intend to continue", "recommend": "Would recommend",
  "PE": "PE composite (Q01-Q03)", "login_freq_code": "Login frequency (1-4)"}
cols = qs + ["PE", "intention", "recommend", "login_freq_code"]
dS = desc(S, cols); dS.insert(0, "Item", [labels[c] for c in cols])
dS.to_csv(T + "T3_descriptives_students_all.csv")
dU = desc(S[S.flag_non_user == "No"], cols); dU.insert(0, "Item", [labels[c] for c in cols])
dU.to_csv(T + "T3b_descriptives_students_users_only.csv")
# instructor: single case, report values only
pd.DataFrame({"Item": [c for c in qs + ["Q10", "intention", "recommend"]],
              "Score": [I[c].iloc[0] for c in qs + ["Q10", "intention", "recommend"]]}).to_csv(T + "T3c_instructor_single_case.csv", index=False)

# ---------- 3. Pearson correlations ----------
cv = ["PE", "Q04", "Q05", "Q06", "Q07", "Q08", "Q09", "intention", "recommend", "login_freq_code"]
def corr_tables(d, name):
    r = d[cv].corr(); n = len(d)
    p = pd.DataFrame(np.nan, index=cv, columns=cv)
    for a in cv:
        for b in cv:
            if a != b: p.loc[a, b] = stats.pearsonr(d[a], d[b])[1]
    star = r.round(2).astype(str) + p.apply(lambda c: c.map(lambda x: "**" if x < .01 else "*" if x < .05 else "" if x == x else ""))
    star.to_csv(T + f"T4_correlation_{name}.csv"); r.round(3).to_csv(T + f"T4_r_{name}.csv"); p.round(3).to_csv(T + f"T4_p_{name}.csv")
    return r, p
rA, pA = corr_tables(S, "students_all_n13")
rU, pU = corr_tables(S[S.flag_non_user == "No"], "students_users_n10")

# ---------- 4. Regression (students) ----------
X_all = ["PE", "Q04"]
def reg(d, y, X, tag):
    Xm = sm.add_constant(d[X]); m = sm.OLS(d[y], Xm).fit()
    infl = m.get_influence(); cook = infl.cooks_distance[0]; zres = infl.resid_studentized_internal
    ci = m.conf_int()
    coef = pd.DataFrame({"B": m.params, "SE": m.bse, "Beta": [np.nan] + [m.params[x] * d[x].std() / d[y].std() for x in X],
        "t": m.tvalues, "p": m.pvalues, "CI low": ci[0], "CI high": ci[1]})
    vs = pd.DataFrame({"VIF": [vif(Xm.values, i + 1) for i in range(len(X))]}, index=X)
    vs["Tolerance"] = 1 / vs.VIF
    coef = coef.join(vs).round(3); coef.to_csv(T + f"T5_regression_{tag}.csv")
    sw = stats.shapiro(m.resid); bp = het_breuschpagan(m.resid, Xm)
    summ = {"n": int(m.nobs), "predictors": len(X), "cases per predictor": round(m.nobs / len(X), 1),
        "R2": round(m.rsquared, 3), "Adj R2": round(m.rsquared_adj, 3), "F": round(m.fvalue, 2), "df": f"{int(m.df_model)},{int(m.df_resid)}",
        "F p": round(m.f_pvalue, 3), "Durbin-Watson": round(durbin_watson(m.resid), 2),
        "Shapiro-Wilk p (residuals)": round(sw.pvalue, 3), "Breusch-Pagan p": round(bp[1], 3),
        "max |std residual|": round(np.abs(zres).max(), 2), "max Cook's D": round(cook.max(), 3), "Cook's D > 4/n": int((cook > 4 / m.nobs).sum())}
    pd.Series(summ).to_frame("value").to_csv(T + f"T6_model_diagnostics_{tag}.csv")
    fig, ax = plt.subplots(1, 3, figsize=(12, 3.6))
    ax[0].scatter(m.fittedvalues, zres, color="#2b6cb0"); ax[0].axhline(0, color="grey", ls="--")
    ax[0].set(xlabel="Fitted values", ylabel="Studentized residual", title="Residuals vs fitted")
    sm.qqplot(m.resid, line="s", ax=ax[1]); ax[1].set_title("Normal Q-Q (residuals)")
    ax[2].stem(range(1, len(cook) + 1), cook); ax[2].axhline(4 / m.nobs, color="red", ls="--", lw=1)
    ax[2].set(xlabel="Case", ylabel="Cook's D", title="Cook's distance (red = 4/n)")
    fig.suptitle(f"Assumption plots - {tag}", y=1.02); fig.tight_layout(); fig.savefig(F + f"fig_residuals_{tag}.png", dpi=200, bbox_inches="tight"); plt.close(fig)
    return m, summ
mA, sA = reg(S, "intention", X_all, "students_all_n13")
mU, sU = reg(S[S.flag_non_user == "No"], "intention", X_all, "students_users_n10")

# ---------- 5. Figures ----------
# Likert diverging bars
fig, ax = plt.subplots(figsize=(9, 5)); cols5 = ["#b2182b", "#ef8a62", "#d9d9d9", "#67a9cf", "#2166ac"]
items = qs + ["intention", "recommend"]
pct = pd.DataFrame({q: S[q].value_counts().reindex(range(1, 6), fill_value=0) / len(S) * 100 for q in items}).T
for k, q in enumerate(items[::-1]):
    row = pct.loc[q]; left = -(row[1] + row[2] + row[3] / 2)
    for v, c in zip(range(1, 6), cols5):
        ax.barh(k, row[v], left=left, color=c, edgecolor="white"); left += row[v]
ax.set_yticks(range(len(items))); ax.set_yticklabels([f"{q}: {labels[q]}" for q in items[::-1]], fontsize=8)
ax.axvline(0, color="k", lw=.6); ax.set_xlabel("% of students (n=13); neutral centred")
ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=c) for c in cols5], labels=["1 SD", "2 D", "3 N", "4 A", "5 SA"], ncol=5, loc="upper center", bbox_to_anchor=(.5, 1.1), frameon=False, fontsize=8)
fig.tight_layout(); fig.savefig(F + "fig1_likert_students.png", dpi=200); plt.close(fig)
# login frequency
fig, ax = plt.subplots(figsize=(5.5, 3.5)); lf = S.login_freq.value_counts().reindex(["Never", "A few times per semester", "Monthly", "Weekly"], fill_value=0)
ax.bar(lf.index, lf.values, color="#2b6cb0"); ax.set(ylabel="Students (n=13)", title="Login frequency")
plt.setp(ax.get_xticklabels(), rotation=20, ha="right"); fig.tight_layout(); fig.savefig(F + "fig2_login_frequency.png", dpi=200); plt.close(fig)
# heatmap
fig, ax = plt.subplots(figsize=(8, 6.5)); im = ax.imshow(rA, cmap="RdBu_r", vmin=-1, vmax=1)
ax.set_xticks(range(len(cv))); ax.set_xticklabels(cv, rotation=45, ha="right"); ax.set_yticks(range(len(cv))); ax.set_yticklabels(cv)
for i in range(len(cv)):
    for j in range(len(cv)): ax.text(j, i, f"{rA.iloc[i, j]:.2f}", ha="center", va="center", fontsize=7)
fig.colorbar(im); ax.set_title("Pearson r, students (n=13)"); fig.tight_layout(); fig.savefig(F + "fig3_correlation_heatmap.png", dpi=200); plt.close(fig)

# ---------- 6. Print key results ----------
pd.set_option("display.width", 200)
print(pd.Series(chk)); print(rel); print(cat.to_string(index=False)); print(dS); print(dU)
print(pd.read_csv(T + "T3c_instructor_single_case.csv").T)
print(rA.round(2)); print(pA.round(3)); print(rU.round(2)); print(pU.round(3))
for tag in ["students_all_n13", "students_users_n10"]:
    print(tag); print(pd.read_csv(T + f"T5_regression_{tag}.csv", index_col=0)); print(pd.read_csv(T + f"T6_model_diagnostics_{tag}.csv", index_col=0).T.to_string())
