---
type: concept
title: CoWoS
aliases: [Chip-on-Wafer-on-Substrate, 코오스, CoWoS-S, CoWoS-L, CoWoS-R, TSMC 2.5D 패키징]
domain: [semiconductor]
tags: [패키징, 첨단패키징, 2.5D집적, 이종집적, AI반도체]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Silicon Interposer]]", "[[HBM]]"]
relates_to: ["[[Foveros]]", "[[Hybrid Bonding]]", "[[UCIe]]"]
sources: ["[[TSMC Technology Symposium]]", "[[IEEE Micro]]"]
---
# CoWoS

> 칩(Chip)을 웨이퍼(Wafer) 상에 먼저 통합 적층한 후 패키지 기판(Substrate)에 실장하는 TSMC의 2.5D/3D 첨단 이종 집적 패키징 플랫폼.

CoWoS(Chip-on-Wafer-on-Substrate)는 TSMC가 2012년 제안하여 글로벌 AI 반도체 생태계(NVIDIA A100, H100, B200 등)의 제조를 독점 지배하게 만든 핵심 2.5D 첨단 이종 집적(Heterogeneous Integration) 패키징 플랫폼이다. 단일 다이(Monolithic Die)로 거대한 AI 칩을 제조하는 면적 한계 및 수율 저하를 극복하기 위해, 프로세서 칩렛(Chiplet)과 복수의 [[HBM]] 메모리를 단일 시스템 칩처럼 초고밀도 결합한다.

CoWoS 플랫폼의 제조 공정 프로세스는 이름이 의미하듯 "Chip-on-Wafer" 단계를 먼저 수행한다. 개별 검증된 Known Good Die(GPU 로직 다이, HBM 스택)들을 실리콘 기반 웨이퍼 매개체 상에 정밀 마이크로범프로 본딩하여 일체화한다. 이 통합 웨이퍼 덩어리를 얇게 연마(Thinning)하고 딥 트렌치 전극을 형성한 후, 최종적으로 거대한 메인 유기 패키지 기판 상에 볼 그리드 어레이(BGA) 볼로 실장하는 "on-Substrate" 공정으로 완료된다.

CoWoS 플랫폼은 수평 인터커넥트 연결 매개체의 구현 기술에 따라 세 가지 아키텍처 라인업으로 유연하게 다변화되어 있다:
1. **CoWoS-S (Silicon Interposer)**: 진통적인 [[Silicon Interposer|실리콘 인터포저]] 전체를 100% 사용하여 최고의 미세 피치와 전기적 신호 일관성을 제공하는 하이엔드 전용 표준.
2. **CoWoS-R (RDL)**: 고가의 실리콘 인터포저 대신 유기 재배선층(RDL, 재배선 유전막)을 사용하여 비용을 절감하고 고주파 신호 손실을 줄인 버전.
3. **CoWoS-L (LSI / Local Silicon Interconnect)**: 유기 RDL 기판 바다에 칩과 칩이 직접 만나는 결합 경계면에만 소형 실리콘 칩(LSI 브릿지)을 파묻어 금전적 경제성과 0.8µm급 고밀도 인터커넥트를 동시에 달성한 차세대 주력 표준.

CoWoS 기술의 패키징 면적(Interposer Area) 확장 속도는 AI 가속기 컴퓨팅 성능을 좌우한다. 풀 레티클 사이즈의 3.3배에 달하는 $2,800\text{ mm}^2$ 면적에 8개의 HBM3e 다이를 통합하는 패키징 수율 확보와, 1000W에 육박하는 초고전력 열 방출(Thermal Dissipation)을 제어하는 쿨링 솔루션 설계가 대만 TSMC 패키징 엔지니어링의 핵심 기술적 진입장벽이다.

## 관계
- AI 가속기 제조에 필수적인 패키징 기술로, 인텔의 대항마 기술이 [[Foveros]] 플랫폼이다.
- 광대역폭 메모리인 [[HBM]]을 가속기 칩과 물리적으로 연결하는 2.5D 통합 바다 역할을 한다.
- 패키징 내부 다이 간 통신을 위해 [[UCIe]] 칩렛 프로토콜 표준이 결합된다.

## 출처
- [[TSMC Technology Symposium]]
- [[IEEE Micro]]
