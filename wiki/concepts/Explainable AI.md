---
type: concept
title: Explainable AI
aliases: [XAI, 설명가능한 AI, 설명가능성]
domain: [ai]
tags: [XAI, 해석가능성, 신뢰성]
origin: commissioned
created: 2026-06-27
updated: 2026-06-28
relates_to: ["[[SHAP]]", "[[Shapley Value]]", "[[LIME]]", "[[Model-Agnostic Explanation]]", "[[Surrogate Model]]"]
sources: ["[[(2025) SHAP-based Explanations are Sensitive to Feature Representation]]"]
---
# Explainable AI

> **Explainable AI**(설명 가능한 인공지능, XAI)는 AI 모델의 판단 근거를 사람이 이해할 수 있게 드러내는 기법·연구 분야다.

대출·채용·의료처럼 결정의 책임을 묻는 고위험 영역에서 "왜 이런 결정이 나왔는가"를 설명할 수 있어야 한다는 요구에서 출발했다. EU AI Act, GDPR의 "설명을 받을 권리"처럼 법·규제 요건이 되면서 중요성이 커졌다. 대표적 도구는 한 관측치의 예측에 각 특성이 기여한 정도를 수치화하는 **국소 특성 기반 설명(local feature-based explanation)**이며, [[SHAP]]가 그 대표다.

대표적인 사후 설명 기법은 다음과 같다.

- [[LIME]] — 입력 포인트 주변에서 변조 샘플을 구하고 국소 선형 모델을 학습시키는 모델 아그노스틱 사후 설명법
- [[SHAP]] — [[Shapley Value]]를 이용해 각 특성의 예측 기여도를 공리적으로 배분하는 사후 설명법

핵심 긴장은 설명이 *모델의 진짜 근거*를 충실히 반영하느냐다. 사후(post-hoc) 설명 기법은 모델 바깥에서 근거를 재구성하므로, 입력 표현이나 배경 데이터 같은 선택에 따라 흔들릴 수 있다([[Data Engineering Attack]]). 그래서 XAI는 "윤리적 만능열쇠"가 아니라 공정성 감사의 여러 도구 중 하나로 신중히 써야 한다.

## 관계
- [[LIME]]과 [[SHAP]]은 이 분야의 대표적 사후 설명 방법이다.
- [[Model-Agnostic Explanation]]은 모델 내부를 보지 않고도 설명을 만들 수 있게 하며, [[Surrogate Model]]은 그 대표 구현 방식이다.
- 공정성(fairness) 감사와 자주 결합되지만, 설명의 견고성 자체가 별도 과제다.

## 출처
- [[(2025) SHAP-based Explanations are Sensitive to Feature Representation]]
