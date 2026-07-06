---
type: source
title: "(2024) Levels of AGI"
source_type: paper
authors: [Morris et al.]
year: 2024
journal: \"ICML\"
citations: 820
source_ref: raw/papers/levels-of-agi-operationalizing-progress-on-the-path-to-agi.pdf
url: https://arxiv.org/abs/2311.02462
domain: [ai]
tags: [AGI, 자율성단계, 안전평가, 구글딥마인드]
created: 2026-07-04
updated: 2026-07-04
concepts: ["[[Agentic AI]]"]
---
# (2024) Levels of AGI

> Morris et al. (2024). AI 시스템의 성능(Performance)과 일반성(Generality)을 정량적 매트릭스로 구조화하여 AGI 및 자율성(Autonomy)의 단계를 정의한 DeepMind의 입장 논문. (인용수: 약 820회 이상)

## 핵심 내용 (간략 요약)

### 문제
인공일반지능(AGI)의 합의된 기준이 부재하여 시스템의 발달 수준을 객관적으로 벤치마킹하기 어렵고, 다단계 리스크에 대응할 적정 안전 가드레일을 공조 설계하기 불가능하다.

### 방법
기존 AGI 정의들의 한계를 분석해 기능 중심 등 6대 원칙을 수립하고, 백분위수 매핑 기준의 **5단계 AGI 성능 수준**과 제어 통제 형태 기반의 **6단계 자율성 레벨(Autonomy L0~L5)**로 결합 정의하였다.

### 결론
일반 챗봇은 자율성 L2에 그치나 에이전트는 L5를 추구하며, 지능 성능(Generality)의 확장에 비례해 자율 제어 능력이 열리지만 리스크도 급증하므로 '지능 성능'과 실제 배치되는 '자율성 레벨'은 엄격히 분리하여 규제해야 한다.

### 시사점
완전 자율 실행의 위험을 상쇄하기 위해 에이전트의 메타인지(한계 인지 후 도움 요청) 설계 장착과 인간이 최종 의사를 결정하는 [[Human-in-the-Loop]] 기반 인터페이스 설계가 상용 배치의 핵심이다.

## 세부 내용 (상세 기술)

### 문제
Artificial General Intelligence (AGI)에 대한 논의는 AI 학계와 빅테크 기업의 미션(Mission) 수준에서 핵심 목표로 채택되고 있으나, AGI라는 개념이 단일 종착점인지 점진적 진행 경로인지, 혹은 통과해야 할 벤치마크는 무엇인지에 대해 합의된 온톨로지(Ontology)가 결여되어 있다. 이로 인해 모델의 성능을 비교하기 어렵고, 정책 입안자와 안전 규제 당국이 지능 수준에 걸맞은 적정 통제 가이드라인을 정의할 수 없어 극도의 파편화와 사회적 혼란을 가중시킨다는 것이 문제이다.

### 방법
본 연구는 Turing Test, Strong AI 등 기존의 AGI 관련 9대 정의를 전수 조사하여 AGI 정의가 갖추어야 할 6가지 원칙(기능 우선주의, 일반성/성능 동시 측정, 인지/메타인지 집중, 잠재력 중심 평가, 생태학적 타당성, 단일 종착점이 아닌 단계적 발전 지향)을 규명하고, 이에 맞춰 2가지 독립 축의 결합 매트릭스를 개발했습니다:
1. **AGI 성능 수준 (Performance & Generality)**: 특정 기술 숙련 인구를 대조군으로 삼아 백분위수로 측정합니다.
   * **Level 1: Emerging**: 미숙련 인간 수준과 비슷하거나 약간 나음 (예: GPT-4, Llama 2 등 현재 대화형 모델).
   * **Level 2: Competent**: 숙련 성인의 **50번째 백분위수 (50th percentile)** 수준.
   * **Level 3: Expert**: 숙련 성인의 **90번째 백분위수 (90th percentile)** 수준.
   * **Level 4: Exceptional**: 숙련 성인의 **99번째 백분위수 (99th percentile)** 수준.
   * **Level 5: Superhuman (ASI)**: 인류의 **100%**를 능가하는 압도적 수준.
2. **인간-AI 인터랙션 자율성 수준 (Levels of Autonomy)**: 제어권 배분 방식에 따라 총 6단계(L0: No AI ➔ L1: Tool ➔ L2: Consultant ➔ L3: Collaborator ➔ L4: Expert ➔ L5: Agent)로 이원화 정의함.

### 결론
본 온톨로지를 정립함으로써 지능의 깊이(Generality)가 성장함에 따라 상위 자율성 레벨이 잠금 해제(Unlocked)되는 상관관계를 입증했습니다. 지능의 일반성 척도로 사용되는 보편 지능 공식 $\Upsilon(\pi)$은 에이전트 정책 $\pi$와 환경 복잡도 $K(\mu)$ 하의 기대 보상 $V_{\mu}^\pi$ 가중합으로 계산됩니다:
$$\Upsilon(\pi) = \sum_{\mu \in E} 2^{-K(\mu)} V_{\mu}^\pi$$
이 지능 수치 $\Upsilon(\pi)$가 급격히 비선형적으로 확장될수록 L5(완전 자율 에이전트) 구동이 용이해지지만, 동시에 시스템 결함, 전력 지연, 악의적 오작동의 x-risk(파멸적 리스크)도 폭증합니다. 따라서 성능이 Competent AGI(Level 2) 이상에 올라선다 하더라도 실제 현장 배치되는 자율성(Autonomy Level) 지표는 Context의 위협 평가에 기반하여 분리 관리되어야 함을 논증했습니다.

### 시사점
따라서 기술적 성능(Performance) 고도화 연구에 발맞춰, AI가 인간 통제를 벗어나지 않게 하는 인간-AI 인터랙션(HAI) 연구가 균형을 이루어야 합니다. 에이전트가 본인의 지능 한계를 실시간 자가 추론하여 불확실할 때 인간에게 가이드라인을 넘기는 '메타인지 교정 루프'의 장착과, 최종 승인은 무조건 인간이 행사하는 [[Human-in-the-Loop]] 협력 체계를 구현하는 인터페이스 거버넌스만이 안전한 AGI 상용화를 이루는 핵심 성공 조건입니다.

## 갱신한 개념
- [[Agentic AI]] (보강)

## 연계 선행·후속 연구

### 선행 연구 (References)
- **"Responsible Scaling Policy"** (Anthropic, 2023) — 바이오 안전 수준(ASL)에서 영감을 얻은 AI 리스크 계층 및 완화 대책 프레임워크. (인용수: 약 60회)
- **"Universal Intelligence: A Definition of Machine Intelligence"** (Legg & Hutter, 2007) — 기계 지능의 Generality(일반성)를 수학적으로 정의한 연구로, 에이전트 정책 $\pi$와 환경 $\mu$ 간의 기대 보상 가중합 공식으로 일반성을 정의함:
  $$\Upsilon(\pi) = \sum_{\mu \in E} 2^{-K(\mu)} V_{\mu}^\pi$$
  (여기서 $K(\mu)$는 환경 $\mu$의 Kolmogorov 복잡도 기반 가중치이며, $V_{\mu}^\pi$는 해당 환경에서 정책 $\pi$가 획득하는 기대 보상). (인용수: 약 980회)

### 후속 연구 (Citations)
- **"The 2025 AI Agent Index"** (Staufer et al., 2026) — 본 연구의 자율성 레벨 스택을 적용하여 실배치 에이전트 30종의 자율 수준을 벤치마킹한 실증 조사. (인용수: 약 15회)
- **"The Shift to Agentic AI: Evidence from Codex"** (Johnston et al., 2026) — 실제 코딩 및 업무 영역에서 자율 위임(Autonomy Shift)이 진행되고 있는 현상을 대규모 로그로 정량 분석. (인용수: 약 20회 내외)
