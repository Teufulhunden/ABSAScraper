import requests, sqlite3, configparser, os, pandas as pd, ast
from datetime import date, timedelta
from pathlib import Path

settings = configparser.ConfigParser(interpolation=None)
settings.read(Path('C:\\Users\\Joseph\\Documents\\ABSAScraper\\Data\\settings.ini'))
kl = ast.literal_eval(settings['settings']['urls'])

#forming the database
con = sqlite3.connect("ABSA.db")
cur = con.cursor()
cur.executescript("""
    DROP TABLE IF EXISTS rawdata;
    DROP TABLE IF EXISTS workingdata;
    DROP TABLE IF EXISTS finaldata;

    CREATE TABLE IF NOT EXISTS rawdata (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        review TEXT,
        rating TEXT,
        date TEXT
    );
    
    CREATE TABLE IF NOT EXISTS workingdata (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item TEXT,
        section TEXT,
        review TEXT,
        scores TEXT
    );
    
    CREATE TABLE IF NOT EXISTS finaldata (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        section TEXT,
        averagereview,
        averagescore
    )
""")
con.commit()

#scraping from yelp
for item in kl:
    url = item
    querystring = {"business":url,"sort_by":"newest","page_size":"49"}
    headers = {"API-Key": os.getenv("omkar_api_key")}
    data = requests.get("https://yelp-scraper.omkar.cloud/businesses/reviews", headers=headers, params=querystring).json()
    simplified = [{"rating": r["rating"], "text": r["text"], "date": r["date"]} for r in data["reviews"]]
    for r in data["reviews"]:
        if date.fromisoformat(r["date"]) >= date.today() - timedelta(days=(float(settings['settings']['reviewlength'])*30)):
            cur.execute(
                "INSERT INTO rawdata (review, rating, date) VALUES (?, ?, ?)",
                (r.get("text", ""), r.get("rating", ""), r.get("date", ""))
            )

df = pd.read_sql('SELECT rating FROM rawdata', con)
df['rating'] = pd.to_numeric(df['rating'], errors='coerce')
avg = df['rating'].mean()

con.commit()
con.close()
