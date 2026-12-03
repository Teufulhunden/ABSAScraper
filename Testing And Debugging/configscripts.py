# import requests, sqlite3, os, pandas as pd
#
# con = sqlite3.connect("ABSA.db")
# cur = con.cursor()
# cur.executescript("""
#     DROP TABLE IF EXISTS workingdata;
#     DROP TABLE IF EXISTS finaldata;
#
#     CREATE TABLE IF NOT EXISTS rawdata (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         review TEXT,
# #         rating TEXT,
# #         date TEXT
# #     );
# #
# #     CREATE TABLE IF NOT EXISTS workingdata (
# #         id INTEGER PRIMARY KEY AUTOINCREMENT,
# #         item TEXT,
# #         section TEXT,
# #         review TEXT,
# #         scores TEXT
# #     );
# #
# #     CREATE TABLE IF NOT EXISTS finaldata (
# #         id INTEGER PRIMARY KEY AUTOINCREMENT,
# #         section TEXT,
# #         averagereview,
# #         averagescore
# #     )
# # """)
# # con.commit()
# #
# import torch
# print("PyTorch version:", torch.__version__)
# print("CUDA available:", torch.cuda.is_available())