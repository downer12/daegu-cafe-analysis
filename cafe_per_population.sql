-- 대구 구·군별 인구 1만 명당 카페 수
SELECT s.시군구명,
       COUNT(*) AS 카페수,
       p.총인구,
       ROUND(COUNT(*) * 10000.0 / p.총인구, 1) AS 만명당카페수
FROM shops s
JOIN population p ON s.시군구명 = p.시군구명
WHERE s.상권업종소분류명 = '카페'
GROUP BY s.시군구명, p.총인구
ORDER BY 만명당카페수 DESC;