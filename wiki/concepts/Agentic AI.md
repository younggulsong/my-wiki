---
type: concept
title: Agentic AI
aliases: [에이전틱 AI, Agent AI, 에이전트 AI]
domain: [ai]
tags: [에이전트, 자율시스템, LLM응용]
origin: commissioned
created: 2026-06-28
updated: 2026-07-04
builds_on: ["[[Transformer]]", "[[In-Context Learning]]", "[[Chain of Thought]]"]
relates_to: ["[[Multi-Agent System]]", "[[World Model]]", "[[RAG]]", "[[ReAct]]", "[[Tool Use]]", "[[BDI Model]]", "[[Human-in-the-Loop]]", "[[Agent Card]]", "[[Intent-Based Automation]]"]
sources: ["[[(2026) From Large AI Models to Agentic AI]]", "[[(2026) Agentic AI Systems in the Age of Generative Models]]", "[[(2026) The Role of Agentic AI in Healthcare]]", "[[(2026) The 2025 AI Agent Index]]", "[[(2026) Agentic AI in Engineering and Manufacturing]]", "[[(2025) Agentic AI for Intent-Based Industrial Automation]]", "[[(2024) Levels of AGI]]", "[[(2026) The Shift to Agentic AI]]", "[[(2026) Exploring Agentic Visual Analytics]]"]
---
# Agentic AI

> LAM(Large AI Model)이 수동적 응답을 넘어 자율적으로 계획·실행·자기최적화하는 패러다임 — 인식(Perception)·추론(Reasoning)·행동(Action)·기억(Memory)을 닫힌 루프로 통합한다.

기존 LLM은 입력이 들어오면 사전학습 지식으로 출력을 생성하는 **수동적(passive)** 구조다. Agentic AI는 여기서 세 가지를 추가해 **능동적(active)** 시스템으로 전환한다. 첫째, **계획(Planning)**: 복잡한 목표를 하위 작업으로 분해하고 실행 순서를 설계한다([[Chain of Thought]]·Tree-of-Thought 등). 둘째, **도구 호출([[Tool Use]])**: 검색엔진·코드 실행기·API 등 외부 도구를 직접 인보크해 실세계와 상호작용한다. 셋째, **메모리와 자기최적화**: 단기 메모리(진행 중 작업 상태)와 장기 메모리(과거 경험)를 통해 실행 결과를 반추하고 전략을 갱신한다.

![Agentic AI System Architecture](file:///Users/ygsong/MYPROJECTS/my_wiki/raw/images/agentic_ai_architecture.jpg)

Agentic AI 시스템의 핵심 모듈은 여섯 가지다: **Agent**(LLM이 핵심 추론 엔진), **[[World Model]]**(환경 시뮬레이션), **Planner**(작업 분해·실행 계획), **Knowledge Base**([[RAG]]·KG로 구성된 외부 지식), **Tools**(일반 도구·도메인 특화 도구), **Memory**(단기·장기 기억). 이 모듈들이 "입력→추론→도구→피드백→최적화" 루프를 형성한다.

```mermaid
graph LR
    User([User / Goal]) --> Core[Agent Core]
    Core --> Planner[Planner / LRM]
    Planner --> Tools[Tools / MCP]
    Tools --> Env[Environment]
    Env -->|Observation| World[World Model]
    World --> Core
    Core <--> Memory[(Memory / RAG)]
```

[[Multi-Agent System]]에서는 여러 에이전트가 협력(unordered/ordered complementary) 또는 경쟁(adversarial)해 단일 에이전트의 한계인 단일 관점 편향과 복잡 작업의 경로 제약을 극복한다.

LAM과 Agentic AI의 핵심 차이는 **실시간 적응성**이다. LAM은 학습 데이터의 패턴으로 추론하는 반면, Agentic AI는 환경 피드백을 받아 전략을 동적으로 조정한다. 이를 가능하게 하는 기반 기술로 [[Model Context Protocol (MCP)]]·[[Context Engineering]] 등이 부상하고 있다.

## AI agent vs. Agentic AI

문헌에서 두 용어가 혼용되지만 구분이 있다. **AI agent**는 좁게 정의된 과제를 수행하는 단일 자율 실체다. **Agentic AI**는 더 높은 수준의 자율성·적응성·조율 능력을 가지며, 개별 에이전트들이 구성 요소로 작동하는 **상위 패러다임**이다.

| 비교 차원 | 전통적 AI Agent | 현대적 Agentic AI |
| :--- | :--- | :--- |
| **자율성 범위** | 인간이 정의한 엄격한 조건-규칙 하에 동작 | 최소한의 인간 개입으로 자율적인 동작 실행 |
| **지시 수용** | 구체적인 명령 및 순차적 절차 지시 요함 | 구어체 수준의 상위 목표 및 의도([[Intent-Based Automation]]) 파싱 |
| **과제 성격** | 단기적이고 명확히 정의된 태스크 위주 | 장기적이며 환경의 불확실성이 큰 동적 골 해결 |
| **적응성** | 환경 변화 시 수동 프로그래밍 재조정 필요 | 환경 피드백과 오류 성찰(Self-Reflection)을 통한 자율 갱신 |
| **도구 활용** | 고정되거나 정적인 제한적 툴 연동 | 도구를 스스로 선택하여 호출하거나 하위 에이전트에 위임 |

Agentic AI의 최소 기준: (1) 자율적 운영, (2) 목표 지향적 행동, (3) 행동 개시(도구 호출 등). 장기 메모리나 다중 에이전트 협력은 자율성의 **정도**를 높이지만 최소 기준은 아니다.

## 3층 자율성 스택

자율성의 정도에 따라 세 층으로 구분할 수 있다.

**반응적 자율성(Reactive Autonomy)**: 환경 자극에 즉각 반응하는 가장 가벼운 레이어. 조건-행동 규칙으로 작동하며, 지연 없는 저지연 응답이 필요할 때 쓰인다. 복잡한 추론 없이 빠른 판단만 한다.

**심의적 자율성(Deliberative Autonomy)**: 계획 알고리즘·의미 추론·역사 메모리를 이용해 맥락적 결정을 내린다. [[Chain of Thought]]·[[ReAct]] 같은 추론 패턴이 이 레이어에서 작동한다.

**메타인지적 자율성(Meta-Cognitive Autonomy)**: 자신의 결정을 되돌아보고 전략을 바꾸거나 메모리를 재가중화하는 가장 높은 레이어. 이상 감지, 경로 재설계, 자기평가를 담당한다. [[Human-in-the-Loop]]는 이 레이어에서 윤리 한계나 이상 신호를 감지하면 사람에게 위임하는 방식으로 통합된다.

## 성능 수준과 자율성의 진화 로드맵

AI의 일반 지능 발달과 자율성의 배치는 성능(Performance, 깊이)과 일반성(Generality, 너비) 및 인간-AI 인터랙션 스타일에 따라 다차원적으로 진화한다 (DeepMind의 *Levels of AGI* 프레임워크 기준).

### 5단계 성능 레벨
1. **Emerging**: 미숙련 인간 수준 (예: ChatGPT, Llama 2 등 일반 모델의 기본 상태).
2. **Competent**: 숙련된 성인의 50번째 백분위수 수준 (특정 코딩/작성 태스크 달성).
3. **Expert**: 숙련된 성인의 90번째 백분위수 수준 (Grammarly, 이미지 생성 등).
4. **Exceptional**: 숙련된 성인의 99번째 백분위수 수준 (Deep Blue, AlphaGo 등).
5. **Superhuman (ASI)**: 100%의 인류를 능가하는 수준 (AlphaFold 등).

### 6단계 자율성 레벨 (Autonomy Levels)
* **Level 0 (No AI)**: 인간이 전적으로 수동 작업 수행.
* **Level 1 (AI as a Tool)**: 인간이 전반을 제어하고 AI는 부차적 작업만 처리 (예: 검색, 맞춤법).
* **Level 2 (AI as a Consultant)**: AI가 주체적으로 동작하지만 인간이 명시적으로 호출할 때만 구동 (예: 요약).
* **Level 3 (AI as a Collaborator)**: 인간과 AI의 대등한 협력 및 공동 조율.
* **Level 4 (AI as an Expert)**: AI가 인터랙션을 주도하고 인간은 피드백과 가이드만 제공.
* **Level 5 (AI as an Agent)**: 완전 자율 작동 에이전트.

실무 사용 실태 실증 분석(*The Shift to Agentic AI*)에 따르면, 현업 사용자들은 일회성 대화형 비서(Level 1~2)에서 스스로 도구를 선택하고 장기 계획을 실행하는 다단계 에이전틱 자율 워크플로우(Level 3~5)로 점진적 이행(Autonomy Shift)을 보이고 있다. 이는 다중 에이전트 동시 구동(Concurrency)과 반복 행동의 스킬화(Skills) 패턴으로 나타난다.

## 실배치 인터페이스 분류 및 거버넌스 현황

현실 세계에서 상용화 및 배포되는 Agentic AI 시스템은 크게 3가지 인터페이스 형태로 나타난다.
1. **에이전트 기능 탑재 채팅 앱 (Chat Application with agentic tools)**: 기존 대화형 인터페이스에 강력한 도구 인벤토리를 부여한 형태 (예: Claude Code, ChatGPT Agent).
2. **브라우저/OS 제어 에이전트 (Browser-based agents)**: 웹 브라우저나 디바이스를 직접 제어하며 백그라운드 태스크나 거래를 유발해 더 높은 오동작 위험을 수반하는 형태 (예: ChatGPT Atlas, Perplexity Comet).
3. **엔터프라이즈 워크플로우 빌더 (Enterprise workflow agents)**: 기존 비즈니스 워크플로우 노드 내에 자율적인 액션을 엮는 기업용 관리 형태 (예: Copilot Studio, ServiceNow Agent).

2026년 기준 실배치된 에이전트들의 80% 이상이 단 3개의 파운데이션 모델 패밀리(GPT, Claude, Gemini)에 기술적으로 의존하고 있어 구조적 집중화 리스크가 존재한다. 또한, 자율 행동 제어를 위한 안전성 평가나 격리 샌드박싱 정보가 전무한 경우가 많아 투명성과 책무성 강화를 위한 [[Agent Card]] 표준화 등 체계적인 거버넌스 보완이 진행되고 있다.

## 관계
- [[Transformer]]·[[In-Context Learning]]·[[Chain of Thought]] 위에 구축된 상위 패러다임이다.
- [[BDI Model]]은 Agentic AI의 인지 아키텍처적 조상 — Belief·Desire·Intention이 현대 모듈로 대응된다.
- [[ReAct]]는 Agentic AI의 핵심 추론-실행 루프 패턴이다.
- [[Tool Use]]는 Agentic AI가 수동적 LLM과 구분되는 가장 직접적인 행동 층이다.
- [[Multi-Agent System]]은 Agentic AI를 여러 에이전트로 확장한 구조다.
- [[World Model]]은 환경 예측·계획 모듈이다.
- [[RAG]]는 Knowledge Base 구성의 핵심 기법이다.
- [[Human-in-the-Loop]]는 메타인지 레이어에서 자율성을 안전하게 제한한다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
- [[(2026) Agentic AI Systems in the Age of Generative Models]]
- [[(2026) The Role of Agentic AI in Healthcare]]
- [[(2026) The 2025 AI Agent Index]]
- [[(2026) Agentic AI in Engineering and Manufacturing]]
- [[(2025) Agentic AI for Intent-Based Industrial Automation]]
- [[(2024) Levels of AGI]]
- [[(2026) The Shift to Agentic AI]]
- [[(2026) Exploring Agentic Visual Analytics]]
