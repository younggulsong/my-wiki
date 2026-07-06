---
type: concept
title: Large AI Model
aliases: [LAM, 대형 AI 모델]
domain: [ai]
tags: [파운데이션모델, AI아키텍처, LAM]
origin: commissioned
created: 2026-06-29
updated: 2026-06-29
builds_on: ["[[Scaling Laws]]"]
relates_to: ["[[Large Language Model]]", "[[Large Vision Model]]", "[[Large Multimodal Model]]", "[[Large Reasoning Model]]", "[[Lightweight Model]]", "[[Agentic AI]]"]
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# Large AI Model

> 거대한 파라미터와 대규모 데이터를 기반으로 사전학습되어 다양한 Downstream 과제를 수행하는 기반 인공지능 모델 (2026).

Large AI Model(LAM)은 기존의 단순 수동적 응답 구조에서 능동적 자율 의사결정을 수행하는 [[Agentic AI]]로 진화하는 기초 지능 레이어다. 6G 통신 및 자율형 컴퓨팅 환경 등 최신 인공지능 연구에서는 LAM을 기능과 다루는 데이터의 모달리티, 그리고 실행 리소스 환경에 따라 5가지 핵심 유형으로 분류한다.

## 5가지 주요 유형
1. **[[Large Language Model]] (LLM)**: 자연어 이해 및 문장 생성을 담당하는 텍스트 중심 모델.
2. **[[Large Vision Model]] (LVM)**: 이미지 및 비디오의 시각적 패턴을 처리하는 모델 (예: [[Vision Transformer]] 백본 모델).
3. **[[Large Multimodal Model]] (LMM)**: 텍스트·시각·음성 등 다중 모달리티 교차 처리 모델.
4. **[[Large Reasoning Model]] (LRM)**: 강화학습과 추론 시간 연산을 통해 다단계 논리 추론 및 에이전트 기획(Planner)을 수행하는 모델.
5. **[[Lightweight Model]]**: 에지 기기 및 온디바이스 환경을 위해 연산량과 크기를 줄인 경량화 모델.

## 관계
- [[Agentic AI]]는 수동적인 LAM 위에 기획자(Planner), 기억(Memory), 도구(Tools) 모듈 등을 결합하여 능동적 에이전트로 확장한 아키텍처다.
- [[Large Reasoning Model]]은 LAM 중에서도 에이전트의 핵심 지능인 Planner 역할을 전담한다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
