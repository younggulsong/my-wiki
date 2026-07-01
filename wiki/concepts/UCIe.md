---
type: concept
title: UCIe
aliases: [Universal Chiplet Interconnect Express, 유씨아이에이, 칩렛 표준 인터커넥트, UCIe 1.0, UCIe 2.0]
domain: [semiconductor]
tags: [패키징, 칩렛, 프로토콜, 표준화, 이종집적]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]"]
relates_to: ["[[CoWoS]]", "[[Foveros]]", "[[CXL]]", "[[Hybrid Bonding]]"]
sources: ["[[UCIe Consortium Specification 1.0/2.0]]", "[[Whitepaper on Open Chiplet Ecosystem]]"]
---
# UCIe

> 서로 다른 파운드리 공정과 제조사에서 만든 다이(Chiplet)들을 패키지 내부에서 플러그 앤 플레이로 상호 연결하는 개방형 업계 표준 인터커넥트 프로토콜.

UCIe(Universal Chiplet Interconnect Express)는 인텔, TSMC, 삼성전자, AMD, NVIDIA, ARM, 아세안 테크놀로지 등 반도체 생태계 주도 기업들이 모여 2022년 결성한 컨소시엄에서 제정한 **개방형 업계 표준 칩렛(Chiplet) 인터커넥트 기술**이다. 

과거 반도체는 단일 미세 로직 기판(Monolithic Die)에 모든 회로를 다 집어넣었으나, 칩 크기가 레티클 한계($800\text{ mm}^2$)에 다다르고 비용이 극심해지자 기능을 개별 작은 다이(Chiplet, 예: Compute 다이, I/O 다이, SRAM 다이, Analog 다이)로 파편화하여 제조한 뒤 첨단 패키징으로 묶는 칩렛 아키텍처가 전면화되었다. 그러나 각사마다 독자적인 칩렛 인터페이스(예: Intel AIB, TSMC LIPINCON)를 사용하여 타사 칩렛 간의 호환성이 가로막혀 있었다. UCIe는 이러한 장벽을 깨고 **"이종 칩렛 간 플러그 앤 플레이(Plug-and-Play)"**를 가능하게 만든 표준 규격이다.

UCIe 표준 프로토콜 계층 아키텍처는 세 가지 층(Layer)으로 체계화되어 있다:
1. **물리층 (Physical Layer)**: 2D/2.5D 표준 패키징(유기 기판) 및 3D 첨단 패키징([[Silicon Interposer]], [[Hybrid Bonding]]) 환경에서 신호 차동 전기선 및 대역폭, 마이크로범프 피치를 제어.
2. **디바이스 어댑터층 (Die-to-Die Adapter Layer)**: 링크 상태 관리 및 파형 에러 검출, 칩렛 간 흐름 제어(Flow Control) 담당.
3. **프로토콜층 (Protocol Layer)**: 데이터센터 산업 표준인 **[[CXL|CXL.io / CXL.mem / CXL.cache]]** 및 PCIe 6.0/7.0, 스트리밍 프로토콜(AXI 등)을 직접 매핑 탑재하여 소프트웨어 호환성을 보장.

UCIe 규격은 1$mm^2$당 수 테라비트(Tbps) 이상의 압도적인 지수적 전송 대역폭 밀도를 요구하면서도, 칩 간 통신 에너지를 **0.5 pJ/bit 이하**로 극도로 낮추는 우수한 전기적 물리 성능 지표를 명시한다. 이를 통해 TSMC 3nm 컴퓨트 칩렛과 삼성 전자 메모리 칩렛, 인텔 I/O 칩렛이 하나의 패키지 속에서 완벽한 신호 조화(Signaling Alignment)를 이루며 동시 작동하는 생태계 통합의 기틀을 마련했다.

## 관계
- 첨단 이종 집적 플랫폼인 TSMC의 [[CoWoS]] 및 인텔의 [[Foveros]] 내부에서 칩렛 간 통신 프로토콜로 통합 적용된다.
- 시스템 레벨의 캐시 일관성 및 메모리 공유를 위해 백본 프로토콜로 [[CXL]] 규격을 탑재한다.
- 초고밀도 물리층 지원을 위해 3D [[Hybrid Bonding]] 기술과 직접 결합하여 대역폭 밀도를 극대화한다.

## 출처
- [[UCIe Consortium Specification 1.0/2.0]]
- [[Whitepaper on Open Chiplet Ecosystem]]
