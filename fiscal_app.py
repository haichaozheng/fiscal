import pandas as pd
import streamlit as st
import os
import matplotlib.pyplot as plt
import matplotlib

# 设置matplotlib支持中文字体
matplotlib.rcParams['font.sans-serif'] = ['SimHei']
matplotlib.rcParams['axes.unicode_minus'] = False

# 设置页面标题
st.title("国家财政数据分析")

# 添加财政赤字定义和计算公式
st.markdown("""
### 财政赤字定义
财政赤字是指政府在一定时期内（通常为一个财政年度）财政支出超过财政收入的部分。

### 计算公式
财政赤字 = 财政支出 - 财政收入

赤字率 = (财政赤字 / 财政收入) × 100%
""")

# 定义文件路径
revenue_file = "c:/haichao/teaching/2025/quantify_finance/data/national_data/国家财政预算收入.xls"
expense_file = "c:/haichao/teaching/2025/quantify_finance/data/national_data/国家财政支出.xls"

# 检查文件是否存在
if not os.path.exists(revenue_file):
    st.error(f"收入数据文件不存在: {revenue_file}")
else:
    st.success("收入数据文件存在")
    
if not os.path.exists(expense_file):
    st.error(f"支出数据文件不存在: {expense_file}")
else:
    st.success("支出数据文件存在")

# 读取数据
try:
    # 读取财政预算收入数据
    revenue_data = pd.read_excel(revenue_file, skiprows=2)
    
    # 读取财政支出数据
    expense_data = pd.read_excel(expense_file, skiprows=2)
    
    # 显示数据基本信息
    st.subheader("财政预算收入数据")
    st.dataframe(revenue_data.head())
    
    st.subheader("财政支出数据")
    st.dataframe(expense_data.head())
    
    # 数据合并
    st.subheader("合并后的财政数据")
    # 假设两个数据集都有相同的列名用于时间，这里我们使用年份作为关键字段
    # 需要根据实际数据结构调整
    
    # 清理数据：移除空行和不需要的列
    revenue_data_clean = revenue_data.dropna(how='all').iloc[:, :2]  # 只保留前两列
    expense_data_clean = expense_data.dropna(how='all').iloc[:, :2]  # 只保留前两列
    
    # 重命名列以匹配
    revenue_data_clean.columns = ['年份', '预算收入']
    expense_data_clean.columns = ['年份', '财政支出']
    
    # 合并数据
    fiscal_merged = pd.merge(revenue_data_clean, expense_data_clean, on='年份', how='inner')
    
    # 按年份升序排列，确保横坐标日期从远到近
    fiscal_merged = fiscal_merged.sort_values(by='年份', ascending=True)
    
    # 计算财政赤字和赤字率
    # 财政赤字 = 财政支出 - 财政收入
    fiscal_merged['财政赤字'] = fiscal_merged['财政支出'] - fiscal_merged['预算收入']
    fiscal_merged['赤字率'] = (fiscal_merged['财政赤字'] / fiscal_merged['预算收入']) * 100
    
    # 显示合并后的数据
    st.dataframe(fiscal_merged)
    
    # 可视化
    st.subheader("财政数据可视化")
    
    # 创建图表
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # 绘制预算收入和财政支出
    ax.plot(fiscal_merged['年份'], fiscal_merged['预算收入'], marker='o', label='预算收入')
    ax.plot(fiscal_merged['年份'], fiscal_merged['财政支出'], marker='s', label='财政支出')
    
    # 添加趋势线
    import numpy as np
    z1 = np.polyfit(range(len(fiscal_merged)), fiscal_merged['预算收入'], 1)
    p1 = np.poly1d(z1)
    ax.plot(fiscal_merged['年份'], p1(range(len(fiscal_merged))), "--", color='blue', label='预算收入趋势线')
    
    z2 = np.polyfit(range(len(fiscal_merged)), fiscal_merged['财政支出'], 1)
    p2 = np.poly1d(z2)
    ax.plot(fiscal_merged['年份'], p2(range(len(fiscal_merged))), "--", color='orange', label='财政支出趋势线')
    
    # 设置图表属性
    ax.set_xlabel('年份')
    ax.set_ylabel('金额')
    ax.set_title('国家财政收入与支出趋势')
    ax.legend()
    ax.grid(True)
    # 优化横坐标显示，每隔12个月显示一个标签
    ax.set_xticks(fiscal_merged['年份'][::12])
    plt.setp(ax.get_xticklabels(), rotation=45, ha='right')
    
    # 在Streamlit中显示图表
    st.pyplot(fig)
    
    # 财政赤字可视化
    st.subheader("财政赤字可视化")
    
    # 创建赤字图表
    fig2, ax2 = plt.subplots(figsize=(12, 6))
    
    # 绘制财政赤字
    ax2.bar(fiscal_merged['年份'], fiscal_merged['财政赤字'], color=['red' if x < 0 else 'blue' for x in fiscal_merged['财政赤字']])
    
    # 添加趋势线
    z3 = np.polyfit(range(len(fiscal_merged)), fiscal_merged['财政赤字'], 1)
    p3 = np.poly1d(z3)
    ax2.plot(fiscal_merged['年份'], p3(range(len(fiscal_merged))), "--", color='green', label='财政赤字趋势线')
    
    # 设置图表属性
    ax2.set_xlabel('年份')
    ax2.set_ylabel('财政赤字')
    ax2.set_title('国家财政赤字情况')
    ax2.legend()
    ax2.grid(True, axis='y')
    # 优化横坐标显示，每隔12个月显示一个标签
    ax2.set_xticks(fiscal_merged['年份'][::12])
    plt.setp(ax2.get_xticklabels(), rotation=45, ha='right')
    
    # 在Streamlit中显示图表
    st.pyplot(fig2)
    
    # 赤字率可视化
    st.subheader("赤字率可视化")
    
    # 创建赤字率图表
    fig3, ax3 = plt.subplots(figsize=(12, 6))
    
    # 绘制赤字率
    ax3.plot(fiscal_merged['年份'], fiscal_merged['赤字率'], marker='d', color='orange')
    
    # 添加趋势线
    z4 = np.polyfit(range(len(fiscal_merged)), fiscal_merged['赤字率'], 1)
    p4 = np.poly1d(z4)
    ax3.plot(fiscal_merged['年份'], p4(range(len(fiscal_merged))), "--", color='purple', label='赤字率趋势线')
    
    # 设置图表属性
    ax3.set_xlabel('年份')
    ax3.set_ylabel('赤字率 (%)')
    ax3.set_title('国家财政赤字率变化')
    ax3.legend()
    ax3.grid(True)
    # 优化横坐标显示，每隔12个月显示一个标签
    ax3.set_xticks(fiscal_merged['年份'][::12])
    plt.setp(ax3.get_xticklabels(), rotation=45, ha='right')
    
    # 在Streamlit中显示图表
    st.pyplot(fig3)
    
except Exception as e:
    st.error(f"读取或处理数据时出错: {str(e)}")