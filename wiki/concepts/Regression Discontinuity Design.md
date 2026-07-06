---
type: concept
title: Regression Discontinuity Design
aliases: [RDD, 회귀 불연속 설계]
domain: [statistics, ai]
tags: [인과관계, 인과추론, 통계학, 준실험]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Causal Effect Estimation]]"]
relates_to: ["[[Average Treatment Effect]]", "[[Difference-in-Differences]]"]
---
# Regression Discontinuity Design

> 특정 실행 변수(Running Variable)가 사전에 설정된 임계값(Cutoff)을 통과하는지 여부에 따라 처치 할당이 결정되는 규칙을 활용하여, 임계값 근방에서 준무작위(Quasi-randomized) 실험 조건을 구성해 인과 효과를 추정하는 준실험 디자인.

회귀 불연속 설계(Regression Discontinuity Design, RDD)는 관찰 데이터만을 이용해 무작위 대조 실험(RCT)에 필적할 만큼 높은 인과적 신뢰도를 확보할 수 있어 현대 통계학 및 경제학에서 매우 각광받는 준실험 방법론이다. 정책 수립이나 비즈니스 운영 시 자원의 한계 등으로 인해 수혜 대상을 특정 정량적 기준(예: 소득 분위, 시험 성적, 연령 등)으로 선별하는 경우가 많은데, RDD는 이 선별 기준선인 임계값(Cutoff)의 바로 직전과 직후에 놓인 대상들이 사실상 거의 동일한 속성을 가질 것이라는 직관적인 가정 위에서 작동한다.

수학적으로 각 개체 $i$의 선택 기준이 되는 실행 변수를 $R_i$, 처치 여부를 $T_i \in \{0, 1\}$, 임계값을 $c$라 하자. 처치 배정이 임계값에 의해 완벽하게 결정되는 Sharp RDD(명확한 RDD) 구조의 경우, 처치 할당 규칙은 다음과 같이 지시 함수 $\mathbb{I}(\cdot)$로 표현된다.

$$T_i = \mathbb{I}(R_i \ge c)$$

이때 임계값 $c$ 근방에서의 인과 효과 $\tau_{RDD}$는 임계값 바로 위에서 접근한 결과값의 극한과 바로 아래에서 접근한 결과값의 극한의 차이로 정의되며, 이는 임계값 지점에서의 **국소 평균 처치 효과(Local Average Treatment Effect, LATE)**를 의미한다.

$$\tau_{RDD} = \lim_{r \downarrow c} \mathbb{E}[Y_i \mid R_i = r] - \lim_{r \uparrow c} \mathbb{E}[Y_i \mid R_i = r]$$

이 식의 작동 메커니즘은 매우 직관적이다. 예를 들어, 시험 성적 $R_i$가 60점($c$) 이상인 학생들에게 장학금 처치 $T_i$를 부여한다고 가정해 보자. 59.9점을 받은 학생과 60.1점을 받은 학생은 실질적인 학업 역량이나 배경 요인 면에서 통계적으로 완벽하게 무작위 배치된 수준으로 동일하다고 볼 수 있다. 오직 단 0.2점 차이로 인해 한 명은 장학금을 받고 다른 한 명은 받지 못하게 된다. 따라서 이 임계값 부근의 좁은 대역폭(Bandwidth) 내에서 결과 변수 $Y$(예: 후속 학기 성적 등)의 값을 그래프로 그리면, 임계값 지점에서 불연속적인 점프(Jump)가 발생하며, 이 단절 현상의 크기가 장학금이라는 처치가 유발한 순수 인과적 효과가 된다.

RDD의 주요 유형은 크게 두 가지로 나뉜다. 첫째, 임계값 도달 여부에 따라 처치 여부가 확률 0에서 1로 완벽히 전환되는 **Sharp RDD**가 있고, 둘째, 임계값을 통과할 때 처치 확률이 급격하게 증가하지만 완벽한 0과 1이 아닌 **Fuzzy RDD(퍼지 RDD)**가 있다. 퍼지 RDD의 경우 처치 확률의 도약(Jump) 비율을 분모로 두는 [[Instrumental Variable|도구변수(Instrumental Variable)]] 추정 방식(Wald Estimator)을 사용하여 인과 효과를 보정한다.

RDD 추정이 정당성을 지니기 위해서는 '잠재적 결과의 연속성 가정(Continuity Assumption)'이 필수적이다. 이는 임계값 $c$를 기준으로 실행 변수 외에 다른 교란 요인들이나 개체 고유의 잠재적 결과값 분포가 급격하게 도약하지 않고 부드럽게 연속적이어야 한다는 가정이다. 또한 연구 대상들이 자신이 처치군에 들기 위해 실행 변수를 임의로 조작(Manipulation)할 수 없어야 한다. 조작이 발생했는지 검증하기 위해 임계값 주위에서 데이터 밀도가 비자연적으로 단절되었는지 검사하는 McCrary 밀도 테스트(McCrary Density Test) 등이 필수 진단 도구로 활용된다.

## 관계
- [[Causal Effect Estimation]] 영역에서 RDD는 인위적으로 구성된 경계선 규칙을 기반으로 미관측 교란의 위협으로부터 가장 강건하게 대항하는 고정밀 준실험 프레임워크다.
- [[Average Treatment Effect]]는 RDD가 추정하는 LATE의 전역적 상위 지표에 해당하며, RDD를 통해 얻는 효과는 임계값 주변 개체에 국한된 국소적 효과다.
- [[Difference-in-Differences]]와 함께 RDD는 임의성이 가미된 자연 실험(Natural Experiment) 조건을 적극적으로 포착하여 인과 효과를 추정하는 대표적 동반 방법론이다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
