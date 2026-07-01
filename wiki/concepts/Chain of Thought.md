---
type: concept
title: Chain of Thought
aliases: [사고의 연쇄, CoT, 체인 오브 쏘트, Chain-of-Thought Prompting, 스크래치패드 추론, Extended Thinking]
domain: [ai]
tags: [LLM, 프롬프팅, 추론]
origin: background
created: 2026-06-27
updated: 2026-06-27
builds_on: ["[[In-Context Learning]]"]
relates_to: ["[[GPT]]", "[[Hallucination]]", "[[RLHF]]"]
sources: []
---
# Chain of Thought

> Few-shot 예시에 중간 추론 단계를 명시함으로써 LLM의 다단계 추론 성능을 향상시키는 프롬프팅 기법.

## 핵심 발견

Wei et al. (2022)은 [[In-Context Learning]] 예시에 **"풀이 과정 → 정답"** 형식을 추가하면 복잡한 수학·논리 과제 성능이 크게 향상됨을 보였다.

기존 Few-shot 예시:
```
Q: 사과 3개를 샀고 5개를 먹었다면 남은 사과는?
A: -2
```

Chain of Thought 예시:
```
Q: 사과 3개를 샀고 5개를 먹었다면 남은 사과는?
A: 처음 3개 있었다. 5개를 먹었으므로 3 - 5 = -2. 남은 사과는 -2.
```

이 형식으로 PaLM(540B)의 GSM8K(초등 수학) 정확도가 17.9% → 56.9%로 올랐다.

## 왜 작동하는가: 계산 단계의 외부화

[[Transformer]]는 단일 forward pass에서 임의로 복잡한 계산을 보장하지 않는다. 레이어 수가 유한하므로, 풀이에 필요한 단계 수가 모델의 깊이를 초과하면 오류가 생긴다.

중간 추론 토큰이 **스크래치패드(scratchpad)** 역할을 한다. 계산 결과를 컨텍스트에 기록하며 처리하면 사실상 더 많은 계산 단계를 갖게 된다. 이것이 **"test-time compute"** 개념의 출발점이다 — 훈련 이후 추론 시점에 더 많은 연산을 쓸수록 더 어려운 문제를 풀 수 있다.

## Zero-shot CoT

Kojima et al. (2022): 예시 없이 **"Let's think step by step"** 한 문구만 추가해도 추론이 개선된다:

$$\text{prompt} = \texttt{"[문제] Let's think step by step."}$$

이는 모델이 단계적 추론 능력을 이미 내재화했지만, 그것을 발현시키는 신호가 필요함을 시사한다.

## Self-Consistency

Wang et al. (2022): 동일한 문제에 대해 여러 독립적인 CoT 경로를 샘플링하고 다수결(majority voting)로 최종 답을 선택한다:

$$\hat{y} = \text{majority}\!\left(y^{(1)}, y^{(2)}, \ldots, y^{(m)}\right)$$

단일 CoT보다 오류 전파에 강하다. 추론 비용이 $m$배 증가하지만 정확도가 크게 향상된다.

## 최신 트렌드: Extended Thinking

OpenAI o1/o3, DeepSeek-R1, Claude의 Extended Thinking 등 최신 모델은 프롬프팅 없이도 CoT를 수행하도록 **[[RLHF]] 기반 훈련**을 적용한다. 모델이 응답 전에 긴 내부 추론 토큰을 생성하며, 이 추론 토큰 길이 자체가 문제 난이도에 적응적으로 조절된다. 어려운 문제일수록 더 긴 추론 체인을 생성한다(test-time compute scaling).

## 한계와 위험

- **[[Hallucination]] 증폭**: 그럴듯한 오류 추론을 유창하게 생성할 때, 중간 과정이 오류를 덮어 더 설득력 있는 틀린 답이 나온다.
- **오류 전파**: 긴 추론 체인의 초기 오류가 이후 단계에 누적된다.
- **비용 증가**: 중간 토큰 생성이 추론 비용(시간·비용)을 수배~수십배 늘린다.

## 관계
- [[In-Context Learning]]의 확장으로, 예시 형식에 "풀이 과정"을 추가한 버전이다.
- [[Hallucination]]은 Chain of Thought가 그럴듯한 오류 추론을 유창하게 생성할 때 특히 위험하다.
- [[RLHF]]를 활용한 Extended Thinking은 프롬프팅이 아닌 훈련으로 CoT를 내면화한다.

## 출처
- Wei et al. (2022) "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models" — Google.
- Kojima et al. (2022) "Large Language Models are Zero-Shot Reasoners".
- Wang et al. (2022) "Self-Consistency Improves Chain of Thought Reasoning in Language Models".
