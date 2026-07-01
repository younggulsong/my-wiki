---
type: concept
title: Foveros
aliases: [Foveros, 인텔 포베로스, Foveros 3D, Foveros Omni, Foveros Direct]
domain: [semiconductor]
tags: [패키징, 첨단패키징, 3D집적, 이종집적, 칩렛]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]"]
relates_to: ["[[CoWoS]]", "[[Hybrid Bonding]]", "[[UCIe]]", "[[BSPDN]]"]
sources: ["[[Intel Technology Roadmap]]", "[[IEEE Transactions on Very Large Scale Integration (VLSI) Systems]]"]
---
# Foveros

> 로직 타일(Tile)을 수평이 아닌 수직으로 직접 3D 적층하여 다이 간 전력 및 데이터 통신 병목을 극복하는 인텔의 3D 칩렛 패키징 플랫폼.

Foveros(포베로스)는 인텔이 2018년 발표하고 클라이언트(Lakefield, Meteor Lake) 및 데이터센터 AI 데이터 프로세서(Ponte Vecchio, Gaudi3) 제품군에 양산 적용해 온 차세대 3D 3차원 이종 집적(3D Heterogeneous Integration) 칩렛 패키징 기술이다. TSMC의 [[CoWoS]]가 칩들을 실리콘 인터포저 위에 나란히 배치는 2.5D 수평 집적 위주인 것과 달리, Foveros는 로직 칩 위에 다른 로직 칩을 직접 3차원 수직으로 수직 적층하는 3D 다이-투-다이(Die-to-Die) 결합 아키텍처다.

Foveros 아키텍처는 하부의 베이스 다이(Base Die / Active Interposer)와 상부의 톱 다이(Top Compute Tiles)로 구성된다:
1. **베이스 다이 (Base Die)**: 전력 관리, I/O 컨트롤러, PCIe 및 캐시 메모리 회로를 탑재한 파운드리 노드 기반의 능동형(Active) 로직 다이.
2. **컴퓨트 타일 (Compute Tiles)**: 최선단 미세 노드(예: Intel 18A, TSMC N3)에서 제작된 CPU, GPU, NPU 컴퓨팅 핵심 로직 타일들.

하부 베이스 다이와 상부 컴퓨트 타일은 수천 개의 미세 TSV 기둥과 36µm~5µm 미세 범프 피치로 수직 관통 결합된다. 이로 인해 수평 금속 배선 전송 대비 신호 전송 기생 용량(C)과 저항(R)이 극적으로 줄어들어, 다이 간 데이터 이동 시 지연 시간(Latency)을 단일 다이 내부 통신 수준으로 낮추고 전력 효율성을 기하급수적으로 높인다.

Foveros 플랫폼의 기술적 진화는 수직 인터커넥트 범프의 미세화 물리 기술에 따라 세 단계로 분류된다:
- **Foveros 3D**: 36µm~50µm 피치의 솔더 마이크로범프(Microbump) 기반 상용 적층.
- **Foveros Omni**: 상부 다이 크기가 하부 다이보다 크거나 변형된 형태일 때 융통성 있는 데이터 라우팅과 후면 전력 공급을 유기적으로 엮어내는 3D 아키텍처.
- **Foveros Direct**: 마이크로범프를 완전히 제거하고 수직 Cu-Cu 면접합을 형성하는 **[[Hybrid Bonding|하이브리드 본딩(Direct Cu-Cu Bonding)]]** 기술을 전면 투입. 범프 피치를 3µm 이하로 극단적으로 줄여 1$mm^2$ 당 10,000개 이상의 수직 인터커넥트를 구현한다.

## 관계
- TSMC의 2.5D/3D 패키징 플랫폼인 [[CoWoS]]와 세계 시장에서 강력히 대립하는 인텔의 프리미엄 3D 이종 집적 플랫폼이다.
- 차세대 버전인 Foveros Direct 공정에서 수직 범프를 완전히 제거하기 위해 [[Hybrid Bonding]] 기술이 필수 핵심 수단으로 적용된다.
- 이종 타일(Tile) 간의 사양 표준화 통신을 위해 [[UCIe]] 칩렛 인터페이스 프로토콜을 규격 채택한다.

## 출처
- [[Intel Technology Roadmap]]
- [[IEEE Transactions on Very Large Scale Integration (VLSI) Systems]]
