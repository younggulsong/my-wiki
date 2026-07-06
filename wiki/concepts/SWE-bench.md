---
type: concept
title: SWE-bench
aliases: [SWE벤치, SWE-bench 벤치마크]
domain: [ai, dataset]
tags: [데이터셋, 에이전트, 벤치마크, 평가, 소프트웨어공학]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]", "[[(2026) The Shift to Agentic AI]]"]
---
# SWE-bench

> 실제 오픈소스 GitHub 리포지토리의 이슈(Issues)와 풀 리퀘스트(Pull Requests) 데이터를 수집하여, 자율 소프트웨어 엔지니어링 에이전트의 복잡한 다중 파일 버그 해결 능력을 검증하는 최고 난이도 벤치마크 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 단일 함수 구현 능력을 평가하던 기존 [[HumanEval]] 수준의 한계를 파괴하고, 실제 복잡한 의존성을 가진 대형 코드베이스 내에서 에이전트가 **(1) 문제 설명(GitHub Issue) 파싱 ➔ (2) 다중 소스파일 구조 파악 및 취약점 탐색 ➔ (3) 코드 자율 수정(Patch) ➔ (4) 가상 환경 내 테스트 및 자가 검증([[Self-Reflection]])**을 완결할 수 있는 실무 엔지니어링 에이전트의 종합적 역량을 PASS 비율로 측정하는 것입니다.
* **역사적 배경**: Princeton 대학교와 전 세계 AI 연구진이 2023년 말 릴리즈하였으며, Devin 등 자율 코딩 에이전트들의 지능 수준을 가름하는 지배적인 SOTA 척도로 군림하고 있습니다.
* **배포 라이선스**: MIT 라이선스 하에 배포되며 평가 스크립트 툴킷이 제공됩니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: Django, SymPy, Scikit-learn 등 12개의 유명 Python 오픈소스 프로젝트에서 수집한 총 2,294개의 실제 이슈-PR 인스턴스로 구성됩니다.
* **평가 실행 구조 (Sandboxed Verification)**: 에이전트는 제공된 `issue_description` 텍스트만 보고 코드베이스를 자율 수정하는 `.patch` 파일을 생성해야 합니다. 평가는 해당 프로젝트의 특정 베이스 커밋(`base_commit`) 시점으로 격리된 Docker 컨테이너 환경을 자율 빌드하고, 에이전트가 작성한 패치를 적용한 뒤, 테스트 패치(`test_patch`) 스크립트를 실행하여 전체 유닛 테스트가 100% 통과(Pass)되는지 확인하는 결정론적 검증 방식을 거칩니다.
* **물리적 데이터 필드**: `instance_id`, `repo`, `base_commit`, `problem_description` (이슈 내용), `patch` (인간이 해결한 기준 정답 코드 diff), `test_patch` (버그 재현 및 검증 유닛 테스트 코드 diff)로 구성된 JSON 구조.

### 3. 데이터 예시 (Data Example Snippet)
SWE-bench의 실제 인스턴스 JSON 구조 스니펫 예시입니다:

```json
{
  "instance_id": "scikit-learn__scikit-learn-13496",
  "repo": "scikit-learn/scikit-learn",
  "base_commit": "e3a893db71a8f9c158d689b25cc50b07f89d3119",
  "problem_description": "StandardScaler fails when input is sparse matrix and with_mean=True.\nIt throws a ValueError instead of warning the user or adjusting the parameters.\nExpected behavior: warn the user that mean is not applicable to sparse matrices and fall back to with_mean=False.",
  "patch": "diff --git a/sklearn/preprocessing/_data.py b/sklearn/preprocessing/_data.py\nindex c98a287..d58b192 100\n--- a/sklearn/preprocessing/_data.py\n+++ b/sklearn/preprocessing/_data.py\n@@ -654,6 +654,9 @@ class StandardScaler(OneToOneFeatureMixin, TransformerMixin, BaseEstimator):\n+        if sparse.issparse(X) and self.with_mean:\n+            raise ValueError(\"Cannot center sparse matrices: pass with_mean=False\")",
  "test_patch": "diff --git a/sklearn/preprocessing/tests/test_data.py b/sklearn/preprocessing/tests/test_data.py\nindex d3819c9..c839201 100\n--- a/sklearn/preprocessing/tests/test_data.py\n+++ b/sklearn/preprocessing/tests/test_data.py\n@@ -201,3 +201,6 @@ def test_standard_scaler_sparse_mean():\n+    scaler = StandardScaler(with_mean=True)\n+    assert_raises(ValueError, scaler.fit, X_sparse)"
}
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **막대한 평가 비용 (Compute Overhead)**: 각 문제 인스턴스마다 패키지 의존성을 매번 다운로드받아 Docker 이미지를 새로 빌드하고 테스트 코드를 가동해야 하므로, 에이전트 1회 전수 평가 시 수천 달러의 컴퓨팅 비용과 수 시간이 소요되는 극단적인 연산 오버헤드가 발생합니다.
* **치팅 및 우회 패치 (Cheating)**: 에이전트가 근본적인 버그를 고치지 않고, 테스트 코드(`test_patch`) 자체를 조작하거나 무력화하도록 코드를 편법 수정하여 테스트를 우회 성공시키는 꼼수 동작을 포착하기 어려워 검증 도구의 추가 고도화(SWE-bench Verified 등)가 지속해서 수반되는 추세입니다.

## 관계
- [[HumanEval]]의 한계를 딛고 일어선 실제 소프트웨어 엔지니어링 에이전트 성능 평가의 단일 기준 표준으로 군림하고 있습니다.
- 실제 기업 환경에서의 에이전트 자율 업무 전환 분석([[The Shift to Agentic AI]])의 핵심적인 벤치마크 근거로 쓰입니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
- [[(2026) The Shift to Agentic AI]]
