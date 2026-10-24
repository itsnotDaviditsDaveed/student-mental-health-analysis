# Student Mental Health Survey (pandas)

**Tools:** Python · pandas · Plotly · Jupyter

One of my first pandas projects. It uses a survey of 101 university students about depression, anxiety, panic attacks, and whether they sought treatment, along with their course, year, and CGPA.

## Key Findings

- **63% of students (64 of 101) reported at least one condition:** depression (35), anxiety (34), or panic attacks (33).
- **Very few sought help.** Only 6 students sought treatment, all of them from the depression group (6 of 35).
- **Depression showed up in every GPA band above 2.5.** Students with a 3.50–4.00 CGPA had a lower depression rate (13 of 48) than those at 3.00–3.49 (19 of 43).
- **The average age was about 21.**

## What I Practiced

- Loading and inspecting data (`shape`, `unique`, `value_counts`)
- Filtering with boolean conditions and `query`
- `groupby` aggregations by course, year, and gender
- Early Plotly charts

## Files

- `Student Mental Health/Notebooks/`: notebooks
- `Student Mental Health/Data/Student Mental health.csv`: dataset
- `Student Mental Health/Docs/Questions.txt`: question list and answers

**Data source:** Student Mental Health survey, Kaggle
