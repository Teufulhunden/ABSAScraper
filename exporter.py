import sqlite3, configparser
import pandas as pd
from pathlib import Path

con = sqlite3.connect(r"C:\Users\Joseph\Documents\ABSAScraper\ABSA.db")
settings = configparser.ConfigParser(interpolation=None)
settings.read(Path('C:\\Users\\Joseph\\Documents\\ABSAScraper\\Data\\settings.ini'))

df0 = pd.read_sql_query("SELECT section, averagereview, averagescore FROM finaldata", con)
df1 = pd.read_sql_query("SELECT review, rating, date FROM rawdata", con)

name = settings["settings"]["name"].strip('"')

df0.to_excel(f"{name}_reviewsentiment.xlsx", index=False)
df1.to_excel(f"{name}_allreviews.xlsx", index=False)
