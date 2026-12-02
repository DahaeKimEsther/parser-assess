# TODO

작업을 시작하기 전에 읽는다. 작성과 갱신은 요청할 때만 한다. (공개 저장소이므로 개인 경로/이메일/사내 문서 내용은 적지 않는다.)

## 참고 세션

최신 세션이 위. 작성 규칙은 CLAUDE.md의 "TODO.md 작성 규칙" 참고.

- `0a63f638-04a0-4da3-a101-4d6410d39f57`: LiteParse를 ParseBench-2 layout에서 `layoutdet`으로 평가하고 결과를 `docs/parsebench-2-experiment2-liteparse-layoutdet.md`에 정리함.
- `8d75de71-031f-439e-a007-40e27a194e84`: TODO.md 작성 규칙을 짧게 유지하는 방향으로 고치고 TODO.md를 줄임.

## 현재 상태

- 남은 기능은 PDF 복잡도(`complexity.py`), LiteParse 엔진(`_liteparse.py`), `parser-assess complexity <PDF|폴더>`다. `uv sync --extra liteparse` 설치 후 24 passed(실측).
- **실제 문서로는 검증하지 않았다.** 확인한 PDF는 최소 PDF와 합성 PDF뿐이다.
- 평가 방식: ParseBench-2 문서를 우리 복잡도 점수로 쉬운 순서대로 정렬해 LiteParse 공식 점수와 함께 본다. 공식 파이프라인과 채점기를 그대로 쓴다(자체 채점기 없음).
- ParseBench-2는 layout 서브셋(535페이지)만 `data/parsebench-2/`에 받았고 LiteParse를 `layoutdet`으로 평가했다. 받는 법은 `docs/parsebench-2.md`, 결과는 `docs/parsebench-2-experiment2-liteparse-layoutdet.md`에 있다.

## 다음 목표

LiteParse가 **어떤 구조 요소까지 쓸 만한지**, 쉬운 문서부터 어려운 문서 순서로 확인한다.

- [ ] **T0(최우선)**: ParseBench-2 데이터를 직접 살펴본다
- [ ] 실행 시간이 빠른 파서 중에 파서 결정기(어떤 파서를 쓸지) 또는 단독 파서로 쓸 만한 것이 있는지 찾아본다
- [ ] T1: `docs/parsebench-2-experiment2-liteparse-layoutdet.md`의 `layoutdet` 결과로 어떤 구성요소까지 쓸 만한지 정리한다
- [ ] T2: `src/parser_assess/cli.py`에 점수 결합 하위 명령 추가. 복잡도 점수 오름차순 정렬, 공식 점수 결합, 결과 폴더가 없거나 형식을 모르면 종료 코드 2, 점수 없는 문서 수 표시
- [ ] T3: `tests/test_assess_cli.py`
- [ ] T5(낮은 우선순위): 결과로 복잡도 점수식 보정(`complexity.py` 상단의 가중치/임계값)
- [ ] 실제 PDF로 `parser-assess complexity`를 돌려 이름 변경 전(`618f748` 이전 커밋)과 같은 표가 나오는지 비교

## 알아둘 사실

- OCR은 꺼져 있다(`ocr_enabled=False`). 스캔 PDF는 본문이 비고 출력에 `empty: true`가 붙는다.
- LiteParse는 글자가 아주 적은 페이지를 `sparse-text`로 보고 `needs_ocr=True`를 준다. 그래서 짧은 정상 페이지(목록, 표, 한국어)도 스캔으로 집계되어 complex가 나온다(합성 샘플에서 관찰).
- 복잡도 점수식(스캔 0.40, 다단 0.25, 표 0.20, 그림 0.15)과 등급 임계값(0.15, 0.40)은 **잠정값**이다.
- 계획 파일이 `.claude/.claude/plans/`에 생긴 적이 있다. 세션 중 작업 폴더가 `.claude`로 바뀌면 상대 경로인 `plansDirectory`(`.claude/plans`)가 그 폴더 기준으로 풀린 것으로 보인다(미검증). 작업 중 `.claude` 안으로 `cd`하지 말고 절대 경로를 쓴다.
- LiteParse 예외: 없는 파일은 `FileNotFoundError`, 깨진 PDF는 `liteparse.types.ParseError`, PDF가 아닌 파일은 예외 없이 빈 결과가 나온다.
- ParseBench-2와 parse-bench 실행에 관한 확인된 사실(받는 법, 옵션 주의, 구조, 공식 파이프라인 동작)은 `docs/parsebench-2.md`에 있다.

## 열린 질문

- `text_items`의 줄·단어 판정을 어떻게 할 것인가(`docs/parsebench-2-experiment2-liteparse-layoutdet.md`의 쟁점)
- v2에 한국어 문서가 있는가(독일어, 일본어, 중국어 파일 이름은 보이나 한국어는 확인하지 못했다)
- 한 페이지짜리 문서에서 sparse-text 오탐이 복잡도 정렬을 왜곡하는가
- 사내 문서가 PDF 위주인가, hwp/Word도 섞여 있는가(LiteParse는 hwp 미지원)
- 검색에 표/헤딩 구조가 얼마나 중요한가, 즉 "쓸 만함"의 기준을 무엇으로 볼 것인가

## 이후 단계

- [ ] 평가 대상 파서 추가(LiteParse 외). 한국어 OCR 동작 확인이 필요하다
- 라우터 연결, OKF writer, 청킹·임베딩·검색은 하지 않기로 했다(`docs/decisions.md` 참고).
