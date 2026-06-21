Credit Risk Default Prediction Dataset
======================================

Synthetic dataset generated for the Innovexa Catalyst machine-learning hard task.

Files
-----
- application.csv: application-level applicant and loan request data for train + test ids.
- bureau.csv: credit bureau features for train + test ids.
- previous_loans.csv: one-to-many previous loan history by applicant.
- payments.csv: one-to-many repayment behavior records by applicant.
- credit_card.csv: one-to-many credit card usage records by applicant.
- train_labels.csv: training target with id and default_12m.
- test.csv: holdout ids with no target.
- dataset_summary.json: row counts, schema, target rate, and generation notes.

Modeling Target
---------------
default_12m: 1 means the applicant is likely to default in the next 12 months; 0 means non-default.
Training default rate: 12.83%.

Important Notes
---------------
- Join all feature tables by id.
- One-to-many files should be aggregated before merging into a modeling table.
- Use application_date, loan/payment/card dates, and prediction_date carefully to avoid leakage.
- Non-key missing values are intentional and should be handled during EDA/preprocessing.
