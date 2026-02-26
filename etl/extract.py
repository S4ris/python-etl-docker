def extract(log_path):
	with open(log_path,"r") as f:
		return f.readlines()
