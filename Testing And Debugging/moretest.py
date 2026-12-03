import requests, sqlite3, configparser, os, pandas as pd
from pathlib import Path

settings = configparser.ConfigParser(interpolation=None)
settings.read(Path('C:\\Users\\Joseph\\Documents\\ABSAScraper\\Data\\settings.ini'))

print(settings.sections())