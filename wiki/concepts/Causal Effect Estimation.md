---
type: concept
title: Causal Effect Estimation
aliases: [인과 효과 추정, 처치 효과 추정, treatment effect estimation, backdoor adjustment]
domain: [ai, statistics]
tags: [인과관계, 개입, Rung2, treatment-effect]
origin: commissioned
created: 2026-06-29
updated: 2026-06-30
builds_on: ["[[Structural Causal Model]]", "[[Ladder of Causation]]"]
relates_to: ["[[Causal Inference]]", "[[LLM for Causal Inference]]", "[[Counterfactual Reasoning]]", "[[Average Treatment Effect]]", "[[Conditional Average Treatment Effect]]", "[[Backdoor Criterion]]", "[[Frontdoor Criterion]]", "[[Do-Calculus]]", "[[Propensity Score]]", "[[Inverse Probability Weighting]]", "[[Instrumental Variable]]", "[[Difference-in-Differences]]", "[[Regression Discontinuity Design]]"]
sources: ["[[(2025) Causal Inference with Large Language Model — A Survey]]"]
---
# Causal Effect Estimation

> 특정 개입(Treatment)이 결과(Outcome)에 미치는 인과적 영향의 계량적 크기를 관찰 또는 실험 데이터를 통해 추정하는 통계적 및 기계학습적 과제.

인과 효과 추정은 [[Ladder of Causation]]의 두 번째 단계인 개입(Intervention, Rung 2)에 위치한다. 단순한 연관성(Association) 분석이 "처치 변수 $X$와 결과 변수 $Y$가 통계적으로 같이 변하는가?"를 묻는다면, 인과 효과 추정은 "처치 $X$를 외생적으로 조절하여 $do(X=x)$를 가했을 때 $Y$의 분포가 어떻게 변화하는가?"를 다룬다. 관찰 데이터(Observational Data)에서 단순 상관관계는 처치와 결과 모두에 영향을 미치는 [[Confounder|교란 변수(Confounder)]]의 존재로 인해 인과적 영향과 왜곡된 Spurious Correlation이 뒤섞이게 된다. 따라서 인과 효과 추정의 주된 목표는 무작위 대조 실험(RCT)을 모방하거나, 관찰 데이터 내의 다양한 편향을 통제하여 오직 처치 행위 자체로 인한 순수한 변화만을 발라내는 데 있다.

이 분야의 이론적 체계는 크게 Donald Rubin의 [[Potential Outcomes Framework|잠재적 결과 프레임워크(Potential Outcomes Framework)]]와 Judea Pearl의 [[Structural Causal Model|구조적 인과 모델(SCM)]]로 양분되어 발전해 왔다. 잠재적 결과 프레임워크에서는 특정 개체가 각 처치를 받았을 때 나타날 수 있는 가상의 잠재적 결과들인 $Y(1)$과 $Y(0)$을 정의하고, 이들의 차이를 추정한다. 그러나 현실에서는 동일한 개체에 대해 처치를 가한 상태와 가하지 않은 상태를 동시에 관찰할 수 없기 때문에, 두 잠재적 결과 중 하나는 반드시 유실된다. 이를 '인과 추론의 근본 문제(Fundamental Problem of Causal Inference)'라고 부른다. 통계학자들은 이 문제를 해결하기 위해 다양한 개체들의 정보를 결합하여 집단 수준에서 평균적인 효과를 계산하는 [[Average Treatment Effect|평균 처치 효과(ATE)]]나, 개체의 세부 특징(Covariates)을 고려한 [[Conditional Average Treatment Effect|조건부 평균 처치 효과(CATE)]]를 대안으로 정립하였다.

관찰 데이터로부터 인과 효과를 올바르게 식별(Identification)하고 추정하기 위해서는 교란 경로를 통제하는 적절한 조건이 필요하다. Judea Pearl의 SCM 체계에서는 그래프 구조를 기반으로 교란 요인을 완전히 차단하는 [[Backdoor Criterion|백도어 기준(Backdoor Criterion)]] 또는 매개 변수를 경유하는 [[Frontdoor Criterion|프론트도어 기준(Frontdoor Criterion)]]을 충족하는 변수군을 찾아내어 식별 과정을 수식화하며, 필요에 따라 [[Do-Calculus|Do-연산(Do-Calculus)]]을 적용하여 복잡한 개입 효과를 관찰 가능한 확률 분포로 변환한다. 한편, 통계적 추정 단계에서는 고차원 공변량의 편향을 줄이기 위해 [[Propensity Score|성향 점수(Propensity Score)]]를 계산하고 이를 [[Inverse Probability Weighting|역확률 가중치(IPW)]]에 대입하는 기법이 널리 쓰인다. 또한, 교란 변수가 관찰되지 않는 까다로운 조건 하에서는 준실험(Quasi-experimental) 설계인 [[Instrumental Variable|도구변수(Instrumental Variable)]], [[Difference-in-Differences|이중차분법(DiD)]], [[Regression Discontinuity Design|회귀 불연속 설계(RDD)]] 등을 도입하여 한계를 극복한다.

## 관계
- [[Structural Causal Model]]은 인과 그래프와 구조 방정식을 통해 개입 효과의 식별 조건들을 명확히 시각화하고 정의하는 프레임워크를 제공한다.
- [[Average Treatment Effect]]와 [[Conditional Average Treatment Effect]]는 이 과정에서 도출하고자 하는 핵심적인 정량적 추정치 표적들이다.
- [[Backdoor Criterion]] 및 [[Frontdoor Criterion]]은 인과 효과 추정을 위한 그래프 분석적 규칙이며, [[Do-Calculus]]를 통해 이들이 수학적으로 정당화된다.
- [[Propensity Score]]와 [[Inverse Probability Weighting]]은 통제 가능한 공변량이 존재할 때 편향을 제거하는 강력한 추정 도구다.
- [[Instrumental Variable]], [[Difference-in-Differences]], [[Regression Discontinuity Design]]은 자연 실험적 상황이나 특수한 데이터 구조를 활용하여 관찰 불가능한 교란 변수의 존재 하에서도 인과 효과를 추정하게 돕는다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
