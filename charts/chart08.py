# -*- coding: utf-8 -*-
"""08 数值百分比 —— 2021年各区域销量及同比（三段式等长堆叠水平条形）"""
import os
import sys

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

# 保证从任意目录运行都能找到项目模块
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from style_params import setup_canvas, add_headings

# ---------- 1. 输入数据（自上而下：华东、西南、西北、东北、华南、华北） ----------
REGIONS = ['华东', '西南', '西北', '东北', '华南', '华北']
Y_POS = [5, 4, 3, 2, 1, 0]
SALES = [2109, 1369, 1872, 1536, 1946, 4321]                 # 第一段：销量
YOY_LABELS = ['-5.8%', '-17.9%', '-15.9%', '-9.3%', '-20.8%', '-13.6%']

COLOR_SALES = '#0B4F9C'      # 第一段 深蓝
COLOR_FILL = '#7EB3E0'       # 第二段 浅蓝
COLOR_YOY = '#A63A4B'        # 第三段 暗红
BAR_HEIGHT = 0.80
BASE = 4321                  # 第一段 + 第二段固定总长
YOY_W = 1080                 # 第三段固定宽度
TOTAL = BASE + YOY_W         # 每行总长固定 5401
LABEL_PAD = 45               # 段内数值标签距段右端的数据间距

# ---------- 2. 画布、背景与三处文字：统一使用 chart01 参数 ----------
fig, ax = setup_canvas()
add_headings(
    fig,
    '2021年各区域销量及同比情况',
    '各区域商品销量同比去年均有下降，其中华南下降最多，同比下降20.8%',
    '*注：数据来源于公司销售系统，统计日期截至2022.01.01',
)

# ---------- 3. 坐标轴：仅保留 Y 轴类别文字，隐藏 X 轴、刻度短线与网格 ----------
ax.set_xlim(0, TOTAL)
ax.set_ylim(-0.55, 5.55)
ax.set_yticks(Y_POS)
ax.set_yticklabels(REGIONS, fontsize=15, color='#FFFFFF')
ax.set_xticks([])
for spine in ax.spines.values():
    spine.set_visible(False)
ax.tick_params(axis='both', which='both', length=0, pad=8)
ax.grid(False)

# ---------- 4. 三段式无缝堆叠条形 ----------
for yi, sales, yoy in zip(Y_POS, SALES, YOY_LABELS):
    # 第一段：深蓝，宽度 = 销量；数值右端内嵌
    ax.barh(yi, sales, left=0, height=BAR_HEIGHT,
            color=COLOR_SALES, edgecolor='none', zorder=2)
    ax.text(sales - LABEL_PAD, yi, str(sales),
            ha='right', va='center', fontsize=12, color='#FFFFFF', zorder=5)

    # 第二段：浅蓝，宽度 = 4321 - 销量，不写数值
    fill_w = BASE - sales
    if fill_w > 0:
        ax.barh(yi, fill_w, left=sales, height=BAR_HEIGHT,
                color=COLOR_FILL, edgecolor='none', zorder=2)

    # 第三段：暗红，固定宽度 1080，居中显示同比
    ax.barh(yi, YOY_W, left=BASE, height=BAR_HEIGHT,
            color=COLOR_YOY, edgecolor='none', zorder=2)
    ax.text(BASE + YOY_W / 2, yi, yoy,
            ha='center', va='center', fontsize=12, color='#FFFFFF', zorder=5)

# ---------- 5. 保存 ----------
output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'output')
os.makedirs(output_dir, exist_ok=True)
out_path = os.path.join(output_dir, 'chart08_数值百分比.png')
fig.savefig(out_path, facecolor=fig.get_facecolor())
plt.close(fig)
print('saved:', out_path)
