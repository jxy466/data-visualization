# -*- coding: utf-8 -*-
"""04 标注柱形图 —— 2021年商品销量情况（逐点配色 + 悬浮尖角标注气泡）"""
import os
import sys

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, Polygon

# 保证从任意目录运行都能找到项目模块
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ---------- 1. 输入数据 ----------
X_LABELS = ['口红', '面膜', '隔离', '防晒', '精华', '面霜', '眼影', '气垫']
Y_VALUES = [9221, 5102, 6571, 5760, 6321, 8612, 2645, 5321]
COLORS = ['#63B0D5', '#429C88', '#E96B4B', '#F7BE00',
          '#00A2E8', '#1372C4', '#4B56E8', '#4A53B5']

# ---------- 2. 全局字体配置（沿用 chart01：Microsoft YaHei 优先，支持真粗体） ----------
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# ---------- 3. 画布与背景（保留 chart04 专属背景色 #171E3A） ----------
BG_COLOR = '#171E3A'
fig, ax = plt.subplots(figsize=(12, 7))
fig.patch.set_facecolor(BG_COLOR)
ax.set_facecolor(BG_COLOR)
fig.subplots_adjust(left=0.08, right=0.96, top=0.80, bottom=0.18)

# ---------- 4. 坐标轴与网格（其余参数全部沿用 chart01） ----------
x = np.arange(len(X_LABELS))
ax.set_ylim(0, 10000)
ax.set_yticks(np.arange(0, 10001, 2000))
ax.set_xticks(x)
ax.set_xticklabels(X_LABELS, fontsize=15, color='#FFFFFF')
ax.set_yticklabels([str(v) for v in range(0, 10001, 2000)], fontsize=12, color='#FFFFFF')
ax.set_xlim(-0.6, 7.6)
ax.set_autoscale_on(False)

for spine in ax.spines.values():
    spine.set_visible(False)
ax.tick_params(axis='both', which='both', length=0, colors='#FFFFFF')
ax.tick_params(axis='x', which='both', pad=12)  # X 标签与 y=0 网格线留出距离

# Y 轴水平虚线网格：线宽 2.5 / 透明度 0.4 / #808080，含 y=0 全部一致
ax.grid(axis='y', linestyle='--', linewidth=2.5, color='#808080', alpha=0.4)
ax.set_axisbelow(True)
for gl in ax.yaxis.get_gridlines():
    gl.set_visible(True)
    gl.set_linestyle('--')
    gl.set_linewidth(2.5)
    gl.set_color('#808080')
    gl.set_alpha(0.4)

# ---------- 5. 柱子：直角纯色、无渐变、无描边 ----------
# chart01 柱宽 0.25（数据单位）在 xlim 跨度 6.2 下约 42.58px；
# chart04 的 xlim 跨度为 8.2，按同比例换算为 0.25*8.2/6.2≈0.330645，视觉宽度与 chart01 一致
width = 0.25 * 8.2 / 6.2  # ≈ 0.330645
ax.bar(x, Y_VALUES, width=width, color=COLORS, edgecolor='none', zorder=3)

# ---------- 6. 悬浮尖角标注气泡：紧凑矩形 + 底部向下等腰三角形（Polygon） ----------
# 按像素换算到数据坐标，保证矩形、三角与间距在任何画布比例下视觉准确
x_span = ax.get_xlim()[1] - ax.get_xlim()[0]      # 8.2
y_span = 10000
fig_w_in, fig_h_in = fig.get_size_inches()
axes_w_px = fig_w_in * fig.dpi * (0.96 - 0.08)
axes_h_px = fig_h_in * fig.dpi * (0.80 - 0.18)
dx_per_px = x_span / axes_w_px
dy_per_px = y_span / axes_h_px

bar_w_px = width / dx_per_px                       # 柱宽对应像素 ≈ 32px
BOX_W = (bar_w_px * 1.2) * dx_per_px               # 矩形宽 ≈ 柱宽 1.2 倍
BOX_H = 24 * dy_per_px                             # 矩形高 24px
TRI_W = 10 * dx_per_px                             # 三角底边宽 10px
TRI_H = 6 * dy_per_px                              # 三角高 6px
TIP_GAP = 3 * dy_per_px                            # 三角尖与柱顶留 3px 空隙（不粘连）

for xi, v, c in zip(x, Y_VALUES, COLORS):
    tip_y = v + TIP_GAP                            # 向下尖角顶点（指向柱顶中心）
    box_bottom = tip_y + TRI_H                     # 矩形底边（与三角底边贴合）
    box_left = xi - BOX_W / 2

    # 紧凑矩形：与该柱同色、无边框、不透明
    ax.add_patch(Rectangle(
        (box_left, box_bottom), BOX_W, BOX_H,
        facecolor=c, edgecolor='none', zorder=6,
    ))
    # 底边正中心向下的等腰三角形：底边贴合矩形底边，尖角朝下
    ax.add_patch(Polygon(
        [(xi - TRI_W / 2, box_bottom),
         (xi + TRI_W / 2, box_bottom),
         (xi, tip_y)],
        closed=True, facecolor=c, edgecolor='none', zorder=6,
    ))
    # 框内白色加粗数值（chart01 字号 12）
    ax.text(xi, box_bottom + BOX_H / 2, str(v),
            ha='center', va='center', fontsize=12, fontweight='bold',
            color='#FFFFFF', zorder=7)

# ---------- 7. 三处文字：左边缘严格对齐 Y 轴 "10000" 标签（figure x=0.034282） ----------
fig.text(0.034282, 0.95, '2021年商品销量情况',
         fontsize=26, fontweight='bold', color='#FFFFFF',
         ha='left', va='top')
fig.text(0.034282, 0.885, '口红销量最好达9221，是眼影最低值2645近3.5倍',
         fontsize=20, fontweight='normal', color='#FFFFFF',
         ha='left', va='top')
fig.text(0.034282, 0.055, '*注：数据来源于公司销售系统，统计日期截至2022.08.31',
         fontsize=14, color='#A0A8B8',
         ha='left', va='bottom')

# ---------- 8. 保存 ----------
output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'output')
os.makedirs(output_dir, exist_ok=True)
out_path = os.path.join(output_dir, 'chart04_标注柱形图.png')
fig.savefig(out_path, facecolor=fig.get_facecolor())
plt.close(fig)
print('saved:', out_path)
