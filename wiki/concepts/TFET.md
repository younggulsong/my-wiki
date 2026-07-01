---
type: concept
title: TFET
aliases: [Tunnel Field-Effect Transistor, 터널 FET, 양자 터널링 트랜지스터]
domain: [semiconductor]
tags: [소자, 트랜지스터, 급경사소자, 초저전력]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]", "[[Subthreshold Swing]]"]
relates_to: ["[[FeFET]]", "[[2D Materials]]"]
sources: ["[[IEEE Electron Device Letters]]", "[[Nature Nanotechnology]]"]
---
# TFET

> 캐리어의 열 이온 방출 대신 밴드 대 밴드 양자 터널링(BTBT) 현상을 이용하여 상온 60 mV/dec 한계를 깨는 급경사 스위칭 소자.

TFET(Tunnel Field-Effect Transistor)은 고전적 MOSFET의 스위칭 메커니즘인 열 이온 방출(Thermionic Emission)의 물리적 한계를 극복하기 위해 제안된 대표적인 급경사(Steep-Slope) 소자다. 고전 MOSFET은 소스 측의 전위 장벽을 넘는 열적으로 활성화된 전자를 통해 전도를 일으키므로, 상온($300\text{ K}$)에서 서브스레쇼운드 스윙([[Subthreshold Swing|SS]])이 $60\text{ mV/dec}$ 이하로 내려갈 수 없다. 반면 TFET은 게이트 전압을 통해 소스-채널 간 에너지 밴드를 변형시켜 전자가 p-n 접합의 좁은 에너지 장벽을 직접 뚫고 지나가는 밴드 대 밴드 터널링(Band-to-Band Tunneling, BTBT) 메커니즘을 이용한다.

TFET의 기본 구조는 p-i-n (Source-Intrinsic-Drain) 족 구조로 이루어진다. 역바이어스 상태인 턴오프 조건에서는 소스의 가전자대(Valence Band)와 채널의 전도대(Conduction Band) 간 에너지 갭이 커서 터널링이 일어날 수 없어 대기 누설 전류($I_{off}$)가 기하급수적으로 작다. 게이트에 정전압을 인가하면 채널의 전도대가 아래로 깊게 꺾이면서 소스 가전자대의 전자 에너지가 채널 전도대 에너지와 정렬(Alignment)되고, 이로 인해 비어있는 에너지 상태로 전자가 양자역학적으로 터널링하며 급격한 전도 채널이 형성된다.

TFET의 정량적 메커니즘은 웬첼-크레이머스-브릴루앙(WKB) 근사법에 따른 터널링 확률 $P_{TB}$로 기술된다:
$$P_{TB} \approx \exp\left( -\frac{4 \sqrt{2 m^*} E_g^{3/2}}{3 q \hbar \mathcal{E}} \right)$$
여기서 $m^*$은 캐리어 유효 질량, $E_g$는 에너지 밴드갭, $\mathcal{E}$는 접합부 수평 전계다. TFET은 상온에서 $SS < 60\text{ mV/dec}$의 가파른 기울기를 보여 초저전력 작동($V_{dd} < 0.5\text{V}$)이 가능하나, 밴드 간 터널링 확률 자체가 제한적이어서 턴온 구동 전류($I_{on}$)가 기존 MOSFET 대비 현저히 낮다는 결정적 한계를 지닌다. 이를 보완하기 위해 $InGaAs, Ge$와 같이 밴드갭이 좁은 이종 접합(Heterojunction) 신소재 및 [[2D Materials]]를 융합한 3차원 튜닝 연구가 추진되고 있다.

## 관계
- 고전 [[MOSFET]]의 상온 물리적 제한인 [[Subthreshold Swing|SS = 60 mV/dec]] 벽을 깨기 위해 개발된 대표적 급경사 소자다.
- 턴온 전류($I_{on}$) 부족 문제를 해결하기 위해 [[2D Materials]] 기반 이종 접합 아키텍처와 결합된다.

## 출처
- [[IEEE Electron Device Letters]]
- [[Nature Nanotechnology]]
