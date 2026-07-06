---
type: concept
title: Large Language Model
aliases: [LLM, 대형 언어 모델]
domain: [ai]
tags: [자연어처리, 텍스트, 생성형AI]
origin: commissioned
created: 2026-06-29
updated: 2026-06-29
builds_on: ["[[Transformer]]", "[[Attention]]", "[[Tokenization]]"]
relates_to: ["[[Large AI Model]]", "[[Large Multimodal Model]]", "[[GPT]]", "[[BERT]]"]
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# Large Language Model

> 대규모 방대한 텍스트 데이터를 방대한 파라미터로 사전학습하여 자연어 이해 및 생성 과제를 수행하는 인공지능 모델.

Large Language Model(LLM)은 현대 대형 AI 모델([[Large AI Model]])의 가장 핵심적이고 보편적인 형태다. 주로 [[Transformer]] 기반의 자기회귀(Autoregressive) 또는 마스크 언어 모델 구조를 사용하며, 다음 토큰 예측(Next-token prediction) 방식을 통해 언어 패턴을 학습한다.

대화, 문서 요약, 번역, 코드 작성 등 자연어 중심의 과제에 탁월하며, 단순 답변 생성을 넘어서 지식 추출 및 문맥 이해의 단일 진실 근간을 제공한다. 멀티모달 확장인 [[Large Multimodal Model]]이나 복잡한 논리 추론 특화 모델인 [[Large Reasoning Model]]의 기반 아키텍처로 기능한다.

## 관계
- [[Transformer]] 아키텍처는 대부분의 현대 LLM을 구성하는 기초 뼈대다.
- [[Large Multimodal Model]]은 LLM의 언어 처리 및 이해 능력에 시각/음성 등 타 모달리티 인코더를 결합하여 확장한 모델이다.
- [[GPT]] 및 [[BERT]]는 대표적인 초창기 및 현대 LLM 구현체다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
