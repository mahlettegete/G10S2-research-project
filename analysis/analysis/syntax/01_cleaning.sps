* 01_cleaning.sps - import and prepare students_clean.csv.
* Edit the path in FILE= to your local copy.
GET DATA /TYPE=TXT /FILE='data/clean/students_clean.csv' /ENCODING='UTF8'
  /DELIMITERS=',' /QUALIFIER='"' /FIRSTCASE=2 /VARIABLES=
  respondent_id A5 consent A3 used_eshe A3 training_received A3 gender A6
  program_level A15 campus A12 learned_via A40 duration_used A20
  Q01 F1 Q02 F1 Q03 F1 Q04 F1 Q05 F1 Q06 F1 Q07 F1 Q08 F1 Q09 F1
  login_freq A30 intention F1 recommend F1 challenges A300 suggestions A300
  collection_date A10 duration_code F1 login_freq_code F1 flag_non_user A3.
DATASET NAME students WINDOW=FRONT.
VARIABLE LEVEL Q01 TO Q09 intention recommend duration_code login_freq_code (ORDINAL).
VARIABLE LEVEL gender campus training_received used_eshe flag_non_user (NOMINAL).
VALUE LABELS Q01 TO Q09 intention recommend 1 'Strongly disagree' 2 'Disagree' 3 'Neutral' 4 'Agree' 5 'Strongly agree'.
VALUE LABELS login_freq_code 1 'Never' 2 'A few times per semester' 3 'Monthly' 4 'Weekly'.
VALUE LABELS duration_code 1 'Never' 2 '<3 months' 3 '3-6 months' 4 '7-12 months' 5 '>12 months'.

* Checks: duplicates, range, missing.
FREQUENCIES VARIABLES=Q01 TO Q09 intention recommend /FORMAT=NOTABLE /STATISTICS=MINIMUM MAXIMUM.
MATCH FILES /FILE=* /BY respondent_id /FIRST=PrimaryFirst.
FREQUENCIES PrimaryFirst.

* Scale scores. Only PE is reliable (alpha=.96); FC and SI had negative alpha, so Q05-Q09 stay as single items.
COMPUTE PE = MEAN(Q01, Q02, Q03).
VARIABLE LABELS PE 'Performance expectancy (mean Q01-Q03)'.
EXECUTE.
RELIABILITY /VARIABLES=Q01 Q02 Q03 /SCALE('PE') ALL /MODEL=ALPHA /SUMMARY=TOTAL.
RELIABILITY /VARIABLES=Q05 Q07 Q08 /SCALE('FC') ALL /MODEL=ALPHA.
RELIABILITY /VARIABLES=Q06 Q09 /SCALE('SI') ALL /MODEL=ALPHA.
SAVE OUTFILE='data/clean/students_scored.sav'.
