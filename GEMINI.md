# GEMINI.md

이 저장소는 **LLM이 작성·유지하는 개인 지식 위키**다.

구조·규칙·워크플로의 단일 진실 소스는 **[`WIKI_GUIDE.md`](./WIKI_GUIDE.md)**다. 이 위키에서 작업하기 전에 반드시 `WIKI_GUIDE.md`를 읽고 그대로 따른다.

- 지식 자체는 `wiki/`에만 쓴다. `raw/`(원본 소스)는 읽기만 하고 수정하지 않는다.
- 핵심 규칙: 원자적(Evergreen) 개념 노트 + 자기충족적 산문, 영어 표제어(분야 표준), dedup, 매 ingest마다 `wiki/index.md`·`wiki/log.md` 갱신.
- 도구 차이: PDF는 텍스트 추출(`pdftotext` 등) 후 ingest. 자세한 내용은 `WIKI_GUIDE.md` §11.
- 설계 배경: `docs/`.
