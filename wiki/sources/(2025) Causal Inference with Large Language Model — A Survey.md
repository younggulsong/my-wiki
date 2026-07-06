---
type: source
title: "(2025) Causal Inference with Large Language Model — A Survey"
source_type: paper
authors: [Jing Ma]
year: 2025
journal: \"NAACL Findings\"
source_ref: raw/papers/2025.findings-naacl.327.pdf
url: https://aclanthology.org/2025.findings-naacl.327/
domain: [ai]
tags: [인과 추론, LLM, 서베이, NAACL]
created: 2026-06-29
updated: 2026-07-04
concepts: ["[[Causal Inference]]", "[[Structural Causal Model]]", "[[Ladder of Causation]]", "[[Causal Discovery]]", "[[Causal Effect Estimation]]", "[[Counterfactual Reasoning]]", "[[LLM for Causal Inference]]"]
---
# (2025) Causal Inference with Large Language Model — A Survey

> Jing Ma (NAACL 2025 Findings). LLM을 인과 추론 과제에 적용한 연구들을 [[Ladder of Causation]] 위계와 방법론 분류로 체계적으로 정리한 서베이.

## 핵심 내용 (간략 요약)

### 문제
수치 데이터 중심의 전통 인과 추론은 텍스트에 내재된 상식과 자연어 맥락을 포착하지 못하며, LLM과 인과 추론의 융합 연구에 대한 통합적인 분류 및 체계적 분석이 결여되어 있다.

### 방법
인과 추론 과제를 Pearl의 **Ladder of Causation 3단계 위계**에 따라 분류하고, 프롬프팅, 파인튜닝, 전통 결합, 지식 보강 등 4대 하이브리드 방법론 계열로 정리해 20개 이상 벤치마크 데이터를 대조했다.

### 결론
Rung 1([[Causal Discovery]]) 영역에서 소형 파인튜닝 모델이 GPT-4를 능가하는 등 성과를 보였으나, Rung 2~3([[Causal Effect Estimation]], [[Counterfactual Reasoning]]) 영역으로 갈수록 LLM 성능이 극단적으로 저하된다.

### 시사점
LLM이 실제적 인과 추론을 수행하는지 단순 텍스트 패턴을 반복하는 "Causal Parrot"인지 검증이 미결 상태이며, 자연어 지식과 전통 데이터 기반 인과 그래프 추론의 하이브리드 결합이 유일한 대안이다.

## 세부 내용 (상세 기술)

### 문제
전통적인 통계학 기반 인과 추론(Causal Inference)은 엄격한 수치 확률 변수 데이터에 의존하여 도메인 지식의 획득이나 현실 세계의 일반 상식, 비정형 자연어 텍스트에 숨겨진 인과 구조를 파악할 수 없습니다. 최근 LLM의 등장은 텍스트에 내재된 상식(Causal Commonsense)을 추출해 인과 추론에 도움을 줄 새로운 기회를 열었으나, 학계의 연구들이 "LLMs for causality(인과 추론을 풀기 위한 도구로서의 LLM)"와 "causality for LLMs(LLM의 성능을 높이고 정합성을 검증하기 위한 인과 추론 기법)" 간의 구분을 혼동하고 있어 연구 로드맵의 파편화를 유발하고 있다는 것이 문제이다.

### 방법
본 논문은 주디아 펄(Judea Pearl)의 **인과관계의 사다리(Ladder of Causation) 3단계 위계**를 기준으로 LLM의 인과 과제를 엄밀하게 매핑하고, 해결 전략을 프롬프팅, 파인튜닝, 전통 모델 융합, 외부 지식 그래프 보강의 4가지 부류로 대조 분석했습니다:
* **Rung 1: Association (연관/관측)**:
  데이터의 상관관계를 추출하는 수준. 인과 그래프 자체를 알아내는 [[Causal Discovery]] 과제 등을 포함.
  $$P(y|x)$$
  (단순히 $x$가 관측되었을 때 $y$의 조건부 확률 추정)
* **Rung 2: Intervention (개입)**:
  인위적으로 시스템 변수 값을 바꿀 때의 변화를 계산. [[Causal Effect Estimation]] 과제 등을 포함.
  $$P(y | \text{do}(x))$$
  (환경에 개입하여 $x$를 강제 설정($\text{do}$-calculus)했을 때 $y$의 인과 효과 확률)
* **Rung 3: Counterfactuals (반사실/귀인)**:
  이미 벌어진 일과 반대되는 가정을 하는 최상위 추론. [[Counterfactual Reasoning]] 과제 등을 포함.
  $$P(y_x | x', y')$$
  (실제로는 $x', y'$가 발생했으나, 가상의 조건 $x$를 취했을 때 가상 결과 $y_x$가 나타날 반사실적 조건부 확률)

이를 기반으로 CLADDER, CaLM, CRASS 등 대표적인 20개 이상의 인과 추론 전용 데이터셋과 30개 이상의 상용 프론티어 LLM 및 오픈소스 모델의 실험 데이터를 종합 비교 분석하였습니다.

### 결론
벤치마킹 데이터 분석을 통해 도출된 핵심 결론은 다음과 같습니다:
* **GPT-4의 지배성과 CoT의 유효성**: 프롬프팅 전략에서는 Chain-of-Thought(CoT) 및 In-Context Learning(ICL)이 인과적 논리 구조 파싱 능력을 극대화하여 GPT-4 계열의 성능을 최상위로 끌어올림.
* **소형 특화 모델의 가능성**: 인과 그래프를 구축하는 Rung 1(Causal Discovery) 과제 중 쌍방향 인과 판별(PCD, Pairwise Causal Discovery)에서 특정 데이터셋으로 파인튜닝된 Mistral-7B v0.2가 GPT-4를 능가하는 성과(정확도 0.90 vs 0.76)를 보임.
* **사다리 상승에 따른 급격한 붕괴**: Rung 1에서는 우수하던 모델들이 Rung 2(개입 효과 계산) 및 Rung 3(반사실적 시나리오 추론)으로 사다리를 올라갈수록 수학적 정합성을 잃고 성능이 급격히 저하되며, 프롬프트 변형에 심하게 요동치는 비일관성을 노출함.

### 시사점
LLM이 실제로 물리 인과 모델을 내부적 표상으로 인지(Cognition)하여 풀고 있는지, 아니면 학습 텍스트 뭉치에 있는 상관 정보를 그럴듯하게 나열하는 **"Causal Parrot(인과적 앵무새)"**에 불과한지에 대한 원초적 비판(Zečević et al., 2023)이 해소되지 않았습니다. LLM의 환각([[Hallucination]])을 극복하고 고신뢰성 인과 모델을 구축하기 위해선, 인간의 상식 자연어 입력을 LLM으로 파싱하여 구조적 인과 모델([[Structural Causal Model]])의 그래프 노드로 매핑한 뒤, 실제 수치 연산은 통계 모델링 엔진에 위임하는 하이브리드 아키텍처 수립이 가장 현실적인 엔지니어링 대안입니다.

## 갱신한 개념
- [[Causal Inference]] (신규) · [[Structural Causal Model]] (신규) · [[Ladder of Causation]] (신규)
- [[Causal Discovery]] (신규) · [[Causal Effect Estimation]] (신규) · [[Counterfactual Reasoning]] (신규)
- [[LLM for Causal Inference]] (신규)

## 메모
- "causal parrot" 비판(Zečević et al., 2023): LLM이 인과를 말하지만 진정 인과적이지 않다는 논쟁 — [[LLM for Causal Inference]]에서 추적.
- CLADDER, CaLM 벤치마크가 Rung 1~3 전체를 가장 포괄적으로 평가.
- 파인튜닝된 Mistral-7B v0.2가 PCD에서 GPT-4를 능가(acc 0.90 vs 0.76) — 소형 특화 모델의 가능성.
