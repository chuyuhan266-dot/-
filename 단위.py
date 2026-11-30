
import streamlit as st



# 사이드바
st.sidebar.header("[단위 선택]")
st.sidebar.write("변환할 단위를 선택하세요")
unit = st.sidebar.radio("단위", ["길이", "온도", "무게"])

# 메인 화면
# 메인 화면
st.markdown(
    "<h1 style='text-align: center;'>만능 단위 변환기</h1>",
    unsafe_allow_html=True
)

st.write("길이, 온도, 무게의 단위를 쉽고 편리하게 변환할 수 있는 웹 프로그램입니다.")

st.divider()

# 단위 선택
if unit == "길이":
    units = ["인치", "센티미터"]
    st.subheader("길이 변환 : 인치 <-> 센티미터")

elif unit == "온도":
    units = ["화씨", "섭씨"]
    st.subheader("온도 변환 : 화씨 <-> 섭씨")

else:
    units = ["킬로그램", "파운드"]
    st.subheader("무게 변환 : 킬로그램 <-> 파운드")

# 변환할 값 입력
value = st.number_input("변환할 값을 입력하세요", value=100)

# 화면을 두 영역으로 분할
col1, col2 = st.columns(2)

with col1:
    input_unit = st.radio("입력단위", units)

with col2:
    output_unit = st.radio("출력단위", units, index=1)

# 변환 버튼
if st.button("변환하기"):

    if input_unit == output_unit:
        result = value

    elif unit == "길이":
        if input_unit == "인치":
            result = value * 2.54
        else:
            result = value / 2.54

    elif unit == "온도":
        if input_unit == "섭씨":
            result = value * 1.8 + 32
        else:
            result = (value - 32) / 1.8

    elif unit == "무게":
        if input_unit == "킬로그램":
            result = value * 2.20
        else:
            result = value / 2.20

    st.success(
        f"결과 : {value} {input_unit} = "
        f"{result:.2f} {output_unit}"
    )
