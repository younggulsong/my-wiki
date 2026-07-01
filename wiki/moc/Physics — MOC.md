---
type: moc
title: Physics — MOC
domain: [physics]
created: 2026-06-27
updated: 2026-06-27
---
# Physics — MOC

이 분야의 지도. 핵심 개념을 읽는 순서로 엮고, 아래 Dataview가 전체를 자동 목록화한다. (규칙: `WIKI_GUIDE.md` §6)

## 읽는 길 (핵심 줄기)
<!-- 개념이 쌓이면 읽는 순서·위계를 손으로 엮는다. 예:
- 통계역학: [[Entropy]] → [[Homeostasis]] -->

## 전체 개념 (자동)
```dataview
TABLE updated, tags
FROM "wiki/concepts"
WHERE contains(domain, "physics")
SORT updated DESC
```

## 최근 갱신 (자동)
```dataview
LIST
FROM "wiki/concepts"
WHERE contains(domain, "physics")
SORT updated DESC
LIMIT 10
```
