import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

con = sqlite3.connect("daegu.db")
query = """
SELECT s.시군구명,
       ROUND(COUNT(*) * 10000.0 / p.총인구, 1) AS 만명당카페수
FROM shops s
JOIN population p ON s.시군구명 = p.시군구명
WHERE s.상권업종소분류명 = '카페'
GROUP BY s.시군구명, p.총인구
ORDER BY 만명당카페수 DESC
"""
df = pd.read_sql_query(query, con)
con.close()
print(df.to_string(index=False))

ax = df.plot(kind="bar", x="시군구명", y="만명당카페수", legend=False)
ax.set_title("대구 구·군별 인구 1만 명당 카페 수")
ax.set_xlabel("")
ax.set_ylabel("카페 수 (인구 1만 명당)")
plt.xticks(rotation=0)
for i, v in enumerate(df["만명당카페수"]):
    ax.text(i, v + 1, str(v), ha="center")
plt.tight_layout()
plt.savefig("daegu_cafe_per_10k.png", dpi=150)
plt.show()