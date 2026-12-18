# -*- coding: utf-8 -*-
"""05 部分层叠柱形图 —— 2021年至今季度销售额(万)和利润额(万)（系列重叠 50%）"""
import os
import sys

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

# 保证从任意目录运行都能找到项目模块
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ---------- 1. 输入数据 ----------
X_LABELS = ['2021Q1', 'Q2', 'Q3', 'Q4', '2022Q1', 'Q2']
REVENUE = [3121, 4086, 4321, 4601, 4936, 4231]   # 销售额（蓝柱）
PROFIT = [1020, 1421, 1502, 1623, 1781, 1432]    # 利润额（粉红柱）
COLOR_REVENUE = '#0070C0'
COLOR_PROFIT = '#E84A6F'

# ---------- 2. 全局字体配置（chart01 参数） ----------
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# ---------- 3. 画布与背景（chart01 参数） ----------
BG_COLOR = '#171E3A'
fig, ax = plt.subplots(figsize=(12, 7))
fig.patch.set_facecolor(BG_COLOR)
ax.set_facecolor(BG_COLOR)
fig.subplots_adjust(left=0.08, right=0.96, top=0.80, bottom=0.18)

# ---------- 4. 坐标轴（按 chart05 要求：无 Y 轴刻度数字、无水平网格线，仅柱底细基线） ----------
x = np.arange(len(X_LABELS))
BAR_W = 0.18            # 单柱宽（约 29px）
OVERLAP = 1 / 3         # 系列重叠比例 ≈ 1/3（Excel Series Overlap ≈ 33%）
OFFSET = BAR_W * (1 - OVERLAP) / 2   # = BAR_W/3 = 0.06：蓝柱左移、红柱右移
# 重叠宽 = BAR_W - 2*OFFSET = 0.06（柱宽 1/3）；整组视觉宽 = 0.30，中心仍在 x

# 像素换算基准（供标签间距与右侧图例使用）
x_span = 5.9 - (-0.6)
y_span = 5600
axes_w_px = 12 * fig.dpi * (0.96 - 0.08)
axes_h_px = 12 * fig.dpi * (0.80 - 0.18)
dx_per_px = x_span / axes_w_px
dy_per_px = y_span / axes_h_px

ax.set_xlim(-0.6, 5.9)
ax.set_ylim(0, 5600)    # 略高于最高值 4936，给顶部数值标签留出空间
ax.set_xticks(x)
ax.set_xticklabels(X_LABELS, fontsize=15, color='#FFFFFF')
ax.set_yticks([])
ax.tick_params(axis='both', which='both', length=0, colors='#FFFFFF')
ax.tick_params(axis='x', which='both', pad=12)   # X 标签与底部基线留出距离

for spine in ax.spines.values():
    spine.set_visible(False)

# 仅保留柱底一条细水平基线（深灰蓝）
ax.axhline(0, color='#4E5880', linewidth=1.2, zorder=1)
ax.grid(False)

# ---------- 5. 双系列部分层叠柱：蓝柱在后(zorder=2)、红柱在前(zorder=3) ----------
ax.bar(x - OFFSET, REVENUE, width=BAR_W, color=COLOR_REVENUE,
       edgecolor='none', zorder=2)
ax.bar(x + OFFSET, PROFIT, width=BAR_W, color=COLOR_PROFIT,
       edgecolor='none', zorder=3)

# ---------- 6. 柱顶数值标签（chart01 字号 12 白色，与柱顶间距 3px） ----------
LABEL_OFFSET = 3 * dy_per_px
for xi, rv, pf in zip(x, REVENUE, PROFIT):
    # 蓝柱标签：蓝柱顶正上方居中
    ax.text(xi - OFFSET, rv + LABEL_OFFSET, str(rv),
            ha='center', va='bottom', fontsize=12, color='#FFFFFF', zorder=5)
    # 红柱标签：红柱顶正上方居中，zorder 高于蓝柱，不被蓝柱遮挡
    ax.text(xi + OFFSET, pf + LABEL_OFFSET, str(pf),
            ha='center', va='bottom', fontsize=12, color='#FFFFFF', zorder=6)

# ---------- 7. 右侧图例：两个上下垂直堆叠的矩形框（销售额 / 利润额） ----------
BOX_W = 0.60                     # 两框同宽 ≈ 97px（收紧）
BOX_H = 32 * dy_per_px           # 框高 32px
BOX_GAP = 8 * dy_per_px          # 上下框间距 8px
LEGEND_CX = 5.46                 # 最右侧 Q2 柱子右侧 / 中上部右侧
UPPER_BOTTOM = 3200              # 上框（销售额）底边：比上一版略下移
LOWER_BOTTOM = UPPER_BOTTOM - BOX_H - BOX_GAP

for bottom, text, edge in (
    (UPPER_BOTTOM, '销售额', COLOR_REVENUE),
    (LOWER_BOTTOM, '利润额', COLOR_PROFIT),
):
    ax.add_patch(Rectangle(
        (LEGEND_CX - BOX_W / 2, bottom), BOX_W, BOX_H,
        facecolor='#202850', edgecolor=edge, linewidth=1.0,
        alpha=0.95, zorder=6,
    ))
    ax.text(LEGEND_CX, bottom + BOX_H / 2, text,
            ha='center', va='center', fontsize=12, color='#FFFFFF', zorder=7)

# ---------- 8. 三处文字：复用 chart01 的左对齐参数 ----------
fig.text(0.042616, 0.95, '2021年至今季度销售额(万)和利润额(万)',
         fontsize=26, fontweight='bold', color='#FFFFFF',
         ha='left', va='top')
fig.text(0.042616, 0.885, '2022年第二季度销售额首次出现下降，降幅达到15%',
         fontsize=20, fontweight='normal', color='#FFFFFF',
         ha='left', va='top')
fig.text(0.042616, 0.055, '*注：数据来源于公司销售系统，统计日期截至2022.06.30',
         fontsize=14, color='#A0A8B8',
         ha='left', va='bottom')

# ---------- 9. 保存 ----------
output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'output')
os.makedirs(output_dir, exist_ok=True)
out_path = os.path.join(output_dir, 'chart05_季度销售额与利润额.png')
fig.savefig(out_path, facecolor=fig.get_facecolor())
plt.close(fig)
print('saved:', out_path)
