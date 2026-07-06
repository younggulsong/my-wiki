---
type: concept
title: Counterfactual Reasoning
aliases: [반사실적 추론, 반사실 추론, CR, counterfactual]
domain: [ai, statistics]
tags: [인과관계, Rung3, 반사실, 가설 추론]
origin: commissioned
created: 2026-06-29
updated: 2026-06-29
builds_on: ["[[Ladder of Causation]]", "[[Structural Causal Model]]"]
relates_to: ["[[Causal Inference]]", "[[Causal Effect Estimation]]", "[[LLM for Causal Inference]]"]
sources: ["[[(2025) Causal Inference with Large Language Model — A Survey]]"]
---
# Counterfactual Reasoning

> "실제로 X가 일어났을 때, 만약 X를 달리 했다면 Y는 어떻게 됐을까?"를 묻는 가설적 추론 — [[Ladder of Causation]]의 최상위 Rung 3에 해당한다.

반사실적 추론은 이미 관찰된 사건을 전제로, 그 사건이 달랐다면 어떤 결과가 나왔을지를 상상하는 능력이다. "내가 그 약을 먹지 않았다면 병이 나았을까?", "다른 직업을 선택했다면 지금 더 행복했을까?" 같은 질문이 여기에 속한다. Rung 2 개입(intervention)이 "앞으로 X를 바꾸면?"을 묻는 반면, 반사실은 "이미 일어난 일을 거슬러 X를 바꿨다면?"을 묻는 것이 핵심 차이다.

[[Structural Causal Model]]에서 반사실은 세 단계로 계산된다. (1) **귀납(Abduction)**: 관찰된 값으로 모델의 외생 변수 $U$를 추론한다. (2) **행동(Action)**: 반사실 조건으로 모델을 수정한다($do(X=x')$). (3) **예측(Prediction)**: 수정된 모델에서 결과 변수 값을 예측한다. 이 과정은 개인 수준의 인과 정보가 필요하기 때문에 집단 수준 통계만으로는 불충분하다.

LLM의 반사실 추론 능력은 CRASS, E-CARE 같은 벤치마크로 평가된다. 이 과제는 가장 난이도가 높으며, GPT-4조차 여러 설정에서 인간 수준에 미치지 못한다. 단순 상식적 반사실("유리가 떨어졌다면 깨졌을 것")에는 강하지만, 복잡한 시나리오에서 자기 일관성을 유지하는 데 어려움을 보인다. [[LLM for Causal Inference]] 관점에서 이 과제는 [[Hallucination]] 위험이 가장 높은 영역이기도 하다.

## 관계
- [[Ladder of Causation]] Rung 3에 해당하며, Rung 1(연관)과 Rung 2(개입)를 모두 포함한다.
- [[Causal Effect Estimation]](Rung 2)과 달리 이미 일어난 사건에 대한 역방향 추론이 필요하다.
- [[LLM for Causal Inference]]에서 이 과제는 가장 어렵고, 프롬프팅 전략만으로 해결되지 않는다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
