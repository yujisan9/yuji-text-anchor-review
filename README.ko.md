# Text Anchor Review — 근사 검색을 보완하는 경량 정밀 일치 라이브러리

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [MIT 릴리스 0.1.0a4](https://github.com/yujisan9/yuji-text-anchor-review/releases/tag/v0.1.0a4) | [공식 웹사이트](https://yuji-library-project.wry-peach-5899.chatgpt.site) | [PyPI](https://pypi.org/project/yuji-text-anchor-review/)

**근사 검색을 보완합니다. 엄밀하게 검증하고, 모호하면 보류합니다.**

기존 검색 또는 AI 도구로 후보를 폭넓게 찾고, 최종 확정·저장 전에 보관된 원문과 문자 및 위치를 대조합니다. 문서가 개정되더라도 엄밀한 조건을 만족하는 위치만 확정하며 불확실한 후보를 추측하거나 삭제하지 않습니다.

Text Anchor Review는 이러한 최종 검증을 위한 경량 Python 라이브러리입니다. 원본 및 대상 스냅샷과 독립 보관된 신뢰할 수 있는 발행 기록을 전제로, 명시된 계약에 따라 문자 그대로의 텍스트, 위치, 유일성, 기록 일관성을 검증합니다.

- **유연한 탐색 유지:** RapidFuzz, Python의 `difflib`, LangExtract 같은 AI 추출 도구 또는 RAG로 후보를 찾을 수 있습니다. 이들을 대체하지 않고 보완합니다.
- **확정 또는 보류(HOLD):** 정확한 조건이 성립할 때만 국소 위치를 확정하고 모호하거나 변경되었거나 검증되지 않은 후보는 후속 판단에 맡깁니다. HOLD는 정보가 거짓이라는 뜻이 아닙니다.
- **작은 크기:** MIT alpha wheel은 11,398바이트, 외부 런타임 의존성 0, 외부 AI 서비스나 API 키 불필요. (0.1.0a4)

수학적 모델과 조건부 형식 검증은 일부 확정 규칙과 내부 매칭 알고리즘의 종료 성질을 뒷받침합니다. Python 구현 전체의 완전한 기계 검증은 아닙니다. 아래 계약과 검증 범위를 확인하고 적용 여부를 판단하세요. 위 탐색 도구는 예시이며 공식 통합이나 추천을 뜻하지 않습니다. 탐색의 폭을 유지하면서 필요한 단계에서 엄밀히 검증하는 권장 흐름이며, 앞 단계의 정확한 검증이 항상 부적절하다는 뜻은 아닙니다. 의미적 진실이나 출처의 진위는 검증하지 않습니다.

## 모호함은 보류하고 판단을 위임합니다

HOLD는 실패가 아니라 정식 검토 결과입니다. 확정할 수 없는 판단을 확정으로 바꾸지 않고 보류 이유와 이용 가능한 근거를 다음 단계에 전달합니다. 사용자, AI 또는 다른 시스템이 판단하고 필요한 정보를 추가해 재검토할 수 있습니다. 호출 애플리케이션의 책임이며 자동 실행이나 정답을 보장하지 않습니다. 자원 제한 시 부분 근거가 없을 수 있습니다.

정확한 위치가 확인되지 않으면 반환 상태를 보존하고 오프셋을 추정하지 않습니다. 불일치·불확실성·자원 제한은 정보의 진위를 확정하지 않습니다.

## 잘하는 것과 범위 밖인 것

| 강점 | 한계 또는 대상 외 |
| --- | --- |
| 문자 단위 완전 일치 | 퍼지 검색, 표기 변형, 바꿔 쓰기 |
| 정확한 국소 문자 위치 | 의미 이해 |
| 수정 스냅샷 간 조건부 재배치 | 원래 정확한 문맥이 바뀐 앵커 추적 |
| 중첩된 모든 출현 횟수 계산 | 모호한 후보 중 의도된 것 추정 |
| 출처 식별자·스냅샷 해시·신뢰된 발행 기록 대조 | 출처 인증, 주장 증명, 사실 판단 |

## 처리 단계

1. **탐색:** 근사 검색, AI 추출이나 RAG로 폭과 유연성을 우선해 후보를 찾습니다.
2. **탐색 후:** 호출자가 원문에서 의도한 범위를 확인하고 신뢰 발행 기록을 독립 보관합니다.
3. **최종 검증:** 확정·저장 전에 제출 기록과 대상 스냅샷을 정확한 계약에 따라 대조합니다.
4. **확정 또는 HOLD:** 조건을 만족한 국소 위치만 확정하고, 모호·변경·불명·예산 초과 후보는 미확정으로 유지합니다.

## 활용 사례

- 딥 리서치와 RAG: 저장 원문의 인용 위치 확인.
- 인용과 출처 관리: 출처 식별 필드 및 국소 스냅샷 해시 대조.
- 문서 개정과 데이터 감사: 변경되지 않은 유일한 문맥의 위치 재확인 또는 보류.

퍼지 검색 엔진, 의미 유사도 모델, 팩트체커, 출처 인증 서비스, 범용 고속 부분 문자열 검색용이 아닙니다. 단일 문서의 단순 매칭에는 Python 표준 라이브러리로 충분할 수 있습니다.

## 설치

Python 3.12 또는 3.13 필요. 0.1.0a4는 MIT 라이선스 alpha 프리릴리스이며 0.1.0a3에서 런타임 동작 변경은 없습니다. 격리 환경에서 제공 wheel 또는 소스 아카이브를 사용하세요. 배포 이름은 `yuji-text-anchor-review`, import 이름은 `text_anchor_review`입니다. [0.1.0a4 릴리스](https://github.com/yujisan9/yuji-text-anchor-review/releases/tag/v0.1.0a4)에서 다운로드하세요. 

```sh
python -m pip install --no-deps ./yuji_text_anchor_review-0.1.0a4-py3-none-any.whl
```

PyPI:

```sh
python -m pip install --pre --no-deps yuji-text-anchor-review
```

## 예제: 폭넓게 탐색하고 엄밀하게 확정

```python
from dataclasses import replace
from difflib import get_close_matches
from text_anchor_review import Source, Snapshot, Session

source = Source("https://example.invalid/article",
                "https://example.invalid/article", "plain-body-v1")
original = Snapshot.from_text(source, "A small leaf grows.")
trusted = Session(original).issue(8, 12)  # selects "leaf"
# In production, store trusted independently at issuance.
# This copy simulates a separately submitted record.
submitted = replace(trusted)

for text in ("Note: A small leaf grows.",
             "A small leaf grows. A small leaf grows.",
             "A large leaf grows."):
    assert get_close_matches(original.text, [text], n=1, cutoff=0.5)
    target = Snapshot.from_text(source, text)
    result = Session(original, target).locate_issued(
        submitted, trusted, max_text_chars=4096, max_anchor_chars=1024
    )
    print(result["state"], result.get("offset"))
```

예상 출력:

```text
CONTEXT_EXACT_RELOCATED 14
CONTEXT_AMBIGUOUS None
CONTEXT_CHANGED_TERM_PRESENT None
```

호출자는 출처 식별자와 추출된 평문 및 신뢰 발행 기록이 적절하며 독립적으로 신뢰 가능한지 확인해야 합니다. 제출된 후보로부터 신뢰 기록을 생성하지 마세요. 이 라이브러리는 URL을 가져오거나 작성자를 인증하거나 신뢰 저장소를 제공하지 않습니다.

## 계약과 한계

`Source`는 요청 URL/식별자, 실제 URL/식별자, 추출 범위를 나타냅니다. `Snapshot`은 비어 있지 않은 불변 평문과 로컬 SHA-256을 포함합니다. `Session.issue(lo, hi, pad=32)`는 버전이 있는 증명 기록을 발행합니다. 범위는 Python 문자열의 반개구간(바이트나 그래핌이 아닌 Unicode 코드 포인트)입니다.

독립 발행 기록 대조 및 자원 제한은 `locate_issued(proof, expected, max_text_chars=..., max_anchor_chars=...)`를 사용합니다. 하위 `locate(proof)`는 정규 로컬 증명만 검사하며 독립 발행한 범위/pad와의 일치 또는 해당 자원 제한을 검사하지 않습니다.

동일 출처의 불변 본문은 기존 선정 위치를 유지합니다. 그 외에는 원본과 대상에서 정확한 원래 문맥이 모두 유일하고 선정 문자열이 완전히 같아야 위치를 확정합니다. 정규화, 공백 보정, 퍼지 매칭을 수행하지 않습니다.

| 결과 | 의미 |
| --- | --- |
| SAME_BODY | 동일 원본 본문 및 선택 범위 |
| CONTEXT_EXACT_SAME_POSITION / CONTEXT_EXACT_RELOCATED | 유일한 정확 문맥; 국소 위치 확정 |
| TERM_ONLY_HOLD / ORIGIN_CONTEXT_AMBIGUOUS / CONTEXT_AMBIGUOUS | 문맥 부족 또는 모호 |
| CONTEXT_CHANGED_TERM_PRESENT / TERM_ABSENT_IN_SNAPSHOT | 원래 정확 문맥 없음 |
| SOURCE_ID_OR_SCOPE_HOLD / TARGET_UNKNOWN | 출처 또는 대상 미검증 |
| ISSUED_PROOF_MISMATCH_HOLD / RESOURCE_LIMIT_HOLD | 독립 발행 기록 불일치 또는 제한 초과 |

계약 외 타입/범위는 예외를 일으킬 수 있습니다. 문자 수 제한은 일반 CPU 시간/RSS 제한이 아니며 선행 데이터 획득이나 스냅샷 생성에는 적용되지 않습니다. 예외, 비확정 결과, 누락 입력은 미확정이지 주장이 거짓이라는 증거가 아닙니다.

**정확한 일치는 의미적 진실이나 출처 증명이 아닙니다.** 동일 문맥이 복사되어 의도된 지시 대상이 변하더라도 국소 재배치가 성공할 수 있습니다. 서명 검증, 출처 진위, 주장 뒷받침, 모든 입력 안전성, 의미 동일성을 보장하지 않습니다.

## 개발 철학: 안전성과 종료성을 구분

이 라이브러리는 음악 플레이리스트 탐색을 위한 독자 딥 리서치 엔진 연구에서 탄생했습니다.

- **안전성(오확정 방지):** 어떤 조건에서 확정할 수 있는지 정의하고, 확인할 수 없으면 HOLD.
- **종료성:** 모체 엔진은 탐색 진전과 새로운 발견에 따른 자연 수렴과 수학적으로 정의된 종료 조건에 따른 수학적 수렴이라는 두 경로를 사용합니다.

모체 엔진은 OR 규칙을 채택합니다. **자연 수렴 또는 수학적 수렴 중 하나가 성립하면 STOP.** 단 한 차례 신규 발견이 없거나 출처를 얻지 못하거나 개별 후보가 HOLD인 것은 그 자체로 수렴의 증거가 아닙니다.

**모호하면 보류하고, 수렴이 성립하면 종료합니다.**

이는 개발 배경이며 패키지 기능을 주장하는 것이 아닙니다. Text Anchor Review는 국소 정밀 검증과 HOLD를 담당하며 전체 탐색 수렴은 판정하지 않습니다. 내부 유한 문자열 매칭 종료 성질은 아래 조건부 수학적 검증의 별도 대상입니다. 다른 독립 라이브러리도 연구 개발 중입니다.

## 형식 검증: 확인된 범위

수학적 모델, 기계 검증 조건 및 독립 회귀 시험을 사용합니다. **부분적·조건부 형식 검증**이며 Python 전체의 기계 증명은 아닙니다. 공개 MIT 0.1.0a4 핵심 구현은 검증한 구현과 바이트 단위로 동일합니다.

| 분야 | 증거와 범위 |
| --- | --- |
| 건전성·완전성·유일성 | 명시 계약에서 국소 정밀 일치, 유일 문맥 재배치, 확정/HOLD 상호 배타성 모델 조건 |
| 내부 매칭 종료성과 출현 횟수 | 임의 유한 길이 KMP 국소 보조정리, 접두사/되돌림 불변식, 창 분할 및 추상 제어를 Z3로 검사하고 수학적 귀납법으로 합성. 복잡도 상한은 조건부이며 혼합 검색의 무조건 선형 시간은 미증명 |
| Python 소스 대응 | 선정한 실제 AST 유래 경로·루프 전이, 명시 원시 연산 가정과 정상 초기화에 의존하는 제한적 정제 |
| 반례·회귀 | 의도적 코드 변형과 독립 예상 출력, Python 3.12/3.13 정상 회귀 4,227,552회에서 관찰 불일치 0; 유한 시험은 모든 입력 증명이 아님 |

초기 모델 의무 117개 중 부정 조건 92 UNSAT, 23 SAT(도달·반례 대조), 2 UNKNOWN. 일반 길이 국소 의무 54 UNSAT, 추상 제어 4개를 제약 Horn 절로 검사. 선정 AST 출력 경로 20 UNSAT, 40 SAT(도달·변형 포함), 1 UNKNOWN. 소스 검색/제어 정제 51 UNSAT(비공허 46, 도달 불가 5), 17 SAT(변형 반례 16, 추상 가정 누락 1). 이 수치들은 합산할 증명 건수가 아닙니다. UNSAT는 모델/가정하의 부정식 충족 불가능, SAT와 UNKNOWN은 증명 성공이 아닙니다. 일부 가정은 구체 증인으로 확인했고 모델과 솔버 역시 신뢰 기반입니다.

**한계:** 유효 불변 평문, 정상 초기화 Source/Snapshot/Session, 독립 보관 신뢰 발행 기록, Python 내장 기능·Unicode·배열·정규식·해시·캐시 의미 및 유한 자원을 가정합니다. Python 구현/VM 완전 등가성, AST 변환 전체의 일반 정당성, 모든 증명 객체의 독립 커널 검증, 무조건적 최악 자원 상한은 미확립입니다. SHA-256 무충돌성·출처 진위·의미 동일성·진실을 보장하지 않으며 경쟁 라이브러리에 형식 검증이 없다고 주장하지 않습니다.

## 실측 장점과 한계

공개 MIT alpha 0.1.0a4 wheel 11,398바이트(약 11KB), 완전 소스 22,413바이트, 외부 런타임 의존성 0, 외부 AI 서비스/API 키 불필요. 프리릴리스이고 이전 a3 라이선스는 유지됩니다.

동일 계약 CPython 3.12/3.13 정상 회귀 4,227,552회(각 2,113,776회, 서로 다른 실제 문서 420만 건이 아님) 불일치 관찰 0. 합성 입력, 독립 참조, 발행 변조, 반례 포함. 형식 검증은 명시 가정 아래 이루어졌고 전체 Python 구현과 원시 연산을 보편 증명하지 않았습니다.

밀집 반복 합성 부하: 반복 문자 65,536개, 중첩 대상 출현 64,513개. **전수 집계** 동일 출력의 표준 라이브러리 `str.find` 중첩 반복과 비교:

| 환경 | 라이브러리 / 표준 라이브러리 중앙값 |
| --- | --- |
| Python 3.12 | 16.90 / 217.69 ms |
| Python 3.13 | 15.93 / 165.82 ms |
| MIT a4 Python 3.12.16 | 16.42 / 206.49 ms (12.57x) |
| MIT a4 Python 3.13.5 | 14.44 / 147.75 ms (10.23x) |

a4는 사전 구축 스냅샷, 5개 교대 배치, 각 3쿼리. 외부 다운로드한 릴리스 클린 설치는 인터프리터별 40/40 테스트 통과. 성능 주장은 이 밀집 전수 출력 상황에 한정됩니다. 상태와 위치만 필요하면 단순 Python 구현이 더 빠를 수 있습니다. 신규성, 범용 속도 우위, 시장 채택은 주장하지 않습니다. 소스에 포함된 `benchmarks/compare_full.py`는 설치 후 재현 가능하며 시간, 동일 계약 검사, Python 버전, 크기를 보고합니다. 환경에 따라 결과가 다르고 비공개 연구 코퍼스는 배포하지 않습니다.

## 선택 사항: LangExtract와 조합 (독립 예제)

[LangExtract](https://github.com/google/langextract)는 추출 후보를 찾아 원문에 정렬합니다. 퍼지·부분 일치를 끄더라도 토큰 단위 일치와 문자 그대로의 일치(대소문자·공백)는 다를 수 있습니다. 이는 계약 차이이지 결함이 아닙니다.

단일 문서는 범위 및 Python 슬라이스 비교로 충분할 수 있습니다. 개정 문서와 독립 발행 기록에는 추가 정밀 검증 단계를 제공합니다. 후보가 신뢰 영수증은 아닙니다. 먼저 범위·문자·선택 의도를 검증하고 발행 기록을 독립 보관합니다. 반복 문자에서 권위 있는 선택을 모르면 미확정으로 둡니다.

완전 소스에 `examples/langextract_example.py`가 포함됩니다. LangExtract 1.7.3 실제 Resolver에 고정 JSON을 사용(LLM 호출 없음)합니다. 별도로 `python -m pip install langextract==1.7.3` 실행, wheel 설치 및 소스 압축 해제 후 루트에서 `python examples/langextract_example.py` 실행. LangExtract는 런타임 의존성이 아닙니다. 출력:

```text
CONTEXT_EXACT_RELOCATED 14
CONTEXT_AMBIGUOUS None
CONTEXT_CHANGED_TERM_PRESENT None
```

통제된 Python 3.12.16 시험에서 두 Resolver 정책 각각 독립 슬라이스 오라클과 212/212 합성 케이스 판정 일치(유일 위치 65 확정, 139 보류, 후보로부터 복구되지 않은 8); 212건 추출 성공이 아닙니다. 개정 150건 중 발행 전 4건 보류, 나머지 146/146건 모두 본 라이브러리/표준 Python 전체 계약 구현과 독립 오라클 일치(71 확정, 75 비확정). 의도적 잘못된 범위/본문 변형 8건 거부. 공개 `lx.extract` API도 고정 출력 로컬 모델로 실행. 실제 LLM 정확도·독립 운영 채택은 미확립. 동일 계약은 표준 Python으로 대체 가능하며 작은 검증된 패키지 인터페이스가 장점입니다.

비공식 독립 예제이며 Google 공식 통합, 파트너십, 추천이 아닙니다. LangExtract의 [Apache-2.0 라이선스](https://github.com/google/langextract/blob/main/LICENSE)는 별도이며 코드 재배포 또는 라이선스 변경은 하지 않습니다.

## 라이선스 및 피드백

**0.1.0a4**부터 [MIT License](https://opensource.org/license/mit)(SPDX: MIT)입니다. 저작권 및 허가 고지 유지 등 조건 아래 상업·비상업 이용, 수정, 재배포, 재라이선스, 판매가 가능합니다. LICENSE와 NOTICE를 참조하세요. 공개 소프트웨어와 문서에만 해당하며 타 프로젝트·자산에는 적용되지 않습니다. 기존 0.1.0a3은 PolyForm Noncommercial 1.0.0을 그대로 유지하며 MIT 배포는 0.1.0a4를 사용하세요.

프로젝트 방향 및 배포: Yuji Library Project, AI 지원으로 개발·검증. 제3자 추천이나 제휴를 뜻하지 않습니다. 버그 보고에는 최소 합성 예제, Python 버전, 예상/실제 결과, 재현 방법을 포함하고 기밀 문서·자격 증명·개인정보를 게시하지 마세요.

**Yuji Library Project**

*경량. 엄밀. 대체가 아닌 보완을 위한 설계.*
