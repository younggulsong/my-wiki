---
type: source
title: "(2026) Agentic AI in Engineering and Manufacturing"
source_type: paper
authors: [Edwards et al.]
year: 2026
journal: \"arXiv\"
citations: 10
source_ref: raw/papers/agentic-ai-in-engineering-and-manufacturing.pdf
url: https://arxiv.org/abs/2604.09633
domain: [ai, automation]
tags: [에이전트, 제조업, 엔지니어링, 장벽분석, NASA]
created: 2026-07-03
updated: 2026-07-04
concepts: ["[[Agentic AI]]"]
---
# (2026) Agentic AI in Engineering and Manufacturing

> Edwards et al. (2026). NASA, GE, Autodesk 등 30개 이상의 제조 및 하드웨어 설계 기업 실무자 인터뷰를 기반으로, 물리 도메인 내 Agentic AI 도입 현황과 기술 장벽을 조명한 질적 실증 분석 연구. (인용수: 10회 미만)

## 핵심 내용 (간략 요약)

### 문제
물리 법칙의 제약과 높은 사고 비용이 따르는 비서비스업(제조 및 엔지니어링) 환경에서 에이전틱 AI가 가치를 창출하는 영역과 구체적인 현장 진입 장벽을 명확히 정의하지 못했다.

### 방법
NASA JPL, GE Vernova, Autodesk 등 4대 도메인 이해관계자 소속 실무진 30명을 대상으로 33회의 정성적 심층 인터뷰를 진행하고 분석했다.

### 결론
에이전트는 주로 문서 정합성 등 저위험 데이터 가공에 쓰이고 있으며, 실제 물리 제어를 달성하는 데 데이터 파편화, 레거시 설계 툴의 폐쇄성, LLM 비결정론성에 의한 책임 불가라는 3대 한계가 작용하고 있음을 밝혔다.

### 시사점
제조업 자율화는 결제 가드레일을 심은 제한된 자율성(Bounded Autonomy)과 가상 디지털 트윈에서 먼저 실험하고 전개하는 단계적 진화(Staged Progression) 모델이 필수적이다.

## 세부 내용 (상세 기술)

### 문제
소프트웨어 코딩이나 업무 비서 영역은 오작동 시 복구 비용이 낮고 피드백 루프가 간결하여 에이전트 도입이 활발하다. 그러나 기계 설계, 부품 가공, 공장 자동화 등의 하드웨어 엔지니어링(OT) 분야는 중력, 마찰력, 열역학 등 엄격한 물리 법칙의 제약 조건 하에서만 작동하며 단 0.1mm의 오차가 장비 파손이나 인명 피해로 직결된다. 이로 인해 에이전트에게 자율적 조작 및 설계 권한을 대행시킬 때 발생하는 구체적인 병목 요인과 가치 창출 도메인에 대한 현장의 실증적 분석 자료가 없다는 것이 문제이다.

### 방법
연구팀은 도입 저해 원인을 다각도로 발굴하기 위해 산업을 구성하는 다음 4가지 핵심 이해관계자 소속 실무자 30명을 섭외하여 33회의 정성적 심층 일대일 인터뷰를 수행하고 귀납적 코딩 질적 분석을 처리했습니다:
* **제조 대기업 (6개사)**: NASA Jet Propulsion Laboratory, GE Vernova, Lockheed Martin 등. 극단적 설계 정밀성과 규제 준수를 요하는 수요처.
* **하드웨어 벤처 및 중소 가공업체 (14개사)**: Inkbit (3D 적층 설계), Cyvl (센서 개발) 등. 기민한 AI 도입을 희망하나 인프라가 부족한 집단.
* **AI 에이전트 개발사 (5개사)**: LangChain, AllSpice, C3 AI 등. 엔지니어링 툴체인용 에이전트 인터페이스 공급 집단.
* **상용 CAD/CAE/CAM 벤더 (3개사)**: Autodesk, Synera 등. 기계 설계 소프트웨어 툴셋을 소유하고 있는 지배적 집단.

### 결론
실증 인터뷰를 코딩 분석한 결과, 제조 현업 엔지니어링 조직의 AI 활용은 도면 생성 자율화가 아닌 규격 사양서 정합성 체크, 재료 명세서(BOM) 자동화 등 행정 보조에 머무르고 있었습니다. 에이전트의 물리 설계 및 자율 제어를 가로막는 **3대 한계 장벽**은 다음과 같습니다:
1. **데이터 파편화**: 엔지니어 개인의 PC나 포맷이 일관되지 않은 로컬 DB에 수많은 도면 히스토리와 센서 데이터가 분산되어 있어 AI 학습 및 RAG 구축을 위한 머신 리더블 데이터 확보가 불가능함.
2. **레거시 툴체인의 폐쇄성**: 현장에 적용된 지 수십 년이 지난 기계 제어용 PLC 및 상용 CAD 도구들이 CLI(Command Line)나 API 프로토콜 연결을 일절 지원하지 않고 수동 GUI만 허용하여 에이전트의 행동 능력이 원천 봉쇄됨.
3. **설명 불가성과 비결정론성**: LLM의 확률적 작동 및 환각으로 인해 오작동 사고 발생 시 최종 제조물의 품질 보증 책임 주체를 규명할 수 없어 사용자들이 도입을 거부함.

### 시사점
따라서 비서비스업/제조 영역의 에이전틱 AI 아키텍처는 완전 자율(Autonomy L5)을 지양하고, 의사결정의 핵심 단계마다 사람의 최종 컨펌을 요구하는 제한된 자율성(Bounded Autonomy) 형태로 설계되어야 합니다. 또한 물리적 충격과 오류 비용을 원천 차단하기 위해, 실제 설비에 탑재하기 전 가상의 디지털 트윈(Simulation Sandbox) 내에서 에이전트를 먼저 가동하여 안전 기준을 통과한 지시어만 실제 PLC 메모리에 송출하는 **단계적 진화(Staged Progression)** 체계를 구축하는 것이 가장 현실적인 상용화 경로입니다.

## 갱신한 개념
- [[Agentic AI]] (보강)

## 연계 선행·후속 연구

### 선행 연구 (References)
- **"The AI Agent Index"** (Casper et al., 2025) — 에이전트 상용 도입 트렌드의 안전 가이드라인 제공. (인용수: 약 80회)
- **"Beyond Cost: Trust and Verification in Generative AI Systems"** (2025) — 고신뢰 산업 도메인에서 LLM 도입 시 발생하는 인간-기계 검증 프로세스 연구. (인용수: 약 40회)
- **"Hybrid AI Agents for Smart Manufacturing"** (2025) — 분산 IIoT 환경에서 룰 기반 지식과 신경망 에이전트를 조율하는 아키텍처 제안. (인용수: 약 10회)

### 후속 연구 (Citations)
- **"Agentic AI for Intent-Based Industrial Automation"** (Romero & Suyama, 2025) — 본 연구가 제기한 기기 제어 장벽을 극복하기 위해 MCP 프로토콜과 의도 기반 제어 스택을 융합 설계하여 실증함. (인용수: 약 15회)
