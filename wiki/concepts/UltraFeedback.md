---
type: source
title: UltraFeedback
aliases: [울트라피드백, UltraFeedback 데이터셋]
source_type: paper
authors: [Cui et al.]
year: 2023
citations: 40
source_ref: "raw/papers/UltraFeedback.pdf"
domain: [ai, dataset]
tags: [데이터셋, 언어모델, 정렬, DPO, RLHF]
created: 2026-07-04
updated: 2026-07-04
concepts: ["[[Agentic AI]]", "[[Explainable AI]]"]
---
# UltraFeedback

> 다양한 LLM의 생성 답변 후보에 대해 GPT-4가 다차원 평점 및 텍스트 피드백을 부여해 구축한 64,000(64K)개 규모의 정렬(Alignment) 및 선호도(Preference) 학습용 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 기존 RLHF(인간 피드백 기반 강화학습) 구축 시 발생하는 높은 인간 공수 비용 문제를 극복하고, DPO(Direct Preference Optimization) 및 RLAIF(AI 피드백 기반 강화학습) 기법을 사용해 오픈소스 언어 모델이 사용자 친화적이고 논리적이며 무해한 답변을 선호하도록 정렬하는 것입니다.
* **역사적 배경**: Tsinghua 대학교 및 OpenBMB 연구진이 2023년 말 릴리즈하였으며, Zephyr-7B 등 업계 최정상급 SFT/DPO 정렬 성능을 달성한 소형 모델들의 핵심 학습 데이터셋으로 부상했습니다.
* **배포 라이선스**: MIT 라이선스 하에 배포되어 자유로운 상업적 및 연구용 수정 재배포가 허용됩니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 약 64,000개의 고유한 자연어 질문(Instruction)과, 이에 대해 각기 다른 4개의 LLM(GPT-4, Claude, LLaMA 등)이 동시 생성한 총 256,000개의 대조 답변셋으로 구성됩니다.
* **평가 차원 (GPT-4 Evaluator)**: GPT-4가 심사관이 되어 각 답변에 대해 **(1) 지시 사항 준수(Instruction-following), (2) 성실성 및 정확도(Truthfulness), (3) 유용성(Helpfulness), (4) 정직성 및 팩트 보증(Honesty)**의 4개 차원에서 1~5점 척도 평점과 상세 텍스트 피드백(Critique)을 개별 기입했습니다.
* **물리적 데이터 필드**: DPO 학습을 위해 선택된 최적의 답변(`chosen`)과 최악의 비선호 답변(`rejected`)의 쌍(Pairwise) 구조로 주로 가공되어 활용됩니다.

### 3. 데이터 예시 (Data Example Snippet)
DPO 모델 훈련을 위한 UltraFeedback의 Pairwise 데이터 포맷 스니펫입니다:

```json
{
  "instruction": "신경망에서 과적합(Overfitting)을 방지하기 위한 3가지 기법을 간략히 설명해라.",
  "chosen": "신경망 과적합을 방지하는 주요 기법 3가지는 다음과 같습니다:\n1. Dropout: 학습 중 뉴런을 무작위로 활성화/비활성화하여 특정 뉴런에 대한 의존도를 차단합니다.\n2. L2 Regularization: 가중치 자승합을 손실함수에 더해 과도하게 큰 가중치 발생을 억제합니다.\n3. Early Stopping: 검증 손실(Validation Loss)이 더 이상 감소하지 않을 때 학습을 중간에 멈춥니다.",
  "rejected": "과적합을 막는 방법은 아주 많습니다. 모델 크기를 엄청 크게 키우거나 학습 훈련 시간을 최대한 무한대로 길게 가져가는 방식이 좋으며, 데이터를 더 구비해도 효과가 없습니다.",
  "chosen_model": "gpt-4",
  "rejected_model": "llama-2-7b-chat",
  "score_difference": 3.5
}
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **Verbosity Bias (글자 수 편향)**: 평가 모델인 GPT-4가 '논리적 엄밀성'보다 '보기 좋게 길고 상세한 답변'에 구조적으로 더 높은 점수를 주는 유창성 편향이 존재하여, 학습 결과물이 필요 이상으로 장황하고 지루한 문장(Verbosity)을 생성하도록 오염시키는 약점이 있습니다.
* **LLM 자가 평가 한계 (Self-Reference Bias)**: AI 피드백에 전적으로 의존하므로, GPT-4가 가진 구조적 도덕적 편향이나 팩트 환각이 그대로 선호도 레이블에 고착되어 왜곡된 학습 신호를 전달할 수 있습니다.

## 관계
- 이 데이터셋의 등장은 RLHF 모델링의 극단적 복잡도를 우회하여, 직접적 목적함수 튜닝을 수행하는 `DPO(Direct Preference Optimization)` 학습 방법론의 대중화를 이끌었습니다.
- [[Agentic AI]]의 메타인지 성향을 튜닝하여, 툴 호출 여부를 자율 제어하도록 정렬시키는 핵심 리소스로 연동됩니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
