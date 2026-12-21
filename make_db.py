import sqlite3
import pandas as pd

# 코드·번호는 계산용 숫자가 아니라서 전부 글자로 읽고, 좌표만 숫자로 바꾼다
df = pd.read_csv("sangga.csv", encoding="utf-8", dtype=str)
df["경도"] = pd.to_numeric(df["경도"])
df["위도"] = pd.to_numeric(df["위도"])

con = sqlite3.connect("daegu.db")
df.to_sql("shops", con, if_exists="replace", index=False)
con.close()

print("DB 만들기 완료:", len(df), "행")