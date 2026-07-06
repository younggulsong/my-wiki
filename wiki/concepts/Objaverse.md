---
type: concept
title: Objaverse
aliases: [오브자버스, Objaverse 데이터셋]
domain: [ai, dataset]
tags: [데이터셋, 3D생성, 멀티모달, 에셋]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# Objaverse

> 앨런 인공지능 연구소(Allen Institute for AI, AI2)가 3D 생성형 AI 모델 훈련을 위해 수집하여 개방한 80만 개 이상의 고품질 3D 메쉬 및 그래픽 에셋 오브젝트 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 2D 이미지 생성의 차원을 넘어, 텍스트나 2D 사진 입력을 받아 완전한 3D 입체 그래픽 데이터(Mesh, Texture, Materials)를 자동 복원하고 생성하는 **3D 생성형 파운데이션 모델(Shap-E, Point-E 등)의 3D 공간 지각 학습**을 지원하는 것입니다.
* **역사적 배경**: AI2 연구진이 3D 컴퓨터 비전 및 그래픽스 연구를 가속화하기 위해 2022년 말 최초 릴리즈하였습니다.
* **배포 라이선스**: 수집된 3D 오브젝트 소스의 출처 사이트(주로 Sketchfab)의 개별 크리에이티브 커먼즈 라이선스(CC-BY, CC-BY-NC 등) 배포 규격을 그대로 상속합니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 총 824,000개 이상의 정렬된 3D 가상 오브젝트. 동물, 가구, 빌딩, 차량, 무기 등 수만 개 카테고리를 포괄합니다.
* **물리적 데이터 포맷**: 산업 표준 3D 포맷인 **glTF (GL Transmission Format)** 파일 및 바이너리 `.glb` 포맷으로 제공됩니다. glTF 포맷은 3D 공간의 폴리곤 버텍스(Vertices, 정점), 페이스(Faces, 면), 애니메이션 리깅(Rigging) 및 물리적 재질 텍스처(Materials/Textures) 정보를 JSON 계층 텍스트 형태로 구조화해 저장합니다.
* **메타데이터 속성**: 개별 3D 객체에는 태그 정보, 명칭, Sketchfab 내 상세 텍스트 설명, 작성자 정보가 바인딩됩니다.

### 3. 데이터 예시 (Data Example Snippet)
Objaverse glTF 파일 구조 내의 노드, 버텍스 버퍼, 재질 텍스처 정보의 JSON 논리 명세 스니펫 예시입니다:

```json
{
  "asset": {
    "version": "2.0",
    "generator": "Objaverse-3D-Exporter"
  },
  "scenes": [{"nodes": [0]}],
  "nodes": [
    {
      "mesh": 0,
      "name": "antique_wooden_chair",
      "translation": [0.0, 0.0, 0.5]
    }
  ],
  "meshes": [
    {
      "primitives": [
        {
          "attributes": {
            "POSITION": 0,
            "NORMAL": 1,
            "TEXCOORD_0": 2
          },
          "indices": 3,
          "material": 0
        }
      ]
    }
  ],
  "materials": [
    {
      "name": "wood_texture_material",
      "pbrMetallicRoughness": {
        "baseColorFactor": [0.8, 0.5, 0.3, 1.0],
        "metallicFactor": 0.0,
        "roughnessFactor": 0.8
      }
    }
  ]
}
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **기하학적 토폴로지(Topology) 불일치**: 오픈 플랫폼에서 비전문가가 업로드한 다양한 3D 모델을 규격 필터 없이 긁어왔기 때문에 폴리곤 면이 뒤집혀 있거나(flipped normals), 메시가 깨져 틈새가 뚫려 있거나(non-manifold geometry), 텍스처 좌표 매핑(UV Mapping)이 어긋나 있는 심각한 3D 기하학 에러가 섞여 있어, 훈련 전 고난도 지오메트리 렌더링 필터 처리가 요구됩니다.
* **카테고리 불균형**: 범용 사물 3D 에셋 대비 공상과학(Sci-Fi) 캐릭터, 게임용 검, 가상 괴물 등 특정 장르 3D 에셋 비중이 비정상적으로 높아, 실생활 물리 환경의 물체 3D 복원 학습 시 분포 오차가 나타납니다.

## 관계
- 3D 표현을 처리하는 디퓨전 트랜스포머 모델([[Diffusion Model]]) 및 가상 물리 엔진에서 행동하는 [[World Model]] 구축 시, 공간 인지 기초 자료로 수집 및 결합됩니다.
- 2D 생성의 [[LAION-5B]] 개념을 3D 벡터 공간 영역으로 투사하여 스케일업한 이정표입니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
