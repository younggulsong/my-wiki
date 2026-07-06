---
type: concept
title: Agentic AI in Healthcare
aliases: [헬스케어 에이전틱 AI, 의료 AI 에이전트]
domain: [ai, healthcare]
tags: [헬스케어, 임상AI, 응용]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Agentic AI]]", "[[Multi-Agent System]]"]
relates_to: ["[[Human-in-the-Loop]]", "[[RAG]]", "[[Hallucination]]"]
sources: ["[[(2026) The Role of Agentic AI in Healthcare]]", "[[(2026) Agentic AI Systems in the Age of Generative Models]]"]
---
# Agentic AI in Healthcare

> 자율 목표 추구·행동 개시·적응적 의사결정을 갖춘 [[Agentic AI]]를 임상 환경에 적용한 분야 — 암 진단, 치료 계획, 응급 모니터링, 재활 코칭 등에서 의료진의 인지 부하를 줄이고 환자 결과를 개선한다.

## AI agent vs. Agentic AI in Healthcare

헬스케어 AI 문헌에서 두 용어가 혼용되지만 구분이 있다. **AI agent**는 좁게 정의된 과제를 수행하는 단일 자율 실체다 — 예를 들어 EHR에서 환자 일정을 자동 조율하는 시스템. **Agentic AI**는 여기서 더 나아가 복잡한 다단계 워크플로를 걸쳐 지속적으로 작동하며, 다수의 임상 서비스를 조율하고, 새로운 상황에 적응한다 — 예를 들어 재입원 위험이 높은 환자를 능동적으로 식별하고, 맞춤형 추적 계획을 수립해, 여러 임상 부서와 협조하는 시스템. Agentic AI의 **최소 기준**은 세 가지다: 자율적 운영(autonomous operation), 목표 지향적 행동(goal-directed behavior), 행동 개시(action initiation).

## 주요 적용 사례

**종양학(Oncology)**: GPT-Plan은 방사선 종양학자(Dosimetrist)·물리학자·치료 계획 에이전트를 다중 에이전트로 구성해 자궁경부암 치료 계획을 전문가 수준으로, 폐암 계획은 전문가를 초월하는 성능을 보였다. ChatExosome은 외소체 분광법으로 간세포암(HCC)을 94.1% 정확도로 진단했다.

**영상의학(Radiology)**: MultiMedRes는 LLM 기반 학습자 에이전트가 흉부 X선 데이터에서 제로샷 진단 추론을 수행해 SOTA 성능을 달성했다.

**응급의학(Emergency Medicine)**: TraumaTracker (2019)는 [[BDI Model]] 기반 두 에이전트(문서화 에이전트 + 알림 생성 에이전트)로 외상 처치를 보조, 9개월간 430건 이상의 외상 보고서를 생성하고 비정상 활력징후를 자율 알림했다.

**재활(Rehabilitation)**: 강화학습 기반 에이전트가 실시간 기술 평가와 자율 전략 최적화로 VR 재활 과제 난이도를 개인화했다.

## 한계와 과제

Collaco et al. (2026) 스코핑 리뷰(7개 연구)에 따르면, 현재 헬스케어 Agentic AI는 **미성숙 단계**다. 무작위 대조시험(RCT)은 1건에 불과하고 대부분 시뮬레이션·탐색적 연구다. 주요 과제: (1) 좁은 적용 범위와 데이터 의존성, (2) 해석가능성 부족([[Hallucination]] 위험), (3) 실세계 임상 검증 부재, (4) 표준화된 평가 지표 없음. [[Human-in-the-Loop]]는 이 한계를 보완하는 필수 안전장치로, 고위험 임상 결정에서는 규제 요건화가 논의된다.

## 관계
- [[Agentic AI]]의 임상 도메인 응용이다.
- [[Multi-Agent System]]이 여러 임상 전문가 역할을 분산 처리한다.
- [[Human-in-the-Loop]]는 임상 안전성의 핵심 요건이다.
- [[RAG]]로 최신 임상 가이드라인과 의학 문헌을 실시간 주입한다.
- [[Hallucination]]은 임상 환경에서 치명적이므로 검증 레이어가 필수다.

## 출처
- [[(2026) The Role of Agentic AI in Healthcare]]
- [[(2026) Agentic AI Systems in the Age of Generative Models]]
