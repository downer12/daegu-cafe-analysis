import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

df = pd.read_csv("sangga.csv", encoding="utf-8", low_memory=False)

cafe = df[df["상권업종소분류명"] == "카페"]
print("대구 카페 수:", len(cafe))

counts = cafe["시군구명"].value_counts()
print(counts)

counts.plot(kind="bar")
plt.title("대구 구·군별 카페 수")
plt.ylabel("카페 수")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("daegu_cafe_by_gu.png", dpi=150)
plt.show()