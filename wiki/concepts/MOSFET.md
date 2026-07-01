---
type: concept
title: MOSFET
aliases: [Metal-Oxide-Semiconductor Field-Effect Transistor, 금속 산화물 반도체 전계효과 트랜지스터]
domain: [semiconductor]
tags: [소자, 트랜지스터, 기초, 반도체물리]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: []
relates_to: ["[[Short-Channel Effects]]", "[[Subthreshold Swing]]", "[[FinFET]]", "[[HKMG]]"]
sources: ["[[S. M. Sze, Physics of Semiconductor Devices]]"]
---
# MOSFET

> 게이트 전압을 통해 반도체 표면의 전위와 반전층(Inversion Layer)을 제어하여 드레인 전류를 조절하는 현대 전자 공학의 기본 스위칭 소자.

MOSFET(Metal-Oxide-Semiconductor Field-Effect Transistor)은 4단자(Gate, Source, Drain, Substrate/Body) 소자로, 게이트 전극에 바이어스를 인가해 산화물 절연체 하부 기판 표면에 캐리어(전자 또는 양공)가 모이는 반전층(Inversion Layer)을 형성함으로써 전도성 채널을 만든다. n채널 MOSFET(nMOS)의 경우 게이트 전압($V_g$)이 문턱 전압(Threshold Voltage, $V_{th}$)을 초과할 때 P형 기판 표면의 에너지 밴드가 아래로 꺾이며 전자가 다수 캐리어인 n형 채널이 형성된다.

선형 영역(Linear Region, $V_{ds} < V_{gs} - V_{th}$)에서의 드레인 전류 식은 다음과 같다:
$$I_{ds} = \mu_n C_{ox} \frac{W}{L} \left[ (V_{gs} - V_{th})V_{ds} - \frac{1}{2}V_{ds}^2 \right]$$
여기서 $\mu_n$은 전하 이동도, $C_{ox} = \frac{\epsilon_{ox}}{t_{ox}}$는 단위 면적당 게이트 산화막 용량, $W$는 채널 폭, $L$은 채널 길이를 의미한다. 드레인 전압($V_{ds}$)이 증가하여 $V_{ds} \ge V_{gs} - V_{th}$ 조건에 도달하면 드레인 단 인근 채널의 반전층이 소멸하는 핀치오프(Pinch-off) 현상이 발생하며, 전류가 포화 영역(Saturation Region)에 진입하여 $I_{ds} \approx \frac{1}{2} \mu_n C_{ox} \frac{W}{L} (V_{gs} - V_{th})^2$의 드레인 전압 독립적 전류를 유지한다.

그러나 채널 길이 $L$이 나노미터 단위로 축소됨에 따라 게이트 전하에 의해서만 통제되어야 할 채널 전위가 드레인 전압의 전계에 심각하게 침범당하는 [[Short-Channel Effects|단채널 효과(SCE)]]가 발생한다. 이는 [[DIBL|드레인 유도 장벽 낮춤(DIBL)]], 문턱 전압 이동, 서브스레쇼운드 누설 전류 증가를 유발하며, 고전적 평면(Planar) MOSFET을 3차원 채널 구조인 [[FinFET]] 및 [[GAAFET]]으로 진화시키는 근본적 동기로 작용했다.

## 관계
- 스케일링 한계에 직면하여 정전기적 통제력을 강화하기 위해 [[FinFET]]과 [[GAAFET]]으로 진화했다.
- 산화막 두께($t_{ox}$) 축소 한계에 따른 누설 전류를 해결하기 위해 [[HKMG]] 공정과 조합되었다.

## 출처
- [[S. M. Sze, Physics of Semiconductor Devices]]
