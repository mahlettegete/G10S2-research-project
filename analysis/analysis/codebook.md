# Codebook (analysis variables)

| Variable | Meaning | Coding |
|---|---|---|
| Q01-Q03 | Usefulness / performance (improves performance, faster tasks, overall useful) | 1-5 Likert |
| PE | Performance expectancy = mean(Q01,Q02,Q03); alpha = .96 | 1-5 |
| Q04 | Ease of finding what I need (single-item ease of use) | 1-5 |
| Q05 | Reliable internet and device | 1-5 |
| Q06 | Others find it useful / encourage use | 1-5 |
| Q07 | AAU gave adequate training | 1-5 |
| Q08 | Technical support available | 1-5 |
| Q09 | College/department encourages use | 1-5 |
| Q10 | (instructors only) enough time and resources | 1-5 |
| intention | Intend to continue using e-SHE (**outcome in regressions**) | 1-5 |
| recommend | Would recommend e-SHE | 1-5 |
| login_freq_code | 1 Never, 2 A few times/semester, 3 Monthly, 4 Weekly | ordinal |
| duration_code | 1 Never, 2 <3 mo, 3 3-6 mo, 4 7-12 mo, 5 >12 mo | ordinal |
| flag_non_user | Said they never used e-SHE (S002, S008, S013) | Yes/No |

Construct grouping (PE, EE etc.) is the analyst's assumption; check it against the proposal.
FC (Q05,Q07,Q08) and SI (Q06,Q09) were tested as scales and rejected (alpha < 0), so those items are analysed singly.
