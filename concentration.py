import pandas as pd

df = pd.read_csv("sangga.csv", encoding="utf-8", low_memory=False)
cafe = df[df["상권업종소분류명"] == "카페"]

rows = []
for gu, g in cafe.groupby("시군구명"):
    by_dong = g["행정동명"].value_counts()
    total = len(g)
    top3 = by_dong.head(3).sum()
    rows.append({
        "구군": gu,
        "카페수": total,
        "행정동수": len(by_dong),
        "상위3개동_카페수": top3,
        "상위3개동_비율(%)": round(top3 / total * 100, 1),
        "1위동": by_dong.index[0],
        "1위동_비율(%)": round(by_dong.iloc[0] / total * 100, 1),
    })
res = pd.DataFrame(rows).sort_values("상위3개동_비율(%)", ascending=False)
print(res.to_string(index=False))