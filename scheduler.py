import subprocess
import time

while True:
    subprocess.run(["python", "predict.py"])
    time.sleep(300)
