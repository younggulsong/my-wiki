---
type: concept
title: Frontdoor Criterion
aliases: [정문 기준, 프론트도어 기준]
domain: [statistics, ai]
tags: [인과관계, Pearl, DAG, 프론트도어]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Structural Causal Model]]"]
relates_to: ["[[Mediator]]", "[[Confounder]]", "[[Do-Calculus]]", "[[Backdoor Criterion]]"]
---
# Frontdoor Criterion

> 관찰되지 않은 교란 변수가 존재하여 백도어 기준을 적용할 수 없을 때, 원인 변수 $X$와 결과 변수 $Y$ 사이의 인과적 경로 상에 존재하는 매개 변수(Mediator) 집합 $Z$를 활용하여 개입 효과를 식별하는 그래픽 기준.

프론트도어 기준(Frontdoor Criterion)은 Judea Pearl에 의해 제안된 인과 효과 식별 기법으로, 처치 변수 $X$와 결과 변수 $Y$ 사이에 관찰할 수 없거나 통제 불가능한 [[Confounder|교란 변수(Confounder)]] $U$가 존재하여 [[Backdoor Criterion|백도어 기준(Backdoor Criterion)]]을 전혀 실행할 수 없는 절망적인 구조적 상황에서도 인과 효과를 온전히 추정할 수 있게 하는 획기적인 우회 조건이다. 이 조건은 원인 $X$가 결과 $Y$에 영향을 미치는 경로가 오직 중간 매개 변수인 [[Mediator|매개 변수(Mediator)]] $Z$를 거쳐서만 전달된다는 구조적 직관에 바탕을 둔다.

구체적으로, 인과 그래프 상에서 변수 $Z$ 집합이 $(X, Y)$에 대하여 다음 세 가지 성질을 보장할 때 프론트도어 기준을 만족한다고 정의된다.

1. **완전한 매개**: $Z$는 $X$에서 $Y$로 가는 모든 유향 경로(Directed Path)를 중간에서 차단(Intersect)한다.
2. **X-Z 간 역문 경로 부재**: $X$에서 $Z$로 가는 역문 경로(Backdoor Path)가 존재하지 않는다. (또는 그러한 경로가 모두 차단되어 있다.)
3. **Z-Y 간 역문 경로의 X 차단**: $Z$에서 $Y$로 가는 모든 역문 경로는 $X$를 조건부화함으로써 완벽하게 차단된다.

프론트도어 기준이 만족되면, 복잡한 인과 효과인 $P(Y \mid do(X=x))$는 관찰 가능한 조건부 확률 분포들의 2단계 연쇄 합으로 변환되는 프론트도어 조정(Frontdoor Adjustment) 공식에 의해 완전히 식별된다.

$$P(Y \mid do(X=x)) = \sum_{z} P(Z=z \mid X=x) \sum_{x'} P(Y \mid X=x', Z=z) P(X=x')$$

이 공식이 유도되는 2단계 과정의 기하학적 직관은 다음과 같다. 먼저 첫 번째 단계는 $X$가 매개 변수 $Z$에 미치는 효과를 추정하는 것이다. $X$와 $Z$ 사이에는 관찰되지 않는 교란 요인 $U$에서 출발하여 $Z$로 직접 연결되는 경로가 없으므로 역문 경로가 존재하지 않는다. 따라서 $P(Z \mid do(X)) = P(Z \mid X)$가 성립한다. 두 번째 단계는 매개 변수 $Z$가 결과 $Y$에 미치는 인과 효과를 구하는 것이다. $Z$와 $Y$ 사이에는 관찰되지 않은 요인 $U$로 통하는 역문 경로($Z \leftarrow X \leftarrow U \rightarrow Y$)가 존재하지만, 다행히도 이 경로에 위치한 $X$는 관찰 가능한 변수다. 따라서 $X$를 통제(백도어 조정)해주면 $Z$에서 $Y$로 가는 효과 $P(Y \mid do(Z)) = \sum_{x'} P(Y \mid Z, X=x') P(X=x')$를 편향 없이 얻게 된다. 최종적으로 이 두 가지 독립적인 부분 효과를 체인 룰처럼 결합함으로써, 관찰되지 않는 교란 요인 $U$의 방해를 완벽하게 배제하고 $X \rightarrow Y$의 총체적인 인과 효과를 추론할 수 있게 된다.

## 관계
- [[Structural Causal Model]]은 프론트도어 기준을 그래프상에서 d-separation을 활용해 검증하고 식별 공식을 도출하기 위한 수학적 플랫폼이다.
- [[Mediator]]는 프론트도어 식별의 핵심 매개체 변수로, 원인의 모든 효과를 통과시키는 완충 지대 역할을 수행한다.
- [[Backdoor Criterion]]은 프론트도어 식별의 두 번째 단계인 $Z \rightarrow Y$ 효과 계산 과정에서 $X$를 통제하는 수학적 도구로 쓰인다.
- [[Do-Calculus]]는 프론트도어 공식 유도의 기초가 되는 대수 규칙(Rule 1, 2, 3)들의 조합으로 이 유도 과정을 엄밀히 증명한다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
