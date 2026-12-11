# data/ - e-SHE survey data (main study)

**Owner:** Mahlet Tegete (Member 3 - data management and collection coordination)
**Study:** Factors affecting the adoption of the e-SHE platform among students and instructors at Addis Ababa University (AAU). Quantitative cross-sectional survey (Google Forms, student and instructor versions).

## Files

| File | What it is |
|---|---|
| `cleaned/students_clean.csv` | Anonymized main-study student responses (13 rows) |
| `cleaned/instructors_clean.csv` | Anonymized main-study instructor response (1 row) |
| `eSHE_dataset_anonymized.xlsx` | Same data in Excel, plus a `Variables` sheet (question wording and coding), the cleaning log, and a `Coverage` sheet (counts calculated with formulas) |
| `data-collection-log.md` | How, when and from whom data was collected; coverage; deviations from the proposal |
| `data-cleaning-log.md` | Every incomplete/duplicate check and anonymization step |

## At a glance (export of Dec 8-11, 2026)
- **Main study:** 13 students (10 female, 3 male; all undergraduate; 7 from "4 Kilo") and **1 instructor**.
- **Pilot test (not included):** the first 7 student and first 2 instructor submissions. They were removed from this dataset and are not analysed.
- No duplicates. One incomplete student answer (S008). Three students say they never used e-SHE (S002, S008, S013; flagged `flag_non_user = Yes`, kept).

## Notes for analysts
- Use all rows in the cleaned files (pilot rows are already removed).
- Likert answers are coded 1-5 (5 = strongly agree); see the `Variables` sheet for the question behind each `Q01`, `Q02`, ... column.
- Please do not edit the data; send corrections to Member 3.

## Anonymity
The forms did not collect names or emails. Exact submission times were removed (date only). Because only one instructor answered the main survey, **instructor rank, gender and college are withheld**: they would identify that person. Raw exports are held by Member 3 and are available to the instructor on request. Report instructor results only as a single anonymous case.

## Coverage limits (see `data-collection-log.md` for details)
1. Very small sample: 13 students and 1 instructor, compared with about 385 from the proposal's sample-size formula.
2. Respondents came from links shared through group members (convenience), not stratified random sampling; no postgraduate students.
3. The "College" question was answered with campus names (4 Kilo, 5 Kilo, 6 Kilo, Sefereselam, Lideta).
4. Noted for the group: the questionnaires have no digital-literacy item, and the pilot had 9 respondents instead of about 30.
