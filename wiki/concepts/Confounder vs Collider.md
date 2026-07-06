---
type: concept
title: Confounder vs Collider
aliases: [교란변수와 합류변수, 교란변수 vs 합류변수]
domain: [statistics, ai]
tags: [인과관계, 통계, 조건부독립, 편향]
origin: commissioned
created: 2026-07-01
updated: 2026-07-01
builds_on: ["[[Confounder]]", "[[Collider]]"]
relates_to: ["[[Causal Inference]]", "[[Structural Causal Model]]"]
sources: ["[[(2025) Causal Inference with Large Language Model — A Survey]]"]
---
# Confounder vs Collider

> 인과 추론에서 [[Confounder]](교란변수)와 [[Collider]](합류변수)에 대해 조건부화(통제)를 수행했을 때 통계적 연결성과 편향이 변화하는 수학적·논리적 원리.

[[Causal Inference]](인과 추론) 및 [[Structural Causal Model]](SCM)에서 가짜 상관관계(Spurious Correlation)를 제어하기 위해서는 변수의 기하학적 구조를 파악하고 올바른 조건부화(Conditioning)를 수행해야 한다. 두 변수는 그래프 구조에서 정반대의 형태를 취하며, 조건부화에 따른 독립성 변화 메커니즘 역시 완전히 반대로 작동한다.

---

## 1. Confounder (교란변수)와 분기 구조

### 1.1 메커니즘
교란변수 $C$는 원인 변수 $X$와 결과 변수 $Y$의 **공통 원인(Common Cause)**으로 작동하는 분기(Fork) 구조를 형성한다.
$$X \leftarrow C \rightarrow Y$$

이 구조에서 $C$는 $X$와 $Y$ 사이에 역방향 경로인 **백도어 경로(backdoor path)**를 생성하며, $X$와 $Y$ 사이에 직접적인 인과가 없음에도 통계적 종속성을 유발한다.

### 1.2 조건부화에 따른 변화
* **조건부화 전 ($X \not\perp Y$)**: 공통 원인 $C$의 변동이 $X$와 $Y$ 모두에 투사되므로 상관관계가 관찰된다.
  $$P(X, Y) = \sum_{c} P(X \mid C=c) P(Y \mid C=c) P(C=c) \neq P(X)P(Y)$$
* **조건부화 후 ($X \perp Y \mid C$)**: $C$를 특정 값 $c$로 고정하여 통제하면, 둘 사이의 동조를 유발하던 정보원인 $C$의 변동성이 소거된다. 결과적으로 백도어 경로가 차단(blocked)되며 조건부 독립이 성립한다.
  $$P(X, Y \mid C) = P(X \mid C)P(Y \mid C)$$

* **직관적 예시**: 기온($C$)이 높을 때 아이스크림 판매량($X$)과 물놀이 사고($Y$)가 동시에 증가하여 가짜 상관관계가 생기지만, '기온이 30도인 날'($C=30$)로 대상을 제한하면 두 변수 사이의 상관관계는 사라진다.

---

## 2. Collider (합류변수)와 합류 구조

### 2.1 메커니즘
합류변수 $Z$는 두 원인 변수 $X$와 $Y$의 **공통 결과(Common Effect)**로 작동하는 합류(V-structure) 구조를 형성한다.
$$X \rightarrow Z \leftarrow Y$$

이 구조에서는 두 원인이 합류점 $Z$에서 충돌하며, 기본적으로 정보의 흐름이 $Z$에서 차단되어 있다.

### 2.2 조건부화에 따른 변화
* **조건부화 전 ($X \perp Y$)**: $X$와 $Y$는 독립적인 외생 변수이며 상호간에 아무런 정보도 공유하지 않는다.
  $$P(X, Y) = P(X)P(Y)$$
* **조건부화 후 ($X \not\perp Y \mid Z$)**: 공통 결과인 $Z$(혹은 그 후손 노드)를 분석 모델에 포함하여 통제하거나 샘플 선택 기준으로 삼으면, 차단되어 있던 경로가 강제로 활성화(d-connection)되어 가짜 연관성이 유발된다.
  $$P(X, Y \mid Z) \neq P(X \mid Z)P(Y \mid Z)$$

* **원인 설명(Explaining Away) 효과**: $Z = X + Y$ 구조에서 $Z$가 어떤 상수 $z$로 고정된다면, $X$의 값이 증가할 때 $Y$의 값은 반드시 감소해야만 $Z=z$를 유지할 수 있다. 이로 인해 원래 독립이었던 $X$와 $Y$ 사이에 인위적인 음의 상관관계가 발생한다.
* **직관적 예시 (버크슨의 역설)**: 외모($X$)와 연기력($Y$)은 무관하지만, '유명 배우 집단'($Z=1$)이라는 합류변수를 기준으로 선택(조건부화)하여 조사하면, 외모가 뛰어난 배우는 연기력이 떨어지고 연기력이 독보적인 배우는 외모가 평범하다는 인위적인 음의 상관관계가 나타난다.

---

## 3. 요약 및 비교

인과 효과의 식별 가능성(identifiability)을 확보하기 위해 각 변수를 어떻게 조작해야 하는지 정리한 표는 다음과 같다.

| 구분 | [[Confounder]] (교란변수) | [[Collider]] (합류변수) |
| :--- | :--- | :--- |
| **인과적 구조** | 분기 (Fork, $X \leftarrow C \rightarrow Y$) | 합류 (V-structure, $X \rightarrow Z \leftarrow Y$) |
| **인과적 관계** | 공통 원인 (Common Cause) | 공통 결과 (Common Effect) |
| **비조건부 상태** | 정보 경로 활성화 ($X \not\perp Y$) | 정보 경로 차단 ($X \perp Y$) |
| **조건부화 결과** | **경로 차단 ($X \perp Y \mid C$)** | **경로 활성화 ($X \not\perp Y \mid Z$)** |
| **통제(Control) 정책** | **반드시 통제해야 함** (교란 편향 제거) | **절대로 통제하지 않아야 함** (선택 편향 방지) |
| **유발 편향** | 교란 편향 (Confounding Bias) | 충돌/선택 편향 (Collider/Selection Bias) |

## 관계
- [[Confounder]]와 [[Collider]]는 d-separation 규칙을 이루는 가장 핵심적인 대조 관계다.
- 이 원리는 [[Backdoor Criterion]]에서 교란 경로를 차단할 변수 집단을 선택할 때 직접적으로 활용된다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
