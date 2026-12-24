# -*- coding: utf-8 -*-
"""07 蝴蝶图（占比版）—— 2022Q1 各区域销售目标完成率对比（中间区域名 + 两侧分离水平条 + 固定百分比列）"""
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

# ---------- 1. 输入数据（自上而下：华东、西北、东北、华北、华南） ----------
REGIONS = ['华东', '西北', '东北', '华北', '华南']
Y_POS = [4, 3, 2, 1, 0]
SHARE_2022 = [36, 31, 18, 13, 9]   # 左蓝条（%）
SHARE_2021 = [42, 26, 19, 12, 5]   # 右红条（%）

COLOR_2022 = '#0070C0'
COLOR_2021 = '#E84A6F'
Y_MIN, Y_MAX = -0.6, 4.8
# 条形厚度与 chart06 完全一致：以 chart01 柱宽（0.25 / 6.2 × 1056px ≈ 42.58px）为基准，
# 沿用 chart06 的 0.88 收细系数 → 约 37.5px；同 Y 跨度 5.4、绘图区高 434px → 0.46623
axes_h_px = FIGSIZE[1] * 100 * (SUBPLOTS_ADJUST['top'] - SUBPLOTS_ADJUST['bottom'])
BAR_HEIGHT_SCALE = 0.88
BAR_HEIGHT = (BAR_WIDTH / BASE_X_SPAN * BASE_AXES_W_PX) * BAR_HEIGHT_SCALE * (Y_MAX - Y_MIN) / axes_h_px
GAP_FROM_CENTER = 0.08             # 条形靠近中心一侧与 x=0 的间距
WIDTH_PER_PCT = 1.75 / 100.0       # 1% -> 0.0175 数据单位
LEFT_LABEL_X = -0.92               # 左侧 2022 百分比固定列（右对齐）
RIGHT_LABEL_X = 0.92               # 右侧 2021 百分比固定列（左对齐）

# ---------- 2. 画布、背景与三处文字：统一使用 chart01 参数 ----------
fig, ax = setup_canvas()
add_headings(
    fig,
    '2022年第一季度销售目标完成情况',
    '华东区域完成率最高达到36%，但是相比去年的42%有所下降',
    '*注：数据来源于公司销售系统，统计日期截至2022.03.31',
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

# ---------- 5. 左右分离水平条 ----------
for yi, p22, p21 in zip(Y_POS, SHARE_2022, SHARE_2021):
    # 左蓝条：右端固定在 x=-0.08，向左生长
    ax.barh(yi, -p22 * WIDTH_PER_PCT, left=-GAP_FROM_CENTER, height=BAR_HEIGHT,
            color=COLOR_2022, edgecolor='none', zorder=2)
    # 右红条：左端固定在 x=+0.08，向右生长
    ax.barh(yi, p21 * WIDTH_PER_PCT, left=GAP_FROM_CENTER, height=BAR_HEIGHT,
            color=COLOR_2021, edgecolor='none', zorder=2)

# ---------- 6. 百分比标签列：固定 x 对齐成一列（12 号白色，垂直居中） ----------
for yi, p22, p21 in zip(Y_POS, SHARE_2022, SHARE_2021):
    ax.text(LEFT_LABEL_X, yi, f'{p22}%', ha='right', va='center',
            fontsize=12, color='#FFFFFF', zorder=5)
    ax.text(RIGHT_LABEL_X, yi, f'{p21}%', ha='left', va='center',
            fontsize=12, color='#FFFFFF', zorder=5)

# ---------- 7. 保存 ----------
output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'output')
os.makedirs(output_dir, exist_ok=True)
out_path = os.path.join(output_dir, 'chart07_蝴蝶图_占比.png')
fig.savefig(out_path, facecolor=fig.get_facecolor())
plt.close(fig)
print('saved:', out_path)
