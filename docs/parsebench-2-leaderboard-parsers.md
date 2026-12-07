# ParseBench-2 리더보드 파서 비교: 비용, 실행 장치, 라이선스, 처리 시간

2026-12-02에 웹 자료를 조사한 것이다. 우리가 직접 돌려 본 결과가 아니며 결정도 아니다. 가격과 라이선스는 바뀔 수 있으니 쓰기 전에 원문을 확인한다.

## 읽는 법

- **비용**: ParseBench 저장소 `leaderboard-v2.csv`의 `Cost_Per_Page`를 1,000페이지당 달러로 환산했다. 단위(센트/페이지)는 README 표기를 따랐고, 산정 방식은 공개 설명을 찾지 못했다. [^1]
- **점수**: ParseBench 저장소 `leaderboard-v2.csv`(커밋 `c19eac99`, 2026-12-02 재채점)의 Overall을 소수 첫째 자리로 반올림했다.
- `미표기`는 모델 카드에 설명이 없다는 뜻이고, `미확인`은 카드나 자료를 확인하지 못했다는 뜻이다.
- 라이선스 가운데 MiniCPM-OCR, HunyuanOCR, jina, LightOnOCR-3, Nemotron은 원문 파일로 대조했다. 나머지는 보조 에이전트가 모델 카드를 읽은 값이다.
- 자체 호스팅 모델은 CSV에 비용이 없다. 라이선스가 무료여도 장비 비용은 든다.

## 1. 호스팅 API (가중치 비공개) [^2]

| 모델 | 점수 | $/1,000페이지 |
|---|---|---|
| LlamaParse (Agentic Plus) | 91.3 | 28.13 |
| Claude Opus 5.5 | 87.6 | 64.92 |
| LlamaParse (Agentic) | 87.3 | 12.50 |
| Reducto (r-1) | 86.7 | 10.00 |
| LlamaParse (Cost Effective) | 85.8 | 3.75 |
| Gemini 4 argon (low) | 85.7 | 26.83 |
| Reducto | 85.2 | 30.01 |
| Datalab (Accurate) | 84.5 | 10.00 |
| Extend (Parse 2) | 84.4 | 25.01 |
| Pulse (Ultra 2) | 84.4 | 15.00 |
| Datalab (Balanced) | 84.3 | 4.00 |
| Extend (Parse Light) | 82.8 | 6.25 |
| GPT-6.2 sol (medium) | 82.6 | 24.68 |
| Gemini 4 neon (low) | 82.1 | 62.04 |
| Datalab (Fast) | 81.5 | 4.00 |
| GPT-6.2 sol (low) | 79.6 | 22.89 |
| GPT-5.6 terra (low) | 78.7 | 31.16 |
| Databricks AI Parse | 78.1 | 4.38 |
| Gemini 3 Flash (minimal) | 78.1 | 8.85 |
| Gemini 3.7 Flash (low) | 77.1 | 8.45 |
| Gemini 3.8 Flash (low) | 77.1 | 8.48 |
| Gemini 3.5 Flash | 76.2 | 49.67 |
| Gemini 3.6 Flash | 76.2 | 41.59 |
| Muse Ember 1.0 (low) | 76.1 | 1.60 |
| GPT-6.1 terra (low) | 75.8 | 11.55 |
| Claude Sonnet 5.5 | 75.5 | 31.30 |
| GPT-6 luna (low) | 75.0 | 1.27 |
| Mistral OCR 4.1 (annotation) | 74.3 | 5.00 |
| Reducto (r-1-mini) | 73.0 | 1.00 |
| LandingAI | 72.5 | 30.01 |
| Claude Haiku 5.5 | 71.7 | 1.55 |
| GPT-5.6 luna (low) | 70.6 | 2.96 |
| Extend (Parse) | 70.6 | 25.01 |
| Mistral OCR 4.1 | 69.6 | 4.00 |
| Reducto (non-agentic) | 67.6 | 22.48 |
| Azure Document Intelligence (layout) | 67.2 | 10.00 |
| Gemini 3.1 Flash-Lite | 64.1 | 3.89 |
| Gemini 3.5 Flash-Lite | 62.6 | 7.17 |

Tencent Hy4 Flash (high)(72.7, 1.49)는 API로 평가됐고, 가중치도 Tencent Hy License 1.0으로 공개됐다고 한다(제3자 자료).

## 2. 가중치 공개 모델

| 모델 | 점수 | 가중치 라이선스 | 상업 이용 | CPU / GPU |
|---|---|---|---|---|
| OCRia-1 | 85.6 | 자체(OpenRAIL-M 기반) | 매출·투자 $2M 미만 무료, 경쟁 파싱 제품은 별도 | 미표기 (레이아웃 박스는 GPU) |
| KDL-Frontier-Parser-nano-v2 | 80.5 | AGPL-3.0 | 카피레프트 조건 | 미표기 (vLLM 예시) |
| Chandra 2 | 79.3 | 수정 OpenRAIL-M (코드 Apache-2.0) | $2M 미만 무료, 경쟁 서비스 불가 | 미표기 |
| Infinity-Parser2 Pro | 78.8 | Apache-2.0 | 가능 | 미표기 (예시는 GPU 2장) |
| LightOnOCR-3 4B | 78.8 | Apache-2.0 | 가능 | 미확인 |
| LightOnOCR-3 0.8B | 77.6 | Apache-2.0 | 가능 | 미확인 |
| MinerU2.5-Pro | 77.2 | 미확인 | 미확인 | 미확인 |
| Infinity-Parser2 Flash | 76.0 | Apache-2.0 | 가능 | 미표기 |
| Qwen3.8 27B (Thinking 포함 2행) | 74.8 / 62.8 | Apache-2.0 | 가능 | 미표기 |
| Nemotron Parse 3.5 | 74.7 | OpenMDW-1.1 | 가능(모델 카드) | NVIDIA GPU (배치 1에서 메모리 약 4~5 GiB) |
| PaddleOCR-VL 1.6 | 71.8 | Apache-2.0 | 가능 | CPU 폴백 코드 있음(속도 미표기) |
| MiniCPM-OCR-1.0 | 71.5 | Apache-2.0 | 가능 | 미확인 |
| surya-ocr-2 | 69.4 | 수정 OpenRAIL-M (코드 Apache-2.0) | $5M 미만 무료 | **CPU 가능**(llama.cpp), GPU(vLLM) |
| HunyuanOCR | 68.4 | Tencent Hunyuan Community [^3] | **한국·EU·영국은 라이선스 적용 지역에서 제외** | 미확인 |
| TeleOCR | 66.2 | Apache-2.0 | 가능 | 미표기 |
| Unlimited-OCR-2 | 65.9 | MIT | 가능 | 미표기 (A800에서 시험) |
| dots.mocr | 64.4 | MIT | 가능 | 미표기 (vLLM 예시) |
| LiteParse + OCRia-nano-1 | 59.7 | LiteParse Apache-2.0, nano는 자체 라이선스 | nano는 $2M 미만 무료, 경쟁 제품은 별도 | **CPU** |
| Falcon-OCR | 58.2 | Apache-2.0 | 가능 | 미표기 |
| jina-ocr-v1 | 49.1 | CC-BY-NC-4.0 | **비상업** | 미확인 |
| Qwen3.5-4B | 43.1 | Apache-2.0 | 가능 | 미표기 |
| gemma-4-E4B-it | 43.0 | Apache-2.0 | 가능 | 미표기 |

## 3. 처리 시간

### 3-1. ParseBench-2 공개 실행 기록 (`headings` 100페이지)

`llamaindex/ParseBench-2-results`의 문서별 `latency_in_ms`를 집계했다. 62개 파이프라인, 각 100건. 필드 정의, 동시 요청 수, 장비는 공개 자료에서 찾지 못했다. 대기 시간이 포함될 수 있어 **파서의 순수 속도로 읽으면 안 된다.** `liteparse_ocria_nano`는 OCR 모델을 붙인 구성이라 OCR을 끄는 우리 설정의 속도가 아니다.

| 중앙값 | 파이프라인 (중앙값 초 / p90 초) |
|---|---|
| 3초 이하 | liteparse_ocria_nano 0.4/0.7, mistral_ocr_4_1 0.9/1.6, reducto_r1 1.7/2.1, reducto_r1_mini 2.3/2.8, reducto 2.4/3.4, mistral_ocr_4_1_annotation 2.6/3.8 |
| 3~6초 | mineru2605pro 3.2/5.1, gemini_3_5_flash_lite 3.4/5.5, gemini_3_1_flash_lite 3.4/5.0, reducto_agentic 3.5/6.9, llamaparse_agentic 3.5/6.6, nemotron_parse_3_5 3.8/6.2, extend_parse_light 4.0/7.5, databricks 4.8/9.4, azure_di_layout 4.8/6.8, datalab_fast 4.9/6.8, muse_ember 5.0/6.2, claude_haiku_5_5 5.2/7.9, datalab_balanced 5.4/6.6, datalab_accurate 5.7/8.0, gemini_3_flash 5.7/8.6, jinaocr 5.7/9.3 |
| 6~12초 | extend_parse 6.1/8.7, llamaparse_cost_effective 6.5/10.6, minicpm_ocr 6.7/12.7, gemini_3_8_flash 8.0/12.0, landingai 8.3/12.1, unlimitedocr2 8.5/12.8, claude_sonnet_5_5 8.7/12.9, gemini_3_7_flash 8.7/13.6, paddleocr_vl_1_6 9.4/24.0, gpt_5_6_terra 9.5/14.0, extend_parse_2 10.8/14.7, gpt_6_luna 10.8/16.1, chandra2 10.9/19.1, gpt_5_6_luna 11.2/17.1 |
| 12~30초 | gpt_6_1_terra 13.7/20.8, teleocr 14.0/35.8, claude_opus_5_5 14.1/20.4, gpt_6_2_sol_low 14.3/21.6, gemini_4_argon 14.5/23.7, gemini_3_6_flash 14.9/23.4, kdl_nano_v2 15.1/30.6, gpt_6_2_sol_med 15.1/22.8, llamaparse_agentic_plus 15.6/35.7, gemini_3_5_flash 16.0/23.8, gemini_4_neon 19.5/27.8, pulse_ultra_2 20.5/28.8, qwen3_8_27b 23.0/38.9, infinity_parser2_flash 23.7/37.8, surya2 24.3/37.3, lightonocr3_0_8b 24.5/43.7, qwen3_5_4b 25.1/82.5, lightonocr3_4b 29.7/67.8 |
| 30초 초과 | hy4_flash 38.5/56.5, qwen3_8_27b_thinking 44.7/432.0, gemma4_e4b 56.9/157.5, infinity_parser2_pro 60.5/101.9, dots_ocr_1_5 75.1/129.1, falconocr 94.0/374.7, hunyuanocr_1_5 95.6/192.9, ocria_1 103.8/170.0 |

### 3-2. 가중치 공개 모델의 공개 처리량

측정 조건이 서로 달라 직접 비교할 수 없다. 수치는 2026-12-02에 아래 '출처'의 원문과 대조했다.

| 모델 | 수치 | 장비 | 측정 주체 |
|---|---|---|---|
| LiteParse + OCRia-nano-1 | 27.8 pages/s, 426 ms/page | CPU 16 vCPU (페이지당 시간은 1코어), ParseBench-1의 300페이지 | 제작사 |
| Nemotron Parse 3.5 | 5.06 (동시 1) ~ 24.05 pages/s (동시 128) | H100 80GB 1개 | 제작사 |
| OCRia-1 | 2.01 (동시 1) ~ 10.21 pages/s (동시 64) | B200 1개 | 제작사 |
| surya-ocr-2 | 2.28 pages/s (동시 32) / 0.061 pages/s | H100 / Apple M4 Max | 제작사 |
| jina-ocr-v1 | 2.57 pages/s (동시 32) | A100 1개 | 제작사 |
| MiniCPM-OCR-1.0 | 1.217 pages/s (동시 1) | RTX 5090 1개 | 제작사 |
| PaddleOCR-VL 1.6 | 0.818 pages/s | RTX 5090, 동시 1 | OpenBMB의 비교 측정 |
| MinerU2.5-Pro | 0.336 pages/s | 위와 같음 | 위와 같음 |
| Unlimited-OCR-2 | 0.246 pages/s | 위와 같음 | 위와 같음 |
| TeleOCR | 0.141 pages/s | 위와 같음 | 위와 같음 |
| Chandra 2 | 0.068 pages/s | 위와 같음 | 위와 같음 |

## 4. 시간·점수 가중 순위 (호스팅 API)

시간점수=(최대시간−시간)/(최대시간−최소시간)×100, 점수점수=(점수−최저점수)/(최고점수−최저점수)×100, 최종점수=시간점수×0.7+점수점수×0.3으로 계산했다. 각 정규화의 범위는 아래 표 대상 집합이다. 처리 시간은 headings 100페이지 공개 기록으로, 대기 시간이 포함될 수 있다. 발급처 링크는 직접 접속 여부를 확인하지 않았다.

| 순위 | 모델 | 중앙값(초) | ParseBench-2 점수 | 최종 점수 | API key 발급처 |
|---:|---|---:|---:|---:|---|
| 1 | Reducto (r-1) | 1.7 | 86.7 | 92.3 | [studio.reducto.ai/api-keys](https://studio.reducto.ai/api-keys) |
| 2 | Reducto | 2.4 | 85.2 | 88.3 | [studio.reducto.ai/api-keys](https://studio.reducto.ai/api-keys) |
| 3 | LlamaParse (Agentic) | 3.5 | 87.3 | 86.5 | [cloud.llamaindex.ai](https://cloud.llamaindex.ai) |
| 4 | Extend (Parse Light) | 4.0 | 82.8 | 80.0 | [Extend Developers](https://dashboard.extend.ai/developers) |
| 5 | Mistral OCR 4.1 | 0.9 | 69.6 | 77.3 | [Mistral API keys](https://console.mistral.ai/api-keys) |
| 6 | Datalab (Balanced) | 5.4 | 84.3 | 76.6 | [datalab.to/app/keys](https://datalab.to/app/keys) |
| 7 | Mistral OCR 4.1 (annotation) | 2.6 | 74.3 | 76.2 | [Mistral API keys](https://console.mistral.ai/api-keys) |
| 8 | Reducto (r-1-mini) | 2.3 | 73.0 | 75.9 | [studio.reducto.ai/api-keys](https://studio.reducto.ai/api-keys) |
| 9 | Datalab (Accurate) | 5.7 | 84.5 | 75.7 | [datalab.to/app/keys](https://datalab.to/app/keys) |
| 10 | Datalab (Fast) | 4.9 | 81.5 | 75.5 | [datalab.to/app/keys](https://datalab.to/app/keys) |
| 11 | LlamaParse (Cost Effective) | 6.5 | 85.8 | 74.3 | [cloud.llamaindex.ai](https://cloud.llamaindex.ai) |
| 12 | Databricks AI Parse | 4.8 | 78.1 | 72.3 | [Databricks 워크스페이스 토큰](https://docs.databricks.com/aws/en/dev-tools/auth/pat) |
| 13 | Muse Ember 1.0 (low) | 5.0 | 76.1 | 69.5 | [Meta Model API](https://dev.meta.ai) |
| 14 | Gemini 3 Flash (minimal) | 5.7 | 78.1 | 69.1 | [AI Studio](https://aistudio.google.com/app/apikey) |
| 15 | Claude Haiku 5.5 | 5.2 | 71.7 | 64.2 | [Anthropic API keys](https://platform.claude.com/settings/keys) |
| 16 | Gemini 3.1 Flash-Lite | 3.4 | 64.1 | 62.6 | [AI Studio](https://aistudio.google.com/app/apikey) |
| 17 | Gemini 3.5 Flash-Lite | 3.4 | 62.6 | 61.1 | [AI Studio](https://aistudio.google.com/app/apikey) |
| 18 | Azure Document Intelligence (layout) | 4.8 | 67.2 | 60.9 | [Azure Portal](https://portal.azure.com) |
| 19 | Gemini 3.8 Flash (low) | 8.0 | 77.1 | 59.8 | [AI Studio](https://aistudio.google.com/app/apikey) |
| 20 | Extend (Parse) | 6.1 | 70.6 | 59.8 | [Extend Developers](https://dashboard.extend.ai/developers) |
| 21 | Extend (Parse 2) | 10.8 | 84.4 | 57.4 | [Extend Developers](https://dashboard.extend.ai/developers) |
| 22 | Gemini 3.7 Flash (low) | 8.7 | 77.1 | 57.3 | [AI Studio](https://aistudio.google.com/app/apikey) |
| 23 | GPT-5.6 terra (low) | 9.5 | 78.7 | 56.1 | [OpenAI API keys](https://platform.openai.com/api-keys) |
| 24 | Claude Sonnet 5.5 | 8.7 | 75.5 | 55.6 | [Anthropic API keys](https://platform.claude.com/settings/keys) |
| 25 | LandingAI | 8.3 | 72.5 | 53.9 | 미확인 |
| 26 | Claude Opus 5.5 | 14.1 | 87.6 | 49.0 | [Anthropic API keys](https://platform.claude.com/settings/keys) |
| 27 | GPT-6 luna (low) | 10.8 | 75.0 | 47.6 | [OpenAI API keys](https://platform.openai.com/api-keys) |
| 28 | LlamaParse (Agentic Plus) | 15.6 | 91.3 | 47.5 | [cloud.llamaindex.ai](https://cloud.llamaindex.ai) |
| 29 | Gemini 4 argon (low) | 14.5 | 85.7 | 45.6 | [AI Studio](https://aistudio.google.com/app/apikey) |
| 30 | GPT-5.6 luna (low) | 11.2 | 70.6 | 41.6 | [OpenAI API keys](https://platform.openai.com/api-keys) |
| 31 | GPT-6.2 sol (medium) | 15.1 | 82.6 | 40.2 | [OpenAI API keys](https://platform.openai.com/api-keys) |
| 32 | GPT-6.2 sol (low) | 14.3 | 79.6 | 39.9 | [OpenAI API keys](https://platform.openai.com/api-keys) |
| 33 | GPT-6.1 terra (low) | 13.7 | 75.8 | 38.1 | [OpenAI API keys](https://platform.openai.com/api-keys) |
| 34 | Gemini 3.6 Flash | 14.9 | 76.2 | 34.2 | [AI Studio](https://aistudio.google.com/app/apikey) |
| 35 | Gemini 3.5 Flash | 16.0 | 76.2 | 30.3 | [AI Studio](https://aistudio.google.com/app/apikey) |
| 36 | Gemini 4 neon (low) | 19.5 | 82.1 | 24.0 | [AI Studio](https://aistudio.google.com/app/apikey) |
| 37 | Pulse (Ultra 2) | 20.5 | 84.4 | 22.8 | [platform.runpulse.com](https://platform.runpulse.com) |

점수에 대응하지 않는 `reducto_agentic` 및 별도 파이프라인 `reducto_nonagentic_change_tracking`은 공개 시간 기록과 점수표 항목의 짝을 확인할 수 없어 순위에서 제외했다. 시간표의 `reducto`는 파이프라인 문서상 기본 Reducto이며, `reducto_r1` 및 `reducto_r1_mini`는 각각 r-1 및 r-1-mini다.

파이프라인 이름과 논문상 모델명은 [ParseBench 공개 파이프라인 목록](https://github.com/run-llama/ParseBench/blob/main/docs/pipelines.md)과 [ParseBench 저장소](https://github.com/run-llama/ParseBench)의 정의를 대조했고, 시간값은 [ParseBench-2-results 데이터셋](https://huggingface.co/datasets/llamaindex/ParseBench-2-results)의 공개 기록을 따랐다.


## 출처

- 비용: https://raw.githubusercontent.com/run-llama/ParseBench/refs/heads/main/leaderboard-v2.csv
- 모델 카드: huggingface.co의 각 저장소(`datalab-to/*`, `llamaindex/*`, `Qwen/*`, `infly/*`, `PaddlePaddle/*` 등)
- LiteParse: https://github.com/run-llama/liteparse
- HunyuanOCR 라이선스: https://github.com/Tencent-Hunyuan/HunyuanOCR/blob/main/LICENSE
- 처리 시간: https://huggingface.co/datasets/llamaindex/ParseBench-2-results
- 공개 처리량: https://arxiv.org/abs/2611.00092 (OCRia-1), https://docs.nvidia.com/nim/ingestion/parse/latest/performance.html (Nemotron), https://github.com/datalab-to/surya (surya 2), https://jina.ai/news/jina-ocr-v1-faster-document-parsing-on-low-budget-gpus (jina), https://www.llamaindex.ai/ocria/ocria-nano-1-report.pdf (OCRia-nano-1), https://github.com/OpenBMB/MiniCPM-OCR/blob/main/docs/minicpm_ocr_1dot0_en.md (MiniCPM-OCR와 비교 측정)

[^1]: 2026-12-03에 커밋 `c19eac99`의 CSV와 점수, 비용을 맞췄다.
[^2]: 서비스별 온프레미스 제공 여부는 조사하지 않았다.
[^3]: LICENSE 원문이 EU, 영국, 한국에는 적용되지 않으며 그 밖의 지역으로 사용을 제한한다고 적고 있다. 평가에 쓰인 버전(1.5)에 같은 조건이 적용되는지는 따로 확인하지 않았다.
