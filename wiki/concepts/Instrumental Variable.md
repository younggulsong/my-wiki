---
type: concept
title: Instrumental Variable
aliases: [도구변수]
domain: [statistics, ai]
tags: [인과관계, 인과추론, 통계학, 계량경제학]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Causal Effect Estimation]]"]
relates_to: ["[[Confounder]]", "[[Structural Causal Model]]"]
---
# Instrumental Variable

> 원인 변수 $X$와 결과 변수 $Y$ 모두에 영향을 미치는 관찰되지 않은 교란 변수가 존재할 때, $X$에는 직접적인 영향을 미치지만 $Y$에는 오직 $X$를 통해서만 간접적으로 영향을 미치는 제3의 변수.

도구변수(Instrumental Variable, IV)는 [[Causal Effect Estimation|인과 효과 추정]] 과정에서 관찰되지 않은 [[Confounder|교란 변수(Unobserved Confounder)]]가 존재하여 기존의 공변량 통제 방식([[Backdoor Criterion|백도어 조정]] 등)을 전혀 쓸 수 없을 때, 이를 우회하여 원인 변수 $X$와 결과 변수 $Y$ 사이의 일관된 인과 효과를 추정하기 위해 고안된 계량경제학과 통계학의 핵심 도구다. 

인과 그래프 $G$ 상에서 도구변수 $Z$가 성립하기 위해서는 다음 세 가지의 엄격한 가정이 충족되어야 한다.

```mermaid
graph LR
    Z[도구변수 Z] --> X[처치 변수 X]
    X --> Y[결과 변수 Y]
    U((미관측 교란 U)) --> X
    U --> Y
```

1. **연관성 (Relevance)**: 도구변수 $Z$는 처치 변수 $X$와 통계적으로 연관되어 있어야 한다. 즉, $Z$가 변하면 $X$도 실질적으로 변화해야 한다. ($Cov(Z, X) \neq 0$)
2. **배제 제약 (Exclusion Restriction)**: 도구변수 $Z$는 결과 변수 $Y$에 직접적인 영향을 미치지 않으며, 오직 처치 변수 $X$라는 정문을 거쳐서만 간접적으로 영향을 미쳐야 한다. 즉, $Z \rightarrow Y$와 같은 직접 화살표나 다른 우회 유향 경로는 존재하지 않는다.
3. **도구의 독립성 (Instrument Unconfoundedness)**: 도구변수 $Z$와 결과 변수 $Y$ 사이의 관계를 교란하는 공통 원인이 존재하지 않아야 한다. 즉, $Z$는 관찰되지 않는 교란 변수 $U$와 아무런 상관관계가 없다. ($Cov(Z, U) = 0$)

도구변수를 활용한 가장 단순한 예로, 선형 인과 관계 모형 $Y = \beta X + U$에서 $Cov(X, U) \neq 0$인 교란 상황이 발생했을 때, 위의 가정을 만족하는 도구변수 $Z$가 존재한다면 OLS(최소자승법) 추정량이 가지는 편향을 해결할 수 있다. 이때 도구변수 추정량 $\beta_{IV}$는 다음과 같이 외생적인 상관 계수의 비율로 계산된다.

$$\beta_{IV} = \frac{Cov(Y, Z)}{Cov(X, Z)}$$

또한 이진 변수 $X$와 $Z$를 갖는 비선형 또는 국소적 상황에서는 이를 '발트 추정량(Wald Estimator)' 형식으로 나타낼 수 있다.

$$\beta_{Wald} = \frac{\mathbb{E}[Y \mid Z=1] - \mathbb{E}[Y \mid Z=0]}{\mathbb{E}[X \mid Z=1] - \mathbb{E}[X \mid Z=0]}$$

직관적으로, 도구변수 $Z$는 처치 변수 $X$ 내부에 섞여 있는 정보 중 교란 요인 $U$로부터 완전히 해방된 깨끗한 '외생적 변동분'만을 분리해 내는 체 역할을 한다. $Z$의 변동으로 인해 나타나는 $Y$의 변화량($Cov(Y, Z)$)을 계산한 다음, 그것이 $X$의 변동량($Cov(X, Z)$)에 기인한 스케일만큼 나누어 줌으로써 $X \rightarrow Y$의 순수한 직접 효과를 유추하는 원리다.

실무적으로 도구변수를 활용하는 가장 대표적인 추정 알고리즘은 2단계 최소자승법(Two-Stage Least Squares, 2SLS)이다. 1단계에서 도구변수 $Z$로 처치 변수 $X$를 예측하는 회귀식을 구성하여 교란으로부터 정화된 예측값 $\hat{X}$을 구하고, 2단계에서 이 예측값 $\hat{X}$을 통해 결과 변수 $Y$를 예측하는 회귀 분석을 돌려 인과 효과를 추정한다. 다만, 도구변수와 처치 변수의 연관성이 너무 낮은 '약한 도구변수(Weak Instrument)' 문제를 겪게 되면 추정치의 분산과 편향이 심각하게 커지므로 사용 시 주의가 필요하다. 또한 도구변수의 적합성(특히 배제 제약)은 데이터 분석만으로 완전히 검증할 수 없으며, 반드시 도메인 지식에 근거하여 논리적으로 정당화되어야 한다.

## 관계
- [[Causal Effect Estimation]]은 도구변수 기법을 통해 미관측 공변량의 한계를 극복하고 완성도 높은 인과 강도를 수치화한다.
- [[Confounder]]는 도구변수가 도려내고자 하는 근본적인 대상인 '관찰되지 않는 교란 요인'이다.
- [[Structural Causal Model]]은 도구변수가 갖는 세 가지 주요 핵심 가정을 인과 DAG 상에서 경로 차단 조건으로 엄밀하게 도식화하고 분석한다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
