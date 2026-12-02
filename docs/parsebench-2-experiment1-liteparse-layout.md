# 실험 1: LiteParse로 ParseBench-2 layout 평가
> 기준 지표는 이후 `layoutdet`으로 바뀌었다. `decisions.md`와 `parsebench-2-experiment2-liteparse-layoutdet.md`를 본다.

ParseBench-2의 데이터셋 사실과 실행 방법은 `docs/parsebench-2.md`에 있다. 이 문서는 한 번 돌린 결과만 적는다.

## 조건

| 항목 | 값 |
|---|---|
| 파서 | LiteParse 2.19.0(`lit`), OCR 꺼짐 |
| 파이프라인 | `liteparse_markdown`, parse-bench 2.1.3 |
| 데이터 | ParseBench-2 `layout` 서브셋 535페이지(받은 시점 최신 v2.09, 받은 리비전은 기록하지 않았다) |
| 실행 시각 | 2026-11-25, 추론 14:44쯤 → 채점 완료 14:46(약 2분, `--force=True` 재실행) |
| 명령 | `PYTHONUTF8=1` 포함, `docs/parsebench-2.md`의 "`--group`으로 서브셋 하나만 돌리는 방법" |
| 결과 위치 | `data/parsebench-2/output/parsebench-2/layout/liteparse_markdown/` (git 제외) |

첫 실행(13:33쯤)은 `PYTHONUTF8`이 없어서 221페이지가 실패했고 점수 0.2732가 나왔다. 이 값은 버렸다.

## 결과

**`layout_grounding_pass_rate` = 0.4809.** 531페이지 성공, 4페이지 실패(점수 0으로 계산). 성공한 531페이지만의 평균은 0.4846, 중앙값 0.4986, 점수 0인 문서는 33개다.

- **결과 폴더**: `layout/liteparse_markdown/`에 `_summary.json`, `_errors.json`, `_metadata.json`, `_next_score.json`, `_evaluation_report.{json,md,html}`, `_evaluation_report_detailed.html`, `_evaluation_results.csv`(문서당 1행), `layout/<이름>.raw.json`, `layout/<이름>.result.json`이 생긴다. `_evaluation_rule_results.csv`는 0바이트로 비어 있다. 전체 점수는 `output/parsebench-2/_score/liteparse_markdown/_next_score.json`.
- **문서 id 키**: `layout/<파일이름>`(서브셋/파일이름, 확장자 없음). jsonl의 `id`, `_evaluation_results.csv`의 `example_id`·`test_id`와 같다. `tags`도 이 csv에 있어 난이도별 집계가 바로 된다.
- **요소 단위 결과**는 `_evaluation_report.json`의 `per_example_results[].metrics[].metadata.element_results`에 있다(요소마다 `gt_class`, `L`, `A`, `score`, `weight`, `why`). `confusion_matrix`는 null이다.
- **실패 4개는 경로 길이 때문이다**: 이름이 긴 `annotated__20250320-annual-report-2024-...-ESEF-format_p22/23/24/27` 4개가 `No such file or directory ...raw.json`으로 실패했다. 절대 경로가 263자로 Windows의 260자 한도를 넘는다(실측, 같은 폴더의 다른 문서는 이름이 최대 112자). 프로젝트를 더 짧은 경로에 두면 사라질 것으로 보인다(미검증).[^1]

난이도 태그별 평균(문서 수): `easy` 0.502(229), `medium` 0.411(167), `hard` 0.356(49). 쉬운 순서대로 점수가 내려가서 태그가 난이도를 잘 반영한다. 그 밖의 태그는 `handwritting` 0.000(6), `ocr` 0.261(3), `default` 0.228(26), `v1.0` 0.802(19)다.

출처별 평균: `tables_core` 0.802(19), `markdown_block_layout` 0.653(86), `doclaynet` 0.539(47), `annotated` 0.445(316), `layout_bad` 0.412(16), `text_core` 0.358(21), `charts_core` 0.228(26).

### 클래스별 점수

성공한 531페이지의 채점 대상 영역 16,388개. 가중 점수는 벌점(정답에 없는 예측)을 뺀 값이라 전체가 0.496이고, 공식 0.4809와 다르다. 위치 맞음은 요소 결과의 `L`(localization으로 보이나 정의는 확인하지 않았다)이 참인 비율이다.

| 클래스 | 요소 | 가중 점수 | 위치 맞음 | 주된 이유(개수) |
|---|---|---|---|---|
| Text | 9,467 | 0.552 | 0.594 | no_localization 3,842, pass 3,052, group 2,122 |
| Section | 2,762 | 0.414 | 0.523 | pass 1,347, no_localization 1,317 |
| Picture | 1,652 | 0.398 | 0.343 | no_localization 1,086, pass 566 |
| Page-header | 1,354 | 0.567 | 0.761 | group 899, no_localization 323, pass 99 |
| Page-footer | 644 | 0.552 | 0.651 | group 333, no_localization 225, pass 67 |
| Table | 236 | 0.330 | 0.394 | no_localization 100, pass 82, table_word_coverage 43 |
| Section-header | 193 | 0.479 | 0.731 | pass 126, no_localization 52 |
| Form | 16 | 0.767 | 0.812 | pass 13 |
| Formula | 24 | 0.323 | 0.542 | 표본이 적다 |
| Caption | 15 | 0.316 | 0.533 | 표본이 적다 |
| Footnote | 12 | 0.700 | 0.750 | 표본이 매우 적다 |
| Key-Value Region | 12 | 0.643 | 0.833 | 표본이 매우 적다 |
| Code | 1 | 1.000 | 1.000 | 표본 1개 |

## 해석할 때 조심할 것

- 점수는 영역을 얼마나 잘 찾았는지이고, "쓸 만한가"의 기준이 아니다. 클래스를 얼마나 잘 분류했는지도 아니다.
- **Page-header/footer가 0.55~0.57로 낮지 않다.** LiteParse는 이 클래스를 만들지 않는데도 그렇다. 이유 `group`(899, 333개)의 뜻을 모른다. 클래스가 달라도 위치와 글자만 맞으면 인정하는지, 요소 여러 개를 묶어 맞힌 것인지 `layout_grounding_score.py`를 읽어야 안다. 그래서 "LiteParse가 만들지 않는 클래스는 점수가 낮다"고 말할 근거가 아직 없다.
- `attr_ok`(속성 맞음)가 Picture와 Formula에서 0.000인 것은 이 두 클래스가 위치만 채점(`grade: box`)하기 때문으로 보인다(이름에서 짐작한 것).
- 4개 실패를 0점으로 센 값이 공식 점수다. 경로를 줄여 다시 돌리면 조금 오를 수 있다.

## `lit`으로 한 페이지 시험

`annotated__0000050863-25-000054_p7.pdf`(난이도 `medium`)를 `lit parse --format json --extract-blocks --no-links --no-ocr`로 돌렸다.

- 블록 14개: figure 12, heading 1, table 1. 정답 규칙은 487개인데 단어 365, 줄 71, **영역 51개**(Text 29, Picture 15, Section 6, Page-footer 1)다. 비교 대상은 영역 51개다.
- `paragraph` 블록이 없다. 본문 문장이 `table` 블록의 셀 하나에 합쳐졌다. 정답에서는 Text 영역 29개다.
- 좌표계는 정답과 같다. 제목 블록(`x=23.5, y=56.1, w=365, h=25`, 612×792)이 정답 Section(`0.039, 0.075, 0.594`를 환산한 값)과 일치한다.
- 한 페이지만 본 것이라 일반화하지 않는다. 전체 결과에서 Text 위치 맞음이 0.594인 것과 이어지는지는 확인하지 않았다.

## 아직 모르는 것

- `group`, `L`, `A`의 정확한 뜻과 클래스 불일치 처리(`layout_grounding_score.py`)
- 경로를 줄이면 실패 4개가 사라지는지
- 같은 페이지를 우리 라이브러리(`_liteparse.py`)로 돌린 출력과 공식 파이프라인의 `lit` 출력이 같은지

[^1]: Windows의 `MAX_PATH`(260자). 우리 저장소 경로(`...\parser-assess\data\parsebench-2\output\parsebench-2\layout\liteparse_markdown\layout\<이름>.raw.json`)가 접두부로 약 120자를 쓴다. `output_dir`을 짧은 경로로 주는 방법도 있으나 해 보지 않았다.
