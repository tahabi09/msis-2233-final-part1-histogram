# MSIS 2233 Final Part 1 — Score Distribution Histogram

Alhamdulillah. Built with MUSE AI.

Score distribution for my MSIS 2233 Final Exam Part 1 (Fall 2026), delivered
on Examind. 51 submissions, mean 78.4%, median 80.7%.

![Score distribution histogram](final-part1-histogram.png)

Most students clustered in the 80s. The mean sitting below the median is
**left skew** — and for an exam, that is what you want to see: most students
did well, a few struggled. The mean alone rarely tells the story; the median
shows the typical student.

## Privacy note

Scores are published only as coarse bin counts (10-point bands), never as
individual scores, so no student's result can be identified from this chart
or the data file.

| Score band | Students |
| --- | ---: |
| Below 60 | 4 |
| 60–69 | 11 |
| 70–79 | 9 |
| 80–89 | 17 |
| 90–100 | 10 |

## Run it

```bash
pip install -r requirements.txt
python final_part1_histogram.py
```

This regenerates `final-part1-histogram.png` from the bin counts in
`data/bin-counts.csv`.

## License

GPL-3.0
