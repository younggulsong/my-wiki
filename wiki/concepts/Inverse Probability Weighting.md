---
type: concept
title: Inverse Probability Weighting
aliases: [IPW, 역확률 가중치]
domain: [statistics, ai]
tags: [인과관계, 인과추론, 통계학, IPW]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Propensity Score]]"]
relates_to: ["[[Causal Effect Estimation]]", "[[Average Treatment Effect]]"]
---
# Inverse Probability Weighting

> 성향 점수(Propensity Score)의 역수를 가중치로 적용하여 관찰 데이터에서 선택 편향(Selection Bias)을 보정하고 가상의 의사 무작위(Pseudo-randomized) 집단을 생성하는 인과 효과 추정 기법.

역확률 가중치(Inverse Probability Weighting, IPW)는 관찰 데이터에서 불균형하게 배정된 처치 확률을 수학적으로 보정하여 설문 조사나 실험 연구의 무작위 배정과 유사한 균형 잡힌 상태를 인위적으로 구축하는 인과 추론 기법이다. 특정 변수 조건 때문에 처치를 받을 확률이 극도로 낮았던 개체가 실제로 처치를 받은 경우, 혹은 그 반대의 경우에 해당하는 드문 샘플에 더 큰 가중치를 부여함으로써, 처치 선택 편향으로 인해 깨진 공변량 분포의 균형을 사후적으로 평평하게 복원한다.

구체적으로 각 개체 $i$에 대하여 처치 여부를 $T_i \in \{0, 1\}$, 계산된 [[Propensity Score|성향 점수]]를 $e(X_i) = P(T_i = 1 \mid X_i)$라 할 때, 모집단 전체의 [[Average Treatment Effect|평균 처치 효과(ATE)]]를 구하기 위한 IPW 가중치 $w_i$는 다음과 같이 정의된다.

$$w_i = \frac{T_i}{e(X_i)} + \frac{1 - T_i}{1 - e(X_i)}$$

이 가중치를 각 개체의 결과 $Y_i$에 곱하여 평균을 취하면, 다음과 같이 ATE의 IPW 추정량을 얻는다.

$$\hat{\tau}_{IPW} = \frac{1}{N} \sum_{i=1}^N \frac{T_i Y_i}{e(X_i)} - \frac{1}{N} \sum_{i=1}^N \frac{(1 - T_i) Y_i}{1 - e(X_i)}$$

이 식의 작동 직관은 다음과 같다. 만약 어떤 개체가 처치를 받을 성향 점수 $e(X_i)$가 0.1에 불과한데 실제로 처치를 받아 $T_i = 1$이 되었다면, 이 개체는 자신과 유사한 배경(공변량)을 가졌으나 처치를 받지 못한 9명의 다른 개체들을 대표하는 것으로 해석할 수 있다. 따라서 이 개체의 결과 데이터에 10배($1/0.1$)의 가중치를 곱해줌으로써, 가상으로 생성된 유사 모집단(Pseudo-population) 내에서 처치군과 통제군이 공변량에 상관없이 무작위로 절반씩 배정된 것과 같은 균일한 분포를 완성하게 된다.

IPW는 성향 점수 매칭(PSM)과 달리 매칭 과정에서 탈락하는 샘플 없이 전체 데이터를 온전히 활용할 수 있다는 강력한 장점이 있다. 그러나 성향 점수가 0이나 1에 매우 가까운 극단적인 개체가 존재할 경우 가중치가 무한대에 가깝게 치솟아 추정량의 분산이 비정상적으로 커지는 치명적인 단점(Extreme Weight Problem)이 있다. 이를 해결하기 위해 가중치를 재조정하는 안정화된 IPW(Stabilized IPW) 기법이나, 성향 점수 모형과 결과 예측 회귀 모형 중 하나만 올바르게 설정되어도 인과 효과를 일관되게 추정해 내는 이중 강건(Doubly Robust, DR) 추정량 등으로 발전되어 현대 기계학습 기반 인과 추론 방법론에 필수적으로 응용되고 있다.

## 관계
- [[Propensity Score]]는 IPW 가중치를 설계하기 위한 필수 입력값으로, 처치 선택 확률을 나타낸다.
- [[Average Treatment Effect]]는 IPW 기법을 적용하여 도출하고자 하는 핵심 집단 추정값이다.
- [[Causal Effect Estimation]]은 IPW와 같은 가중치 기반 편향 보정 수식을 포함하는 넓은 범위의 인과 효과 산출 과제를 대변한다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
