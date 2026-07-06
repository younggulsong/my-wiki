---
type: concept
title: Multi-Agent System
aliases: [MAS, 멀티에이전트 시스템, 다중 에이전트]
domain: [ai]
tags: [에이전트, 분산시스템, 협력]
origin: commissioned
created: 2026-06-28
updated: 2026-07-04
builds_on: ["[[Agentic AI]]", "[[Chain of Thought]]"]
relates_to: ["[[World Model]]", "[[RAG]]", "[[Model Context Protocol (MCP)]]"]
sources: ["[[(2026) From Large AI Models to Agentic AI]]", "[[(2026) Exploring Agentic Visual Analytics]]"]
---
# Multi-Agent System

> 여러 자율 에이전트가 각자의 역할과 추론 전략을 가지고 협력·경쟁해 단일 에이전트로는 해결하기 어려운 복잡한 작업을 처리하는 아키텍처.

단일 에이전트 시스템은 두 가지 고유한 한계를 가진다. **경로 제약(path limitation)**: 하나의 추론 흐름으로만 문제를 접근해 최적해를 놓칠 수 있다. **단일 관점 편향(single-mode bias)**: 동일한 모델이 생성과 검증을 동시에 하면 오류를 스스로 발견하기 어렵다. Multi-Agent System은 역할 분리와 관점 다양화로 이 한계를 극복한다.

에이전트 간 상호작용 방식은 세 가지로 분류된다:

**비순서적 보완 협력(Unordered Complementary)**: 고정된 순서 없이 에이전트들이 자유롭게 정보·전략을 공유한다. 다양한 관점에서 복잡한 문제를 분석해 전체 추론 능력을 높인다.

**순서적 보완 협력(Ordered Complementary)**: 에이전트 A의 출력이 에이전트 B의 입력이 되는 파이프라인 구조. 정보 흐름이 명확하고 효율적이며, 역할 특화로 각 단계의 품질이 높아진다.

**적대적 협력(Adversarial)**: 에이전트들이 서로의 추론을 비판·도전한다. 게임 이론적 학습을 통해 개별 에이전트의 추론 능력과 시스템 전체의 견고성을 동시에 강화한다.

CommLLM 같은 구현체에서는 MDR(Multi-agent Data Retrieval)·MCP(Multi-agent Collaborative Planning)·MER(Multi-agent Evaluation and Reflection) 세 모듈이 각각 지식 검색·계획·평가·반성을 담당해 "입력→추론→피드백→최적화"의 닫힌 루프를 형성한다. 에이전트 간 통신 표준화에는 [[Model Context Protocol (MCP)]]가 활용된다.

### 멀티 에이전트 역할 정형화 체계 (Role-Workflow)
복잡한 파이프라인(예: 데이터 분석 및 소프트웨어 생산 라이프사이클)을 완전히 자율화하기 위해 현대 멀티 에이전트 시스템은 역할을 4가지 차원으로 정형화하여 협업한다:
1. **PLANNER (계획자)**: 사용자의 상위 분석 목표를 구체적인 하위 태스크 시퀀스로 해체하고 작업 워크플로우를 설계 및 조율한다.
2. **CREATOR (생성자)**: 계획된 구조에 따라 실제 코드, 마크다운 텍스트, 시각 구조물 등을 생성하고 도구([[Tool Use]])를 직접 트리거하여 실행한다.
3. **REVIEWER (검증자)**: 생성된 결과물의 실행 비용, 의미론적 정합성, 규칙 준수 여부, 심미성 등을 엄격히 심사 및 평가하여 수정 의견(Self-Reflection)을 보낸다.
4. **CONTEXT MANAGER (맥락 관리자)**: 대화 이력, 툴 프로필, 데이터 스키마 정보 등 동적으로 갱신되는 중간 상태들을 영속적으로 유지 및 에이전트 간 정렬(Alignment)한다.

## 관계
- [[Agentic AI]]를 복수 에이전트로 확장한 구조다.
- [[Model Context Protocol (MCP)]]가 에이전트 간 정보 교환을 표준화한다.
- [[World Model]]은 다른 에이전트의 행동까지 예측하는 데 활용된다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
- [[(2026) Exploring Agentic Visual Analytics]]
