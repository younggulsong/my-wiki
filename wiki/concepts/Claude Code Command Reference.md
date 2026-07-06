---
type: concept
title: Claude Code Command Reference
aliases: [Claude Code 명령어 목록, 슬래시 명령어 치트시트]
domain: [ai]
tags: [Claude Code, 레퍼런스, CLI]
origin: commissioned
created: 2026-07-04
updated: 2026-07-04
builds_on: ["[[Slash Command]]", "[[Claude Code]]"]
relates_to: ["[[CLAUDE.md]]", "[[Hook (Claude Code)]]", "[[Permission Mode (Claude Code)]]", "[[Plugin (Claude Code)]]", "[[Checkpoint (Claude Code)]]", "[[Auto-Compact (Claude Code)]]", "[[Subagent (Claude Code)]]", "[[Effort (Claude)]]", "[[Claude Pricing]]", "[[Model Context Protocol (MCP)]]"]
sources: []
---
# Claude Code Command Reference

> Claude Code가 제공하는 내장 [[Slash Command]] 중 실무에서 자주 쓰는 것들을 범주별로 추려 정리한 실용 참조표.

Claude Code는 150개가 넘는 내장 명령어를 제공하지만, 실제로 자주 손이 가는 것은 이 중 일부다. 명령어 가용성은 플랫폼·요금제·버전에 따라 달라지고 계속 추가·개편되므로 — 공식 문서 스스로도 "세션에서 `/`를 입력해 지금 쓸 수 있는 전체 목록을 확인하라"고 안내한다 — 이 노트는 완전한 목록이 아니라 자주 쓰이는 것들의 스냅숏이다. `<필수인자>`는 반드시 넣어야 하는 인자, `[선택인자]`는 생략 가능한 인자를 뜻한다.

## 세션·컨텍스트 관리
| 명령어                           | 용도                                                              |
| ----------------------------- | --------------------------------------------------------------- |
| `/clear [이름]`                 | 새 대화 시작(이전 대화는 나중에 `/resume`으로 접근 가능)                           |
| `/resume [세션]`                | 이전 세션을 ID·이름으로 재개하거나 선택 목록을 연다                                  |
| `/rewind`                     | 체크포인트로 되감거나 특정 시점부터 대화를 요약 — [[Checkpoint (Claude Code)]]       |
| `/compact [지시]`               | 대화 이력을 요약해 컨텍스트를 확보 — [[Auto-Compact (Claude Code)]]            |
| `/context [all]`              | 현재 컨텍스트 사용량을 색상 그리드로 시각화                                        |
| `/add-dir <경로>`               | 세션에 파일 접근용 작업 디렉터리를 추가                                          |
| `/cd <경로>`                    | 프롬프트 캐시를 유지한 채 세션 작업 디렉터리를 이동                                   |
| `/branch [이름]` · `/fork <지시>` | 현재 시점에서 대화를 분기하거나 백그라운드 서브에이전트로 포크 — [[Subagent (Claude Code)]] |

## 모델·추론·설정
| 명령어 | 용도 |
|---|---|
| `/model [모델명]` | 모델을 전환하고 기본값으로 저장 — [[Claude]] |
| `/effort [level\|auto]` | 추론 강도(`low`~`max`)를 설정 — [[Effort (Claude)]] |
| `/config [key=value]` | 설정 화면을 열거나 특정 설정값을 바로 지정 |
| `/output-style` | 응답의 출력 스타일을 설정 |
| `/permissions` | 허용/거부/질문 권한 규칙을 관리 — [[Permission Mode (Claude Code)]] |

## 코드 워크플로·리뷰
| 명령어 | 용도 |
|---|---|
| `/plan [설명]` | Plan 모드로 바로 진입해 읽기 전용 탐색·분석부터 시작 |
| `/code-review [effort] [--fix] [--comment]` | 현재 diff를 버그·재사용·효율성 관점에서 검토 |
| `/security-review` | 보류 중인 변경분의 보안 취약점을 분석 |
| `/review [PR]` | GitHub 풀 리퀘스트를 리뷰(인자 없으면 열린 PR 목록 표시) |
| `/diff` | 커밋되지 않은 변경분과 턴별 diff를 인터랙티브하게 확인 |
| `/run` · `/verify` | 앱을 직접 실행해 변화를 눈으로 확인·검증(테스트만으로 판단하지 않기 위함) |

## 프로젝트 설정·메모리
| 명령어 | 용도 |
|---|---|
| `/init` | 저장소를 스캔해 `CLAUDE.md` 초안을 생성 — [[CLAUDE.md]] |
| `/memory` | CLAUDE.md를 편집하거나 자동 메모리를 토글·조회 — [[CLAUDE.md]] |
| `/hooks` | 등록된 훅 설정을 확인 — [[Hook (Claude Code)]] |

## 멀티 에이전트·플러그인·MCP
| 명령어 | 용도 |
|---|---|
| `/agents` | 서브에이전트 목록·설정을 관리 — [[Subagent (Claude Code)]] |
| `/plugin [subcommand]` | 플러그인을 설치·활성화·관리 — [[Plugin (Claude Code)]] |
| `/mcp [reconnect\|enable\|disable]` | MCP 서버 연결과 인증을 관리 — [[Model Context Protocol (MCP)]] |

## 진단·계정·데이터
| 명령어 | 용도 |
|---|---|
| `/doctor` | 설치·설정 상태를 진단 |
| `/usage`(별칭 `/cost`) | 세션 비용과 요금제 사용량을 확인 — [[Claude Pricing]] |
| `/login` · `/logout` | Anthropic 계정 인증/해제 |
| `/export [파일명]` | 대화를 텍스트로 내보내기 |
| `/help` | 사용 가능한 명령어 도움말(가장 정확한 실시간 목록은 `/`만 입력해 확인) |

## 관계
- [[Slash Command]]라는 일반 인터페이스 패턴을 Claude Code가 구체적으로 구현한 목록이다.
- [[Claude Code]]의 확장 메커니즘(훅·권한·플러그인·서브에이전트·메모리)마다 대응하는 진입점 명령어가 있다.

## 출처
- Anthropic Claude Code Commands 문서 (code.claude.com/docs/en/commands, 2026-07 기준). 문서 자체가 "세션 내 `/` 자동완성이 가장 정확하다"고 명시하므로, 이 표는 스냅숏으로 취급한다.
