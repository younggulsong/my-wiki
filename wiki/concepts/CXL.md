---
type: concept
title: CXL
aliases: [Compute Express Link, 씨엑스엘, CXL 메모리, CXL.mem, 이종 메모리 인터커넥트]
domain: [semiconductor]
tags: [메모리, 인터커넥트, 서버, 아키텍처, AI반도체]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[DRAM]]"]
relates_to: ["[[HBM]]", "[[UCIe]]"]
sources: ["[[CXL Consortium Specification]]", "[[Intel Technical Whitepaper]]"]
---
# CXL

> PCIe 물리층을 기반으로 호스트 프로세서와 악셀러레이터, 메모리 장치 간의 일관성 있는 초고속 메모리 공유 및 풀링을 제공하는 오픈 표준 인터커넥트.

CXL(Compute Express Link)은 인텔, 삼성전자, SK하이닉스, AMD, NVIDIA, 구글 등 글로벌 반도체 빅테크 컨소시엄이 제정하고 발전시키는 PCIe(PCI Express 5.0/6.0/7.0) 물리층 기반의 차세대 개방형 차세대 인터커넥트 표준 프로토콜이다. 데이터센터 및 대규모 AI 데이터 처리가 증가함에 따라 CPU 직결 메모리 채널 개수의 물리적 한계로 인한 메모리 용량 및 대역폭 확장 병목(Memory Wall)을 해결하기 위해 개발되었다.

CXL 프로토콜은 세 가지 하위 표준 프로토콜의 조합으로 작동한다:
1. **CXL.io**: 장치 검색, 인벤토리, 레지스터 접근 및 I/O 동작(기존 PCIe와 동등).
2. **CXL.cache**: 가속기(GPU/NPU)가 호스트 CPU의 메인 메모리를 캐시 일관성(Cache Coherency) 있게 읽고 쓸 수 있도록 지원.
3. **CXL.mem**: 호스트 CPU가 CXL 제어기에 연결된 외부 메모리 확장 장치(CXL Memory Expander)를 자신의 주메모리 공간(HDM, Host-Managed Device Memory)처럼 로드/스토어(Load/Store) 명령어로 직접 접근 가능하게 지원.

CXL이 데이터센터 시스템 아키텍처에 가져온 파격적 혁신은 **메모리 풀링(Memory Pooling / Memory Disaggregation)**이다. CXL 2.0/3.0 규격에서는 스위치(Switch) 아키텍처를 통해 수백 개의 대용량 DRAM 메모리를 하나의 거대한 "메모리 뱅크 풀(Pool)"로 묶은 뒤, 복수의 서버 CPU가 필요한 만큼 메모리 용량을 동적으로 유연하게 할당받아 사용하고 반납할 수 있다. 이는 고가의 DRAM 자원 낭비(Stranded Memory)를 제거하고 서버 TCO(총소유비용)를 획기적으로 개선한다.

CXL 메모리 컨트롤러 ASIC 칩에는 기존 [[DRAM]]뿐만 아니라 차세대 비휘발성 메모리([[STT-MRAM]], [[ReRAM]])를 융합할 수 있어, AI 대규모 언어 모델 추론 및 인메모리 데이터베이스(IMDB) 시스템의 핵심 시스템 버스 표준으로 거듭나고 있다.

## 관계
- 초고대역폭에 특화된 [[HBM]]과 상호보완적 관계를 형성하며, CXL은 초고용량 팽창 및 메모리 풀링 공유에 특화되어 있다.
- 칩렛 간 결합 표준인 [[UCIe]]와 프로토콜 차원에서 상호 연동되어 패키지 내부 및 외부 메모리 확장을 단일화한다.

## 출처
- [[CXL Consortium Specification]]
- [[Intel Technical Whitepaper]]
