---
type: concept
title: Causal Abstraction on Graphs
aliases: [그래프 인과 추상화]
domain: [ai]
tags: [인과추론, 그래프, 추상화]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
relates_to: ["[[Causal Knowledge Graph]]", "[[Causal Representation Learning on Graphs]]"]
---
# Causal Abstraction on Graphs

> 복잡하고 노드 밀도가 높은 미시 수준(Micro-level)의 인과 그래프를 더 단순하고 해석 가능한 거시 수준(Macro-level)의 인과 그래프로 매핑하면서, 두 수준 간의 개입(Intervention) 결과가 구조적으로 일관되게 보존되도록 보장하는 수학적·이론적 프레임워크.

Causal Abstraction on Graphs는 수만 개의 변수들로 구성된 거대한 물리적 혹은 정보적 네트워크에서 핵심적인 인과 관계 구조만을 보존한 채 시스템을 단순화하기 위한 고도의 수학적 방법론이다. 실세계의 복잡계 시스템을 분석할 때 모든 미시적 변수 간의 인과적 관계식(예: 개별 뉴런의 전위 변화, 유전자 가닥별 화학 반응)을 그대로 유지하며 인과 추론을 수행하는 것은 연산의 한계와 노이즈 누적으로 인해 불가능에 가깝다. 따라서 우리는 세포 수준, 혹은 경로(Pathway) 수준의 거시적 요약 노드를 선언해 분석하기를 원한다. 이때 Causal Abstraction은 미시적 그래프 상에 임의의 인위적인 개입을 가하고 이를 거시 수준으로 매핑한 결과가, 처음부터 거시 수준의 추상 노드에 해당 개입을 매핑해 가했을 때 도출되는 예측 결과와 항상 완벽히 일치해야 함을 요구한다.

이러한 일관성은 인과 다이어그램에서 **교환법칙(Commutativity)**이라는 대수학적 성질로 엄밀하게 정의된다. 즉, 미시 상태 공간의 개입 연산 $do(X_{\text{micro}})$를 수행한 뒤 추상화 매핑 함수 $\tau$를 통과시켜 얻는 거시 상태 분포가, 미시 개입을 거시 개입 $do(X_{\text{macro}})$로 바꾼 뒤 거시 상태 공간에서 직접 계산하여 도출한 상태 분포와 일치해야 한다. 만약 이 조건이 충족된다면, 이 추상화는 '정밀한(Exact) 인과 추상화'로 간주되며, 두 레벨 간의 인과적 서사가 왜곡 없이 완벽히 정렬되었음을 의미한다. 현실적인 대규모 지식 그래프의 경우 완벽한 일관성 대신 오차 범위를 허용하는 '근사적(Approximate) 인과 추상화'를 모델링하기 위해 쿨백-라이블러 발산(KL Divergence) 등의 거리 메트릭을 최소화하는 방향으로 매핑 매개변수를 최적화한다.

Causal Abstraction은 [[Causal Knowledge Graph]]를 실제 의사결정 시스템에 탑재하는 데 결정적인 교량 역할을 수행한다. 수억 개에 달하는 지식 그래프 노드 중 불필요한 세부 정보를 가진 서브그래프들을 몇 개의 거시적 영향력 노드로 기하학적으로 뭉쳐 표현함으로써 정보 손실 없이 인과 추론 속도를 획기적으로 향상시킬 수 있으며, 인간 사용자가 이해할 수 있는 최적의 추상 레벨에서 원인 분석 보고서를 도출할 수 있게 돕는다.

## 관계
- [[Causal Knowledge Graph]]의 극단적인 노드 개수 팽창 문제를 해결하기 위해, 논리적이고 일관성을 갖춘 거시적 도메인 단위로 그래프를 압축하는 도구로 쓰인다.
- [[Causal Representation Learning on Graphs]]가 저차원 latent 임베딩을 구성할 때, 거시적 관점의 일관된 인과 법칙을 만족하도록 규제(Regularization)하는 조건식을 제시한다.
- [[Community Detection]]과 유사하게 그래프 분할을 수행하지만, 단순한 밀집도 기준이 아닌 '인과적 개입의 동형성(Isomorphism)'을 기준으로 노드 융합을 지휘한다는 점에서 이론적 차별성을 갖는다.

## 출처
- Rubenstein, P. K. et al. (2017). "Causal relation at different levels of abstraction". UAI.
- Beckers, S., & Halpern, J. Y. (2019). "Abstracting causal models". AAAI.
