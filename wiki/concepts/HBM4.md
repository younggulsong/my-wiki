---
type: concept
title: HBM4
aliases: [High Bandwidth Memory 4th Gen, HBM 6세대 메모리, Custom Base Die HBM]
domain: [semiconductor]
tags: [메모리, DRAM, HBM, 패키징, AI반도체]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[HBM]]", "[[DRAM]]", "[[Hybrid Bonding]]"]
relates_to: ["[[CoWoS]]", "[[UCIe]]", "[[CXL]]"]
sources: ["[[SK Hynix Tech Summit]]", "[[Samsung Foundry Forum]]", "[[JEDEC Standard Spec]]"]
---
# HBM4

> 인터페이스 버스 폭을 2048-bit로 2배 확장하고 베이스 다이에 선단 파운드리 로직 공정을 도입하여 초고대역폭과 Custom IP를 융합하는 6세대 HBM 규격.

HBM4(High Bandwidth Memory 4th Generation, JEDEC 기준 6세대 HBM)는 AI 슈퍼컴퓨팅 및 LLM 추론/학습용 GPU의 메모리 대역폭 병목(Memory Wall)을 근본적으로 극복하기 위해 설계된 광대역폭 메모리 기술이다. HBM3e까지 유지되어 온 1024-bit 물리적 I/O 인터페이스 버스 폭(Interface Bus Width)을 HBM4에 이르러 **2048-bit**로 2배 확장하는 물리적/아키텍처적 도약을 이뤄냈다. 핀당 전송 속도의 무리한 상승 없이도 핀 수의 두 배 증설을 통해 단일 스택당 초당 1.5TB~2.0TB 이상의 가공할 만한 데이터 전송 대역폭을 달성한다.

HBM4 아키텍처에서 일어난 가장 패러다임적인 변화는 **베이스 다이(Base Die / Buffer Die)의 파운드리 첨단 로직 공정 전환**이다. 기존 HBM3e까지는 범용 레거시 DRAM 공정 기반의 베이스 다이를 사용했으나, HBM4부터는 2048개의 초고밀도 TSV(Through-Silicon Via) 및 미세 I/O 라우팅, 전력 효율성, 그리고 칩렛/파운드리 고객 맞춤형 IP 융합을 위해 **4nm/3nm급 파운드리 첨단 파운드리 노드(Advanced Logic Node)**를 기반으로 제작된다. 이에 따라 SK하이닉스-TSMC, 삼성전자 메모리-파운드리 간의 융합 생태계 결합이 전면화되었다.

패키징 및 물리적 집적 차원에서는 16단(16-Hi) 및 20단(20-Hi) 코어 DRAM 다이 적층이 표준화된다. 16단 이상 적층 시 패키지 Z축 전체 높이 제약(JEDEC 스펙 720µm 수준)을 맞추기 위해 칩 두께가 극도로 얇아지며, 기존의 MR-MUF(Mass Reflow Molded Underfill)나 NCF(Non-Conductive Film) 기반 마이크로범프(Microbump) 기술은 접합 한계 및 갭 좁힘 한계에 봉착한다. 따라서 HBM4의 최선단 하이엔드 제품군에는 범프를 제거하고 Copper-to-Copper 면접합을 형성하는 **[[Hybrid Bonding|하이브리드 본딩(Direct Cu-Cu Bonding)]]** 기술이 필수적으로 적용된다. 하이브리드 본딩은 칩 간 간격을 1µm 미만으로 줄여 열저항(Thermal Resistance)을 혁신적으로 개선하고 적층 한계를 극복하게 한다.

## 관계
- 기존 [[HBM|HBM3/HBM3e]]의 1024-bit 버스 한계를 2048-bit로 돌파한 차세대 규격이다.
- 베이스 다이 제작에 파운드리 로직 공정이 도입되어 커스텀 PIM(Processing-In-Memory) 기능 및 [[UCIe]] 칩렛 인터페이스와의 통합 가능성을 연다.
- 16단 이상 초고밀도 적층의 열 배출 및 미세 피치 접합을 위해 [[Hybrid Bonding]] 기술과 [[CoWoS]] 패키징 프로세스가 핵심 수단으로 연계된다.

## 출처
- [[SK Hynix Tech Summit]]
- [[Samsung Foundry Forum]]
- [[JEDEC Standard Spec]]
