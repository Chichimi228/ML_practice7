import sqlite3
from datetime import datetime
import joblib
import pandas as pd

con = sqlite3.connect("iris.db")
df = pd.read_sql("SELECT * FROM input_data", con)
model, names = joblib.load("model.pkl")
preds = model.predict(df.drop(columns="id").values)
ts = datetime.now().isoformat()
con.executemany("INSERT INTO predictions VALUES (?, ?, ?)", [(int(i), names[p], ts) for i, p in zip(df["id"], preds)])
con.commit()
con.close()
print(f"{ts}: {len(preds)} predictions")
