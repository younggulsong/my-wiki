---
type: concept
title: Qwen
aliases: [큐원, 통의천문, Tongyi Qianwen]
domain: [ai]
tags: [llm, 오픈소스, 멀티모달]
origin: commissioned
created: 2026-07-05
updated: 2026-07-05
builds_on: ["[[Transformer]]", "[[Attention]]"]
relates_to: ["[[GPT]]", "[[Claude]]", "[[Gemini]]", "[[Large Reasoning Model]]", "[[Mixture of Experts]]"]
sources: []
---
# Qwen

> 알리바바 클라우드(Alibaba Cloud)가 개발하고 지속적으로 업데이트하는 대형 언어 모델(LLM) 및 멀티모달 모델 패밀리.

Qwen은 텍스트 생성, 추론, 코딩, 수학, 멀티모달 등 다양한 태스크를 아우르는 고성능 모델 제품군으로, 오픈소스 생태계와 상용 API 시장 양측에서 강력한 입지를 다지고 있다. 주로 디코더 전용(Decoder-only) [[Transformer]] 아키텍처를 기반으로 하며, 추론 효율성을 극대화하기 위해 [[Multi-Head Attention|Grouped Query Attention (GQA)]] 및 [[Positional Encoding|RoPE (Rotary Position Embedding)]], 그리고 SwiGLU 활성화 함수를 공통적으로 채택하고 있다.

## 주요 진화 단계

- **Qwen 1.0 / 1.5**: 2023년 최초 공개된 초기 모델 패밀리로, 다양한 도메인 지식과 기본 언어 정렬 성능을 검증하며 오픈소스 기여의 첫 발을 뗐다.
- **Qwen 2.0 / 2.5**: 2024년 말 릴리스된 대규모 업데이트 버전. 특히 Qwen2.5는 최대 18조(18T) 개의 토큰을 활용해 사전학습되었으며, 코딩과 수학적 추론 능력이 극적으로 향상되었다. 코딩 특화 모델인 `Qwen2.5-Coder`와 수학 특화인 `Qwen2.5-Math`는 동일 매개변수 체급의 타 모델들을 압도하며 실전 개발 툴킷 및 학습 벤치마크에서 뛰어난 성과를 냈다.
- **Qwen 3 (최신 세대)**: 2025년 4월 제안된 최신 플래그십 아키텍처. o1 및 DeepSeek R1과 같은 [[Large Reasoning Model]]의 자율적 논리 탐색 방식을 접목하여, 사용자가 '생각 모드(Thinking Mode)'와 '빠른 응답 모드(Non-thinking Mode)'를 동적으로 선택 및 제어할 수 있는 하이브리드 추론(Hybrid Reasoning) 아키텍처를 지원한다. 대표적인 오픈소스 모델군으로 Mixture-of-Experts 구조를 채택한 `Qwen3-235B-A22B` MoE 모델이 있으며, 최대 1M 컨텍스트 윈도우를 지원한다. 2026년 5월에는 이 기능을 한층 더 발전시킨 상용 API 계열의 `Qwen3.7-Plus` 및 `Qwen3.7-Max`가 공개되어 최첨단 프론티어 AI 지능을 제공하고 있다.

## 특화 서브 브랜드

Qwen 생태계는 일반 목적의 범용 LLM 외에도 특정 추론 패러다임을 위한 서브 모델군을 활발하게 실험 및 분화하고 있다.
- **QwQ (Qwen with Questions)**: 심층 텍스트 추론에 특화된 모델 제품군이다. 최종 정답을 도출하기 전에 모델 내부에서 가정에 질문을 던지고, 다차원적인 탐색(Tree-of-Thought 등) 및 중간 논리 단계를 상세하게 출력(CoT)하도록 유도되어 있다. `QwQ-32B`는 상대적으로 가벼운 매개변수에도 불구하고 고난도 논리 문제에서 뛰어난 성능을 입증했다.
- **QvQ (Visual Reasoning)**: QwQ의 추론 메커니즘을 멀티모달 영역으로 확장한 시각적 다단계 추론 모델군이다. 이미지, 도표, 물리적/공간적 배치 관계가 담긴 시각 정보를 입력받아, 내재된 인과 관계나 복잡한 수학·물리적 의미를 스스로 생각한 후 단계별로 분석해 낸다. `QvQ-72B` 등이 실험 모델로 제공된다.
- **Qwen-VL / Qwen2.5-VL**: 텍스트를 넘어 이미지와 비디오를 처리하는 핵심 비전-언어 멀티모달 모델군이다. 동적 해상도 처리 기술을 탑재하여 텍스트가 빽빽한 문서 분석 및 동영상 타임라인 기반 질의응답에서 독보적인 정확도를 보인다.

## 관계
- [[GPT]] 및 [[Gemini]], [[Claude]]와 대등한 지능을 목표로 하는 오픈 가중치/API 모델로서, 중국어와 영어는 물론 다국어 지원에 강점을 가진다.
- [[Mixture of Experts]] 및 GQA 아키텍처를 채택함으로써, 대규모 매개변수 모델에서도 하드웨어 연산 자원을 효율적으로 보존하고 빠른 토큰 처리가 가능하게 한다.

## 출처
- Alibaba Cloud Qwen Team 공식 발표 자료 및 기술 리포트
