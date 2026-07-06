---
type: concept
title: Cooperative Game Theory
aliases: [협력 게임 이론, 협동 게임 이론]
domain: [ai]
tags: [수학, 설명가능성, 공정배분]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: []
relates_to: ["[[Shapley Value]]", "[[SHAP]]"]
sources: ["[[(2025) SHAP-based Explanations are Sensitive to Feature Representation]]"]
---
# Cooperative Game Theory

> 여러 참가자가 협력해 얻는 총 이득을 각 참가자의 기여도에 따라 공정하게 배분하는 게임 이론의 분기.

Cooperative Game Theory는 개인 행동의 경쟁보다 집단 협력의 가치 분배에 초점을 둔다. 핵심 질문은 "전체 성과를 이루는 데 누가 얼마나 기여했는가"다. 이때 참가자 집합의 부분집합마다 생길 수 있는 이득을 비교해, 개별 참가자의 한계 기여를 정의한다.

가장 널리 알려진 해는 [[Shapley Value]]다. Shapley Value는 모든 가능한 참가 순서를 평균내어, 어떤 참가자가 협력에 추가될 때 만들어내는 평균적 한계 기여를 계산한다. 그래서 공정성, 효율성, 대칭성 같은 공리를 만족한다. [[SHAP]]은 이 아이디어를 머신러닝 특성 귀속에 가져온 것이다.

이 노트가 중요한 이유는, 설명가능성 연구에서 "기여도 배분"을 수학적으로 정당화하는 기반이기 때문이다. 즉 [[SHAP]]은 단순한 휴리스틱이 아니라 Cooperative Game Theory의 공리적 배분을 실전 모델 설명으로 옮긴 구현체다.

## 관계
- [[Shapley Value]]는 Cooperative Game Theory의 대표 해법이다.
- [[SHAP]]은 Cooperative Game Theory의 공리적 배분을 머신러닝 특성 귀속으로 옮긴 방법이다.
- SHAP 기반 설명의 공정성 해석은 이 이론적 기반 위에 서 있다.

## 출처
- [[(2025) SHAP-based Explanations are Sensitive to Feature Representation]]
