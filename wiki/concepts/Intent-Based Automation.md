---
type: concept
title: Intent-Based Automation
aliases: [의도 기반 자동화, Intent-Based Systems, 의도 기반 제어]
domain: [automation, ai]
tags: [제어, 자동화, 에이전트, HMI, Industry 5.0]
origin: commissioned
created: 2026-07-04
updated: 2026-07-04
builds_on: ["[[Agentic AI]]", "[[Tool Use]]"]
relates_to: ["[[Model Context Protocol (MCP)]]", "[[Human-in-the-Loop]]", "[[Explainable AI]]"]
sources: ["[[(2025) Agentic AI for Intent-Based Industrial Automation]]"]
---
# Intent-Based Automation

> 사용자가 세부적인 제어 명령이나 절차(How)를 일일이 지정하지 않고, 상위 수준의 목적이나 의도(What)를 자연어로 표현하면 시스템이 이를 자율적으로 해석하고 실행 도구를 조율하여 동작을 완성하는 제어 패러다임.

컴퓨터 네트워크 도메인의 의도 기반 네트워킹(Intent-Based Networking, IBN)에 뿌리를 둔 **Intent-Based Automation**은 인간-기계 인터페이스(HMI)의 복잡성을 제거하기 위해 최근 [[Agentic AI]] 기술과 융합하여 산업 및 제조업 분야로 확장되었다.

핵심 동작 파이프라인은 다음과 같이 구성된다:
1. **의도 분해 (Intent Decomposition)**: 사용자가 입력한 구어체 자연어 목적을 분석하여 정형화된 메타데이터(기대치/Expectations, 제약 조건/Conditions, 표적/Targets, 상황 맥락/Context 등)로 파싱한다.
2. **에이전트 오케스트레이션**: 파싱된 정형 명세를 기초로 하여 상위 에이전트가 하위 도메인 특화 에이전트 또는 도구([[Tool Use]]) 목록을 할당하고 협업 구조를 구성한다.
3. **도구 호출 및 물리 제어**: [[Model Context Protocol (MCP)]] 등의 표준 프로토콜을 통하여 실제 공장 제어 설비(PLC, IIoT 센서망)의 API 및 데이터베이스 제어 명령어로 매핑하여 자율 실행한다.

이 패러다임은 인더스트리 5.0이 지향하는 **인간 중심성(Human-centricity)**을 구현하여, 현장 작업자가 복잡한 툴체인 코딩 지식 없이도 안정적으로 설비를 다룰 수 있게 하여 휴먼 에러를 줄인다. 다만, 환각([[Hallucination]])에 기인한 의도 오해와 외부 물리 장치의 폭주를 차단하기 위한 설명 가능한 AI([[Explainable AI]])의 연동 및 엄격한 실시간 가드레일이 수반되어야 한다.

## 관계
- [[Agentic AI]]의 자율적인 판단과 계획 능력을 물리 장치 제어로 매핑하는 매개 패러다임이다.
- 에이전트가 세부 절차를 실행하기 위해 필요한 [[Tool Use]] 및 [[Model Context Protocol (MCP)]] 규격의 안정적 인보크를 요구한다.
- 오작동을 차단하기 위해 메타인지 레이어의 [[Human-in-the-Loop]] 개입과 긴밀히 통합되어 설계된다.

## 출처
- [[(2025) Agentic AI for Intent-Based Industrial Automation]]
