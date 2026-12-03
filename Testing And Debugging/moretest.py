import sqlite3, subprocess, sys

subprocess.run([sys.executable, "processor.py"])
con = sqlite3.connect(r"C:\Users\Joseph\Documents\ABSAScraper\\Data\ABSA.db")
print(con.execute("SELECT COUNT(*) FROM rawdata").fetchall())
con.close()