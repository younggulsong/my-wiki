---
type: source
title: From Large AI Models to Agentic AI
source_type: paper
authors: [Feibo Jiang, Cunha Pan, Kezhi Wang, Pietro Michiardi, Octavia A. Dobre, Merouane Debbah]
year: 2026
source_ref: "raw/papers/From_Large_AI_Models_to_Agentic_AI_A_Tutorial_on_Future_Intelligent_Communications copy.pdf"
domain: [ai]
tags: [에이전틱AI, LAM, LLM, 튜토리얼]
created: 2026-06-28
updated: 2026-06-28
concepts: ["[[Agentic AI]]", "[[Large AI Model]]", "[[Large Language Model]]", "[[Large Vision Model]]", "[[Large Multimodal Model]]", "[[Large Reasoning Model]]", "[[Lightweight Model]]", "[[Vision Transformer]]", "[[Diffusion Model]]", "[[World Model]]", "[[Multi-Agent System]]", "[[Context Engineering]]", "[[Model Context Protocol (MCP)]]", "[[RAG]]"]
---
# From Large AI Models to Agentic AI

> Jiang et al. (2026). IEEE JSAC Vol.44. LAM(Large AI Model)에서 Agentic AI로의 진화를 6G 통신 맥락에서 체계적으로 정리한 튜토리얼.

## 핵심 내용

### 문제
6G 통신 시스템은 동적 환경 적응, 제한된 지각·응답 능력, 낮은 확장성 문제를 안고 있다. 기존 LAM은 사전학습 지식으로 수동적으로 응답하는 구조라 실시간 자율 의사결정이 불가능하다.

### 방법
LAM([[Large AI Model]])을 기능과 데이터 모달리티에 따라 5가지 유형([[Large Language Model|LLM]]·[[Large Vision Model|LVM]]·[[Large Multimodal Model|LMM]]·[[Large Reasoning Model|LRM]]·[[Lightweight Model|Lightweight]])으로 체계적으로 분류하고, 내부 학습(사전학습→파인튜닝→정렬)과 외부 학습(RAG·KG·Graph RAG) 두 축으로 정리한다. 이를 바탕으로 Agent·World Model·Planner·Knowledge Base·Tools·Memory 6개 모듈로 구성된 Agentic AI 아키텍처를 제안한다.

### 결론
[[Agentic AI]]는 LAM의 수동적 응답 구조를 능동적 실행 루프로 전환해 실시간 환경 적응을 가능하게 한다. [[Multi-Agent System]]은 협력(unordered/ordered) + 경쟁(adversarial) 구조로 단일 에이전트의 경로 제약과 단일 관점 편향을 극복한다.

### 시사점
도메인 지식이 빠르게 변하는 분야에서는 파인튜닝보다 외부 학습(RAG·Graph RAG)이 더 유연하다. [[Context Engineering]]과 [[Model Context Protocol (MCP)]]은 멀티에이전트 협조의 핵심 인프라로 부상하고 있다. 통신 외 범용 Agentic AI 아키텍처 설계 원칙으로도 직접 적용 가능하다.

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
