# -*- coding: utf-8 -*-
"""02 带均值柱形图 —— 3月各区域销量分布（纯蓝柱 + axhline 平均值线）"""
import os
import sys

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

# 保证从任意目录运行都能找到项目模块
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ---------- 1. 输入数据 ----------
X_LABELS = ['华北', '华南', '东北', '西北', '西南', '华东']
Y_VALUES = [2354, 1902, 3524, 2698, 2896, 2563]
AVERAGE = 2656  # 平均值（题设给定）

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
ax.set_xlim(-0.6, 5.6)
ax.set_ylim(0, 4000)

# 隐藏全部边框线
for spine in ax.spines.values():
    spine.set_visible(False)

# X 轴：不显示刻度短线，仅显示区域标签（白色 15）；标签下移与 y=0 基线留出距离
ax.set_xticks(x)
ax.set_xticklabels(X_LABELS, fontsize=15, color='#FFFFFF')
ax.tick_params(axis='x', which='both', length=0, pad=12)

# Y 轴：不显示任何刻度标签和刻度短线
ax.set_yticks([])
ax.tick_params(axis='y', which='both', length=0, labelleft=False)

# 仅保留 X 轴基线（y=0 处的浅灰色水平线），不要任何网格线
ax.axhline(0, color='#5A6080', linewidth=3.5, zorder=1)
ax.grid(False)

# ---------- 5. 柱状图（纯蓝，无渐变） ----------
bars = ax.bar(x, Y_VALUES, width=0.25, color='#0070C0', zorder=3)

# 柱顶数值标签：白色 12，水平居中，位于柱顶正上方
# 华东(2563)柱顶低于均值线 2656：按 Excel 样式把标签放在柱顶内部（白色文字直接写在柱子上），
# 自然位于水平线下方，且不被均值线遮挡
for xi, v in zip(x, Y_VALUES):
    if X_LABELS[xi] == '华东':
        ax.text(xi, v - 90, str(v), ha='center', va='center',
                fontsize=12, color='#FFFFFF', zorder=7)
    else:
        ax.text(xi, v + 45, str(v), ha='center', va='bottom',
                fontsize=12, color='#FFFFFF', zorder=7)

# ---------- 6. 平均值线（axhline 水平直线，无标记、无折线） ----------
ax.axhline(AVERAGE, color='#F0A500', linewidth=2, zorder=5)
# 右端文本标签：与均值线同色，水平右对齐
ax.text(5.5, AVERAGE + 95, '平均值：2656',
        ha='right', va='bottom', fontsize=12, color='#F0A500', zorder=6)

# ---------- 7. 标题 / 副标题 / 底部注释 ----------
# 位置与 chart01 保持一致：三者左边缘 x=0.042616，与 Y 轴数值标签左边缘对齐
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
out_path = os.path.join(output_dir, 'chart02_带均值柱形图.png')
fig.savefig(out_path, facecolor=fig.get_facecolor())
plt.close(fig)
print('saved:', out_path)
