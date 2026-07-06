---
type: concept
title: Agent Card
aliases: [에이전트 카드, Agentic Cards, 에이전트 명세서]
domain: [ai]
tags: [에이전트, 문서화, 거버넌스, 설명가능성]
origin: commissioned
created: 2026-07-03
updated: 2026-07-03
builds_on: ["[[Agentic AI]]"]
relates_to: ["[[Human-in-the-Loop]]", "[[Tool Use]]"]
sources: ["[[(2026) The 2025 AI Agent Index]]"]
---
# Agent Card

> AI 에이전트 시스템의 동작 메커니즘, 자율성 레벨, 허용된 도구의 권한 범위, 예외 처리 및 가드레일 정보를 투명하게 기술하는 표준 문서화 프레임워크.

기존 AI 모델의 속성을 기록하는 Model Card나 정적 소프트웨어 시스템 중심의 System Card와 달리, **Agent Card**는 동적으로 자율 동작하며 외부 환경(OS, 웹, 데이터베이스 등)에 직접적 물리 변화를 유발하는 [[Agentic AI]]의 고유 리스크를 설명하기 위해 제안되었다.

Agent Card에 필수적으로 포함되는 주요 핵심 영역은 다음과 같다:
1. **자율성 범위 및 제어 권한**: 에이전트가 단독으로 의사결정을 내릴 수 있는 자율성의 깊이와 인간의 개입 루프([[Human-in-the-Loop]]) 및 비상 정지(Emergency Stop) 작동 기준을 정의한다.
2. **도구 인벤토리 및 인터랙션 수준**: 에이전트가 호출할 수 있는 도구([[Tool Use]]) 목록과 각 도구의 시스템 쓰기 권한 범위(Read-Only vs. Read-Write)를 명확히 고지한다.
3. **환경 식별 프로토콜**: 에이전트가 웹에 접근할 때 자신이 AI 에이전트임을 고지하고 통신 표준(예: User-Agent 식별자)을 준수하는지 기재한다.
4. **안전성 평가 및 샌드박싱**: 악의적 도구 남용, 권한 에스컬레이션, 데이터 유출 등을 차단하기 위한 격리된 샌드박싱 환경 명세 및 에이전트 특화 안전성 검증 결과를 문서화한다.

이 문서화 체계는 에이전트 도입에 따른 노동 환경 침해, 예측 불가능한 도구 호출의 폭주, 보안 구멍(Vulnerabilities) 등 새롭게 대두되는 다차원적 사회기술적(Sociotechnical) 위험을 방지하고 에이전트의 책임성(Accountability)을 강화하는 실무적 규제 수단으로 작용한다.

## 관계
- [[Agentic AI]]의 실제 배포 및 통제를 위한 핵심 문서화 규격이다.
- 에이전트가 실행하는 [[Tool Use]]의 부작용을 사전에 모니터링할 수 있도록 돕는다.
- 메타인지 레이어에 있는 [[Human-in-the-Loop]] 통제권 강화를 실현하기 위한 진입 장치다.

## 출처
- [[(2026) The 2025 AI Agent Index]]
