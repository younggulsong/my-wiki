---
type: source
title: "(2026) From Large AI Models to Agentic AI"
source_type: paper
authors: [Feibo Jiang, Cunha Pan, Kezhi Wang, Pietro Michiardi, Octavia A. Dobre, Merouane Debbah]
year: 2026
journal: \"IEEE JSAC\"
source_ref: "raw/papers/From_Large_AI_Models_to_Agentic_AI_A_Tutorial_on_Future_Intelligent_Communications copy.pdf"
url: https://arxiv.org/abs/2505.22311
domain: [ai]
tags: [에이전틱AI, LAM, LLM, 튜토리얼]
created: 2026-06-28
updated: 2026-07-04
concepts: ["[[Agentic AI]]", "[[Large AI Model]]", "[[Large Language Model]]", "[[Large Vision Model]]", "[[Large Multimodal Model]]", "[[Large Reasoning Model]]", "[[Lightweight Model]]", "[[Vision Transformer]]", "[[Diffusion Model]]", "[[World Model]]", "[[Multi-Agent System]]", "[[Context Engineering]]", "[[Model Context Protocol (MCP)]]", "[[RAG]]"]
---
# (2026) From Large AI Models to Agentic AI

> Jiang et al. (2026). IEEE JSAC Vol.44. LAM(Large AI Model)에서 Agentic AI로의 진화를 6G 통신 맥락에서 체계적으로 정리한 튜토리얼.

## 핵심 내용 (간략 요약)

### 문제
사전 학습에 고정된 기존 대규모 AI 모델(LAM)들은 동적인 실시간 통신 환경에서 능동적으로 추론하고 자율 제어 명령을 송출하는 데 한계가 뚜렷하다.

### 방법
LAM을 5가지 유형(LLM, LVM, LMM, LRM, Lightweight)으로 분류하고, Agent Core를 두뇌로 하여 World Model, Planner, KB, Tools, Memory를 융합한 6모듈 자율 에이전트 루프를 제안했다.

### 결론
에이전틱 시스템은 수동적 질의응답을 능동 지각-행동 루프로 전환해 실시간 적응을 확보하며, MAS의 협력/경쟁 구조를 통해 단일 에이전트의 오작동 및 관점 편향을 극복한다.

### 시사점
지식이 신속히 변하는 산업계에선 외부 RAG 결합이 효과적이며, [[Context Engineering]]과 [[Model Context Protocol (MCP)]] 표준이 자율 조율의 핵심 하부 인프라로 자리 잡을 것이다.

## 세부 내용 (상세 기술)

### 문제
6G 및 지능형 무선 통신 환경은 섀넌 채널 한계 극복, 극저지연 자율 슬라이싱, 무인기(UAV) 경로 제어 등 복잡하고 시변(Time-varying)하는 동적 요소를 다룹니다. 기존의 대규모 인공지능 모델(LAM, Large AI Models)은 대량의 오프라인 텍스트 및 이미지 데이터로 사전학습되어 고정된 웨이트(Weights) 형태로만 작동하므로, 실시간으로 바뀌는 분산 기기나 네트워크 링크 환경에 유연하게 적응하지 못하고 단순히 입력에 반응해 그럴듯한 답변을 내는 수동적 컨텍스트 처리(Passive Context Processing) 수준에 그칩니다. 이로 인해 실시간 물리적 의사결정과 지연 없는 자동 제어 루프를 통제하지 못한다는 문제가 있습니다.

### 방법
본 논문은 기술의 백본이 되는 LAM 구조를 태스크 목적과 모달리티에 따라 LLM(텍스트), LVM(비전), LMM(멀티모달), LRM(추론 특화), Lightweight Models(경량화 모델)의 **5대 유형**으로 정밀 정규화하고, 이들의 최적화 경로를 내부적 웨이트 조정(사전학습 ➔ 파인튜닝 ➔ 정렬)과 외부적 외부 기억 연동(RAG, Knowledge Graph)의 두 갈래 축으로 해부했습니다.

이를 계승하여, 통신 및 물리 인프라 자율 통제를 위한 **6대 핵심 모듈형 Agentic AI 아키텍처**를 설계 제안했습니다:
* **Agent Core (Cognitive Controller)**: 신경망 두뇌로서 인지 판단 및 자율 조율 총괄.
* **World Model (Context)**: 동적인 물리 제약 및 가상 환경 상태를 매핑하여 결과 예측.
* **Planner (Reasoning)**: 목표 달성을 위해 행동 단계 분해 및 스케줄링.
* **Knowledge Base (Domain Facts)**: RAG, Graph RAG 등을 결합한 오프라인 전문 지식 창고.
* **Tools / MCP (Execution)**: 외부 물리 환경을 직접 트리거하는 기능 호출 채널.
* **Memory (Retention)**: 장단기 기억 유지를 위한 데이터베이스.

### 결론
프레임워크 검증 결과, Agentic AI 아키텍처는 기존 LAM의 단발성 응답 구조를 **Perception(지각) ➔ Planning(계획) ➔ Action(실행) ➔ Feedback(피드백)**의 자율 루프로 변환시켜 실시간 대역폭 변화 및 채널 간섭에 즉시 대처하는 통제력을 확보했습니다. 또한 다중 에이전트 시스템([[Multi-Agent System]]) 환경에서 에이전트 간의 상호작용을 순차/비순차 보완 협력과 적대적 경쟁(Adversarial) 구조로 분산 설계하여, 단일 에이전트가 단일 논리 흐름에 매몰되어 오작동을 인지하지 못하는 '경로 제약(Path Limitation)' 및 '단일 관점 편향(Single-mode bias)' 에러를 근본적으로 회피할 수 있음을 검증했습니다.

### 시사점
도메인 환경과 API 규격이 빠르게 전환되는 영역에서는 대규모 파인튜닝 비용보다 Graph RAG 등 외부 학습 결합을 정교화하는 것이 훨씬 유연하고 비용 효율적입니다. 향후 대규모 자율 통제망 조율을 달성하기 위해선 개별 에이전트의 프롬프트 컨텍스트를 규격화하는 **Context Engineering**과 에이전트 간 정보 전송 및 툴 인보크 규격을 표준화하는 **Model Context Protocol (MCP)** 프로토콜이 필수적인 통신 인프라 표준 규격으로 정착할 것입니다.

## 아키텍처 구조도 및 이미지

![Agentic AI System Architecture](file:///Users/ygsong/MYPROJECTS/my_wiki/raw/images/agentic_ai_architecture.jpg)

### 시스템 실행 루프 (Mermaid)
```mermaid
graph TD
    subgraph Foundation ["LAM (Foundation Layer)"]
        LAM["Large AI Model (LLM/LVM/LMM/LRM)"]
    end

    subgraph Agentic_Core ["Agentic AI Execution Loop"]
        Core["Agent Core (Cognitive Controller)"]
        World["World Model (Environment & Context)"]
        Planner["Planner (Reasoning & Goal Setting)"]
        KB["Knowledge Base (RAG & Domain Facts)"]
        Tools["Tools / MCP (Function Calling)"]
        Memory["Memory (Short/Long-term Storage)"]
        
        Core -->|1. State Perception| World
        Core -->|2. Strategic Planning| Planner
        Core -->|3. Fact Retrieval| KB
        Core -->|4. Action Execution| Tools
        Core -->|5. Context Retention| Memory
        Tools -->|Feedback Loop| Core
    end

    LAM -->|Evolution & Backbone| Core
```

## 갱신한 개념
- [[Large AI Model]] (신규) · [[Large Language Model]] (신규) · [[Large Vision Model]] (신규)
- [[Large Multimodal Model]] (신규) · [[Lightweight Model]] (신규) · [[Large Reasoning Model]] (보강)
- [[Agentic AI]] (보강) · [[Vision Transformer]] (보강) · [[Diffusion Model]] (보강)
- [[World Model]] (보강) · [[Multi-Agent System]] (보강) · [[Context Engineering]] (보강)
- [[Model Context Protocol (MCP)]] (보강) · [[RAG]] (보강 — Graph RAG 섹션 추가)

## 메모
- 6G 통신 응용(semantic communication, edge AI, UAV 등)은 이번 ingest에서 제외. 필요 시 별도 노트로.
- DiT(Diffusion Transformer)는 [[Diffusion Model]] 노트에서 [[Vision Transformer]]와의 결합으로 정리.
