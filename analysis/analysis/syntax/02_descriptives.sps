* 02_descriptives.sps
FREQUENCIES VARIABLES=gender program_level campus training_received used_eshe learned_via duration_used login_freq
  /BARCHART PERCENT.
DESCRIPTIVES VARIABLES=Q01 TO Q09 PE intention recommend login_freq_code
  /STATISTICS=MEAN STDDEV MIN MAX.
* Users only (exclude 3 flagged non-users).
TEMPORARY.
SELECT IF (flag_non_user = 'No').
DESCRIPTIVES VARIABLES=Q01 TO Q09 PE intention recommend login_freq_code
  /STATISTICS=MEAN STDDEV MIN MAX.
