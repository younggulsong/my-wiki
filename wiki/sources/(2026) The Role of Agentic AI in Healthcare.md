---
type: source
title: "(2026) The Role of Agentic AI in Healthcare"
source_type: paper
authors: [Bernardo G. Collaco, Syed Ali Haider, Srinivasagam Prabha, Cesar A. Gomez-Cabello, Ariana Genovese, Nadia G. Wood, Sanjay P. Bagaria, Narayanan Gopala, Cui Tao, Antonio Jorge Forte]
year: 2026
journal: \"npj Digital Medicine\"
source_ref: raw/papers/s41746-026-02517-5_reference.pdf
url: https://doi.org/10.1038/s41746-026-02517-5
domain: [ai, healthcare]
tags: [헬스케어, 에이전틱AI, 스코핑리뷰]
created: 2026-06-28
updated: 2026-07-04
concepts: ["[[Agentic AI in Healthcare]]", "[[Human-in-the-Loop]]", "[[BDI Model]]", "[[Agentic AI]]"]
---
# (2026) The Role of Agentic AI in Healthcare

> Collaco et al. (2026). npj Digital Medicine. 헬스케어에서의 Agentic AI 스코핑 리뷰 — 5개 데이터베이스에서 984건 검색, 7개 연구 최종 포함.

## 핵심 내용 (간략 요약)

### 문제
의료 현장에서 AI 에이전트 용어 혼용이 심해 개념 정의가 모호하며, 자율 에이전트의 실제 임상 성능과 안전 한계를 종합적으로 평가한 체계적 벤치마크가 부재하다.

### 방법
5대 주요 의학 문헌 DB에서 984건의 연구를 검색한 뒤 엄격한 선정 기준(자율성, 목표지향, 행동개시 요건 충족)을 적용해 7개의 실증 연구를 심층 분석하였다.

### 결론
암 진단 정확도 94.1% 및 전문가급 방사선 치료 설계 등 유망한 성능이 확인되었으나, 무작위 임상시험(RCT)은 단 1건에 불과했고 조사 대상 전부가 장기 메모리를 결여한 PoC 단계에 머무름을 입증했다.

### 시사점
의료 도메인의 에이전트 배치는 여전히 연구 단계로, 신뢰성을 확보하기 위해선 환자 안전 가드레일을 심은 [[Human-in-the-Loop]] 통제권 보장과 FDA 등 전문 규제 대응 방안이 수립되어야 한다.

## 세부 내용 (상세 기술)

### 문제
의료 인공지능 분야가 발달함에 따라 임상 의사결정을 보조하고 자율적으로 처방이나 치료 계획을 설계하려는 "AI Agent" 연구가 활발히 투고되고 있습니다. 그러나 의료 기술 분야에서 "AI Agent"라는 단어가 단순 분류기 모델부터 자율 주행형 시스템에 이르기까지 일관성 없이 무분별하게 혼용되어 지식의 파편화를 유발하고 있습니다. 또한 임상의사와 환자의 생명 및 안전에 직접 직결되는 고위험 도메인임에도 불구하고, 헬스케어 시스템 내부에서 에이전틱 아키텍처가 실제로 유효한 임상적 유용성을 달성하는지, 그리고 어떤 구조적 한계와 규제 장벽에 막혀 있는지 스코핑 리뷰(Scoping Review)를 통해 체계적으로 규명된 바 없다는 것이 연구의 핵심 쟁점입니다.

### 방법
연구진은 헬스케어 내 에이전트 연구 동향을 정량 평가하기 위해 PubMed, Embase 등 5대 글로벌 의학 데이터베이스를 쿼리하여 총 **984건의 문헌**을 수집했습니다. 이중 단순 ML 분류기나 챗봇 모델을 배제하고, 에이전트의 작동 요건인 **(1) 자율적 의사결정(Autonomy), (2) 목적 지향적 추론(Goal-oriented), (3) 환경에 작용하는 행동 개시(Execution)**의 3대 조작적 조건을 완벽히 충족하는 최종 **7개의 임상 실증 논문**을 엄격한 피어 리뷰 기준 하에 선정하여 교차 비교 분석했습니다.

### 결론
최종 선정된 7개 연구는 종양학(Oncology), 방사선과(Radiology), 응급의학(Emergency Medicine), 신체 재활(Rehabilitation) 등 4대 분과 시스템의 성과를 보였으나, 동시에 명확한 구조적 한계가 드러났습니다:
* **임상적 유용성 입증**: 유방암 및 결장암 자율 병기 진단 에이전트의 경우 **94.1%의 정확도**를 기록했고, 방사선 치료 설계 에이전트는 인간 전문의와 동등 수준의 정밀 제어 능력을 검증함.
* **실증 및 RCT의 부재**: 분석된 7건의 임상 연구 중 가혹한 대조군 비교를 수반하는 **무작위 배정 임상시험 (RCT)은 단 1건**에 그쳤으며, 대다수가 모의 환자 시뮬레이션이나 탐색적 후속 분석 단계에 그쳐 임상 증거력이 낮음.
* **장기 기억(Long-term Memory)의 결여**: 조사된 7개 에이전트 플랫폼 전부가 단기 세션 외에 과거의 환자 진료 이력 및 치료 피드백을 누적 보관하고 학습하는 영속적 기억 보관 모듈이 부재해, 환자 상태 변화에 따른 장기 연속 치료 계획 조율이 불가능한 한계를 증명함.

### 시사점
본 스코핑 리뷰는 의료계의 Agentic AI 도입이 아직 **개념 실증(Proof-of-Concept) 단계**에 머물러 있음을 고발합니다. 구조화가 잘 되어 있고 단일 오류 비용이 높은 고정밀 진단 영역에서는 사전에 고정된 전통적 ML(Deep Learning) 방식이 여전히 유리하며, 동적으로 진료 가이드라인을 분해하고 조율해야 하는 복잡한 임상 워크플로우에 한해 자율 에이전트를 선택적 배포해야 합니다. 또한 오진으로 인한 법적 책임 소재와 의료 윤리 리스크를 극복하기 위해, 에이전트의 처방 지시를 임상의가 실시간 감시 및 결제하는 [[Human-in-the-Loop]] 가이드라인 정립과 향후 FDA 및 EU AI Act의 규제 인증 표준 프로토콜 개발이 선결 과제입니다.

## 갱신한 개념
- [[Agentic AI in Healthcare]] (신규) · [[Human-in-the-Loop]] (보강 — 임상 안전 맥락)
- [[BDI Model]] (보강 — TraumaTracker 사례)
- [[Agentic AI]] (보강 — agent vs. agentic 구분)

## 메모
- 헬스케어 도메인 첫 ingest. Healthcare — MOC 신설.
