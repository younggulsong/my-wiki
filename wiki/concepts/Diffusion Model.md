---
type: concept
title: Diffusion Model
aliases: [확산 모델, DDPM, 디퓨전 모델]
domain: [ai]
tags: [생성모델, 이미지생성, 확률모델]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Self-Supervised Learning]]", "[[Transformer]]"]
relates_to: ["[[Vision Transformer]]", "[[Embedding]]"]
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# Diffusion Model

> 데이터에 가우시안 노이즈를 점진적으로 추가(정방향)한 뒤, 신경망으로 역방향 복원을 학습해 순수 노이즈에서 고품질 샘플을 생성하는 확률적 생성 모델 (Ho et al., 2020).

Diffusion Model은 두 프로세스의 대칭 구조로 작동한다. **정방향 확산(forward diffusion)**: 원본 샘플 $x_0$에 $T$스텝에 걸쳐 노이즈를 누적 추가해 순수 가우시안 노이즈 $x_T$로 만든다. 각 스텝의 전이는:

$$q(x_t \mid x_{t-1}) = \mathcal{N}\!\left(\sqrt{1-\beta_t}\, x_{t-1},\, \beta_t \mathbf{I}\right)$$

여기서 $\beta_t$는 스텝별 노이즈 분산이다. **역방향 복원(reverse denoising)**: 노이즈 예측 네트워크 $\epsilon_\theta(x_t, t)$를 학습해 매 스텝 노이즈를 제거한다:

$$x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\!\left(x_t - \frac{\beta_t}{\sqrt{1-\alpha_t}}\epsilon_\theta(x_t, t)\right) + \sigma_t z, \quad z \sim \mathcal{N}(0, \mathbf{I})$$

GAN이 적대적 학습의 불안정성을 가지고 VAE가 잠재 공간 표현 품질에 한계가 있는 것과 달리, Diffusion Model은 학습이 안정적이고 생성 다양성이 뛰어나다. 단점은 $T$번의 역방향 스텝을 순차 실행해야 해서 **추론 속도가 느리다**는 것이다.

Stable Diffusion, DALL-E, Imagen 등 현재 최고 수준의 이미지·비디오 생성 모델이 모두 Diffusion 계열이다. **DiT(Diffusion Transformer)**는 기존 U-Net 백본을 [[Vision Transformer]]로 교체해 확장성을 크게 높인 변형으로, OpenAI Sora 같은 비디오 생성 모델의 기반이 된다.

## 관계
- [[Vision Transformer]](ViT)를 백본으로 쓰는 **DiT**로 확장되어 생성 품질과 확장성을 동시에 향상했다.
- [[Embedding]] 공간에서 노이즈 제거를 학습한다는 점에서 표현 학습과 깊이 연결된다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
- Ho et al. (2020) "Denoising Diffusion Probabilistic Models" — DDPM 원 논문.
