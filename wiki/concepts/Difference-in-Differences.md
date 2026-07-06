---
type: concept
title: Difference-in-Differences
aliases: [DiD, 이중차분법]
domain: [statistics, ai]
tags: [인과관계, 인과추론, 통계학, 준실험]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Causal Effect Estimation]]"]
relates_to: ["[[Average Treatment Effect]]", "[[Regression Discontinuity Design]]"]
---
# Difference-in-Differences

> 처치 집단과 통제 집단의 처치 전후 결과 변수 변화량을 비교함으로써, 시간의 흐름에 따른 공통 변화와 두 집단 간의 고정적인 관찰 불가능한 이질성을 배제하고 인과 효과를 추정하는 준실험(Quasi-experimental) 디자인.

이중차분법(Difference-in-Differences, DiD)은 경제학, 사회과학 및 비즈니스 임팩트 평가에서 널리 활용되는 대표적인 준실험 설계론이다. 인과 추론 연구에서 가장 까다로운 장벽 중 하나는 시간의 경과에 따라 외부 환경(경기 변동, 계절성 등)이 자연스럽게 변하는 '시계열적 효과'와 처치 집단과 통제 집단 자체가 본질적으로 다르게 구성되어 발생하는 '집단 간 고유의 이질성(시간-불변 교란 요인)'이다. 이중차분법은 데이터의 종단적 구조(Panel Data 혹은 Repeated Cross-sectional Data)를 활용하여 이 두 가지 왜곡 요인을 이중의 뺄셈 연산으로 완벽히 상쇄하고 순수한 개입 효과만을 발라낸다.

수학적으로 처치 여부를 결정하는 집단 구분 $G \in \{T, C\}$ (처치군, 통제군)과 개입 전후 시점 $t \in \{\text{pre}, \text{post}\}$가 주어졌을 때, 각 집단과 시점에 따른 결과 변수의 기대값을 각각 $Y_{G, t}$라고 정의한다. 이때 이중차분 추정량 $\tau_{DiD}$는 다음과 같이 이중 차분 형태로 계산된다.

$$\tau_{DiD} = (Y_{T, \text{post}} - Y_{T, \text{pre}}) - (Y_{C, \text{post}} - Y_{C, \text{pre}})$$

이 식의 논리 구조는 다음과 같다. 첫 번째 차분인 $(Y_{T, \text{post}} - Y_{T, \text{pre}})$는 처치군에서 나타난 시간 경과에 따른 변화량이다. 이 변화량 안에는 순수한 처치의 효과뿐만 아니라 시간이 흐르면서 자연스럽게 변한 트렌드 효과가 혼재되어 있다. 두 번째 차분인 $(Y_{C, \text{post}} - Y_{C, \text{pre}})$는 개입을 받지 않은 통제군이 보인 시간 경과에 따른 변화량으로, 오직 자연적인 트렌드 효과만을 대변한다. 따라서 처치군의 변화량에서 통제군의 변화량을 빼줌으로써 공통적인 시계열 트렌드를 완벽히 제거하고 개입으로 인한 순수 효과를 분리한다. 이를 회귀 분석 프레임워크로 정형화하면 다음과 같이 상호작용항(Interaction Term)을 포함하는 선형 모형으로 구성할 수 있다.

$$Y_{it} = \beta_0 + \beta_1 \text{Treatment}_i + \beta_2 \text{Post}_t + \beta_3 (\text{Treatment}_i \times \text{Post}_t) + \epsilon_{it}$$

여기서 $\text{Treatment}_i$는 처치군 여부(1 또는 0), $\text{Post}_t$는 개입 후 시점 여부(1 또는 0)를 나타내며, 두 더미 변수의 곱인 상호작용항의 계수 $\beta_3$가 바로 편향이 제거된 이중차분 인과 효과 추정치 $\tau_{DiD}$가 된다.

이중차분법이 타당성을 인정받기 위한 가장 치명적이고 중요한 전제 조건은 **평행 추세 가정(Parallel Trends Assumption)**이다. 이는 만약 처치가 적용되지 않았더라면 처치군과 통제군이 시간이 흐름에 따라 동일한 궤적으로 변화했을 것이라는 가정이다. 두 집단의 절대적인 결과값 수준은 달라도 상관없으나, 시간에 따른 변화 추세(기울기)는 평행해야 한다. 만약 처치 전에 이미 두 집단의 트렌드가 다르게 움직였거나(Diverging Trends), 개입 시점에 처치군에게만 영향을 준 제3의 외생적 충격이 가해진 경우 평행 추세 가정이 무너져 추정 결과에 심각한 편향이 발생한다. 이를 검증하기 위해 연구자들은 개입 이전의 여러 시점 데이터를 확보하여 사전 추세를 테스트하는 이벤트 연구(Event Study) 디자인 등을 병행하여 가정을 정당화한다.

## 관계
- [[Causal Effect Estimation]]에서 이중차분법은 종단적 시계열 흐름과 고정 효과 통제를 결합하여 인과 강도를 추론하는 특수한 실행 구조다.
- [[Average Treatment Effect]]는 이중차분법을 통해 최종적으로 식별 및 획득하고자 하는 표적 인과 효과 수치에 해당한다.
- [[Regression Discontinuity Design]]은 이중차분법과 유사하게 자연적인 경계선을 이용해 통제 집단을 모방하지만, 시계열적 종단 정보가 아닌 특정 실행 변수의 불연속성을 타깃으로 삼는다는 점에서 방법론적 차이를 보인다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
