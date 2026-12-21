import sqlite3
import pandas as pd

df = pd.read_csv("population.csv", encoding="cp949")

pop = pd.DataFrame()
# "대구광역시 중구 (2711000000)" 에서 구·군 이름만 꺼내기 (첫 줄 '대구광역시 전체'는 NaN이 됨)
pop["시군구명"] = df["행정구역"].str.extract(r"대구광역시\s+([^\s(]+)")[0]
pop["총인구"] = df["2026년11월_총인구수"].str.replace(",", "").astype(int)
pop = pop.dropna()

con = sqlite3.connect("daegu.db")
pop.to_sql("population", con, if_exists="replace", index=False)
con.close()

print(pop.to_string(index=False))
print("합계:", pop["총인구"].sum())