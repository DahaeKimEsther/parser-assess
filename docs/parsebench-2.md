# ParseBench-2 메모

ParseBench-2를 받고 쓸 때 알아둘 것. 확인한 날짜는 2026-11-25이고, 실측과 추정을 구분해 적는다. 실험 결과는 이 문서가 아니라 `parsebench-2-experiment<번호>-*.md`에 따로 적는다.

- 실험 1: LiteParse, layout 535페이지(0.4809) → `parsebench-2-experiment1-liteparse-layout.md`
- 실험 2: 실험 1의 추론 결과를 `layoutdet`으로 재채점(현재 기준) → `parsebench-2-experiment2-liteparse-layoutdet.md`

## 주소

- GitHub: https://github.com/run-llama/ParseBench
- 데이터셋: https://huggingface.co/datasets/llamaindex/ParseBench-2 (Apache-2.0)
- 파서별 문서 단위 출력 모음: `llamaindex/ParseBench-2-results` (HuggingFace)

## 개요

- 4,317케이스(페이지 1장 = 1케이스), 원본 문서 2,645건, 서브셋 13개, 전체 9,215개 파일 약 1.575GB(실측).
- v1(`parsebench`)과 점수를 비교할 수 없다. v1 데이터와 폴더도 섞지 않는다.[^1]
- 데이터셋 버전과 `parse-bench` 버전을 고정해서 기록한다. 카드가 점수 비교 시 고정하라고 적었다. 확인 시점의 데이터셋 최신은 v2.09, `parse-bench`는 2.1.3.

| 차원 | 서브셋 (케이스 수, 용량) |
|---|---|
| Text | `text` (508, 203MB) |
| Formatting | `headings` (100, 16MB), `strikeout` (128, 37MB), `underline` (125, 32MB) |
| Tables | `tables` (500, 84MB), `complex_table_headers` (149, 17MB), `financial_tables` (319, 66MB), `insurance_filing_tables` (412, 69MB), `dense_tables` (373, 82MB) |
| Charts | `charts` (568, 167MB) |
| Layout | `layout` (535, 631MB) |
| Forms | `forms` (500, 77MB), `fillable_forms` (100, 23MB) |

용량은 서브셋 폴더와 `<서브셋>.jsonl`의 합이다. 이 밖에 `_audit/`(55개, 71MB)가 있고 평가에는 필요 없어 보인다.

## 받는 방법과 주의

```powershell
# 전체(9,215개 파일, 1.575GB). 3시간 이상 소요예상
parse-bench download --dataset parsebench-2

# 일부만(예: layout, 608MB, 2분 33초). parse-bench에는 서브셋만 받는 옵션이 없어서 huggingface_hub를 직접 쓴다.
python -I -c "from huggingface_hub import snapshot_download; snapshot_download(repo_id='llamaindex/ParseBench-2', repo_type='dataset', local_dir='data/parsebench-2/data_parsebench-2', allow_patterns=['layout/*', 'layout.jsonl'])"
```

- **`--test`는 v2에 없다.** `run`, `download` 모두 `The 'parsebench-2' dataset has no test subset` 오류로 바로 실패한다(실측).
- **`--group`은 데이터를 받는 범위를 정하지 않는다.** 실행(추론과 채점) 범위만 정한다. 데이터가 없으면 `run`이 `snapshot_download`를 필터 없이 불러 전체를 받는다(소스 확인).[^2]
- **`download`에도 `--group`이 없다.** 옵션은 `--data_dir`, `--force`, `--test`, `--dataset`뿐이다.
- **일부만 받으려면 `huggingface_hub`를 직접 쓴다.** layout만 받았을 때 1,071개 파일 608MB가 2분 33초 걸렸다(실측).
- **받는 폴더 이름은 `data_parsebench-2`다.** `parse-bench`가 기본으로 찾는 이름이다. `data/` 아래에 두면 git에서 제외된다.
- **일부만 받은 폴더는 `run`이 "준비 안 됨"으로 볼 수 있다.** 13개 서브셋 폴더 모두에 `*.test.json`이 있어야 준비된 것으로 본다(소스 확인). 부분 다운로드 뒤 `run`이 나머지를 받으려 하는지는 아직 돌려 보지 않았다(미검증).[^3]
- 폴더 구조: `<서브셋>/<이름>.pdf|.jpg`, `<이름>.test.json`(정답과 채점 규칙), `<서브셋>.jsonl`(페이지당 1행).

## layout 서브셋 (받아 둠)

- 535페이지(PDF 514, JPG 21). 위치는 `data/parsebench-2/data_parsebench-2/layout/`와 `layout.jsonl`.
- `test_rules`의 규칙은 `granularity`로 셋으로 나뉜다: 영역(`None`/`region`) 28,617개, 줄(`line`) 70,070개, 단어(`word`) 285,786개. **채점 단위는 영역**이고, 줄과 단어는 단어 박스와 줄 순서(하이픈 이음)를 맞추는 보조 정보다(소스 확인).
- 영역은 페이지당 최소 1, 중앙값 47, 최대 256개다.
- 영역의 클래스별 개수: Text 20,125, Section 2,797, Picture 2,460, Page-header 1,358, 분류 없음 668, Page-footer 648, Table 237, Section-header 193, 그 밖의 클래스는 모두 40개 이하(Checkbox-Selected 37, Formula 24, Form 16, Caption 15, Checkbox-Unselected 14, Footnote 12, Key-Value Region 12, Code 1).
- 영역 중 11,283개는 `grade`가 `none`이거나 `ignore`/`optional`이라 채점하지 않고, 788개는 `grade: box`라 위치만 본다.
- 난이도 태그(`tags`): `easy` 229, `medium` 169, `hard` 51 외 소수(`handwritting`, `multicolumn`, `ocr` 등). 문서별 난이도 필드가 있다.
- jsonl 한 줄: `id`, `subset`, `dimension`, `document`, `expected_markdown`(null), `test_rules`, `metadata`, `tags`. `test_rules`와 `metadata`는 JSON 문자열이라 한 번 더 파싱해야 한다.
- 정답 요소: `bbox`(0~1로 정규화한 `[x, y, w, h]`), `canonical_class`, `source_label`, `ro_index`(읽기 순서), `content.text`, `attributes`.
- `.test.json`에는 `expected_markdown`이 문자열로 있다. jsonl에서는 null이다. 첫 페이지만 확인했고 535개 전부인지는 모른다.

## 공식 `liteparse_markdown` 파이프라인 (소스 확인)

- `lit parse --format json --extract-blocks`와 `--format markdown`을 모두 호출한다. 위치 정보(bbox)를 만들어 layout 채점에 쓴다.[^4]
- LiteParse 블록과 벤치마크 클래스의 대응: heading → Section-header, paragraph → Text, list_item → List-item, table·grid_fallback → Table, figure → Picture, code → Code. 선(`rule`)은 버린다.
- 이 코드만 보면 Page-header, Page-footer, Formula, Caption, Footnote, Checkbox-\*, Form, Key-Value Region은 LiteParse가 만들지 않는 클래스다. 클래스 매핑기(`LiteParseLabelMapper`)는 블록 라벨이 이미 벤치마크 클래스 이름이라 대소문자만 맞추는 조회이고, 모르는 라벨이면 오류를 낸다(소스 확인). 즉 채점기가 LiteParse 블록을 다른 클래스로 바꿔 주지 않는다.
- 채점기(`layout_grounding.py`)는 영역마다 `sqrt(면적)`을 가중치로 쓰고, 위치와 속성이 맞은 요소의 "조임" 점수를 더한다. 정답에 없는 예측은 `sqrt(면적)`만큼 분모에 벌점으로 더한다. 점수 식은 `sum(w·s) / (sum(w) + 벌점)`이다. 세부 기준(위치 일치 임계값 등)은 `layout_grounding_score.py`에 있고 읽지 않았다.
- 마크다운의 파이프 표는 HTML `<table>`로 바꿔서 표 채점기에 넘긴다. `--no-links`와 `--no-ocr`(설정 `ocr_enabled=false`)를 쓴다.
- v2 점수는 `output/parsebench-2/_score/<pipeline>/_next_score.json`에 6개 차원 점수와 전체 점수로 나온다. 서브셋 하나만 돌리면 나머지 차원은 `missing`이고 `next_score`(전체)는 null이다(실측).

## parse-bench 실행 (실측)

- 설치: `uv tool install "parse-bench[liteparse]"`로 전역 설치한다(2.1.3). 같이 설치되는 `lit`은 2.19.0이라 우리 라이브러리와 버전이 같고, `--extract-blocks`, `--no-links`, `--no-ocr`를 지원한다.
- `lit`이 PATH에 없어서 `$env:LITEPARSE_BIN = "$(uv tool dir)\parse-bench\Scripts\lit.exe"`로 지정해야 한다(창을 닫으면 사라진다). 안 하면 전부 실패한다.
- `--open_report` 기본값이 True라 브라우저가 열린다. `--open_report=False`를 준다. `--dataset` 기본값은 v1(`parsebench`)이다.
- 공식 `liteparse_markdown` 설정은 `output_format=markdown`, `ocr_enabled=false`로 우리 설정과 같다.
- **`--group`으로 서브셋 하나만 돌리는 방법**(소스 확인, 실행은 아직): v2 `run`은 `--input_dir`를 명시하면 준비 검사와 자동 다운로드를 건너뛴다. 그래서 일부만 받은 폴더도 쓸 수 있다.[^5] 결과는 `output/parsebench-2/<서브셋>/<파이프라인>/`, 점수는 `output/parsebench-2/_score/<파이프라인>/_next_score.json`에 생긴다. 결과가 있는 서브셋만 채점한다.

```powershell
$env:PYTHONUTF8 = "1"
$env:LITEPARSE_BIN = "$(uv tool dir)\parse-bench\Scripts\lit.exe"
cd data\parsebench-2
parse-bench run liteparse_markdown --dataset parsebench-2 --group layout --input_dir data_parsebench-2 --open_report=False --force=True
```

이 명령은 실행해서 끝까지 도는 것을 확인했다(약 2분, 535페이지).
- 결과 형식(v1 기준): `output/liteparse_markdown/`에 `_summary.json`, `_errors.json`, `_metadata.json`이 생기고 문서 id는 `카테고리/파일이름`이다. v2는 서브셋별 폴더(`output/parsebench-2/<서브셋>/<파이프라인>/`)이고 문서 id는 `서브셋/파일이름`이다. 파일 구성은 실험 1에 있다.
- **Windows 한글 환경에서는 `$env:PYTHONUTF8 = "1"`이 필요하다(실측).** 없으면 `lit` 출력을 cp949로 읽다가 실패한다. 535페이지 중 221개가 `the JSON object must be str ... not NoneType`으로 실패했고(`subprocess(text=True)`가 `stdout`을 `None`으로 돌려준다), 결과 저장도 `cp949 can't encode` 오류로 끝나 서브셋이 `missing`이 되었다. `PYTHONUTF8=1`을 주면 둘 다 사라진다. 이 오류가 나면 점수를 믿으면 안 된다.

## 아직 모르는 것

- layout 채점기가 한 요소를 맞았다고 보는 기준과 클래스 매핑
- 위치 일치 임계값과 "조임" 점수식(`layout_grounding_score.py`)
- v2에 한국어 문서가 있는지(언어 메타데이터는 `en`뿐이고, `text`에는 중국어, 일본어, 독일어 파일이 보인다)

[^1]: v1 `--test` 데이터(`data/parsebench/data/test`)와 v2는 저장소 구조가 다르다. v1은 `docs/<카테고리>/`, v2는 서브셋 폴더가 최상위다.
[^2]: `parse_bench/data/download.py`의 `download_dataset`과 `pipeline/cli.py`의 호출부. 11-20에 `--test` 없이 시작했다가 9,215개 파일을 받으려 했던 것이 이 동작이다. 용량(1.575GB)보다 파일 수가 시간을 좌우한다.
[^3]: `is_dataset_ready`가 서브셋마다 `*.test.json` 존재를 확인한다. 이 동작은 코드를 읽은 것이고 실행해서 확인한 것이 아니다.
[^5]: `parse_bench/pipeline/cli.py`의 `_run_subsets`: `if input_dir is None and not is_dataset_ready(...)`일 때만 `download_dataset`을 부른다. `run` 앞부분에서 `--test`는 v2에서 막는다.
[^4]: `parse_bench/inference/providers/parse/liteparse.py`. `extract_blocks` 기본값이 True다. LiteParse 블록의 bbox는 PDF 포인트 단위라 페이지 크기로 나눠 0~1로 정규화한다.
