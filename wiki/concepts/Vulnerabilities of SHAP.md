---
type: concept
title: Vulnerabilities of SHAP
aliases: [SHAP의 한계와 취약점, SHAP 취약성, SHAP 한계, SHAP Limitations]
domain: [ai]
tags: [XAI, 설명가능성, 취약점, 보안]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[SHAP]]", "[[Explainable AI]]"]
relates_to: ["[[Data Engineering Attack]]", "[[Bucketization]]", "[[Model-Agnostic Explanation]]", "[[Perturbation]]"]
sources: ["[[(2025) SHAP-based Explanations are Sensitive to Feature Representation]]"]
---
# Vulnerabilities of SHAP

> [[SHAP]]이 복잡한 모델을 사후(post-hoc) 근사 설명하는 과정에서 발생하는 높은 연산 복잡도, 특성 상관관계 무시로 인한 표본 왜곡, 그리고 전처리 조작을 통한 적대적 공격에 대한 보안적 취약성.

## 1. 연산 복잡도 및 근사 한계

[[Shapley Value]]의 정밀 계산은 특성 수 $M$에 대해 $O(2^M)$의 지수 시간 복잡도를 요구한다. 따라서 실무에서는 KernelSHAP나 TreeSHAP 같은 근사 알고리즘을 사용한다. KernelSHAP는 특성 부재 시 기본값을 채워 넣는 방식으로 동작하는데, 이때 특성 간 상관관계를 무시하고 독립성을 가정(marginal distribution sampling)하는 경우가 많다. 이로 인해 실제 데이터 분포에서 일어날 수 없는 비현실적인 특성 조합(out-of-distribution sample)이 생성되어 평가에 반영되고, 결국 모델 행동과 동떨어진 설명 결과가 유도될 수 있다.

## 2. 특성 표현 민감성 (Feature Representation Sensitivity)

SHAP 값은 원본 데이터의 정보 내용뿐만 아니라, 데이터가 모델에 입력되기 직전 어떤 표현(representation) 형식으로 전처리되었는지에 따라 크게 달라진다. 연속형 변수를 여러 구간으로 나누는 [[Bucketization]](이산화)이나 원-핫 인코딩(one-hot encoding) 방식을 바꾸면, 모델의 예측 성능이나 내부 로직은 완전히 동일하더라도 각 특성의 SHAP 기여도 순위가 뒤바뀌는 현상이 발생한다. 이는 SHAP 설명의 일관성과 객관성에 근본적인 의문을 제기한다.

## 3. 적대적 조작과 데이터 엔지니어링 공격

SHAP가 사후(post-hoc)에 모델 입력과 출력만을 바탕으로 기여도를 산출한다는 점을 악용하는 [[Data Engineering Attack]]에 취약하다. 공격자는 모델 자체를 수정하지 않고 데이터 전처리 스키마나 인코딩 구조만 조절함으로써, 인종·성별 등 민감한 특성의 SHAP 중요도를 의도적으로 0으로 은폐하거나 특정 특성의 기여도를 유위적으로 부풀릴 수 있다. 또한, 근사 과정에서 생성되는 변조 데이터(perturbed sample)를 감지하여 외부에 설명할 때만 공정하게 보이는 척 동작하는 적대적 모델 설계(Slack et al., 2020)도 가능하다.

## 관계
- [[SHAP]]의 사후 근사 구조 및 공리적 설명 방식에서 기인하는 본질적 약점을 정리한 노마다.
- [[Bucketization]] 등 전처리 방법의 변화가 설명 결과를 뒤흔드는 주요 원인으로 작용한다.
- [[Data Engineering Attack]]은 이 취약점을 악용해 모델 설명의 공정성과 검증 가능성을 무력화하는 대표적 공격 패턴이다.
- [[Explainable AI]] 시스템을 실무에 도입할 때 설명 결과만을盲信하지 않고 전처리 파이프라인과 모델 래핑 구조까지 종합적으로 검증해야 함을 시사한다.

## 출처
- [[(2025) SHAP-based Explanations are Sensitive to Feature Representation]]
- Slack et al. (2020) "Fooling LIME and SHAP: Adversarial Attacks on Post hoc Explanation Methods" — AISTATS 2020.
