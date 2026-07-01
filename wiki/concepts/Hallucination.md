---
type: concept
title: Hallucination
aliases: [환각, 할루시네이션, LLM 환각, AI 환각, 사실적 오류, Confabulation]
domain: [ai]
tags: [LLM, 신뢰성, 정렬]
origin: background
created: 2026-06-27
updated: 2026-06-28
builds_on: []
relates_to: ["[[RAG]]", "[[Graph RAG]]", "[[RLHF]]", "[[Chain of Thought]]", "[[GPT]]", "[[Self-Supervised Learning]]"]
sources: []
---
# Hallucination

> LLM이 사실과 다르거나 검증 불가한 내용을 자신감 있게 생성하는 현상.

## 구조적 원인

Hallucination은 신경망이 텍스트를 확률적으로 생성하는 방식의 **구조적 부산물**이다. [[Self-Supervised Learning]]으로 사전학습된 LLM의 목표는 "다음에 올 법한 토큰"을 예측하는 것이지, "참인 것"을 출력하는 것이 아니다. 모델은 유창하고 일관된 텍스트를 생성하도록 최적화됐으므로, 사실 여부와 무관하게 그럴듯하게 들리는 텍스트를 생성한다.

**캘리브레이션(calibration) 부재**: 이상적으로는 모델이 "나는 이것을 모른다"고 인식하면 낮은 확률을 부여해야 한다. 실제로는 희귀 지식에 대해서도 높은 확률(=자신감)으로 틀린 내용을 생성하는 경향이 있다. 확률 $P(x_t \mid x_{<t})$의 최대값이 높다고 해서 그것이 사실임을 보장하지 않는다.

## 유형 분류

**사실적 환각 (Factual Hallucination)**
존재하지 않는 논문 인용, 틀린 날짜·수치·인물명을 생성. 예: "김OO는 2021년 논문에서 …라고 했다"(그런 논문 없음).

**충실도 환각 (Faithfulness Hallucination)**
제공된 컨텍스트와 모순되는 내용을 생성. 요약 과제에서 원문에 없는 내용을 추가하거나, 원문의 수치를 바꾸는 것이 대표적. [[RAG]]에서 검색된 문서를 무시하고 내부 지식으로 응답하는 것도 포함.

**추론 환각 (Reasoning Hallucination)**
[[Chain of Thought]] 과정에서 그럴듯해 보이지만 논리적으로 틀린 추론 단계를 생성. 중간 과정이 설득력 있어 오류를 발견하기 더 어렵다.

## RLHF와의 관계

[[RLHF]]는 Hallucination을 줄이는 데 기여하지만, **보상 해킹(reward hacking)**이라는 새로운 위험을 만들 수 있다. 보상 모델이 "자신감 있고 유창한" 응답을 높게 평가하는 경향이 있으면, 모델은 "더 그럴듯한 틀린 답"을 생성하도록 최적화될 수 있다.

## 완화 전략

| 전략 | 방법 | 효과 |
|------|------|------|
| **[[RAG]]** | 근거 문서를 프롬프트에 주입 | 사실적 환각 감소 |
| **[[Graph RAG]]** | 엔티티-관계 그래프와 커뮤니티 요약을 컨텍스트로 제공 | 구조적 근거 강화 |
| **[[RLHF]]** / DPO | 정직성·불확실성 인정을 선호 학습 | 전반적 빈도 감소 |
| **인용 의무화** | 응답을 특정 출처와 묶어 검증 가능하게 | 사후 검증 가능 |
| **Self-Refine** | 생성 후 자기 비판·재생성 | 추론 오류 감소 |
| **불확실성 표현** | "잘 모르겠습니다"를 훈련 | 캘리브레이션 향상 |

현재까지 Hallucination을 **완전히 제거**하는 방법은 없다. 특히 훈련 데이터에 없는 희귀 지식, 긴 추론 체인, 다국어 환경에서 더 자주 발생한다.

## 탐지

자동 탐지도 어렵다. 주요 접근:
- **사실 검증 파이프라인**: 주장을 추출하고 외부 지식 베이스와 대조.
- **불확실성 추정**: 동일 프롬프트를 여러 번 실행해 출력 분산이 크면 Hallucination 의심.
- **NLI 기반 충실도 체크**: 생성된 텍스트가 소스와 모순되는지 NLI 모델로 검사.

## 관계
- [[RAG]]는 근거 문서를 프롬프트에 주입해 사실적 환각을 줄이는 가장 실용적인 접근이다.
- [[Graph RAG]]는 지식의 구조적 엔티티-관계를 추적하므로 왜곡된 응답 생성을 유의미하게 억제하는 완화 기법이다.
- [[RLHF]]는 정직성을 선호 신호로 학습시켜 환각 빈도를 줄이지만, 보상 해킹으로 오히려 악화될 위험도 있다.
- [[Chain of Thought]]는 추론 투명성을 높이지만, 그럴듯한 오류 추론을 유창하게 생성해 환각을 감추기도 한다.

## 출처
- Ji et al. (2023) "Survey of Hallucination in Natural Language Generation".
- Maynez et al. (2020) "On Faithfulness and Factuality in Abstractive Summarization".
- Guerreiro et al. (2023) "Hallucinations in Large Multilingual Translation Models".
