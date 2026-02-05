import streamlit as st
import pandas as pd
import plotly.express as px

# 1. 앱 헤더 및 스타일 설정
st.set_page_config(page_title="My Asset Manager", layout="wide")
st.title("📈 My Personal Portfolio Dashboard")
st.markdown("---")

# 2. 데이터 요약 (엑셀 데이터 기반)
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("총 운용 자산", "약 2,000만원", "+2.5%")
with col2:
    st.metric("코인 운영 자금 (10%)", "현 원금의 10%", "손절 2% 준수")
with col3:
    st.info("다음 리밸런싱: 2026-02-28")

# 3. 자산 배분 시각화
st.subheader("📊 전체 자산 배분 현황")
# 샘플 데이터 구성
data = {
    'Category': ['주도주', '미국지수 ETF', '현금', '금/은/원자재', '한국지수'],
    'Amount': [8500000 + 450 + 1125, 3400000 + 300, 3400000 + 375 + 375, 1700000 + 225, 150]
}
df_chart = pd.DataFrame(data)
fig = px.pie(df_chart, values='Amount', names='Category', hole=0.4, color_discrete_sequence=px.colors.sequential.RdBu)
st.plotly_chart(fig)

# 4. 투자 원칙 체크리스트
st.sidebar.header("📜 투자 원칙 (Rule Book)")
st.sidebar.warning("1. 코인 레버리지: 5배 고정")
st.sidebar.warning("2. 손절 라인: 전체 자산의 2%")
st.sidebar.warning("3. 물타기 금지 / 20% 수익 시 불타기")
