---
type: concept
title: Causal Discovery
aliases: [인과 발견, 인과 구조 학습, PCD, pairwise causal discovery, full graph discovery]
domain: [ai, statistics]
tags: [인과관계, DAG, 구조 학습, causal graph]
origin: commissioned
created: 2026-06-29
updated: 2026-06-30
builds_on: ["[[Structural Causal Model]]"]
relates_to: ["[[Causal Inference]]", "[[LLM for Causal Inference]]", "[[Knowledge Graph]]", "[[Ladder of Causation]]", "[[Constraint-based Causal Discovery]]", "[[Score-based Causal Discovery]]", "[[Functional Causal Model]]"]
sources: ["[[(2025) Causal Inference with Large Language Model — A Survey]]"]
---
# Causal Discovery

> 관찰 데이터(또는 도메인 지식)에서 변수들 사이의 인과 방향 그래프(DAG)를 복원하는 과제 — "무엇이 무엇의 원인인가"를 데이터로부터 학습한다.

인과 발견은 [[Structural Causal Model]]의 그래프 구조를 알려지지 않은 상태에서 추론하는 문제다. 크게 두 수준으로 나뉜다. **쌍별 인과 발견(Pairwise Causal Discovery, PCD)**은 두 변수 A, B 사이에서 $A \to B$인지 $A \leftarrow B$인지(또는 인과 관계 없음)를 판별한다. **전체 그래프 발견(Full Graph Discovery)**은 시스템의 모든 변수에 걸쳐 전체 DAG를 재구성하는 더 복잡한 문제다.

인과 발견의 접근법은 크게 세 가지 패러다임으로 나뉜다. 첫째, 조건부 독립성 검정을 통해 그래프 구조의 제약 조건을 찾아 나가는 **[[Constraint-based Causal Discovery]]**, 둘째, 특정 스코어 함수를 극대화하는 그래프를 탐색하는 **[[Score-based Causal Discovery]]**, 셋째, 데이터의 비대칭적 분포와 함수 형태를 가정하여 인과 방향을 식별하는 **[[Functional Causal Model]]** 기반 접근법이다. 전통적인 알고리즘인 PC 알고리즘, GES, LiNGAM 등이 각각의 범주를 대표한다.

최근에는 연속 최적화(예: NOTEARS)를 통해 이산적인 그래프 공간 탐색을 실수 공간의 최적화 문제로 치환하는 시도도 활발히 연구되고 있으나, 여전히 비선형성이나 데이터 크기에 따른 한계가 존재한다. 이에 대응하여 변수의 의미적 맥락(semantic context)을 이해하고 사전 지식을 통합할 수 있는 LLM 기반 인과 발견([[LLM for Causal Inference]])이 보완적 대안으로 떠오르고 있다. LLM은 데이터 분포의 기하학적 형태 대신 텍스트에 담긴 도메인 지식과 상식을 활용해 변수 간의 인과적 선후 관계를 추론한다.

그러나 LLM의 추론 능력이 실제 물리적 인과 법칙에 대한 이해에 기반한 것인지, 아니면 훈련 데이터 속의 텍스트 상관관계(correlation)를 재현하는 'causal parrot'에 불과한지에 대해서는 학계의 평가가 분분하다. 특히 상관관계를 통해 인과적 사실을 유도하는 Corr2Cause 벤치마크 테스트에서 대규모 언어 모델들은 무작위 선택 수준의 낮은 성능을 보여주며, 이는 데이터 기반의 통계적 추론과 맥락 기반의 기호적 추론을 어떻게 통합할 것인가라는 새로운 과제를 던져주고 있다.

## 관계
- [[Structural Causal Model]]의 그래프 구조(DAG)를 복원하는 것이 이 과제의 목표다.
- [[Constraint-based Causal Discovery]], [[Score-based Causal Discovery]], [[Functional Causal Model]]은 인과 발견을 수행하는 세 가지 주요 방법론적 기둥이다.
- [[LLM for Causal Inference]]에서 LLM은 변수 이름과 문맥을 이용해 PCD와 전체 그래프 발견을 수행한다.
- [[Knowledge Graph]]와 달리, Causal Discovery는 방향성 있는 인과 화살표를 찾으며 상관이 아닌 개입 관계를 다룬다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
