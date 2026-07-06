---
type: concept
title: Shapley Value
aliases: [섀플리 값, 샤플리 값, Shapley values]
domain: [ai]
tags: [게임이론, 기여도분배, XAI]
origin: commissioned
created: 2026-06-27
updated: 2026-06-27
relates_to: ["[[Explainable AI]]", "[[SHAP]]"]
sources: ["[[(2025) SHAP-based Explanations are Sensitive to Feature Representation]]"]
---
# Shapley Value

> 협력 게임에서 각 참가자가 전체 성과에 기여한 몫을 공정하게 배분하는 값. 1953년 Lloyd Shapley가 제안.

## 수식

플레이어 집합 $N$에서 플레이어 $i$의 Shapley Value는:

$$\phi_i(v) = \sum_{S \subseteq N \setminus \{i\}} \frac{|S|!\;(|N| - |S| - 1)!}{|N|!} \bigl[v(S \cup \{i\}) - v(S)\bigr]$$

각 항의 의미:
- $v(S \cup \{i\}) - v(S)$: 연합 $S$에 플레이어 $i$가 추가될 때의 **한계 기여(marginal contribution)**.
- $\frac{|S|!\;(|N| - |S| - 1)!}{|N|!}$: 모든 가능한 참가 순서에서 플레이어 $i$가 정확히 이 위치에 올 **확률** — 즉 모든 순서에 대한 평균 한계 기여가 된다.

직관: "플레이어 $i$가 있는 경우와 없는 경우의 성과 차이"를 가능한 모든 부분 연합(coalition)에 대해 가중 평균한다.

## 공정성 공리

Shapley Value는 다음 네 공리를 동시에 만족하는 **유일한** 배분 방식이다:

| 공리 | 의미 |
|------|------|
| **효율성(Efficiency)** | $\sum_{i \in N} \phi_i = v(N)$ — 모든 기여도의 합이 전체 성과와 일치한다. |
| **대칭성(Symmetry)** | 어떤 순서로 참가해도 기여가 같으면 같은 몫을 받는다. |
| **더미(Dummy)** | 어떤 연합에서도 기여가 0인 플레이어는 0을 받는다. |
| **가산성(Additivity)** | 두 게임의 합산 게임에서의 몫 = 각 게임 몫의 합. |

효율성이 특히 중요하다 — 전체 성과가 정확히 배분되므로, 모든 기여도가 "닫혀" 있다.

## 계산 복잡도

정확한 계산은 $|N|$개 플레이어에 대해 $2^{|N|}$개 부분 집합을 고려해야 하므로 **지수 복잡도** $O(2^n)$다. 현실에서는 Monte Carlo 샘플링이나 구조적 근사로 처리한다.

## 머신러닝에의 적용

"플레이어=입력 특성, 성과=모델 예측"으로 대응시키면 각 특성의 예측 기여도를 공정하게 계산할 수 있다 — 이것이 [[SHAP]]의 이론적 토대다. 특성 $i$의 Shapley Value:

$$\phi_i = \sum_{S \subseteq F \setminus \{i\}} \frac{|S|!\;(|F| - |S| - 1)!}{|F|!} \bigl[f(S \cup \{i\}) - f(S)\bigr]$$

여기서 $F$는 전체 특성 집합, $f(S)$는 특성 집합 $S$만 사용했을 때의 모델 예측(나머지 특성은 기댓값 등으로 대체).

## 관계
- [[SHAP]]는 이 값을 머신러닝 설명에 효율적으로 적용한 대표 구현이다.
- 협력 게임 이론의 핵심 개념으로, 비용·이익 배분·연합 형성 등 폭넓은 도메인에 적용된다.

## 출처
- Shapley, L.S. (1953) "A Value for n-Person Games" — 원 논문.
- [[(2025) SHAP-based Explanations are Sensitive to Feature Representation]]
