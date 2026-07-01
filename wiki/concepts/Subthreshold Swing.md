---
type: concept
title: Subthreshold Swing
aliases: [Subthreshold Swing, 서브스레쇼운드 스윙, SS, 서브스레쇼운드 기울기]
domain: [semiconductor]
tags: [소자, 트랜지스터, 반도체물리, 전력효율]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]", "[[Short-Channel Effects]]"]
relates_to: ["[[TFET]]", "[[FeFET]]", "[[GAAFET]]"]
sources: ["[[Physics of Semiconductor Devices]]"]
---
# Subthreshold Swing

> 문턱 전압 이하 영역에서 드레인 전류를 10배(1 decade) 변화시키는 데 필요한 게이트 전압의 변화량.

서브스레쇼운드 스윙(Subthreshold Swing, SS)은 트랜지스터가 턴오프(Off) 상태에서 턴온(On) 상태로 전환될 때 전압 스위칭 특성이 얼마나 가파르고 효율적인지를 나타내는 지표다. 단위는 $\text{mV/dec}$ (millivolts per decade)를 사용한다. $SS$ 값이 작을수록 더 적은 게이트 전압 변화만으로 전류를 급격히 증가시킬 수 있으므로, 낮은 작동 전압($V_{dd}$)에서도 높은 온/오프 전류 비($I_{on}/I_{off}$)를 확보하여 초저전력 반도체를 구현할 수 있다.

수학적으로 $SS$는 다음과 같이 공핍 커패시턴스($C_{dep}$)와 게이트 산화막 커패시턴스($C_{ox}$)의 비로 유도된다:
$$SS = \ln(10) \cdot \frac{k_B T}{q} \cdot \left(1 + \frac{C_{dep}}{C_{ox}}\right)$$
여기서 $\frac{k_B T}{q}$는 열 전압(Thermal Voltage)으로 상온($300\text{ K}$)에서 약 $25.9\text{ mV}$이다. 이 열 이온 방출(Thermionic Emission) 메커니즘에 따른 캐리어의 볼츠만 분포 제한으로 인해, 고전적인 표준 MOSFET의 상온 물리학적 하한선은 **$SS \ge 60\text{ mV/dec}$**로 물리적으로 고정되어 있다.

단채널 효과가 심화되면 $C_{dep}$가 커져 $SS$ 값이 $100\text{ mV/dec}$ 이상으로 불량해지며, 이는 대기 누설 전류를 급증시킨다. [[GAAFET]]과 같은 3D 게이트 구조는 $C_{ox}$의 제어력을 극대화하여 $SS$를 상온 한계치인 $60\text{ mV/dec}$에 근접하게 개선한다. 한편, 열 이온 방출 한계인 $60\text{ mV/dec}$ 벽을 깨고 차세대 초저전력 스위치를 구현하기 위해 양자 터널링 방식을 이용하는 [[TFET|터널 FET(TFET)]]이나 음의 커패시턴스를 이용하는 [[FeFET|강유전체 FET(FeFET/NC-FET)]]과 같은 급경사 소자(Steep-Slope Devices) 연구가 활발히 진행되고 있다.

## 관계
- [[MOSFET]]의 턴온/턴오프 스위칭 전력 효율성을 정량화하는 지표다.
- 고전적 물리 한계치인 $60\text{ mV/dec}$를 타파하기 위해 [[TFET]] 및 [[FeFET]]이 차세대 스위치 소자로 고안되었다.
- [[GAAFET]] 구조는 $SS$ 특성을 고전 한계치 부근까지 끌어올리는 정전기적 완벽함을 제공한다.

## 출처
- [[Physics of Semiconductor Devices]]
