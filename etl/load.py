import time
from db.connection import get_connection

def load(df):
	retries = 5
	delay = 3

	for attempt in range(retries):
		try:
			conn = get_connection()
			break
		except Exception:
			print(f"DB not ready, retrying {attempt+1}/{retries}...")
			time.sleep(delay)
	else:
		raise Exception("Database not available")


	cur = conn.cursor()

	try:
		cur.execute("""
			CREATE TABLE IF NOT EXISTS error_logs (
			message TEXT UNIQUE,
			log_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
			);
			""")
		conn.commit()

		for msg in df["message"]:
			cur.execute(
				"""
				INSERT INTO error_logs(message)
				VALUES (%s)
				ON CONFLICT DO NOTHING;
				""",
				(msg,)
			)
		conn.commit()

	except Exception as e:
		conn.rollback()
		raise e

	finally:
		cur.close()
		conn.close()
