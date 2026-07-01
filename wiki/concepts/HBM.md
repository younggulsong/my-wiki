---
type: concept
title: HBM
aliases: [High Bandwidth Memory, 고대역폭 메모리, HBM2, HBM3, HBM3e]
domain: [semiconductor]
tags: [메모리, DRAM, HBM, 패키징, AI반도체]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[DRAM]]"]
relates_to: ["[[HBM4]]", "[[CoWoS]]", "[[Silicon Interposer]]", "[[Hybrid Bonding]]"]
sources: ["[[JEDEC HBM Specification]]", "[[SK Hynix Tech Papers]]"]
---
# HBM

> 수직으로 다층 적층한 DRAM 다이를 실리콘 관통 비아(TSV)로 연결하여 1024-bit 수평 광대역폭을 구현한 AI 초고속 메모리 서브시스템.

HBM(High Bandwidth Memory, 고대역폭 메모리)은 복수의 DRAM 코어 다이(Core Die)를 수직으로 적층하고, 그 사이를 수천 개의 실리콘 관통 비아(Through-Silicon Via, TSV) 전극으로 수직 관통 연결하여 초고속 데이터 전송 대역폭을 달성한 3D 반도체 메모리 규격이다. 2013년 SK하이닉스와 AMD가 공동 개발하여 JEDEC 표준으로 제정된 이래, AI 슈퍼컴퓨팅, LLM 전용 GPU 가속기(NVIDIA H100, B200 등)의 필수 메인 메모리 아키텍처로 자리잡았다.

전통적인 DDR5, GDDR6 메모리가 32-bit 내지 64-bit의 좁은 데이터 버스 폭(Data Bus Width)을 가지며 초고주파 핀 속도로 전송 대역폭을 극복하려 했던 것과 달리, HBM은 **1024-bit**에 달하는 가공할 만한 수평 물리 인터페이스 버스 폭을 제공한다. 이로 인해 동작 주파수를 과도하게 높이지 않고도 전력 효율성을 극대화하면서 단일 칩 패키지당 초당 수 테라바이트(TB/s)의 획기적인 테라급 데이터 전송 대역폭을 확보한다:
$$\text{Total Bandwidth} = \text{Bus Width (1024-bit)} \times \text{Data Rate per Pin}$$

HBM 기술의 세대별 진화 과정(HBM1 → HBM2 → HBM3 → HBM3e)은 적층 단수(4단 → 8단 → 12단 → 16단)와 TSV 미세 피치 축소, 그리고 적층 시 칩 간 열을 배출하고 접합하는 방열 패키징 공정의 발전사다. SK하이닉스는 Liquid 오버 몰딩을 투입하는 MR-MUF(Mass Reflow Molded Underfill) 기술로 열저항과 수율을 정복했으며, 삼성전자는 NCF(Non-Conductive Film) 기반의 열압착 본딩을 고도화시켰다. HBM 스택은 프로세서(GPU/NPU)와 동일한 substrate 상에서 접속되어야 하므로 [[Silicon Interposer|실리콘 인터포저]] 기반의 [[CoWoS|2.5D 패키징(CoWoS)]]과 일체형 융합을 이룬다.

## 관계
- 기존 DDR/GDDR의 수평 전송 한계를 극복한 초고속 AI 메모리의 대명사다.
- 버스 폭을 2048-bit로 2배 다변화하고 로직 베이스 다이를 결합하는 차세대 규격인 [[HBM4]]로 통합 발전한다.
- 프로세서 다이와의 접속을 위해 [[Silicon Interposer]] 및 [[CoWoS]] 첨단 패키징 솔루션을 필수 탑재한다.

## 출처
- [[JEDEC HBM Specification]]
- [[SK Hynix Tech Papers]]
