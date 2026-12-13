* 03_correlation.sps - Pearson, all students (n=13).
CORRELATIONS /VARIABLES=PE Q04 Q05 Q06 Q07 Q08 Q09 intention recommend login_freq_code
  /PRINT=TWOTAIL NOSIG /MISSING=PAIRWISE.
* Sensitivity: users only (n=10).
TEMPORARY.
SELECT IF (flag_non_user = 'No').
CORRELATIONS /VARIABLES=PE Q04 Q05 Q06 Q07 Q08 Q09 intention recommend login_freq_code
  /PRINT=TWOTAIL NOSIG /MISSING=PAIRWISE.
