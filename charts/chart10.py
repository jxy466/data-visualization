# -*- coding: utf-8 -*-
"""10 甘特图 —— 2022年化妆品类目采购项目进度（顶部日期轴 + 双色完成度任务条 + 条内百分比）"""
import os
import sys
from datetime import datetime

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

# 保证从任意目录运行都能找到项目模块
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from style_params import (
    setup_canvas, TITLE,
    BAR_WIDTH, BASE_X_SPAN, BASE_AXES_W_PX, FIGSIZE, SUBPLOTS_ADJUST,
)

# ---------- 1. 输入数据（自上而下：制定计划 -> 项目总结） ----------
TASKS = ['制定计划', '方案设计', '资源调配', '第一阶段', '第二阶段', '第三阶段', '项目总结']
Y_POS = [6, 5, 4, 3, 2, 1, 0]
STARTS = [
    datetime(2022, 3, 1), datetime(2022, 3, 13), datetime(2022, 3, 22),
    datetime(2022, 4, 2), datetime(2022, 4, 16), datetime(2022, 5, 11),
    datetime(2022, 5, 26),
]
ENDS = [
    datetime(2022, 3, 12), datetime(2022, 3, 21), datetime(2022, 4, 1),
    datetime(2022, 4, 15), datetime(2022, 5, 10), datetime(2022, 5, 25),
    datetime(2022, 6, 2),
]
PROGRESS = [0.51, 0.32, 0.21, 0.85, 0.36, 0.68, 0.68]
BAR_LABELS = ['51%', '32%', '21%', '85%', '36%', '68%', '68%']
TICK_DATES = [
    datetime(2022, 3, 1), datetime(2022, 3, 16), datetime(2022, 3, 31),
    datetime(2022, 4, 15), datetime(2022, 4, 30), datetime(2022, 5, 15),
    datetime(2022, 5, 30), datetime(2022, 6, 14),
]
TICK_LABELS = ['2022/3/1', '2022/3/16', '2022/3/31', '2022/4/15',
               '2022/4/30', '2022/5/15', '2022/5/30', '2022/6/14']

COLOR_BASE = '#0070C0'      # 任务条全程底色（深蓝）
COLOR_PROGRESS = '#00A2E8'  # 已完成部分叠加色（亮蓝）
Y_MIN, Y_MAX = -0.6, 6.6
# 条形厚度与 chart01 柱宽视觉等宽：以 0.25 / 6.2 × 1056px ≈ 42.58px 为基准，
# 沿用 chart06 的 0.88 收细系数 → 约 37.5px；按绘图区高 434px、Y 跨度 7.2 换算得 0.62
axes_h_px = FIGSIZE[1] * 100 * (SUBPLOTS_ADJUST['top'] - SUBPLOTS_ADJUST['bottom'])
BAR_HEIGHT_SCALE = 0.88
BAR_HEIGHT = (BAR_WIDTH / BASE_X_SPAN * BASE_AXES_W_PX) * BAR_HEIGHT_SCALE * (Y_MAX - Y_MIN) / axes_h_px

# ---------- 2. 画布、背景与主标题：统一使用 chart01 参数（原图无副标题/注释，留空） ----------
fig, ax = setup_canvas()
fig.text(s='2022年化妆品类目采购项目进度', **TITLE)

# ---------- 3. 坐标轴：Y 轴任务名在左，日期刻度与标签在顶部 ----------
ax.set_xlim(datetime(2022, 2, 28), datetime(2022, 6, 15))
ax.set_ylim(Y_MIN, Y_MAX)
ax.set_yticks(Y_POS)
ax.set_yticklabels(TASKS, fontsize=15, color='#FFFFFF')
ax.xaxis.tick_top()
ax.set_xticks(TICK_DATES)
ax.set_xticklabels(TICK_LABELS, fontsize=12, color='#FFFFFF')

for spine in ax.spines.values():
    spine.set_visible(False)
ax.tick_params(axis='both', which='both', length=0)
ax.tick_params(axis='x', which='both', top=True, labeltop=True,
               bottom=False, labelbottom=False, pad=8, colors='#FFFFFF')
ax.tick_params(axis='y', which='both', pad=2)

# 顶部每个日期对应一条贯穿上下的竖向虚线网格
ax.set_axisbelow(True)
ax.grid(False)
ax.grid(axis='x', linestyle='--', linewidth=2.5, alpha=0.4, color='#808080')
for gl in ax.xaxis.get_gridlines():
    gl.set_visible(True)
    gl.set_linestyle('--')
    gl.set_linewidth(2.5)
    gl.set_color('#808080')
    gl.set_alpha(0.4)

# ---------- 4. 双色任务条：深蓝全程底条 + 亮蓝完成段叠加，条内居中仅显示百分比 ----------
for yi, start, end, progress, label in zip(Y_POS, STARTS, ENDS, PROGRESS, BAR_LABELS):
    duration = end - start
    ax.barh(yi, duration, left=start, height=BAR_HEIGHT,
            color=COLOR_BASE, edgecolor='none', zorder=3)
    ax.barh(yi, duration * progress, left=start, height=BAR_HEIGHT,
            color=COLOR_PROGRESS, edgecolor='none', zorder=4)
    ax.text(start + duration / 2, yi, label,
            ha='center', va='center', fontsize=12, color='#FFFFFF', zorder=5)

# ---------- 5. 保存 ----------
output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'output')
os.makedirs(output_dir, exist_ok=True)
out_path = os.path.join(output_dir, 'chart10_甘特图.png')
fig.savefig(out_path, facecolor=fig.get_facecolor())
plt.close(fig)
print('saved:', out_path)
