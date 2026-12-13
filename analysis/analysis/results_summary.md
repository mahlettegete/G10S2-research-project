# Results summary (draft for the report)

## What the data can and cannot support
- **Students: n = 13** (10 actual users, 3 flagged non-users). **Instructors: n = 1.**
- Instructors: only descriptive reporting of one anonymous case. Correlation and regression are mathematically impossible with n = 1.
- Students: all inferential results are **exploratory**. With n = 13, correlations need |r| >= .55 to reach p < .05, and the usual 10-15 cases per predictor allows only 1 predictor. The model below has 2 (6.5 cases per predictor), so treat it as illustrative, not as evidence about AAU students in general.
- Convenience sample (7 of 13 from 4 Kilo, undergraduates only): no generalisation.

## Data preparation
No duplicates, no out-of-range values, no missing Likert answers. Reliability: PE (Q01-Q03) alpha = .96. The planned facilitating-conditions (Q05, Q07, Q08) and social-influence (Q06, Q09) composites had negative alpha (-.02 and -.51), so those items are analysed one by one.

## Descriptives (students, n = 13)
- 77% female (10), 23% male (3); all undergraduate; 54% from 4 Kilo.
- 69% received no training; 77% say they have used e-SHE, yet 54% log in "Never", 38% a few times per semester, 8% weekly.
- Means (1-5): usefulness items 2.7-2.9, ease (Q04) 3.08, internet/device (Q05) 3.38 (highest), training (Q07) 2.46 and support (Q08) 2.54 (lowest), intention 2.69, recommend 2.77. Averages sit at or below neutral.
- Instructor (one case): usefulness items 3, 3, 3; training and support 4, 4; department encouragement 2; resources 2; intention 3.

## Pearson correlations (students, n = 13; table T4)
Significant at .05: PE-intention r = .57 (p = .043); PE-recommend r = .70 (p = .007); technical support Q08-intention r = .72 (p = .006); Q08-recommend r = .58 (p = .040); intention-recommend r = .86. Social support Q06 was borderline (r = .53 with intention, p = .064). Ease of use (Q04) was unrelated to intention (r = -.17). Users-only results (n = 10) point the same way but with larger p-values.

## Multiple regression, students (outcome = intention; table T5, T6)
Predictors: PE and Q04. n = 13: R2 = .55, adj. R2 = .46, F(2,10) = 6.09, p = .019. PE B = 0.82 (p = .007); Q04 B = -0.58 (p = .049). The negative Q04 sign is probably a suppression effect (its zero-order r is -.17), not a real "ease lowers intention" finding; do not interpret it substantively. Users-only (n = 10): R2 = .58, F(2,7) = 4.79, p = .049; PE p = .020; Q04 p = .084.

## Assumption checks
- Multicollinearity: VIF = 1.25, tolerance = .80 for both predictors (fine; limit VIF < 5).
- Independence: Durbin-Watson 2.24 (n = 13), 1.68 (n = 10).
- Normal residuals: Shapiro-Wilk p = .92 / .67. Homoscedasticity: Breusch-Pagan p = .37 / .38. With so few cases these tests have almost no power, so inspect the plots too.
- Outliers/influence: max |studentized residual| = 2.11; max Cook's D = 1.25 (n = 13), above 1, so at least one case is highly influential and the coefficients are unstable.
- Not checked: linearity beyond the residual plots (single 1-5 items are ordinal).

## Suggested wording for the limitations section
"Because only 13 students and one instructor responded, inferential tests are exploratory and have very low power; the regression is reported for transparency only."

## Items to confirm with the group
1. Is the outcome "intention" the right dependent variable (login frequency has little variation and is partly 'never' for users)?
2. Does the proposal map items to constructs as assumed (PE = Q01-03; EE = Q04)?
3. The instructor should approve how the small sample is handled (the collection log already plans this).
