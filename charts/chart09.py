# -*- coding: utf-8 -*-
"""09 对比柱形图 —— 商品 2021/2022 销量分组柱 + 白色差值箭头 + 蓝色顶部连线"""
import os
import sys

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

# 保证从任意目录运行都能找到项目模块
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from style_params import setup_canvas, add_headings, bar_width_for_axes

# ---------- 1. 输入数据 ----------
PRODUCTS = ['口红', '面膜', '隔离', '防晒', '精华']
SALES_2021 = [3568, 4135, 4436, 4106, 4936]   # 左柱 深蓝
SALES_2022 = [2569, 3241, 2965, 3209, 3541]   # 右柱 浅蓝
DIFF = [999, 894, 1471, 897, 1395]

COLOR_2021 = '#0070C0'
COLOR_2022 = '#7EB3E0'
X_LEFT, X_RIGHT = -0.55, 4.80
# 单柱宽按 chart01 像素等宽换算：0.25 × (x_span / 6.2) ≈ 0.21573 → 42.58px（与 chart01 完全一致）
BAR_W = bar_width_for_axes(X_RIGHT - X_LEFT)
BAR_GAP = 0.04                # 同组两柱的小间隙（≈7.7px），组间 1.0 保留明显空白
HALF_STEP = (BAR_W + BAR_GAP) / 2

# ---------- 2. 画布、背景与三处文字：统一使用 chart01 参数 ----------
fig, ax = setup_canvas()
add_headings(
    fig,
    '2022年商品对比去年销售情况',
    '商品整体比去年销量有所下降，其中隔离下降最多，下降33%',
    '*注：数据来源于公司销售系统，统计日期截至2022.01.01',
)

# ---------- 3. 坐标轴：无边框、无 Y 轴数字与网格，保留 y=0 细基线 ----------
x = np.arange(len(PRODUCTS))
ax.set_xlim(X_LEFT, X_RIGHT)
ax.set_ylim(0, 5800)
ax.set_xticks(x)
ax.set_xticklabels(PRODUCTS, fontsize=15, color='#FFFFFF')
ax.set_yticks([])
for spine in ax.spines.values():
    spine.set_visible(False)
ax.tick_params(axis='both', which='both', length=0, pad=12)
ax.grid(False)
ax.axhline(0, color='#4E5880', linewidth=1.2, zorder=1)

# ---------- 4. 分组柱：左 2021 深蓝、右 2022 浅蓝 ----------
ax.bar(x - HALF_STEP, SALES_2021, width=BAR_W, color=COLOR_2021,
       edgecolor='none', zorder=2)
ax.bar(x + HALF_STEP, SALES_2022, width=BAR_W, color=COLOR_2022,
       edgecolor='none', zorder=2)

# ---------- 5. 数值标签 + 差值箭头 + 蓝色顶部连线 ----------
for xi, v21, v22, diff in zip(x, SALES_2021, SALES_2022, DIFF):
    # 2021 柱顶上方白字
    ax.text(xi - HALF_STEP, v21 + 40, str(v21),
            ha='center', va='bottom', fontsize=12, color='#FFFFFF', zorder=6)
    # 2022 浅蓝柱内部顶端居中白字
    ax.text(xi + HALF_STEP, v22 - 55, str(v22),
            ha='center', va='top', fontsize=12, color='#FFFFFF', zorder=6)

    # 白色差值箭头：位于 2022 柱顶中心，从 2022 高度竖直向上指到 2021 柱顶高度
    x_arrow = xi + HALF_STEP
    ax.annotate('', xy=(x_arrow, v21), xytext=(x_arrow, v22),
                arrowprops=dict(arrowstyle='-|>', color='#FFFFFF', lw=1.6,
                                mutation_scale=12, shrinkA=0, shrinkB=0),
                zorder=5)
    # 顶部蓝色连接线：从 2021 柱顶中心水平延伸到箭头竖线顶端
    ax.plot([xi - HALF_STEP, x_arrow], [v21, v21],
            color=COLOR_2021, linewidth=1.6, solid_capstyle='butt', zorder=4)
    # 箭头右侧差值
    ax.text(x_arrow + 0.05, (v21 + v22) / 2, str(diff),
            ha='left', va='center', fontsize=12, color='#FFFFFF', zorder=6)

# ---------- 6. 图例：绘图区左上角横向排列色块 ----------
handles = [
    Patch(facecolor=COLOR_2021, edgecolor='none', label='2021销量'),
    Patch(facecolor=COLOR_2022, edgecolor='none', label='2022销量'),
]
ax.legend(handles=handles, loc='upper left', bbox_to_anchor=(0.0, 1.0),
          ncol=2, frameon=False, fontsize=12, labelcolor='#FFFFFF',
          handlelength=1.0, handleheight=0.9, handletextpad=0.5,
          columnspacing=1.5, borderaxespad=0.3, borderpad=0.0)

# ---------- 7. 保存 ----------
output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'output')
os.makedirs(output_dir, exist_ok=True)
out_path = os.path.join(output_dir, 'chart09_对比柱形图.png')
fig.savefig(out_path, facecolor=fig.get_facecolor())
plt.close(fig)
print('saved:', out_path)
