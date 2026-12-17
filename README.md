# Salary Estimator

Estimates yearly base pay from job title, age, education, department, seniority and review score, using an XGBoost regressor.

![Screenshot](docs/screenshot.png)

## Run it

You need Python 3.13.

```bash
pip install -r requirements.txt
python app.py
```

Open http://localhost:5001.

## Accuracy

Average of 5-fold cross-validation, where each record is scored by a model that never saw it:

- R2: 0.827
- Average error (USD): 8383.743

The data set is a small public sample, so treat the result as a rough guide.

## Train it again

```bash
python train.py
```

This reads `data/glassdoor_pay.csv`, prints the scores above and saves `model.joblib`.

## Tests

```bash
pip install pytest
python -m pytest
```

## Files

| File | What it does |
| --- | --- |
| `app.py` | The web page |
| `fields.py` | The questions on the form |
| `train.py` | Trains and scores the model |
| `notebooks/exploration.ipynb` | The first experiments that led to this app |

## Licence

Code: MIT, © 2026 Shabbir Ezzuddin Malegaonwala. The data set is a public one and belongs to its authors.
