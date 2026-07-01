---
type: concept
title: Gemini
aliases: [제미나이, Gemini Pro, Gemini Flash, Gemini Ultra, Gemini 1.5, Gemini 2.0, Gemini 3.0]
domain: [ai]
tags: [LLM, Google, Gemini, 멀티모달, 컨텍스트]
origin: commissioned
created: 2026-06-29
updated: 2026-06-29
builds_on: ["[[Transformer]]", "[[Frontier AI Models]]"]
relates_to: ["[[Claude]]", "[[GPT-5]]", "[[Agentic AI]]"]
sources: []
---
# Gemini

> Google이 처음부터 멀티모달성을 고려해 아키텍처를 설계한 프론티어 AI 모델 계열로, 초대형 컨텍스트 윈도우와 네이티브 멀티모달 연산 능력이 특징이다.

Gemini는 Google DeepMind가 개발한 차세대 멀티모달 프론티어 모델 라인업이다. 텍스트 단일 모달리티를 먼저 학습한 뒤 타 모달리티를 결합하는 기존 방식과 달리, 설계 초기 단계부터 텍스트, 코드, 이미지, 오디오, 비디오 데이터를 통합 처리하도록 구현된 Native Multimodal 아키텍처를 채택했다.

## 주요 특징 및 라인업
- **Native Multimodality**: 별도의 교차 인코더 없이 교차 모달리티 간 정보 손실을 최소화하여 오디오의 억양, 비디오의 시간적 뉘앙스, 시각적 문서 구조를 정밀하게 직관적으로 이해한다.
- **초대형 컨텍스트 윈도우 (Long Context Window)**: 수백만(1M~2M+ 토큰)에 달하는 방대한 컨텍스트 윈도우를 실시간 추론 속도로 지원한다. 수 시간 분량의 비디오 분석, 수십만 줄의 전체 코드베이스 분석, 방대한 기술 문서 세트를 한 번에 인프롬프트로 수용한다.
- **티어 구성 (Pro / Flash / Ultra)**: 최고의 범용 성능과 복합 멀티모달 처리를 담당하는 **Pro**, 대규모 워크로드와 경량 실시간 처리를 담당하는 고효율 **Flash**, 최고 사양 지능 연산을 담당하는 **Ultra** 계열로 분화되어 제공된다.

Gemini는 프롬프트 캐싱(Prompt Caching)과 고속 트랜스포머 최적화를 통해 긴 문맥 처리 시 유효 비용과 지연 시간을 대폭 축소하는 최첨단 인프라 기술을 결합하고 있다.

## 관계
- [[Frontier AI Models]] 중 초대형 문맥 연산 및 Native 멀티모달 성능을 이끄는 핵심 모델이다.
- [[GPT-5]] 및 [[Claude]]와 함께 전 지구적 프론티어 AI 생태계를 구성한다.

## 출처
- Google Gemini 모델 아키텍처 및 보고서.
