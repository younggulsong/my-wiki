---
type: concept
title: GPU Memory Hierarchy
aliases: [GPU 메모리 계층, HBM, SRAM, 온칩 메모리, 메모리 대역폭]
domain: [ai]
tags: [GPU, 하드웨어, 최적화, 딥러닝시스템]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: []
relates_to: ["[[FlashAttention]]", "[[Tiling]]", "[[Online Softmax]]", "[[KV Cache]]", "[[Selective SSM]]"]
sources: []
---
# GPU Memory Hierarchy

> GPU의 연산장치(Tensor Cores)와 물리적 메모리를 접근 속도, 대역폭(Bandwidth), 및 용량에 따라 Register, L1/SRAM, L2, HBM 등 물리적 계층 구조로 모델링하여 알골리즘의 병목을 분석하는 성능 모델.

## 1. 현대 GPU의 메모리 계층 스펙 비교 (Nvidia H100 기준)

딥러닝 연산의 실제 실행 속도는 단순히 이론적 연산 성능(FLOPs)에 의해 결정되지 않고, 연산 유닛에 데이터를 얼마나 빠르게 공급할 수 있느냐에 달려 있다.

| 메모리 계층 (Level)                           | 용량 (Capacity) | 대역폭 (Bandwidth) | 접근 지연시간 (Latency)     | 물리적 위치                      |
| :--------------------------------------- | :------------ | :-------------- | :-------------------- | :-------------------------- |
| **Register (레지스터)**                      | SM당 ~256 KB   | ~33 TB/s        | ~1 clock cycle        | SM 온칩 (Tensor Core 직결)      |
| **L1 Data Cache / Shared Memory (SRAM)** | SM당 ~228 KB   | ~12~19 TB/s     | ~19~32 clock cycles   | SM 온칩                       |
| **L2 Cache**                             | 전체 ~50 MB     | ~12 TB/s        | ~200 clock cycles     | GPU 칩 내부 온칩                 |
| **High Bandwidth Memory (HBM3)**         | ~80 GB        | ~3.35 TB/s      | ~600~800 clock cycles | GPU 패키지 오프칩 (Interposer 연결) |

위 표에서 보듯, **HBM(오프칩)과 SRAM(온칩) 간의 대역폭 차이는 4~5배 이상, 지연 시간 차이는 20배 이상**에 달한다. 따라서 HBM에 데이터를 읽고 쓰는 횟수(IO Operations)를 줄이는 것이 현대 딥러닝 최적화의 최우선 과제다.

## 2. Roofline 모델과 연산 강도 (Arithmetic Intensity)

알고리즘이 GPU 메모리 계층에서 어떤 병목에 직면했는지 분석하기 위해 **Arithmetic Intensity(연산 강도)** 개념을 사용한다:

$$\text{Arithmetic Intensity} = \frac{\text{Total Floating Point Operations (FLOPs)}}{\text{Total Memory Access Bytes (Bytes)}}$$

- **Compute-Bound (연산 병목)**: 연산 강도가 높아 GPU의 연산 유닛(Tensor Core)이 100% 가동되는 상태 (예: 큰 대형 행렬 곱셈 $GEMM$).
- **Memory-Bound (메모리 병목)**: 연산 강도가 낮아 연산 유닛은 놀고 있고 HBM 메모리 대역폭 제한으로 인해 기다리는 상태 (예: Element-wise 연산, Softmax, LayerNorm, 배치 사이즈가 작은 자기회귀 디코딩).

## 3. IO 인식 알고리즘과 소프트웨어 최적화

GPU Memory Hierarchy의 한계를 극복하기 위해 최신 AI 아키텍처는 **IO-Awareness(입출력 인식)** 기법을 적극 도입한다:

1. **[[Tiling]] (타일링)**: 전체 큰 텐서를 HBM에서 한 번에 읽지 않고, 온칩 SRAM 크기(예: 128x128 블록)에 맞게 타일 단위로 쪼개어 올려놓고 복수의 연산을 연속 수행한다.
2. **[[FlashAttention]]**: 기존 Attention 연산이 $N \times N$ 중간 결과 행렬을 HBM에 쓰고 다시 읽던 $O(N^2)$ IO 병목을, SRAM 타일링과 [[Online Softmax]] 재계산 기법을 통해 HBM 접근을 $O(N)$으로 줄인 혁신적 구현이다.
3. **[[KV Cache]] 최적화**: LLM 생성 추론 시 HBM 대역폭 병목을 줄이기 위해 Multi-Query Attention(MQA), Grouped-Query Attention(GQA), PagedAttention, 및 FP8/INT4 양자화를 적용한다.

## 관계
- [[FlashAttention]]의 설계 이념이 바로 GPU Memory Hierarchy의 HBM-SRAM 대역폭 격차를 극복하는 것이다.
- [[Tiling]]과 [[Online Softmax]]는 메모리 계층 한계를 수학적/구조적으로 우회하기 위한 필수 빌딩 블록이다.
- [[Selective SSM]] (Mamba)의 Fused Kernel 알고리즘 역시 intermediate states를 SRAM 내부에서 스캔 처리함으로써 메모리 대역폭 병목을 해결한다.

## 출처
- Dao et al. (2022) "FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness".
- Williams et al. (2009) "Roofline: An Insightful Visual Performance Model for Multicore Architectures".
