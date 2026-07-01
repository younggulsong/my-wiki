---
type: concept
title: ALD
aliases: [Atomic Layer Deposition, 원자층 증착, PEALD, 원자층 증착 공정]
domain: [semiconductor]
tags: [공정, 박막증착, 원자층, Sub-3nm]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]"]
relates_to: ["[[ALE]]", "[[GAAFET]]", "[[HKMG]]", "[[3D DRAM]]"]
sources: ["[[Steven M. George, Atomic Layer Deposition Review]]", "[[Journal of Vacuum Science & Technology]]"]
---
# ALD

> 전구체와 반응 가스를 주입하고 퍼지하는 사이클을 반복하여 원자 한 층 단위의 정밀한 두께 제어와 100%에 가까운 단차 도포성을 제공하는 화학 증착 공정.

ALD(Atomic Layer Deposition, 원자층 증착)는 반도체 기판 표면에서 전구체(Precursor) 몰레큘의 자기제한적 반응(Self-Limiting Surface Reaction) 특성을 이용해 박막을 원자 한 층(Mono-layer) 단위로 증착하는 정밀 박막 공정이다. 일반적인 CVD(화학 기상 증착)가 반응 기체들을 동시에 주입하여 가스 상 화학 반응을 유도하는 것과 달리, ALD는 반응 물질들을 시차를 두고 분리 주입하는 4단계 화학 사이클을 복수 반복한다.

ALD의 표준 1 사이클(Cycle)은 다음과 같이 구성된다:
1. **제1 전구체 주입 (Precursor Pulse)**: 기판 표면에 화학 흡착(Chemisorption)되어 자기제한적 단분자층을 형성함.
2. **제1 퍼지 (First Purge)**: 반응하지 않고 남아있는 여분의 전구체 및 부산물 가스를 불활성 가스($Ar, N_2$)로 완전 제거함.
3. **제2 반응 가스 주입 (Reactant Pulse)**: 표면에 흡착된 전구체와 치환 반응을 일으켜 원하는 원자층 박막($HfO_2, Al_2O_3, TiN$ 등)을 생성함.
4. **제2 퍼지 (Second Purge)**: 남아있는 반응 가스 및 부산물을 완전 퍼지함.

이 자기제한 특성으로 인해 ALD는 박막의 두께를 사이클 횟수(Number of Cycles)로 완전 직관 제어할 수 있다. 무엇보다 종횡비(Aspect Ratio)가 100:1 이상으로 극단적인 3D 딥 트렌치나 [[GAAFET]]의 미세 나노시트 갭 내부에서도 유전체 박막 두께가 일정하게 도포되는 **100%의 단차 도포성(Conformality / Step Coverage)**을 제공한다. 플라즈마 전하 에너지 기반의 PEALD(Plasma-Enhanced ALD)를 사용하면 공정 온도를 200℃ 이하로 낮출 수 있어 열 이력(Thermal Budget) 제어에도 극히 유리하다.

ALD는 선단 로직 반도체의 [[HKMG]] 고유전율 게이트 절연막, 게이트 워크펑션 금속 증착, [[GAAFET]] 내측 스페이서, 그리고 [[3D NAND]] 및 [[3D DRAM]]의 유전체 핀홀 방지층 형성에 필수 불가결한 핵심 표준 공정으로 자리잡고 있다.

## 관계
- 증착 분야의 자기제한 공정으로, 식각 분야의 자기제한 공정인 [[ALE|원자층 식각(ALE)]]과 완벽한 쌍대(Dual) 관계를 이룬다.
- [[GAAFET]] 나노시트 사이 미세 공극에 원자층 두께로 박막을 채우는 [[HKMG]] 증착의 핵심 기법이다.

## 출처
- [[Steven M. George, Atomic Layer Deposition Review]]
- [[Journal of Vacuum Science & Technology]]
