import streamlit as st
import subprocess
import json
import sys

st.title("🎯 KOL 达人评估系统")
st.write("输入达人信息，系统会自动评估并给出评分")

# 创建表单让用户输入达人信息
with st.form("kol_form"):
    st.subheader("达人基本信息")
    kol_name = st.text_input("达人名称", "示例达人")
    
    st.subheader("各维度评分（1-5分）")
    col1, col2 = st.columns(2)
    
    with col1:
        fan_portrait = st.slider("粉丝画像匹配度", 1.0, 5.0, 4.2, 0.1)
        data_health = st.slider("数据健康度", 1.0, 5.0, 4.5, 0.1)
        business_match = st.slider("商业匹配度", 1.0, 5.0, 4.0, 0.1)
    
    with col2:
        content_quality = st.slider("内容质量", 1.0, 5.0, 5.0, 0.1)
        cooperation = st.slider("合作意愿度", 1.0, 5.0, 3.0, 0.1)
    
    # 提交按钮
    submitted = st.form_submit_button("开始评估")

# 当用户提交表单时
if submitted:
    st.success("正在评估中，请稍候...")
    
    # 创建一个进度条
    progress_bar = st.progress(0)
    
    # 模拟评估过程
    for i in range(100):
        # 这里可以添加实际的评估逻辑
        progress_bar.progress(i + 1)
    
    # 计算加权总分（这里用简单的加权平均作为示例）
    weights = {
        'fan_portrait': 0.25,
        'data_health': 0.20,
        'business_match': 0.25,
        'content_quality': 0.20,
        'cooperation': 0.10
    }
    
    weighted_score = (
        fan_portrait * weights['fan_portrait'] +
        data_health * weights['data_health'] +
        business_match * weights['business_match'] +
        content_quality * weights['content_quality'] +
        cooperation * weights['cooperation']
    )
    
    # 根据分数确定推荐等级
    if weighted_score >= 4.5:
        recommendation = "S（强烈推荐）"
        color = "green"
    elif weighted_score >= 4.0:
        recommendation = "A（推荐）"
        color = "green"
    elif weighted_score >= 3.5:
        recommendation = "B（可以考虑）"
        color = "orange"
    elif weighted_score >= 3.0:
        recommendation = "C（需谨慎）"
        color = "orange"
    else:
        recommendation = "D（不推荐）"
        color = "red"
    
    # 显示结果
    st.subheader("🎉 评估结果")
    
    # 创建两列布局
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("达人名称", kol_name)
        st.metric("加权总分", f"{weighted_score:.2f}")
    
    with col2:
        st.metric("推荐等级", recommendation)
    
    # 显示详细评分
    st.subheader("📊 各维度详细评分")
    
    scores_data = {
        "维度": ["粉丝画像匹配度", "数据健康度", "商业匹配度", "内容质量", "合作意愿度"],
        "评分": [fan_portrait, data_health, business_match, content_quality, cooperation],
        "权重": ["25%", "20%", "25%", "20%", "10%"]
    }
    
    import pandas as pd
    df = pd.DataFrame(scores_data)
    st.dataframe(df, use_container_width=True)
    
    # 显示雷达图
    st.subheader("📈 评分雷达图")
    
    import plotly.graph_objects as go
    
    categories = ['粉丝画像', '数据健康', '商业匹配', '内容质量', '合作意愿']
    values = [fan_portrait, data_health, business_match, content_quality, cooperation]
    
    fig = go.Figure(data=go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        line_color='blue'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 5]
            )),
        showlegend=False
    )
    
    st.plotly_chart(fig)
    
    # 显示评估报告
    st.subheader("📋 评估报告摘要")
    
    report = f"""
    ### 达人评估报告
    
    **达人名称：** {kol_name}
    
    **综合评分：** {weighted_score:.2f}/5.0
    
    **推荐等级：** {recommendation}
    
    **优势分析：**
    - 内容质量得分最高：{content_quality}/5
    - 数据健康度良好：{data_health}/5
    
    **改进建议：**
    - 合作意愿度有待提升：{cooperation}/5
    - 建议加强商业匹配度：{business_match}/5
    """
    
    st.markdown(report)
    
    # 提供下载报告的功能
    report_text = f"""
    达人评估报告
    ============
    
    达人名称：{kol_name}
    综合评分：{weighted_score:.2f}
    推荐等级：{recommendation}
    
    各维度得分：
    - 粉丝画像匹配度：{fan_portrait}
    - 数据健康度：{data_health}
    - 商业匹配度：{business_match}
    - 内容质量：{content_quality}
    - 合作意愿度：{cooperation}
    
    评估时间：{pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}
    """
    
    st.download_button(
        label="下载评估报告",
        data=report_text,
        file_name=f"kol_evaluation_{kol_name}.txt",
        mime="text/plain"
    )

# 侧边栏
with st.sidebar:
    st.header("关于")
    st.info("""
    ### KOL 达人评估系统
    
    本系统根据以下5个维度评估达人：
    1. 粉丝画像匹配度
    2. 数据健康度
    3. 商业匹配度
    4. 内容质量
    5. 合作意愿度
    
    每个维度按1-5分评分，系统会自动计算加权总分并给出推荐等级。
    """)
    
    st.header("使用说明")
    st.write("""
    1. 填写达人基本信息
    2. 调整各维度评分滑块
    3. 点击"开始评估"按钮
    4. 查看详细评估报告
    """)