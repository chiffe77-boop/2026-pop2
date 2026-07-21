import requests
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="전국 고령화 단계구분도", layout="wide")

POPULATION_URL = "https://raw.githubusercontent.com/greatsong/modudata/main/data/population_yearly.csv.gz"
GEOJSON_URL = "https://raw.githubusercontent.com/greatsong/modudata/main/data/boundaries/sigungu_kr.geojson"
TARGET_YEAR = 2026


@st.cache_data(show_spinner="인구 데이터를 불러오는 중...")
def load_population():
    df = pd.read_csv(POPULATION_URL, compression="gzip")
    df = df[df["연도"] == TARGET_YEAR].copy()
    # 동 코드는 10자리, 앞 5자리가 시군구 코드
    df["코드"] = df["코드"].astype(str)
    df["시군구코드"] = df["코드"].str[:5]
    return df


@st.cache_data(show_spinner="시군구 경계 데이터를 불러오는 중...")
def load_geojson():
    resp = requests.get(GEOJSON_URL)
    resp.raise_for_status()
    return resp.json()


@st.cache_data(show_spinner="고령화율을 계산하는 중...")
def compute_aging_ratio(df: pd.DataFrame) -> pd.DataFrame:
    total_cols = [c for c in df.columns if c.startswith("계_")]

    # '계_65세'부터 '계_100세 이상'까지: 65세 이상 열만 골라내기
    def age_from_col(col: str):
        label = col[len("계_"):]
        if label == "100세 이상":
            return 100
        if label.endswith("세"):
            try:
                return int(label[:-1])
            except ValueError:
                return None
        return None

    elderly_cols = [c for c in total_cols if (age_from_col(c) is not None and age_from_col(c) >= 65)]

    total_pop = df.groupby("시군구코드")[total_cols].sum().sum(axis=1)
    elderly_pop = df.groupby("시군구코드")[elderly_cols].sum().sum(axis=1)
    ratio = (elderly_pop / total_pop * 100).round(2)

    grouped = ratio.reset_index()
    grouped.columns = ["코드", "고령화율"]
    return grouped


def build_name_lookup(geojson: dict) -> pd.DataFrame:
    rows = [
        {
            "코드": f["properties"]["코드"],
            "시군구": f["properties"]["시군구"],
            "시도": f["properties"]["시도"],
        }
        for f in geojson["features"]
    ]
    return pd.DataFrame(rows)


def main():
    st.title("전국 고령화 단계구분도")
    st.caption(f"{TARGET_YEAR}년 6월 기준, 읍·면·동 인구를 시군구 단위로 집계한 65세 이상 인구 비율")

    population = load_population()
    geojson = load_geojson()

    ratio_df = compute_aging_ratio(population)
    name_lookup = build_name_lookup(geojson)

    merged = name_lookup.merge(ratio_df, on="코드", how="left")

    fig = px.choropleth(
        merged,
        geojson=geojson,
        locations="코드",
        featureidkey="properties.코드",
        color="고령화율",
        color_continuous_scale="Reds",
        hover_name="시군구",
        hover_data={"코드": False, "고령화율": ":.2f"},
        labels={"고령화율": "고령화율(%)"},
    )
    fig.update_geos(
        fitbounds="locations",
        visible=False,  # 배경 지도(타일) 숨기고 경계만 표시
    )
    fig.update_layout(
        margin={"r": 0, "t": 0, "l": 0, "b": 0},
        height=800,
    )

    st.plotly_chart(fig, use_container_width=True)

    with st.expander("데이터 표로 보기"):
        st.dataframe(
            merged[["시도", "시군구", "코드", "고령화율"]].sort_values("고령화율", ascending=False),
            use_container_width=True,
            hide_index=True,
        )


if __name__ == "__main__":
    main()
