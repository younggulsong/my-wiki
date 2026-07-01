# Art Wiki — 미학(Aesthetics) 섹션 설계

**날짜**: 2026-06-28  
**상태**: 승인됨

---

## 목표

Art — MOC의 첫 번째 실질적 콘텐츠로 미학(Aesthetics) 이론 섹션을 구축한다. 이론적 뼈대(미학 핵심 개념·역사 흐름) 위에 개인 감상·연결을 쌓는 혼합형 위키.

---

## 구조: 허브-스포크

`Aesthetics` 허브 노트 1개 + 핵심 범주 노트 4개, 총 5개.

| 파일명 | 역할 | 핵심 내용 |
|---|---|---|
| `Aesthetics.md` | 허브 | 미학의 정의 + 플라톤→칸트→현대 압축 흐름. 하위 개념들로 링크 발산 |
| `Mimesis.md` | 범주 | 모방론. 플라톤의 예술 비판 → 아리스토텔레스의 복권 |
| `Beauty.md` | 범주 | 미(美)란 무엇인가. 객관적 미 vs 주관적 미. 칸트의 무관심적 쾌 |
| `Sublime.md` | 범주 | 숭고(崇高). 미와의 차이. 버크·칸트의 숭고론. 압도감과 이성의 관계 |
| `Taste.md` | 범주 | 취미판단(Judgment of Taste). "이것은 아름답다"는 주장의 논리적 구조 |

### MOC 읽는 길 (역사 순)

```
Aesthetics → Mimesis → Beauty → Sublime → Taste
```

고대 모방론 → 미의 본질 → 숭고 → 칸트 취미판단 순서로 미학사의 핵심 흐름을 커버한다.

---

## 노트 본문 구성

WIKI_GUIDE §3.2 템플릿 + art 전용 `## 개인 메모` 섹션:

```
리드 정의 (blockquote)
본문 산문 1~3문단 (왜/어떻게, 역사적 맥락 포함)
## 관계
## 개인 메모   ← art 전용 추가 섹션
## 출처
```

### frontmatter 패턴

```yaml
type: concept
title: Beauty
aliases: [미, 미(美), 아름다움]
domain: [art]
tags: [미학, 칸트]
origin: background
builds_on: ["[[Aesthetics]]"]
relates_to: ["[[Sublime]]", "[[Taste]]"]
```

### 출처 처리

1차 소스(칸트 원전 등)가 아직 `raw/`에 없으므로, 초기 노트는 `origin: background`로 표기하고 `## 출처`에 인라인 참고문헌(저자·연도) 형식으로 기록. 나중에 소스 노트 생성 시 교체.

---

## 완료 기준

- [ ] 5개 개념 노트 생성 (`wiki/concepts/`)
- [ ] Art — MOC `읽는 길` 업데이트
- [ ] `wiki/index.md` — `개념 — Art` 섹션 추가
- [ ] `wiki/log.md` append
