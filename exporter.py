import sqlite3
import pandas as pd
from main import getsetting

con = sqlite3.connect(r"C:\Users\Joseph\Documents\ABSAScraper\ABSA.db")

df = pd.read_sql_query("SELECT section, averagereview, averagescore FROM finaldata", con)
print(df)

df.to_excel()
