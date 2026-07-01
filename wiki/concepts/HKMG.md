---
type: concept
title: HKMG
aliases: [High-k Metal Gate, 하이키 금속 게이트, HKMG 공정]
domain: [semiconductor]
tags: [공정, 박막, 소자, 게이트, Sub-45nm]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]"]
relates_to: ["[[FinFET]]", "[[GAAFET]]", "[[ALD]]", "[[DRAM]]"]
sources: ["[[Intel 45nm HKMG Announcement]]", "[[IEEE Transactions on Electron Devices]]"]
---
# HKMG

> 이산화규소 게이트 절연막을 고유전율(High-k) 물질로 대체하고 폴리실리콘 게이트를 금속 전극으로 전환하여 누설 전류를 통제하는 게이트 구조.

HKMG(High-k Metal Gate)는 45nm 로직 공정 노드에서 인텔이 세계 최초로 양산 도입한 반도체 게이트 전극 기술 혁신이다. 수십 년간 표준으로 쓰이던 이산화규소($SiO_2$, 유전상수 $k \approx 3.9$) 게이트 절연막은 소자 스케일링으로 두께가 1nm 이하로 얇아지면서 전자가 산화막을 직접 뚫고 지나가는 **양자역학적 직렬 터널링(Direct Quantum Tunneling)** 현상이 발생하여 가공할 만한 대기 누설 전류를 유발했다.

HKMG 공정의 물리적 핵심은 물리적 두께($t_{phys}$)를 두껍게 유지하면서도 정전기적 게이트 용량($C_{ox}$)을 동등하거나 오히려 높이는 **등가 산화막 두께(EOT, Equivalent Oxide Thickness)** 개념에 기반한다:
$$\text{EOT} = t_{phys} \cdot \left( \frac{k_{SiO_2}}{k_{high-k}} \right)$$
유전상수($k$)가 20 이상으로 높은 하프늄 기반 산화물($HfO_2$ 또는 $HfSiO$)을 고유전율(High-k) 절연막으로 도입함으로써, 물리적 두께를 두껍게 유지하여 터널링 누설 전류를 10,000배 이상 극적으로 단축시켰다.

또한 High-k 물질을 기존의 폴리실리콘(Polysilicon) 게이트와 결합할 경우 계면 열화 및 '게이트 폴리 공핍 효과(Poly Depletion Effect)'와 문턱 전압 핀칭 현상이 발생하므로, 게이트 전극을 금속(Metal Gate, 예: $TiN, TaN, Al$ 합금) 소재로 완전히 변경하였다. 금속 전극의 일을 함수(Work Function)를 미세 조절(Work Function Engineering)하여 nFET과 pFET 각각의 문턱 전압을 정밀 제어한다. HKMG 공정은 미세한 3D 입체 공간에 금속 전극과 고유전막을 공극 없이 도포해야 하므로 양자 수준의 [[ALD|원자층 증착(ALD)]] 공정 기술과 불가분의 관계를 맺고 있다.

## 관계
- 2D [[MOSFET]]의 산화막 양자 터널링 누설 전류 한계를 정면 돌파한 45nm 이후 반도체 게이트의 기본 표준 공정이다.
- 3차원 트랜지스터인 [[FinFET]]과 [[GAAFET]]의 게이트 절연막 형성 공정에 핵심적으로 연계되어 적용된다.
- 고용량 미세 [[DRAM]]의 셀 트랜지스터 및 캐패시터 미세화에도 HKMG 공정이 전면 적용되고 있다.

## 출처
- [[Intel 45nm HKMG Announcement]]
- [[IEEE Transactions on Electron Devices]]
