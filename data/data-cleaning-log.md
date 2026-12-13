# Data cleaning and anonymization log

Raw exports are held by Mahlet Tegete and never edited. All changes below were made on copies.

| # | Applies to | Change | Reason |
|---|---|---|---|
| 1 | First 7 student + first 2 instructor submissions | Removed from the main dataset | Pilot test |
| 2 | All | Removed exact timestamp, kept submission date | Anonymity |
| 3 | All | Assigned IDs S001-S013 and I001 in order of submission | Anonymity |
| 4 | Instructors | Withheld rank, gender and college (only 1 instructor response) | Re-identification risk |
| 5 | All | Trimmed spaces; unified capitalisation and campus spelling ("4 kilo" -> "4 Kilo") | Consistency |
| 6 | All | Likert text -> 1-5; login frequency and duration also given numeric codes (text kept) | Ready for analysis |
| 7 | S010 | "just about a month" (typed under Other) -> "Less than 3 months" | Category recode |
| 8 | S008 | Truncated answer ("I n") set to blank; "how did you first learn" missing in the raw data | Incomplete answer |
| 9 | S002, S008, S013 | Flagged `flag_non_user = Yes`, kept | Never used e-SHE - group decision |

## Checks that passed
- Duplicate responses: none. Consent: all "Yes".
- For every student, "used e-SHE = No" matches "duration = Never".
- Every Likert answer mapped to 1-5.

## Noticed but not changed
- 7 of 13 students log in "Never" although 10 say they have used e-SHE. This is a result, not an error.
- Free-text answers were left as written.
