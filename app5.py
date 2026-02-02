import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="My健康ログ", page_icon="💊")
st.title("🏥 健康管理ログ")

# --- セッション状態でのデータ保持 ---
if 'health_logs' not in st.session_state:
    st.session_state.health_logs = pd.DataFrame(
        columns=["日付", "薬（飲み）", "薬（塗り）", "血圧（上）", "血圧（下）", "便", "歩数"]
    )

# --- 入力フォーム ---
with st.form("health_form"):
    st.subheader("今日の記録")
    col1, col2 = st.columns(2)
    
    with col1:
        log_date = st.date_input("日付", date.today())
        med_drink = st.checkbox("薬飲んだ？")
        med_apply = st.checkbox("薬塗った？")
        ben = st.checkbox("便 出た？")

    with col2:
        bp_high = st.number_input("血圧（上）", min_value=0, value=120)
        bp_low = st.number_input("血圧（下）", min_value=0, value=80)
        steps = st.number_input("歩数", min_value=0, step=100)

    submitted = st.form_submit_button("記録を保存")

    if submitted:
        new_entry = pd.DataFrame({
            "日付": [log_date],
            "薬（飲み）": ["OK" if med_drink else "ー"],
            "薬（塗り）": ["OK" if med_apply else "ー"],
            "血圧（上）": [bp_high],
            "血圧（下）": [bp_low],
            "便": ["OK" if ben else "ー"],
            "歩数": [steps]
        })
        st.session_state.health_logs = pd.concat([st.session_state.health_logs, new_entry], ignore_index=True)
        st.success("記録しました！")

# --- ランキングと履歴 ---
st.write("---")
tab1, tab2 = st.tabs(["🏆 歩数ランキング", "表形式で見る"])

with tab1:
    st.subheader("たくさん歩いた日 TOP 3")
    if not st.session_state.health_logs.empty:
        top_3 = st.session_state.health_logs.sort_values(by="歩数", ascending=False).head(3)
        for i, (index, row) in enumerate(top_3.iterrows(), 1):
            st.write(f"{i}位: {row['日付']} — **{row['歩数']} 歩**")
    else:
        st.write("データがありません")

with tab2:
    st.subheader("すべての記録")
    st.dataframe(st.session_state.health_logs)

    