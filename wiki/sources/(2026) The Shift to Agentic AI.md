---
type: source
title: "(2026) The Shift to Agentic AI"
aliases: [The Shift to Agentic AI: Evidence from Codex]
source_type: paper
authors: [Johnston et al.]
year: 2026
journal: \"arXiv\"
citations: 20
source_ref: raw/papers/the-shift-to-agentic-ai-evidence-from-codex.pdf
url: https://arxiv.org/abs/2606.26959
domain: [ai]
tags: [에이전트, 실증분석, 오픈AI, 노동생산성]
created: 2026-07-04
updated: 2026-07-04
concepts: ["[[Agentic AI]]"]
---
# (2026) The Shift to Agentic AI

> Johnston et al. (2026). OpenAI의 에이전틱 업무 플랫폼인 Codex의 실사용 대규모 로그 데이터를 정량적으로 분석하여, 단순 챗(Chat)에서 자율 위임(Delegated Workflows)으로 전환되는 양상을 최초로 입증한 실증 경제학 연구. (인용수: 약 20회 내외)

## 핵심 내용 (간략 요약)

### 문제
단순 챗봇 비서에서 다단계 자율 실행권을 가진 에이전트(Agentic AI) 워크플로우로 실무 근로자들의 사용 형태가 실제 전이되는지(Autonomy Shift)에 대한 대규모 실증 통계 연구가 누락되어 있다.

### 방법
OpenAI의 에이전트 플랫폼 Codex의 대용량 익명 데이터 로그를 분석하여 개인, 기업, OpenAI 내부 직원 3대 그룹 간의 토큰 및 도구 호출, 병렬 에이전트 구동Concurrency, Skills 지표를 추적했다.

### 결론
상반기 사용자 5배 증가를 포함해 OpenAI 내부 임직원의 ChatGPT 업무 사용량이 Codex 에이전트로 99.8% 대체되었고, 헤비 유저의 10% 이상이 3개 이상 에이전트를 동시 구동하며 고난도 태스크 위임 비율이 10배 폭증했음을 실증했다.

### 시사점
에이전트의 보급은 단순 조회 보조에서 '생산 대행'으로의 구조적 패러다임 전환을 뜻하므로, 이에 걸맞은 기업 내 워크플로우의 전면적 재설계(Redesign)와 검증 체계 수립 여부가 핵심 생존 척도가 될 것이다.

## 세부 내용 (상세 기술)

### 문제
생성형 AI(Generative AI)의 도입으로 노동 생산성이 개선되었다는 거시 경제적 보고서들은 주로 단발성 챗봇(Chat) 형태의 AI 조력 분석에 치우쳐 있다. 그러나 에이전트 인터페이스(Agentic AI)는 사용자가 복잡한 일련의 절차를 지시하는 대신, 도구 제어권을 위임하면 에이전트가 백그라운드에서 파일 수정, API 호출, 터미널 명령어 등을 자율 조율하여 완결 짓는 완전히 다른 메커니즘을 가진다. 이러한 자율적 위임이 실제로 현업 근로자들에게 어떻게 침투하고 워크플로우 방식을 파괴적으로 바꾸어 나가는지, 그리고 그 확산 속도와 실효성 편차는 어떠한지 정량적인 대량 통계 로그를 통해 규명된 바가 없다는 것이 문제이다.

### 방법
본 연구는 2025년 4월 출시된 OpenAI의 에이전틱 생산 플랫폼 Codex의 대용량 실사용 데이터 로그를 수집하고, 개인정보를 철저히 침해하지 않는 자동 분석 파이프라인 분류기를 구축하여 다음 3대 사용자 대조군을 정밀 추적하였습니다:
* **개인 사용자 (Individuals)**: Free/Pro 계정 사용자로, workflow 통합이 최소화된 대조군.
* **외부 기업 사용자 (Organizations)**: 비즈니스/엔터프라이즈 계정으로, 보안 규정 및 로컬 파이프라인 제어가 동반된 대조군.
* **OpenAI 내부 임직원 (OpenAI Workers)**: 에이전트에 대한 AI 리터러시가 극도로 높고, 사용 쿼타 제약이 없으며 정보 공유가 실시간 활성화된 얼리어답터/샌드박스 대조군.

이후 개별 에이전트 턴(Turn) 당 외부 API 툴 호출률, 하루 공수 이상(8시간 이상) 소요되는 고난도 태스크의 위임 비율, 1인당 병렬 에이전트 동시 구동수(Concurrency), 그리고 팀 간 재사용 가능한 일련의 스킬 묶음(Skills) 사용 빈도를 정량 평가했습니다.

### 결론
대규모의 자율성 이행(Autonomy Shift) 트렌드가 실증 데이터로 완벽히 규명되었습니다:
* **생성 토큰의 극적인 전이율**: 에이전틱 인터페이스인 Codex는 단순 챗봇인 ChatGPT의 토큰 쉐어를 파괴적으로 흡수했습니다. 특히 내부 정보 공유가 원활한 OpenAI 임직원의 경우, **ChatGPT 생성 토큰의 99.8%가 Codex로 대체**되었습니다. 외부 기업 사용자는 **63.3%**의 토큰을 에이전트로 전이하였으며, 개인 사용자는 **16.5%**를 전이하였습니다.
* **도구 호출 빈도**: Codex turns 중 **60.3%**가 도구 자율 호출을 동반(ChatGPT는 21.9%에 불과)하여 단순 검색/답변을 넘어선 '위임된 생산(Delegated Production)'의 특성을 증명했습니다.
* **병렬 협업(Concurrency) 및 Skills**: Codex 다년차 헤비 유저의 **10% 이상**이 주당 3개 이상의 자율 에이전트를 백그라운드에 띄워 동시에 연산하도록 병렬 처리했습니다. 또한 전체 사용자의 **26.6%**가 복잡한 다단계 업무 매크로를 패키징한 "Skills" 기능을 활용하여 업무에 적용하고 있음을 밝혔습니다. 8시간 이상 인간 공수가 투입될 만한 고난도 문제의 에이전트 자율 위임 비중은 상반기 중 **10배 폭증**하였습니다.

### 시사점
본 실증 데이터는 에이전트의 확산이 단순 질문 보조를 넘어서, 기계에 노동과 권한을 통째로 이양하는 '생산 대행'으로의 패러다임 전환이 실제로 실현되고 있음을 경고합니다. 기업이 에이전트로 인한 비약적인 생산성 폭발을 현실화하려면 기존의 부서 편제와 업무 프로세스를 에이전틱 파이프라인에 최적화되게 전면 재설계(Workflow Redesign)해야 하며, 동시에 에이전트 산출물을 승인 및 감시할 수 있는 검증(Verification) 거버넌스 투자를 병행해야만 에이전트 폭주 리스크를 방어할 수 있습니다.

## 갱신한 개념
- [[Agentic AI]] (보강)

## 연계 선행·후속 연구

### 선행 연구 (References)
- **"Levels of AGI: Operationalizing Progress on the Path to AGI"** (Morris et al., 2024) — 성능과 자율성을 매치하는 이론적 프레임워크 제공. (인용수: 약 820회)
- **"GPTs are GPTs: An Early Look at the Labor Market Impact Potential of Large Language Models"** (Eloundou et al., 2023) — LLM의 업무별 잠재 대체율을 산출한 초기 경제학 분석. (인용수: 약 800회)

### 후속 연구 (Citations)
- **"Agentic AI in Engineering and Manufacturing: Industry Perspectives"** (Edwards et al., 2026) — 실제 비서비스업(제조업) 실무에 에이전트를 통합하려 할 때 부딪히는 구체적 툴 파편화 장벽 규명. (인용수: 10회 미만)
- **"The Productivity Bottlenecks of Agentic Workflow Redesign"** (Demirer et al., 2026) — 에이전트 위임으로 개별 단위 생산성은 급증했으나 전체 프로젝트 완료율 병목이 발생하는 비대칭 현상 조사. (인용수: 10회 미만)
