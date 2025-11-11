import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

# --- 페이지 설정 ---
st.set_page_config(
    page_title="한국의 국가지질공원",
    page_icon="🏞️",
    layout="wide"
)

# --- 국가지질공원 데이터 (예시 데이터) ---
# 실제 데이터는 더 정확한 좌표와 상세 정보가 필요할 수 있습니다.
data = {
    '이름': [
        '제주도', '울릉도·독도', '부산', '강원평화지역', '청송',
        '무등산권', '한탄강', '강원고생대', '경북동해안', '전북서해안권',
        '백령·대청', '진안·무주', '고흥'
    ],
    '위도': [
        33.361667, 37.5146, 35.1796, 38.2049, 36.4357,
        35.1165, 38.0000, 37.3510, 36.5658, 35.6133,
        37.9658, 35.8456, 34.6057
    ],
    '경도': [
        126.529167, 130.8681, 129.0756, 128.0833, 129.0180,
        126.9142, 127.1333, 128.3245, 129.3702, 126.6346,
        124.6430, 127.3919, 127.2831
    ],
    '소개': [
        '화산 활동으로 형성된 독특한 지형과 생태계',
        '동해의 화산섬으로 다양한 화산 지형 보유',
        '도시와 어우러진 해안 지형 및 지질 유산',
        'DMZ 인근의 청정 자연과 지질학적 중요성',
        '유네스코 세계지질공원, 주왕산 등 기암괴석',
        '주상절리가 발달한 서석대, 입석대 등',
        '용암 대지가 만든 현무암 협곡과 폭포',
        '고생대의 지층과 화석이 풍부한 지역',
        '다양한 해안 지형과 지질 명소',
        '고창, 부안 등 갯벌과 해안 지질 유산',
        '서해 최북단, 점박이물범 서식지 및 지질 명소',
        '마이산의 타포니 지형 등 독특한 지질 경관',
        '우주발사기지 인근의 다도해와 공룡 발자국 화석'
    ]
}
geoparks_df = pd.DataFrame(data)

# --- 스트림릿 앱 UI ---
st.title("🏞️ 한국의 국가지질공원 지도")
st.write("우리나라의 아름다운 국가지질공원을 소개합니다.")

# --- 사이드바 ---
st.sidebar.header("국가지질공원 목록")
selected_park_name = st.sidebar.selectbox(
    "지질공원을 선택하세요:",
    geoparks_df['이름']
)

# 선택된 공원 정보 표시
selected_park = geoparks_df[geoparks_df['이름'] == selected_park_name].iloc[0]

st.sidebar.subheader(f"📍 {selected_park['이름']}")
st.sidebar.write(f"**위치 (위도, 경도):**")
st.sidebar.write(f"{selected_park['위도']:.4f}, {selected_park['경도']:.4f}")
st.sidebar.write(f"**소개:**")
st.sidebar.write(selected_park['소개'])


# --- 메인 지도 ---
st.header("국가지질공원 지도")

# 한국 중심부의 위도와 경도
center_lat = 36.5
center_lon = 127.5

# Folium 맵 생성
m = folium.Map(location=[center_lat, center_lon], zoom_start=7)

# 데이터프레임을 순회하며 마커 추가
for idx, row in geoparks_df.iterrows():
    popup_html = f"""
    <h4>{row['이름']}</h4>
    <p>{row['소개']}</p>
    <p>위도: {row['위도']:.4f}, 경도: {row['경도']:.4f}</p>
    """
    
    # 선택된 공원은 다른 아이콘으로 표시
    if row['이름'] == selected_park_name:
        icon = folium.Icon(color='red', icon='star')
    else:
        icon = folium.Icon(color='blue', icon='info-sign')

    folium.Marker(
        location=[row['위도'], row['경도']],
        popup=folium.Popup(popup_html, max_width=300),
        tooltip=row['이름'],
        icon=icon
    ).add_to(m)

# 스트림릿에 Folium 맵 표시
# st_folium은 지도의 중심과 확대/축소 상태를 반환할 수 있습니다.
map_data = st_folium(m, width='100%', height=600)

# --- 데이터 테이블 표시 (옵션) ---
st.subheader("국가지질공원 데이터")
st.dataframe(geoparks_df[['이름', '위도', '경도', '소개']], use_container_width=True)

st.caption("본 데이터는 예시이며, 실제와 다소 차이가 있을 수 있습니다.")
