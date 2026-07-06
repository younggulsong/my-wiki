---
type: moc
title: Automation — MOC
domain: [automation]
created: 2026-06-27
updated: 2026-07-04
---
# Automation — MOC

이 분야의 지도. 핵심 개념을 읽는 순서로 엮고, 아래 Dataview가 전체를 자동 목록화한다. (규칙: `WIKI_GUIDE.md` §6)

## 읽는 길 (핵심 줄기)
- 산업 제어 패러다임의 진화: [[Agentic AI]] ➔ [[Intent-Based Automation]] (의도 기반 자동화 제어)

## 전체 개념 (자동)
```dataview
TABLE updated, tags
FROM "wiki/concepts"
WHERE contains(domain, "automation")
SORT updated DESC
```

## 최근 갱신 (자동)
```dataview
LIST
FROM "wiki/concepts"
WHERE contains(domain, "automation")
SORT updated DESC
LIMIT 10
```
