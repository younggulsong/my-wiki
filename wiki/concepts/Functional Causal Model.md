---
type: concept
title: Functional Causal Model
aliases: [함수형 인과 모델, FCM]
domain: [ai, statistics]
tags: [인과발견, LiNGAM, ANM, PNL, 식별가능성]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Causal Discovery]]"]
relates_to: ["[[Structural Causal Model]]"]
sources: []
---
# Functional Causal Model

> 내생 변수를 원인 변수들의 결정론적 함수와 독립적인 외생 노이즈의 결합으로 표현하고, 함수 형태나 노이즈 분포에 구조적 제약을 가함으로써 관찰 데이터만으로 인과 방향을 완전히 식별(Identifiability)해내는 모델링 패러다임.

함수형 인과 모델(Functional Causal Model, FCM)은 [[Structural Causal Model]]에서 각 변수의 생성 과정을 구체적인 수학적 함수로 규정하는 접근법이다. 전통적인 제약 기반 및 점수 기반 알고리즘은 관찰 데이터로부터 방향의 모호성이 남는 Markov 동등성 클래스(CPDAG)만을 식별할 수 있다는 근본적인 한계가 있다. 반면 함수형 인과 모델은 인과 관계의 '비대칭성(asymmetry)'을 수학적으로 증명하여, 부모 노드와 자식 노드 사이의 일방향성 인과 경로를 단 하나의 DAG로 고유하게 찾아낸다. 이를 식별 가능성(identifiability)의 확보라고 하며, 주로 다음과 같은 세 가지 모델이 연구와 실무에서 널리 쓰인다.

- **LiNGAM (Linear Non-Gaussian Acyclic Model)**: 선형 비가우시안 비순환 모델은 변수 간의 관계가 선형(linear)이고, 외생 노이즈가 가우시안(정규) 분포가 아닌 **비가우시안(non-Gaussian)** 분포를 따르며, 그래프가 비순환적이라고 가정한다. 
  
  $$X_i = \sum_{j < i} b_{ij} X_j + e_i$$
  
  여기서 에러 항 $e_i$들은 서로 통계적으로 독립이다. 가우시안 분포 하에서는 상관관계의 대칭성 때문에 인과 방향을 구별할 수 없지만, 데이터가 조금이라도 비가우시안 특성을 띠면 독립성 분석(Independent Component Analysis, ICA)을 통해 방향성(즉, 인과적 순서와 가중치 $b_{ij}$)을 고유하게 추정할 수 있다. 이는 통계학의 Darmois-Skitovich 정리에 기반한 혁신적인 성과다.
- **ANM (Additive Noise Model)**: 가산 노이즈 모델은 인과 관계가 비선형(nonlinear) 함수이고 노이즈가 더해지는 구조($Y = f(X) + e, \ e \perp\!\!\!\perp X$)를 가질 때, 반대 방향($X = g(Y) + \tilde{e}, \ \tilde{e} \perp\!\!\!\perp Y$)으로의 가산 노이즈 모델은 성립할 수 없다는 비대칭성에 기반한다. 선형-가우시안이라는 매우 특수한 경우를 제외하면, 비선형 관계에서는 올바른 인과 방향으로 회귀 분석을 수행했을 때의 잔차(residual)만 입력 변수와 독립이 된다. 따라서 양방향 회귀 분석 후 잔차 독립성 검정을 통해 인과 방향을 판별할 수 있다.
- **PNL (Post-Nonlinear Model)**: 사후 비선형 모델은 가산 노이즈 모델을 일반화하여, 노이즈가 더해진 결과에 측정 왜곡이나 변형을 나타내는 가역적인 사후 비선형 함수 $g$가 추가로 적용된 구조($Y = g(f(X) + e)$)를 가정한다. 다소 복잡하지만 실세계의 비선형 센서 왜곡 등을 반영할 수 있으며, 이 역시 수학적으로 높은 식별 가능성을 제공한다.

## 관계
- [[Causal Discovery]] 분야에서 Markov 동등성 클래스의 경계를 넘어 완전한 DAG를 도출하게 해주는 핵심 열쇠다.
- [[Structural Causal Model]]의 구체적인 함수 형태($f_i$)와 외생 변수($U_i$) 분포에 대한 특수한 가정을 추가함으로써 모델을 완성한다.
- 데이터의 선형성 여부 및 노이즈의 가우시안 여부에 따라 LiNGAM, ANM, PNL 중 적합한 방법론을 선택하여 인과 구조 학습을 진행한다.

## 출처
- Shimizu, S., Hoyer, P. O., Hyvärinen, A., & Kerminen, A. (2006). A linear non-Gaussian acyclic model for causal discovery. *Journal of Machine Learning Research*, 7, 2003-2030.
- Hoyer, P., Janzing, D., Mooij, J. M., Peters, J., & Schölkopf, B. (2009). Nonlinear causal discovery with additive noise models. *Advances in Neural Information Processing Systems*, 21.
