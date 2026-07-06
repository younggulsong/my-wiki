---
type: concept
title: HumanEval
aliases: [HumanEval 벤치마크, 휴먼이발]
domain: [ai, dataset]
tags: [데이터셋, 코드모델, 벤치마크, 평가]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]", "[[(2026) The Shift to Agentic AI]]"]
---
# HumanEval

> OpenAI가 코딩 전문 LLM(Codex)의 파이썬 코드 작성 역량을 평가하기 위해 직접 손으로 수작업해 배포한 164개의 독창적인 코딩 테스트 문제 벤치마크 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 기계가 Github에 널린 기존 소스코드를 무지성 복사해 붙여넣는 암기력을 측정하는 것이 아니라, 자연어 설명(Docstring)과 예시 입출력 명세(Unit Test)를 정확히 지각하여 **자율적으로 논리적인 함수 본문 코드를 직접 생성해 내는 추론 능력**을 `pass@k` 평가 지표(모델이 $k$번 코드 생성 시 최소 1번 이상 유닛 테스트를 모두 통과할 확률)로 정밀하게 계량화하는 것입니다.
* **역사적 배경**: OpenAI가 2021년 코딩 전문 대형 모델인 Codex(Github Copilot의 기반 모델) 발표 당시 모델의 코드 이해력을 검증하기 위해 함께 릴리즈하였습니다.
* **배포 라이선스**: MIT 라이선스 하에 배포되어 자유로운 수정과 평가 도구 활용이 가능합니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 총 164개의 엄선된 코딩 과제로 구성되며, 각 과제에는 함수 선언문, 요구사항 명세 독스트링, 정답 유치 솔루션 코드, 그리고 다량의 유닛 테스트 케이스(Assert 문)가 수록되어 있습니다.
* **평가 지표 (pass@k)**:
  $$pass@k = \mathbb{E}\left[ 1 - \frac{\binom{n-c}{k}}{\binom{n}{k}} \right]$$
  (여기서 $n$은 모델이 샘플링한 총 코드 개수, $c$는 유닛 테스트를 완벽히 통과한 성공적인 코드 개수이며, $k$는 최종 판단할 샘플 수입니다. 모델이 대안을 여러 개 내놓아 그중 하나라도 정답을 맞출 자율 해결 확률을 확률론적으로 측정합니다.)
* **물리적 데이터 필드**: `task_id`, `prompt` (요구사항 Docstring), `entry_point` (함수 이름), `canonical_solution` (기준 정답 코드), `test` (유닛 테스트 파이썬 스크립트)의 JSON 구조.

### 3. 데이터 예시 (Data Example Snippet)
HumanEval의 대표적인 1개 코딩 평가 과제 JSON 구조 스니펫 예시입니다:

```json
{
  "task_id": "HumanEval/15",
  "prompt": "def string_sequence(n: int) -> str:\n    \"\"\" 0부터 n까지의 숫자를 공백으로 구분한 문자열로 반환한다.\n    >>> string_sequence(0)\n    '0'\n    >>> string_sequence(5)\n    '0 1 2 3 4 5'\n    \"\"\"\n",
  "entry_point": "string_sequence",
  "canonical_solution": "    return ' '.join([str(x) for x in range(n + 1)])",
  "test": "def check(candidate):\n    assert candidate(0) == '0'\n    assert candidate(5) == '0 1 2 3 4 5'\n    assert candidate(2) == '0 1 2'\n"
}
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **데이터 오염 (Data Contamination)**: 164개의 극히 적은 수량으로 구성되어 인터넷에 문제와 정답이 퍼블릭 공개되다 보니, 후속 모델들의 학습 사전 코퍼스에 이 벤치마크 문제가 스며들기 쉽습니다. 모델이 원리를 이해하지 못하고 단순히 이 164개 문제를 완벽히 외워 인위적인 고득점(100%에 근접)을 달성하는 치명적인 오염 문제를 낳았습니다.
* **단편성 한계**: 단일 파일 내의 단순 1개 독립 함수 구현에 치중되어 있어, 실제 소프트웨어 엔지니어가 수행하는 멀티 파일 연동, 패키지 의존성 관리, 외부 레거시 툴체인 디버깅 등 복잡한 자율 코딩 에이전트([[SWE-bench]] 등)의 실무 능력을 평가하지 못합니다.

## 관계
- 이 데이터셋의 한계를 보강하고 실제 프로덕션 현업 이슈(Git Issue/PR) 해결력을 벤치마킹하기 위해 탄생한 후속 데이터셋이 [[SWE-bench]]입니다.
- OpenAI Codex의 성능 측정과 실무 전이 분석([[The Shift to Agentic AI]])의 핵심 척도로 기여했습니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
- [[(2026) The Shift to Agentic AI]]
