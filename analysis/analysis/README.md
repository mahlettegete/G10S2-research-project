# analysis/ - e-SHE adoption study

Rerun everything: `python scripts/run_analysis.py` (needs pandas, scipy, statsmodels, matplotlib).
SPSS equivalents are in `syntax/` (run 01 to 04 in order; the SPSS output was not generated here, the numbers come from the Python script).

| Folder | Content |
|---|---|
| data/clean | cleaned inputs plus `students_scored.csv` (with PE) |
| data/raw | leave empty: raw exports stay with Mahlet and may contain timestamps |
| syntax | SPSS .sps files |
| scripts | Python pipeline |
| tables | T0-T6 as CSV |
| figures | fig1 Likert, fig2 login frequency, fig3 correlation heatmap, residual plots |
| codebook.md, results_summary.md | variable definitions; findings and limitations |

Do not commit instructor free text or anything that could identify the single instructor.
