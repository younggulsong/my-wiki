---
type: concept
title: DIBL
aliases: [Drain-Induced Barrier Lowering, 드레인 유도 장벽 낮춤]
domain: [semiconductor]
tags: [소자, 트랜지스터, 반도체물리, 누설전류]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Short-Channel Effects]]", "[[MOSFET]]"]
relates_to: ["[[Subthreshold Swing]]", "[[FinFET]]", "[[GAAFET]]"]
sources: ["[[IEEE Transactions on Electron Devices]]"]
---
# DIBL

> 높은 드레인 전압에 의해 형성된 수평 전계가 소스 측의 전위 장벽을 강제로 낮추어 턴오프 상태에서도 누설 전류를 유발하는 현상.

DIBL(Drain-Induced Barrier Lowering, 드레인 유도 장벽 낮춤)은 단채널 MOSFET에서 드레인 바이어스 전압($V_{ds}$)이 증가함에 따라 드레인 영역의 공핍층이 소스 인근까지 확장되어, 소스와 채널 사이에 존재하던 캐리어 전위 장벽(Potential Barrier)을 물리적으로 낮추는 현상이다. 이상적인 MOSFET에서는 소스 측 전위 장벽이 오직 게이트 전압($V_{gs}$)에 의해서만 통제되어야 하지만, DIBL이 발생하면 게이트 전압이 문턱 전압보다 낮아 칩이 꺼져 있어야 하는 상태에서도 높은 드레인 전압에 의해 장벽이 무너지면서 소스에서 채널로 전자가 대량 주입된다.

DIBL은 정량적으로 드레인 전압 변화에 따른 문턱 전압($V_{th}$)의 변동률로 정의되며, 단위는 $\text{mV/V}$를 사용한다:
$$\text{DIBL} = -\frac{V_{th}^{DD} - V_{th}^{lin}}{V_{dd} - V_{ds,lin}}$$
여기서 $V_{th}^{DD}$는 높은 드레인 전압($V_{dd}$)에서의 문턱 전압이고, $V_{th}^{lin}$은 낮은 드레인 전압($V_{ds,lin} \approx 0.05\text{V}$)에서의 문턱 전압이다. 장채널 소자에서는 DIBL 값이 0에 가깝지만, 단채널 평면 소자에서는 $100\text{ mV/V}$를 초과하여 심각한 문턱 전압 불안정성과 정적 대기 전력 소모(Static Standby Power)를 유발한다.

DIBL 현상을 최소화하기 위해서는 게이트가 채널 전위를 장악하는 정전기적 통제력(Electrostatic Control)을 높여야 한다. 자연적 길이(Natural Length, $\lambda$) 파라미터 $\lambda = \sqrt{\frac{\epsilon_{si}}{\epsilon_{ox}} t_{si} t_{ox}}$가 작을수록 DIBL 억제력이 우수해진다. 따라서 실리콘 채널 두께($t_{si}$)와 산화막 두께($t_{ox}$)를 극도로 얇게 제어할 수 있는 [[FinFET]]의 3면 게이트 및 [[GAAFET]]의 4면 완전 둘러싸임 게이트 구조가 DIBL 현상을 수 mV/V 수준으로 강하게 통제하는 최선단 소자 공학의 표준이 되었다.

## 관계
- [[Short-Channel Effects|단채널 효과(SCE)]]를 정량적으로 평가하는 핵심 물리 지표다.
- 문턱 전압을 저하시켜 [[Subthreshold Swing|서브스레쇼운드 누설 전류]]를 기하급수적으로 증가시킨다.
- [[FinFET]]과 [[GAAFET]] 구조 도입을 통해 DIBL 파라미터를 극적으로 개선할 수 있다.

## 출처
- [[IEEE Transactions on Electron Devices]]
