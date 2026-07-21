# 2026-pop2# 전국 고령화 단계구분도

대한민국 시군구별 고령화율(65세 이상 인구 비율)을 단계구분도(Choropleth Map)로 시각화하는 Streamlit 앱입니다.

## 데모

Streamlit Cloud 배포 링크: _(배포 후 여기에 URL을 추가하세요)_

## 주요 기능

- 2026년 6월 기준 전국 읍·면·동 인구 데이터를 시군구 단위로 집계
- 시군구별 65세 이상 인구 비율(%)을 계산하여 지도에 표시
- Plotly 기반 단계구분도: 배경 지도(타일) 없이 시군구 경계만 표시, 고령화율이 높을수록 진한 색으로 표현
- 마우스를 올리면 시군구 이름과 고령화율(%)을 툴팁으로 확인 가능
- 지도 하단 데이터 표에서 전체 시군구를 고령화율 순으로 확인 가능

## 데이터 출처

- 인구 데이터: [population_yearly.csv.gz](https://raw.githubusercontent.com/greatsong/modudata/main/data/population_yearly.csv.gz) (2015~2026년, 매년 6월 기준, 읍·면·동 단위 1세별 인구)
- 시군구 경계 GeoJSON: [sigungu_kr.geojson](https://raw.githubusercontent.com/greatsong/modudata/main/data/boundaries/sigungu_kr.geojson)

## 고령화율 계산 방법

1. 인구 데이터에서 `연도`가 2026인 행만 사용합니다.
2. 각 읍·면·동의 `코드`(10자리) 앞 5자리를 시군구 코드로 사용해 그룹핑합니다.
3. 65세 이상 인구는 `계_65세`부터 `계_100세 이상`까지의 열을 모두 더해 계산합니다.
4. 전체 인구는 `계_`로 시작하는 모든 나이 열을 더해 계산합니다 (`남_`, `여_` 열은 제외).
5. 고령화율 = (65세 이상 인구 / 전체 인구) × 100

## 실행 방법

### 로컬 실행

```bash
pip install -r requirements.txt
streamlit run main.py
```

### Streamlit Cloud 배포

1. 이 저장소를 GitHub에 올립니다.
2. [Streamlit Community Cloud](https://streamlit.io/cloud)에서 New app을 클릭합니다.
3. 저장소, 브랜치, `main.py` 경로를 지정하고 Deploy합니다.

## 파일 구성

| 파일 | 설명 |
| --- | --- |
| `main.py` | Streamlit 앱 메인 코드 |
| `requirements.txt` | 필요한 파이썬 라이브러리 목록 |
| `README.md` | 프로젝트 설명 |

## 사용 라이브러리

- [Streamlit](https://streamlit.io/) — 웹 앱 프레임워크
- [Pandas](https://pandas.pydata.org/) — 데이터 처리
- [Plotly](https://plotly.com/python/) — 단계구분도 시각화
- [Requests](https://docs.python-requests.org/) — GeoJSON 데이터 다운로드
