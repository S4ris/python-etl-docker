import pandas as pd

def transform(lines):
	errors = [line.strip() for line in lines if "ERROR" in line]
	df = pd.DataFrame(errors, columns=["message"])
	df["log_time"] = pd.Timestamp.now()
	return df
