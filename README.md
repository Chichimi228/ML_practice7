# Iris Batch Prediction Pipeline

Reads iris data from SQLite, predicts with a trained model, writes results to the `predictions` table. Runs every 5 minutes.

## Run

```bash
pip install -r requirements.txt
python init_db.py
python train.py
python predict.py
python scheduler.py
```

## Cron (alternative to scheduler.py)

```
*/5 * * * * cd /path/to/iris-batch && python predict.py >> cron.log 2>&1
```

## Tables

- `input_data`: id, sepal_length, sepal_width, petal_length, petal_width
- `predictions`: id, prediction, prediction_timestamp
