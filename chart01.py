# -*- coding: utf-8 -*-
"""01 渐变柱形图 —— 3月各区域销量分布（垂直渐变柱 + 标题/副标题/注释）"""
import os
import sys

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle

# 保证从任意目录运行都能找到项目模块
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ---------- 1. 输入数据 ----------
X_LABELS = ['华北', '华南', '东北', '西北', '西南', '华东']
Y_VALUES = [2354, 1902, 3524, 2698, 2896, 2563]

# ---------- 2. 全局字体配置 ----------
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# ---------- 3. 画布与背景 ----------
BG_COLOR = '#171E3A'
fig, ax = plt.subplots(figsize=(12, 7))
fig.patch.set_facecolor(BG_COLOR)
ax.set_facecolor(BG_COLOR)

# 为标题/副标题/底部注释预留空间
fig.subplots_adjust(left=0.08, right=0.96, top=0.80, bottom=0.18)

# ---------- 4. 坐标轴与网格 ----------
x = np.arange(len(X_LABELS))
ax.set_xlim(-0.6, len(X_LABELS) - 0.4)
ax.set_ylim(0, 4000)
ax.set_yticks(np.arange(0, 4001, 1000))
ax.set_xticks(x)
ax.set_xticklabels(X_LABELS, fontsize=15, color='#FFFFFF')
ax.set_yticklabels([str(v) for v in range(0, 4001, 1000)], fontsize=12, color='#FFFFFF')

# 隐藏全部边框线
for spine in ax.spines.values():
    spine.set_visible(False)

# 隐藏 tick 短线，但保留刻度文字；x 轴标签下移，与 y=0 网格线留出距离
ax.tick_params(axis='both', which='both', length=0, colors='#FFFFFF')
ax.tick_params(axis='x', which='both', pad=12)

# 仅保留 Y 轴水平网格：灰色虚线（样式不变），线宽 2.5、透明度 0.4
# yticks 含 0，故 y=0 处的水平网格线一并保留显示
ax.grid(axis='y', linestyle='--', linewidth=2.5, color='#808080', alpha=0.4)
ax.set_axisbelow(True)
# 显式统一全部 y 轴水平网格线（含 y=0），确保线宽/透明度/样式完全一致
for gl in ax.yaxis.get_gridlines():
    gl.set_visible(True)
    gl.set_linestyle('--')
    gl.set_linewidth(2.5)
    gl.set_color('#808080')
    gl.set_alpha(0.4)

# ---------- 5. 垂直渐变柱（imshow + clip_path） ----------
width = 0.25
# 自定义颜色映射：底部 #0066CC 深蓝 -> 顶部 #00D4FF 亮青
cmap = LinearSegmentedColormap.from_list('bar_gradient', ['#0066CC', '#00D4FF'])
# 256 行 1 列的渐变图：第 0 行(值0)=底部深蓝，最后一行(值1)=顶部亮青
gradient = np.linspace(0, 1, 256).reshape(-1, 1)

for xi, v in zip(x, Y_VALUES):
    im = ax.imshow(
        gradient,
        cmap=cmap,
        aspect='auto',
        origin='lower',
        extent=[xi - width / 2, xi + width / 2, 0, v],
        zorder=2,
    )
    # 裁剪路径：把渐变精确限制在柱子矩形内，不溢出
    clip_rect = Rectangle(
        (xi - width / 2, 0), width, v, transform=ax.transData
    )
    im.set_clip_path(clip_rect)

# ---------- 6. 数据标签 ----------
for xi, v in zip(x, Y_VALUES):
    ax.text(xi, v + 40, str(v), ha='center', va='bottom',
            fontsize=12, color='#FFFFFF', zorder=3)

# ---------- 7. 标题 / 副标题 / 底部注释 ----------
# 三者左边缘与 Y 轴数值标签（如"4000"的"4"）左边缘绝对垂直对齐
# 经测量 Y 轴四位数标签左边缘 figure x=0.042616，三者统一用该 x 值、ha='left'
# 主/副标题整体上移，与 y=4000 网格线留出不小距离
fig.text(0.042616, 0.95, '3月各区域销量分布',
         fontsize=26, fontweight='bold', color='#FFFFFF',
         ha='left', va='top')
fig.text(0.042616, 0.885, '东北销量最多占比总销量的22%，华南销量最低',
         fontsize=20, fontweight='normal', color='#FFFFFF',
         ha='left', va='top')
fig.text(0.042616, 0.055, '*注：数据来源于公司销售系统，统计日期截至2022.03.31',
         fontsize=14, color='#A0A8B8',
         ha='left', va='bottom')

# ---------- 8. 保存 ----------
output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'output')
os.makedirs(output_dir, exist_ok=True)
out_path = os.path.join(output_dir, 'chart01_渐变柱形图.png')
fig.savefig(out_path, facecolor=fig.get_facecolor())
plt.close(fig)
print('saved:', out_path)
