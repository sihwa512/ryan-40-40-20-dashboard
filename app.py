import streamlit as st
import pandas as pd
import plotly.express as px

# 設定網頁標題與寬版顯示
st.set_page_config(page_title="Sihwa 資本 - 40-40-20 投資儀表板", layout="wide")
st.title("Sihwa 資本 | 雷恩 40-40-20 槓桿平衡投資法")
st.markdown("---")

# 區塊一：資產配置
st.header("🟡 區塊一：資產配置圓餅圖")
st.write("您可直接於下方表格修改最新總市值，圓餅圖將即時連動更新：")

# 預設資料庫 
data = {
    "資產類別": ["原型底倉 (00662A)", "原型加碼倉", "正2攻擊 (00670L)", "絕對保命金 (00865B)", "撤退備戰金 (台幣)"],
    "目標比例": ["40%", "0%", "40%", "20%", "0%"],
    "總市值": [11170050, 988500, 0, 7264500, 4309152]
}
df = pd.DataFrame(data)

# 讓網頁產生可編輯的表格
edited_df = st.data_editor(df, use_container_width=True)

# 繪製互動式圓餅圖
fig = px.pie(edited_df, values='總市值', names='資產類別', 
             title='目前資金水位與比例監控',
             color_discrete_sequence=px.colors.sequential.Teal)
st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# 區塊二：雙核雷達
st.header("🔴 區塊二：雙核雷達警報器 (240 SMA 監控)")
col1, col2 = st.columns(2)

with col1:
    st.metric(label="00662A 距離年線偏離率", value="5.73%", delta="在年線之上", delta_color="normal")
with col2:
    st.success("🟩 系統判定：安全，持股續抱")
    st.warning("🟥 提示：若跌破年線 -3%，請無情清空正2轉備戰現金")

st.markdown("---")

# 區塊三：微笑曲線
st.header("🔵 區塊三：熊市微笑曲線打點表")
st.write("跌破年線後，依跌幅階梯分批買入原型底倉：")

col_a, col_b = st.columns(2)
with col_a:
    st.subheader("📉 左側下跌段")
    st.checkbox("-8% (投入 5%)")
    st.checkbox("-10% (投入 5%)")
    st.checkbox("-15% (投入 5%)")
    st.checkbox("-20% (投入 5%)")
    st.checkbox("-25% (投入 5%)")
    st.checkbox("-30% (投入 5%)")

with col_b:
    st.subheader("📈 右側上漲段")
    st.checkbox("從 -8% 反彈 (投入 2%)")
    st.checkbox("從 -10% 反彈 (投入 2%)")
    st.checkbox("從 -15% 反彈 (投入 2%)")
    st.checkbox("從 -20% 反彈 (投入 2%)")
    st.checkbox("從 -25% 反彈 (投入 2%)")
    st.checkbox("從 -30% 反彈 (投入 2%)")

st.error("🛑 跌破 -30% 深淵：停止加碼，進入冬眠模式保護現金！")
