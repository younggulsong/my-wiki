---
type: concept
title: Do-Calculus
aliases: [do-연산, do-calculus]
domain: [statistics, ai]
tags: [인과관계, Pearl, do-연산, 인과대수]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Ladder of Causation]]"]
relates_to: ["[[Backdoor Criterion]]", "[[Frontdoor Criterion]]", "[[Structural Causal Model]]"]
---
# Do-Calculus

> 개입(Intervention)을 포함하는 인과적 확률 식을 순수 관찰 확률 분포로 변환하기 위해 Judea Pearl이 정의한 세 가지 추론 규칙으로 구성된 대수적 연산 체계.

Do-Calculus(Do-연산)는 Judea Pearl이 정립한 인과대수학의 중추적 정수다. [[Ladder of Causation|인과 계층]]의 두 번째 단계(Rung 2, 개입)에 대응하는 기호인 $do(X)$ 연산이 포함된 임의의 결합 확률 분포식을, 첫 번째 단계(Rung 1, 관찰)인 일반적인 조건부 확률 $P(Y \mid X)$로만 구성된 식으로 변환(식별)하기 위한 대수 규칙들의 집합이다. Do-Calculus는 임의의 인과 그래프(DAG) 구조를 기반으로, 어떤 인과 효과가 관찰 데이터로부터 고유하게 추정 가능한지(식별 가능성, Identifiability) 판별하고 이를 실제로 수식화하는 표준 도구로 기능한다.

기본적으로 주어진 인과 그래프 $G$에 대해, 임의의 변수 집합 $X$를 외생적으로 개입하여 고정시킨 가상의 수정 그래프들을 기호로 정의한다. $G_{\overline{X}}$는 $X$로 들어오는 모든 화살표를 제거한 그래프(즉, $X$의 부모들과의 연관을 차단한 그래프)이고, $G_{\underline{X}}$는 $X$에서 나가는 모든 화살표를 제거한 그래프(즉, $X$가 후손들에게 미치는 인과적 영향을 도려낸 그래프)이다. Do-Calculus는 이와 같이 수정된 그래프에서의 조건부 독립 성질(d-separation)을 활용하여 다음과 같은 세 가지 엄밀한 수학적 변환 규칙을 규정한다.

### 제1법칙: 관찰의 삽입 및 삭제 (Insertion/Deletion of Observations)
개입 하에서도 특정 변수 $Z$와 결과 $Y$가 조건부 독립이라면, $Z$에 관한 관찰 정보는 확률식에서 무시될 수 있다.
$$P(Y \mid do(X), Z, W) = P(Y \mid do(X), W) \quad \text{if } (Y \perp\!\!\!\perp Z \mid X, W)_{G_{\overline{X}}}$$

### 제2법칙: 행동과 관찰의 교환 (Action/Observation Exchange)
처치 변수 $Z$로 통하는 모든 역문 경로가 차단된 상태라면, $Z$에 개입을 가하는 행동($do(Z)$)은 단순한 $Z$의 관찰 정보로 전환될 수 있다. 이 규칙은 [[Backdoor Criterion|백도어 조정]]의 수학적 모태가 된다.
$$P(Y \mid do(X), do(Z), W) = P(Y \mid do(X), Z, W) \quad \text{if } (Y \perp\!\!\!\perp Z \mid X, W)_{G_{\overline{X}\underline{Z}}}$$

### 제3법칙: 행동의 삽입 및 삭제 (Insertion/Deletion of Actions)
처치 변수 $Z$에서 결과 $Y$로 가는 유향 경로가 모두 통제되거나 존재하지 않아 아무런 영향도 주지 않는다면, $Z$에 가하는 개입 행동($do(Z)$)을 수식에서 완전히 삭제할 수 있다.
$$P(Y \mid do(X), do(Z), W) = P(Y \mid do(X), W) \quad \text{if } (Y \perp\!\!\!\perp Z \mid X, W)_{G_{\overline{X}\overline{Z(W)}}}$$
*(여기서 $Z(W)$는 그래프 $G_{\overline{X}}$에서 $W$ 노드들의 조상이 아닌 $Z$의 서브셋 노드들이다.)*

Do-Calculus의 역사적 중요성은 이것이 지닌 '완전성(Completeness)'에 있다. 2006년 컴퓨터 과학자 Ilya Shpitser와 Yimin Huang 등에 의해 독립적으로 증명된 바에 따르면, 임의의 인과 그래프 하에서 관찰 데이터를 통해 식별할 수 있는 모든 인과 효과 $P(Y \mid do(X))$는 이 세 가지 규칙만을 유한하게 적용함으로써 예외 없이 관찰 가능한 확률 분포 식으로 유도될 수 있음이 밝혀졌다. 반대로, Do-Calculus를 통해 관찰 식으로 변환되지 않는 식은 해당 그래프 구조 하에서 절대로 식별할 수 없는(Identifiable하지 않은) 인과 관계임이 입증된다.

## 관계
- [[Ladder of Causation]]의 Rung 2(개입) 질문을 Rung 1(연관) 식으로 공식 변환하는 열쇠가 Do-Calculus다.
- [[Structural Causal Model]]은 Do-Calculus 규칙의 적용 기준이 되는 개입 그래프($G_{\overline{X}}$, $G_{\underline{X}}$)를 구성하는 개념적 프레임워크다.
- [[Backdoor Criterion]]과 [[Frontdoor Criterion]]은 Do-Calculus의 3대 규칙들을 체계적으로 연결하여 자주 쓰이는 범용적인 인과 공식으로 사전 정의해 둔 대표적인 특수 정리들이다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
