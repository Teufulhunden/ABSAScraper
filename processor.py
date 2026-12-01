from transformers import pipeline
from categorizer import getcategory
from setfit import AbsaModel
import os, sqlite3, pandas as pd

access_token = os.getenv("HF_token_key")

model = AbsaModel.from_pretrained(
    "tomaarsen/setfit-absa-bge-small-en-v1.5-restaurants-aspect",
    "tomaarsen/setfit-absa-bge-small-en-v1.5-restaurants-polarity",
    token=access_token,
)
con = sqlite3.connect(r"C:\Users\Joseph\Documents\ABSAScraper\ABSA.db")
cur = con.cursor()

reviews = pd.read_sql("SELECT review FROM rawdata", con)

rows = reviews["review"].tolist()
preds = model.predict(rows)

for review_text, pred in zip(rows, preds):
    cur.execute("INSERT INTO workingdata (review) VALUES (?)", (review_text,))
    for item in pred:
        cur.execute(
            "INSERT INTO workingdata (section, scores) VALUES (?, ?)",
            (getcategory(item["span"]), item["polarity"])
        )

con.commit()

