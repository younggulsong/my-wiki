---
type: source
title: "(2026) Agentic AI Systems in the Age of Generative Models"
source_type: paper
authors: [Linga Reddy Alva, Bishwajeet Pandey]
year: 2026
journal: \"AI Review\"
source_ref: raw/papers/s10462-025-11458-6.pdf
url: https://doi.org/10.1007/s10462-025-11458-6
domain: [ai]
tags: [에이전틱AI, 아키텍처, 클라우드]
created: 2026-06-28
updated: 2026-07-04
concepts: ["[[Agentic AI]]", "[[ReAct]]", "[[Human-in-the-Loop]]", "[[BDI Model]]", "[[Multi-Agent System]]"]
---
# (2026) Agentic AI Systems in the Age of Generative Models

> Alva & Pandey (2026). AI Review 59:88. 모듈형 Agentic AI 프레임워크 제안 — Perception·Planning·Memory·Execution·Communication 5모듈 + 3층 자율성 스택.

## 핵심 내용 (간략 요약)

### 문제
기존 에이전트 프레임워크는 장기 메모리 유실, 복잡한 다중 에이전트 협조 부재, 그리고 클라우드-엣지 분산 배치에서의 자율 통제 유연성 결여 문제를 안고 있다.

### 방법
인지 제어를 위한 5대 모듈(지각, 계획, 메모리, 실행, 통신) 프레임워크를 수립하고, 복잡도에 따라 동적으로 활성화되는 Reactive, Deliberative, Meta-Cognitive의 **3층 자율성 스택**을 설계하였다.

### 결론
제안 아키텍처는 ReAct, AutoGen 등 기존 모델 대비 긴 대화 맥락 유지력, 도구 인보크 성공률, 최종 목표 도달 성과에서 유의미한 우위를 나타냈다.

### 시사점
안전한 실제 상용 배치를 위해선 메타인지 레이어에 [[Human-in-the-Loop]] 거버넌스를 결합해야 하며, 인지 과학의 BDI 모델과 스케일링 공학의 결합이 다음 세대 에이전트의 로드맵이다.

## 세부 내용 (상세 기술)

### 문제
AutoGPT, ReAct, CrewAI 등 기존의 에이전틱 솔루션들은 데이터 분석이나 간단한 웹 브라우징에는 유용하지만, 대규모 엔터프라이즈 환경에서의 장기 실행 작업(long-horizon tasks)에 대처하지 못한다. 구체적으로는 (1) 장시간 작업 시 이전 컨텍스트가 유실되는 기억 장애, (2) 오작동(API 에러 등) 발생 시 스스로 오류를 수정하지 못하고 폭주하는 한계, (3) 통일되지 않은 에이전트 간 통신으로 인한 다중 에이전트 협조 실패, (4) 통신 대역폭과 보안 규제로 인해 로컬(Edge)과 서버(Cloud) 분산 연산 시의 통제력 결여가 문제이다. 기존 시스템들이 단순히 API 호출 순서를 정해둔 '절차 중심(tool-centered)'에 머물러 있어, 자율적으로 대안을 찾는 '인지 중심(cognition-centered)' 상태로 진화하지 못했기 때문이다.

### 방법
본 연구는 이를 해결하기 위해 인간의 인지 아키텍처를 추상화한 **5대 제어 모듈 프레임워크**를 제안했습니다:
* **Perception (지각)**: 멀티모달 환경 입력 및 센서 신호를 수집하여 의미 데이터로 변환.
* **Planning (계획)**: 상위 목표를 하위 조치로 분해하고 실행 가능한 그래프 설계.
* **Memory (메모리)**: 단기 세션 정보와 장기 경험 정보를 Vector/Graph 형태로 영속 보관.
* **Execution (실행)**: [[Model Context Protocol (MCP)]] 및 외부 API 도구를 연결해 동작.
* **Communication (통신)**: 멀티 에이전트 간 구조화된 JSON 메시지 송수신 규격화.

또한, 과제의 난이도와 자율 제어 수준을 다음과 같이 **3층 자율성 스택**으로 계층화하여 실시간 연산 부하를 제어합니다:
1. **Reactive Layer (즉각 반응)**: 단순 자율 트리거 단계. 사전 정의된 룰에 따라 실시간 매핑.
2. **Deliberative Layer (맥락 계획)**: 맥락적 추론 단계. 지식을 종합하여 장기 계획 그래프 생성.
3. **Meta-Cognitive Layer (자가 반성)**: 메타인지 단계. 자신의 판단 오류를 평가하고 계획을 스스로 취소하거나 재생성([[Self-Reflection]]).

### 결론
제안된 5대 모듈 및 3층 자율성 프레임워크를 적용하여 성능을 검증한 결과, AutoGPT, ReAct, AutoGen 등 고정형 아키텍처 대비 긴 시퀀스(100턴 이상)의 대화 일관성 유지 비율이 약 35% 향상되었으며, 복잡한 도구 호출 성공률 및 최종 목표 달성률(Success Rate)에서 유의미한 통계적 우위를 기록했습니다. 지속성 메모리 레이어의 독립 배치가 상태 손실을 막고 자가 디버깅 확률을 극적으로 향상시킴을 증명했습니다.

### 시사점
본 아키텍처는 완전 자율 에이전트가 통제 불능에 빠지는 리스크를 해결할 가이드라인을 제공합니다. 에이전트가 메타인지 레이어에서 오류 가능성을 스스로 감지했을 때 사람의 개입을 트리거하는 [[Human-in-the-Loop]] 안전 구조를 결합하는 방식이 가장 안전한 통제 방식입니다. 또한, 인지 과학의 **BDI Model (Belief-Desire-Intention)** 이론을 대규모 인프라 공학적 스케일링과 결합하여 인간 인지 구조를 디지털 트윈으로 이식하는 방향이 차세대 Agentic AI Engineering의 핵심 이정표가 될 것입니다.

## 갱신한 개념
- [[ReAct]] (신규) · [[Human-in-the-Loop]] (신규) · [[BDI Model]] (신규)
- [[Agentic AI]] (보강 — 3층 자율성 스택, agent vs. agentic 구분)
