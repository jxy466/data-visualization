# -*- coding: utf-8 -*-
"""06 蝴蝶图 —— 2022年上半年各区域对比去年销量（中间区域名 + 左右分离水平条）"""
import os
import sys

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

# 保证从任意目录运行都能找到项目模块
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from style_params import (
    setup_canvas, add_headings,
    BAR_WIDTH, BASE_X_SPAN, BASE_AXES_W_PX, FIGSIZE, SUBPLOTS_ADJUST,
)

# ---------- 1. 输入数据（自上而下：华南、华北、东北、西北、华东） ----------
REGIONS = ['华南', '华北', '东北', '西北', '华东']
Y_POS = [4, 3, 2, 1, 0]
SALES_2022 = [2238, 1531, 1426, 1321, 1215]   # 左蓝条
SALES_2021 = [2066, 1436, 1531, 1265, 1003]   # 右红条

COLOR_2022 = '#0070C0'
COLOR_2021 = '#E84A6F'
Y_MIN, Y_MAX = -0.6, 4.8
# 以 chart01 柱宽为基准（0.25 / 6.2 × 1056px ≈ 42.58px），略微收细 0.88 倍 ≈ 37.5px；
# 水平条形厚度沿 Y 轴度量，按绘图区高度 434px、Y 跨度 5.4 换算为数据单位 ≈ 0.46623
axes_h_px = FIGSIZE[1] * 100 * (SUBPLOTS_ADJUST['top'] - SUBPLOTS_ADJUST['bottom'])
BAR_HEIGHT_SCALE = 0.88
BAR_HEIGHT = (BAR_WIDTH / BASE_X_SPAN * BASE_AXES_W_PX) * BAR_HEIGHT_SCALE * (Y_MAX - Y_MIN) / axes_h_px
GAP_FROM_CENTER = 0.10
SCALE = 0.85 / 2500.0

# ---------- 2. 画布、背景与三处文字：统一使用 chart01 参数 ----------
fig, ax = setup_canvas()
add_headings(
    fig,
    '2022年上半年各区域对比去年销量',
    '2022年整体销量高于2021年，只有东北区域较2021有所下降',
    '*注：数据来源于公司销售系统，统计日期截至2022.06.30',
)

# ---------- 3. 坐标轴：无边框、无中心线、无刻度与网格 ----------
ax.set_xlim(-1.0, 1.0)
ax.set_ylim(Y_MIN, Y_MAX)
ax.set_xticks([])
ax.set_yticks([])
for spine in ax.spines.values():
    spine.set_visible(False)
ax.tick_params(axis='both', which='both', length=0)
ax.grid(False)

# ---------- 4. 中间区域名称（x=0 居中，15 号白色） ----------
for yi, region in zip(Y_POS, REGIONS):
    ax.text(0, yi, region, ha='center', va='center',
            fontsize=15, color='#FFFFFF', zorder=4)

# ---------- 5. 左右分离水平条与内嵌数值标签 ----------
for yi, v22, v21 in zip(Y_POS, SALES_2022, SALES_2021):
    # 左蓝条：右端固定在 x=-0.10，向左延伸
    w22 = -v22 * SCALE
    ax.barh(yi, w22, left=-GAP_FROM_CENTER, height=BAR_HEIGHT,
            color=COLOR_2022, edgecolor='none', zorder=2)
    left_end = -GAP_FROM_CENTER + w22
    ax.text(left_end + 0.025, yi, str(v22),
            ha='left', va='center', fontsize=12, color='#FFFFFF', zorder=5)

    # 右红条：左端固定在 x=+0.10，向右延伸
    w21 = v21 * SCALE
    ax.barh(yi, w21, left=GAP_FROM_CENTER, height=BAR_HEIGHT,
            color=COLOR_2021, edgecolor='none', zorder=2)
    right_end = GAP_FROM_CENTER + w21
    ax.text(right_end - 0.025, yi, str(v21),
            ha='right', va='center', fontsize=12, color='#FFFFFF', zorder=5)

# ---------- 6. 顶部年份列标题（位于最上方华南条形之上） ----------
YEAR_HEADER_Y = 4.45
ax.text(-0.35, YEAR_HEADER_Y, '2022', ha='center', va='center',
        fontsize=16, color=COLOR_2022, zorder=5)
ax.text(0.35, YEAR_HEADER_Y, '2021', ha='center', va='center',
        fontsize=16, color=COLOR_2021, zorder=5)

# ---------- 7. 保存 ----------
output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'output')
os.makedirs(output_dir, exist_ok=True)
out_path = os.path.join(output_dir, 'chart06_蝴蝶图.png')
fig.savefig(out_path, facecolor=fig.get_facecolor())
plt.close(fig)
print('saved:', out_path)
