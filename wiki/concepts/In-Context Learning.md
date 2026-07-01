---
type: concept
title: In-Context Learning
aliases: [인컨텍스트 학습, ICL, Few-Shot Prompting, Zero-Shot Prompting, 맥락 학습, 퓨샷 러닝]
domain: [ai]
tags: [LLM, 프롬프팅, 창발]
origin: background
created: 2026-06-27
updated: 2026-06-27
builds_on: []
relates_to: ["[[GPT]]", "[[Chain of Thought]]", "[[Fine-tuning]]", "[[Scaling Laws]]"]
sources: []
---
# In-Context Learning

> 기울기 갱신(학습) 없이, 프롬프트에 제시된 예시나 지시만으로 새 과제를 수행하는 LLM의 능력.

## 정의와 유형

[[GPT]]-3(2020)에서 두드러지게 관찰된 창발(emergent) 능력이다. 동일한 가중치 $\theta$를 가진 모델이 프롬프트 구성만으로 번역·분류·코드 생성 등 전혀 다른 과제를 수행한다 — $\theta$는 바뀌지 않는다.

| 유형 | 설명 |
|------|------|
| **Zero-shot** | 예시 없이 과제 설명(지시문)만으로 수행. |
| **One-shot** | 예시 1개 제공. |
| **Few-shot** | 예시 $k$개 제공 $(k \approx 2 \sim 32)$. |

## 메커니즘 가설

왜 파라미터 갱신 없이 새 과제를 수행하는가? 두 가지 주요 가설이 있다.

**패턴 매칭 가설**: 사전학습 중 수천억 토큰에서 유사한 (입력, 출력) 패턴을 방대하게 봤기 때문에, 프롬프트가 해당 패턴을 활성화한다. In-Context Learning은 새 학습이 아니라 기억에서의 검색에 가깝다.

**암묵적 경사하강 가설** (Akyürek et al., 2022; Von Oswald et al., 2023): Transformer의 [[Attention]] 메커니즘이 암묵적으로 작은 경사하강(gradient descent) 단계를 시뮬레이션한다. 수식으로 표현하면, $l$번째 Attention 레이어가 파라미터 없이 다음과 유사한 연산을 수행한다:

$$h^{l+1} = h^l - \eta \nabla_h \mathcal{L}(h^l,\; \text{demonstration})$$

이 가설은 ICL이 암묵적 메타러닝(meta-learning)이라는 관점을 지지한다.

## 성능에 영향하는 요소

ICL은 강력하지만 불안정하다:

- **예시 순서**: 동일한 예시 집합도 순서에 따라 성능이 수 퍼센트포인트 달라진다.
- **예시 형식**: 레이블 표기 방식(True/False vs 1/0)만 바꿔도 성능이 달라진다.
- **예시 품질**: 틀린 레이블을 의도적으로 제공해도 모델은 종종 올바른 패턴을 따른다 — 레이블 자체보다 형식·분포가 더 중요할 수 있다(Min et al., 2022).
- **모델 크기**: 소형 모델(~7B 이하)에서는 Few-shot이 오히려 성능을 저하시키기도 한다.

## ICL vs Fine-tuning

| | In-Context Learning | [[Fine-tuning]] |
|--|--|--|
| 파라미터 갱신 | 없음 | 있음 |
| 비용 | 추론 시 컨텍스트 길이 비용 | 학습 컴퓨팅 비용 |
| 유연성 | 즉각 전환 가능 | 과제당 별도 모델 |
| 성능 상한 | 컨텍스트 크기에 제한 | 더 높은 성능 |

## 관계
- [[Chain of Thought]]는 In-Context Learning에 "풀이 과정" 예시를 추가해 추론 성능을 높인 확장이다.
- [[Scaling Laws]]와 연결: ICL 능력은 모델이 충분히 클 때(~100B+) 신뢰할 수 있게 창발한다.
- [[Fine-tuning]]은 ICL보다 과제 적응 효과가 강하지만, 즉각적인 과제 전환에는 ICL이 유리하다.

## 출처
- Brown et al. (2020) "Language Models are Few-Shot Learners" — GPT-3, ICL 체계화.
- Min et al. (2022) "Rethinking the Role of Demonstrations: What Makes In-Context Learning Work?".
- Akyürek et al. (2022) "What Learning Algorithm is In-Context Learning?".
