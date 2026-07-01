---
type: concept
title: Multi-Patterning
aliases: [Multi-Patterning, 멀티 패터닝, LELE, SADP, SAQP, 셀프 얼라인 패터닝]
domain: [semiconductor]
tags: [공정, 리소그래피, 노광, 미세화]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[MOSFET]]"]
relates_to: ["[[EUV]]", "[[High-NA EUV]]", "[[DSA]]"]
sources: ["[[SPIE Advanced Lithography]]", "[[Journal of Micro/Nanolithography]]"]
---
# Multi-Patterning

> 단일 노광 장비의 광학적 해상도 한계를 극복하기 위해 노광, 증착, 식각 공정을 수회 반복하여 회로 밀도를 배가시키는 기술.

멀티 패터닝(Multi-Patterning)은 광학 노광 장비의 물리적 해상도 분해능 한계($R \propto \frac{\lambda}{\text{NA}}$) 이하의 극미세 하프 피치(Half-Pitch) 패턴을 웨이퍼 상에 전사하기 위해 정교하게 안출된 공정 기법군이다. 193nm 불화아르곤 수중침전(ArFi) 노광으로 20nm 이하 라인을 묘화할 수 없게 되자, 노광을 분할하거나 자기정렬(Self-aligned) 기법을 도입하여 피치를 1/2, 1/4로 조각내는 패터닝 공정이 산업계의 필수 요소가 되었다.

주요 멀티 패터닝 구현 기법은 다음과 같다:
1. **LELE (Litho-Etch-Litho-Etch)**: 회로 패턴을 두 그룹으로 나누어 첫 번째 노광과 식각을 진행한 뒤, 웨이퍼를 재정렬하여 그 사이에 두 번째 노광과 식각을 실행하는 직접적 분할 방식. 그러나 두 노광 단계 간의 중첩 오차(Overlay Error, <2nm 제어 필요)를 제어하기가 지극히 어렵다.
2. **SADP (Self-Aligned Double Patterning)**: 노광으로 첫 희생 더미 패턴(Core Pattern)을 만든 후, 그 표면에 스페이서(Spacer) 유전체 박막을 원자층 증착([[ALD]]) 공정으로 균일하게 코팅한다. 이후 비등방성 건식 식각으로 측벽 스페이서만 남기고 더미 패턴을 제거함으로써, 노광 장비의 해상도보다 2배 조밀한 미세 라인 패턴을 자가정렬 방식으로 얻는다.
3. **SAQP (Self-Aligned Quadruple Patterning)**: SADP 공정을 연속 2회 적용하여 원래 노광 해상도 피치를 4배로 극단적으로 조각내는 공정. 10nm 이하 로직 및 DRAM 핀/라인 공정에 광범위하게 쓰였다.

멀티 패터닝은 [[EUV]] 도입 이전까지 반도체 미세화를 이끈 핵심 동력이었으나, 공정 단수(Step Count)가 급증하여 타이트한 제조 비용 상승과 수율 감소를 유발하는 한계가 명확했다. [[EUV|0.33 NA EUV]] 도입으로 SAQP 공정이 단일 노광으로 대체되었으나, 2nm 이하 공정에서 다시 0.33 NA EUV의 멀티 패터닝(EUV-SADP)이 필요해짐에 따라 이를 단일 노광으로 통합하기 위한 [[High-NA EUV]] 도입이 가속화되고 있다.

## 관계
- 노광 광원의 파장 한계를 공정 반복을 통해 보완한 미세화 핵심 기술이다.
- 공정 단수 증가와 비용을 줄이기 위해 단일 노광 솔루션인 [[EUV]] 및 [[High-NA EUV]]로 대체 및 진화한다.
- 차세대 물리 화학적 자가정렬 패턴화 기술인 [[DSA|자기조립 패터닝(DSA)]]과 경쟁 및 보완 관계를 형성한다.

## 출처
- [[SPIE Advanced Lithography]]
- [[Journal of Micro/Nanolithography]]
