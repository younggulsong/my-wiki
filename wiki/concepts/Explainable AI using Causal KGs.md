---
type: concept
title: Explainable AI using Causal KGs
aliases: [인과 지식 그래프 활용 XAI]
domain: [ai]
tags: [XAI, 인과추론, 지식그래프]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
relates_to: ["[[Causal Knowledge Graph]]", "[[Explainable AI]]", "[[Counterfactual Reasoning]]"]
---
# Explainable AI using Causal KGs

> 딥러닝 모델의 블랙박스 의사결정 과정을 인과 지식 그래프 상의 유방향 경로와 인과 메커니즘으로 매핑하여, 모델의 예측 결과에 대해 사실적(Factual) 및 반사실적(Counterfactual) 인과적 논거를 인간이 이해할 수 있는 자연어 형태로 제공하는 설명 가능한 인공지능 방법론.

Explainable AI using Causal KGs는 기계학습 모델의 해석 가능성(Interpretability) 수준을 상관 분석에서 인과적 인과 규명 수준으로 도약시키기 위한 융합형 XAI 프레임워크다. [[Explainable AI]]의 고전적 도구인 LIME이나 SHAP 등은 특정 입력 변수가 모델 예측 값의 변화에 통계적으로 얼마나 기여했는지를 기여도(Attribution Score) 점수로 환산해 보여준다. 하지만 이는 변수들 간의 다중 공선성이나 허위 유사 상관관계가 존재할 때, 원인이 아닌 엉뚱한 변수의 중요도를 높게 평가하는 결함을 안고 있다. 즉, 모델이 결정을 내린 '통계적 흔적'은 보여줄 수 있으나, 시스템 배후의 작동 역학에 근거한 진짜 '이유'는 설명하지 못한다.

Causal KGs를 활용한 설명 시스템은 딥러닝 모델이 포착한 가중치 반응 패턴을 [[Causal Knowledge Graph]]의 사전 인과 토폴로지 경로 상에 정렬하는 방식으로 작동한다. 모델이 의료 진단 태스크에서 "환자 B에게 합병증 Y가 발생할 확률이 높다"고 예측하면, 설명 엔진은 학습된 임베딩 표현과 지식 그래프 상의 인과 경로들을 함께 탐색하여 `X (약물 투여) -> M (혈압 상승) -> Y (신부전 합병증)` 과 같은 매개 경로를 추적해 낸다. 무엇보다 이 방법론의 백미는 **반사실적 설명(Counterfactual Explanation)**의 구현에 있다. 사용자가 "만약 약물 X를 투여하지 않았다면 합병증 Y가 발생하지 않았을 것인가?"라고 질문하면, 설명 엔진은 [[Causal Knowledge Graph]] 상에서 [[Counterfactual Reasoning]] 계산을 가동하여 "약물 X를 제거하더라도 환자의 기저 질환인 교란 변수 Z로 인해 합병증 Y는 여전히 발생했을 것"이라는 식의 실제 인과적 대조 증명을 수행할 수 있다.

이와 같은 설명 방식은 단순 수치 나열에 그쳤던 설명 리포트를 인간 전문가(의사, 금융 분석가, 규제 기관)가 검증하고 납득할 수 있는 상식적인 인과론적 논증으로 환원해 준다. 이는 모델의 안전성을 정교하게 진단하고 잘못 학습된 가짜 지름길(Shortcut) 특징을 찾아내어 기계학습 모델을 디버깅하고 개선하는 데 실질적인 도움을 준다.

## 관계
- [[Causal Knowledge Graph]]가 소유한 인과적 사전 지식을 활용해 모델의 판단이 가지는 과학적 개연성을 검증하는 구조를 갖춘다.
- [[Counterfactual Reasoning]]을 시뮬레이션하여 "만약 ~를 하지 않았더라도 같은 결과가 나왔을 것인가?"라는 본질적 형태의 XAI 질문에 정확히 답변한다.
- SHAP, LIME 등의 전통적인 [[Explainable AI]] 도구가 지닌 데이터 상관관계 의존성과 비일관성을 보완하여 인과 기반의 설명 일관성을 제공한다.

## 출처
- Pearl, J. (2018). "Why: The New Science of Cause and Effect". Basic Books.
- Ghalegolaei, A. et al. (2023). "Causal Explanations for Graph Neural Networks: A Survey". arXiv preprint.
