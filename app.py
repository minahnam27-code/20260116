import streamlit as st 
import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns 

# 1. 한글 폰트 설정
plt.rcParams['font.family'] = 'Malgun Gothic' 
plt.rcParams['axes.unicode_minus'] = False

st.title("국세청 근로소득 데이터 분석기")

# 2. 경로 설정
file_path = "data/국세청_근로소득 백분위(천분위) 자료_20241231.csv"

try: 
    # 3. 데이터 로드
    df = pd.read_csv(file_path, encoding='cp949')
    st.success("파일이 성공적으로 로드되었습니다.")

    # 4. 데이터 미리 보기
    st.subheader("데이터 확인하기")
    st.dataframe(df.head(10)) 

    st.subheader("항목별 분포 그래프")
    
    # 5. 숫자형 데이터가 있는 컬럼만 필터링 (가장 중요한 부분!)
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

    if numeric_cols:
        selected_col = st.selectbox("분석할 항목(숫자 데이터)을 선택하세요:", numeric_cols)
        
        # 6. 그래프 그리기
        fig, ax = plt.subplots(figsize=(10, 5))
        sns.histplot(df[selected_col], ax=ax, color='#cc00ff', bins=30, kde=True)
        
        plt.title(f"[{selected_col}] 분포")
        plt.xlabel(selected_col)
        plt.ylabel("빈도수")
        
        # 7. Streamlit에 그래프 표시
        st.pyplot(fig) 
    else:
        st.warning("데이터프레임에 분석 가능한 숫자 데이터가 없습니다.")

# 8. 예외 처리 (try문과 들여쓰기 라인이 같아야 함)
except FileNotFoundError:
    st.error("❌ 파일을 찾을 수 없습니다. 경로를 확인해주세요.")
except Exception as e:
    st.error(f"❌ 오류가 발생했습니다: {e}")