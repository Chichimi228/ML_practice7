import sqlite3
from sklearn.datasets import load_iris

X = load_iris().data
con = sqlite3.connect("iris.db")
con.execute("DROP TABLE IF EXISTS input_data")
con.execute("CREATE TABLE input_data (id INTEGER PRIMARY KEY, sepal_length REAL, sepal_width REAL, petal_length REAL, petal_width REAL)")
con.execute("CREATE TABLE IF NOT EXISTS predictions (id INTEGER, prediction TEXT, prediction_timestamp TEXT)")
con.executemany("INSERT INTO input_data (sepal_length, sepal_width, petal_length, petal_width) VALUES (?, ?, ?, ?)", X.tolist())
con.commit()
con.close()
