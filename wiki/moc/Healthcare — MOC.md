---
type: moc
title: Healthcare — MOC
domain: [healthcare]
created: 2026-06-28
updated: 2026-06-28
---
# Healthcare — MOC

이 분야의 지도. 헬스케어 AI 개념을 읽는 순서로 엮는다. (규칙: `WIKI_GUIDE.md` §6)

## 읽는 길 (핵심 줄기)

### AI 기반
- 배경: [[Agentic AI]] → [[Multi-Agent System]]
- 추론 패턴: [[ReAct]] · [[Chain of Thought]]
- 안전 메커니즘: [[Human-in-the-Loop]]

### 헬스케어 응용
- 개요: [[Agentic AI in Healthcare]]
- 임상 도메인: 종양학·방사선과·응급의학·재활 (→ [[Agentic AI in Healthcare]])

### 신뢰성 · 안전
- [[Human-in-the-Loop]] — 임상 안전성의 핵심 요건
- [[Hallucination]] — 임상 환경에서 치명적 위험

## 전체 개념 (자동)
```dataview
TABLE updated, tags
FROM "wiki/concepts"
WHERE contains(domain, "healthcare")
SORT updated DESC
```
