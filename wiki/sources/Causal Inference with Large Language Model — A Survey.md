---
type: source
title: Causal Inference with Large Language Model — A Survey
source_type: paper
authors: [Jing Ma]
year: 2025
source_ref: raw/papers/2025.findings-naacl.327.pdf
domain: [ai]
tags: [인과 추론, LLM, 서베이, NAACL]
created: 2026-06-29
updated: 2026-06-29
concepts: ["[[Causal Inference]]", "[[Structural Causal Model]]", "[[Ladder of Causation]]", "[[Causal Discovery]]", "[[Causal Effect Estimation]]", "[[Counterfactual Reasoning]]", "[[LLM for Causal Inference]]"]
---
# Causal Inference with Large Language Model — A Survey

> Jing Ma (NAACL 2025 Findings). LLM을 인과 추론 과제에 적용한 연구들을 [[Ladder of Causation]] 위계와 방법론 분류로 체계적으로 정리한 서베이.

## 핵심 내용

### 문제
전통적 인과 추론 방법은 수치 데이터에 의존하고 도메인 지식·상식·자연어 인과 관계를 다루지 못한다. LLM은 이 역량을 갖추고 있어 인과 추론의 새로운 가능성을 열지만, "LLMs for causality"와 "causality for LLMs"를 구분하고 체계적으로 정리한 서베이가 부족했다.

### 방법
인과 과제를 [[Ladder of Causation]] 위계(Rung 0: 인과 발견, Rung 1~2: 인과 효과 추정, Rung 2~3: 반사실·귀인·설명)에 따라 분류하고, LLM 적용 방법론을 프롬프팅·파인튜닝·전통 방법 결합·지식 보강의 4계열로 정리한다. 20개 이상 벤치마크 데이터셋(CLADDER, CaLM, CRASS, E-CARE, CEPairs 등)과 30개 이상 LLM에 대한 실험 결과를 비교 분석한다.

### 결론
GPT-4 계열이 전반적으로 가장 강하며, CoT와 ICL 같은 프롬프팅 전략이 성능을 유의미하게 향상시킨다. Rung 1([[Causal Discovery]])에서 LLM은 전통 방법과 대등하거나 능가하지만, Rung 2~3([[Causal Effect Estimation]], [[Counterfactual Reasoning]])으로 갈수록 성능이 급격히 저하되고 일관성도 약해진다. 모든 과제에서 최적인 단일 LLM이나 전략은 존재하지 않는다.

### 시사점
LLM이 진정한 인과 추론을 하는지, 아니면 상관 패턴을 반복하는 "causal parrot"인지에 대한 근본 물음이 미해결이다. [[Hallucination]] 해소, 통합 벤치마크 구축, 인과 특화 LLM 개발이 핵심 과제로 남는다. 자연어의 인과 정보를 전통적 데이터 기반 방법과 결합하는 방향이 가장 유망하다.

## 갱신한 개념
- [[Causal Inference]] (신규) · [[Structural Causal Model]] (신규) · [[Ladder of Causation]] (신규)
- [[Causal Discovery]] (신규) · [[Causal Effect Estimation]] (신규) · [[Counterfactual Reasoning]] (신규)
- [[LLM for Causal Inference]] (신규)

## 메모
- "causal parrot" 비판(Zečević et al., 2023): LLM이 인과를 말하지만 진정 인과적이지 않다는 논쟁 — [[LLM for Causal Inference]]에서 추적.
- CLADDER, CaLM 벤치마크가 Rung 1~3 전체를 가장 포괄적으로 평가.
- 파인튜닝된 Mistral-7B v0.2가 PCD에서 GPT-4를 능가(acc 0.90 vs 0.76) — 소형 특화 모델의 가능성.
