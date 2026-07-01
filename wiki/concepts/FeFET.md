---
type: concept
title: FeFET
aliases: [Ferroelectric FET, 강유전체 FET, NC-FET, 음의 커패시턴스 FET]
domain: [semiconductor]
tags: [소자, 트랜지스터, 메모리, 급경사소자, NVM]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]", "[[Subthreshold Swing]]", "[[HKMG]]"]
relates_to: ["[[TFET]]", "[[STT-MRAM]]", "[[ReRAM]]"]
sources: ["[[Nano Letters]]", "[[IEEE International Electron Devices Meeting (IEDM)]]"]
---
# FeFET

> 게이트 절연막에 강유전체 물질을 도입하여 자발 분극에 의한 비휘발성 메모리 특성 및 음의 커패시턴스(NC) 현상을 구현하는 소자.

FeFET(Ferroelectric Field-Effect Transistor)은 게이트 절연막(Gate Dielectric) 계층에 자발적 정전 분극(Spontaneous Polarization) 특성을 갖는 강유전체(Ferroelectric) 물질을 결합한 3단자 소자다. 과거 $SrBi_2Ta_2O_9$(SBT)나 $Pb(Zr,Ti)O_3$(PZT) 같은 전통적 강유전체는 미세 공정에 부적합하고 실리콘과의 계면 반응성이 나빴으나, 2011년 하프늄 산화물에 지르코늄을 도핑한 **$Hf_{1-x}Zr_xO_2$ (HZO)** 차세대 강유전체 박막이 발견되면서 선단 HKMG 공정과의 완벽한 호환성을 확보하며 연구가 급물살을 탔다.

FeFET은 크게 두 가지 독보적인 응용 물리적 가치를 지닌다:
1. **임베디드 비휘발성 메모리 (eNVM)**: 강유전체 박막 내부 전기쌍극자(Electric Dipole)의 분극 방향이 외부 게이트 전압의 극성에 따라 상/하로 반전(Switching)된다. 이 잔류 분극(Remanent Polarization, $P_r$)은 전원이 차단되어도 유지되며, 채널 전위를 비대칭적으로 변형시켜 문턱 전압($V_{th}$)을 이동시킨다. 이 $V_{th}$ 윈도우(Memory Window, MW) 차이를 이용해 로직 칩 내부에 비휘발성 데이터를 고밀도로 저장할 수 있다.
2. **급경사 소자 (NC-FET, Negative Capacitance FET)**: 강유전체 물질이 전상전이(Phase Transition) 부근의 상에 위치할 때 내부 전계 변형에 의해 과도 상태(Transient State)에서 **음의 커패시턴스(Negative Capacitance)** 특성을 나타낸다. 내부 게이트 전위가 외부 인가 전압보다 오히려 증폭되는 전위 전압 증폭 효과($A_v = \frac{\partial V_{int}}{\partial V_g} > 1$)가 발생하며, 이를 통해 고전적 물리 한계인 [[Subthreshold Swing|SS < 60 mV/dec]]의 가파른 스위칭 특성을 달성한다.

현업 엔지니어링 챌린지는 강유전체 HZO 박막의 반복 스위칭에 따른 내구성(Endurance, 보통 $10^{6} \sim 10^{8}$ 회로 기존 DRAM 대비 낮음) 제약과, 강유전체 도메인(Domain)의 무작위 분포로 인한 소자 간 문턱 전압 산란(Variation) 문제다. 또한 계면 산화막 트랩 전하에 의해 시간 경과에 따라 저장 데이터가 소실되는 피로(Fatigue) 및 웨이크업(Wake-up) 현상을 제어하기 위해 원자층 증착([[ALD]])을 통한 양질의 3D 나노스케일 계면 제어 기술이 다각도로 연구되고 있다.

## 관계
- [[HKMG]] 공정에서 사용되는 하프늄 산화물 기반($HfO_2$) 박막에 지르코늄을 결합해 직접 상용화 가능한 차세대 메모리 소자다.
- 상온 물리 한계치를 돌파하는 음의 커패시턴스 메커니즘을 통해 [[Subthreshold Swing|SS]]를 60 mV/dec 이하로 내리는 급경사 소자로 작동한다.

## 출처
- [[Nano Letters]]
- [[IEEE International Electron Devices Meeting (IEDM)]]
