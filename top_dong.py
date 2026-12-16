import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

df = pd.read_csv("sangga.csv", encoding="utf-8", low_memory=False)
cafe = df[df["상권업종소분류명"] == "카페"].copy()

# 같은 동 이름이 다른 구에 있을 수 있어서 '구 + 동'으로 묶기
cafe["지역"] = cafe["시군구명"] + " " + cafe["행정동명"]
top10 = cafe["지역"].value_counts().head(10)
print(top10)

top10.sort_values().plot(kind="barh")
plt.title("대구 카페 밀집 행정동 TOP 10")
plt.xlabel("카페 수")
plt.tight_layout()
plt.savefig("daegu_cafe_top10_dong.png", dpi=150)
plt.show()