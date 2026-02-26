from etl.extract import extract
from etl.transform import transform
from etl.load import load
import os

def main():

	lines = extract("data/app.log")
	df = transform(lines)
	load(df)
	print("Pipeline executed successfully.")

if __name__ == "__main__":
	main()

