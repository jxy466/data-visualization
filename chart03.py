# -*- coding: utf-8 -*-
"""03 渐变圆柱图 —— 3月商品销量对比（垂直渐变 + 立体高光 + 引线直连柱顶的数值框）"""
import os
import sys

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Ellipse

# 保证从任意目录运行都能找到项目模块
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ---------- 1. 输入数据 ----------
X_LABELS = ['口红', '面膜', '隔离', '防晒', '精华', '面霜']
Y_VALUES = [653, 523, 648, 856, 714, 785]

# ---------- 2. 全局字体配置 ----------
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# ---------- 3. 画布与背景 ----------
BG_COLOR = '#171E3A'
fig, ax = plt.subplots(figsize=(12, 7))
fig.patch.set_facecolor(BG_COLOR)
ax.set_facecolor(BG_COLOR)
fig.subplots_adjust(left=0.08, right=0.96, top=0.80, bottom=0.18)

# ---------- 4. 坐标轴与网格 ----------
x = np.arange(len(X_LABELS))
ax.set_ylim(0, 1200)
ax.set_yticks(np.arange(0, 1201, 200))
ax.set_xticks(x)
ax.set_xticklabels(X_LABELS, fontsize=15, color='#FFFFFF')
ax.set_yticklabels([str(v) for v in range(0, 1201, 200)], fontsize=12, color='#FFFFFF')
ax.margins(x=0.08)
# 右侧多留出空间，避免最右柱(面霜)的悬空标签框被边界截断
ax.set_xlim(-0.6, 5.9)
# 锁定坐标范围：下方标签框用显示坐标绘制，避免其 datalim 改写 xlim/ylim
ax.set_autoscale_on(False)

for spine in ax.spines.values():
    spine.set_visible(False)
ax.tick_params(axis='both', which='both', length=0, colors='#FFFFFF')
ax.tick_params(axis='x', which='both', pad=12)  # X 标签与 y=0 基线留出间距

# 水平虚线网格：减淡
ax.grid(axis='y', linestyle='--', linewidth=1.6, color='#9AA0B8', alpha=0.35)
ax.set_axisbelow(True)
# y=0 单独一条稍亮实线基线
ax.axhline(0, color='#6A7090', linewidth=1.2, zorder=2)

# ---------- 5. 圆角圆柱 + 垂直渐变 + 立体高光 + 细描边 ----------
width = 0.18          # 柱宽
corner_x = 0.06       # 圆角半径 ≈ 柱宽 1/3（适度圆角，不是大半球）
half_w = width / 2

# x、y 数据单位的像素比例悬殊，统一圆角会把 y 方向压成亚像素。
# 因此 x 圆角用数据单位 0.06，y 圆角按像素换算，使上下圆角在视觉上等宽。
x_span = ax.get_xlim()[1] - ax.get_xlim()[0]  # 6.5（与显式 set_xlim 一致）
y_span = 1200
fig_w_in, fig_h_in = fig.get_size_inches()
axes_w_px = fig_w_in * fig.dpi * (0.96 - 0.08)
axes_h_px = fig_h_in * fig.dpi * (0.80 - 0.18)
corner_y = (corner_x / x_span * axes_w_px) / axes_h_px * y_span


def rounded_bar_path(cx, bottom, top, hw, crx, cry):
    """四角适度圆角的柱体路径；底边精确落在 y=bottom，不下沉。"""
    k = 0.5522847498  # 贝塞尔逼近 1/4 圆系数
    left, right = cx - hw, cx + hw
    verts = [
        (left, bottom + cry),                                                  # MOVETO
        (left, bottom + cry - k * cry), (left + crx - k * crx, bottom), (left + crx, bottom),  # 左下圆角
        (right - crx, bottom),                                                 # 底边
        (right - crx + k * crx, bottom), (right, bottom + cry - k * cry), (right, bottom + cry),  # 右下圆角
        (right, top - cry),                                                    # 右边
        (right, top - cry + k * cry), (right - crx + k * crx, top), (right - crx, top),  # 右上圆角
        (left + crx, top),                                                     # 顶边
        (left + crx - k * crx, top), (left, top - cry + k * cry), (left, top - cry),  # 左上圆角
        (left, bottom + cry),                                                  # 闭合（左边）
    ]
    codes = (
        [Path.MOVETO]
        + [Path.CURVE4] * 3 + [Path.LINETO]
        + [Path.CURVE4] * 3 + [Path.LINETO]
        + [Path.CURVE4] * 3 + [Path.LINETO]
        + [Path.CURVE4] * 3 + [Path.CLOSEPOLY]
    )
    return Path(verts, codes)


def rounded_box_path(left, bottom, w, h, crx, cry):
    """圆角矩形路径（数据坐标）；圆角 x/y 半径分别给出，避免非等比坐标压扁。"""
    k = 0.5522847498
    right, top = left + w, bottom + h
    verts = [
        (left + crx, bottom),
        (right - crx, bottom), (right - crx + k * crx, bottom),
        (right, bottom + cry - k * cry), (right, bottom + cry),
        (right, top - cry), (right, top - cry + k * cry),
        (right - crx + k * crx, top), (right - crx, top),
        (left + crx, top), (left + crx - k * crx, top),
        (left, top - cry + k * cry), (left, top - cry),
        (left, bottom + cry), (left, bottom + cry - k * cry),
        (left + crx - k * crx, bottom), (left + crx, bottom),
        (left + crx, bottom),  # CLOSEPOLY 占位顶点
    ]
    codes = (
        [Path.MOVETO]
        + [Path.LINETO]
        + [Path.CURVE4, Path.CURVE4, Path.CURVE4]
        + [Path.LINETO]
        + [Path.CURVE4, Path.CURVE4, Path.CURVE4]
        + [Path.LINETO]
        + [Path.CURVE4, Path.CURVE4, Path.CURVE4]
        + [Path.LINETO]
        + [Path.CURVE4, Path.CURVE4, Path.CURVE4]
        + [Path.CLOSEPOLY]
    )
    return Path(verts, codes)


# 垂直渐变：顶部亮青 #00D4FF -> 底部深蓝 #0072CE
cmap = LinearSegmentedColormap.from_list('bar_gradient', ['#0072CE', '#00D4FF'])
gradient = np.linspace(0, 1, 256).reshape(-1, 1)

# 水平高光：在左侧约 1/3 宽度处叠半透明白色窄条（alpha 峰值 0.18）
n = 256
t = np.linspace(0, 1, n)
highlight_alpha = 0.18 * np.exp(-((t - 0.33) / 0.16) ** 2)
highlight = np.zeros((1, n, 4))
highlight[..., :3] = 1.0
highlight[..., 3] = highlight_alpha

for xi, v in zip(x, Y_VALUES):
    bar_path = rounded_bar_path(xi, 0, v, half_w, corner_x, corner_y)
    extent = [xi - half_w, xi + half_w, 0, v]

    # 垂直渐变主体
    im = ax.imshow(gradient, cmap=cmap, aspect='auto', origin='lower',
                   extent=extent, zorder=3)
    im.set_clip_path(bar_path, ax.transData)

    # 水平高光（圆柱质感）
    hl = ax.imshow(highlight, aspect='auto', origin='lower',
                   extent=extent, zorder=4, interpolation='bilinear')
    hl.set_clip_path(bar_path, ax.transData)

    # 细描边，zorder 高于渐变与高光
    ax.add_patch(PathPatch(bar_path, facecolor='none', edgecolor='#3FB8FF',
                           linewidth=0.8, alpha=0.45, zorder=5))

# ---------- 6. 柱顶圆点 + 加长引线 + 悬空标签框（框内：左圆点 + 右数字） ----------
# 关键：x、y 数据单位像素比例悬殊，标签框的宽/高与圆点半径都按像素换算到数据单位，
# 这样框是视觉上的圆角矩形、圆点是视觉上的正圆，且圆点与数字都落在框内。
dx_per_px = x_span / axes_w_px          # 每像素对应的 x 数据单位
dy_per_px = y_span / axes_h_px          # 每像素对应的 y 数据单位

LEAD_PX = 46      # 引线长度（像素）：标签框悬空在柱顶上方更高处
BOX_W_PX = 74     # 标签框宽（像素）
BOX_H_PX = 30     # 标签框高（像素）
lead_data = LEAD_PX * dy_per_px
box_w = BOX_W_PX * dx_per_px
box_h = BOX_H_PX * dy_per_px

for xi, v in zip(x, Y_VALUES):
    # 引线直接连到柱顶中心（柱顶不画圆点）
    box_bottom = v + lead_data
    ax.plot([xi, xi], [v, box_bottom],
            color='#8FB6D8', lw=1.2, zorder=6)

    # 悬空标签框：深色圆角矩形（用自定义路径，圆角按像素换算避免被压扁）
    box_left = xi - box_w / 2
    box_cy = box_bottom + box_h / 2
    corner_x_box = 0.05                          # 圆角 x 半径（数据单位）≈7px
    corner_y_box = corner_x_box / dx_per_px * dy_per_px
    ax.add_patch(PathPatch(
        rounded_box_path(box_left, box_bottom, box_w, box_h, corner_x_box, corner_y_box),
        facecolor='#2A3160', edgecolor='#4A5280', linewidth=1, alpha=0.95, zorder=7,
    ))

    # 框内左侧亮色小圆点：椭圆按像素换算，视觉上是正圆，位于框内左侧 1/5 处
    dot_x = box_left + box_w * 0.20
    dot_y = box_cy
    dot_rx = 0.045                               # x 半径（数据单位）≈ 6px
    dot_ry = dot_rx / dx_per_px * dy_per_px
    ax.add_patch(Ellipse(
        (dot_x, dot_y), 2 * dot_rx, 2 * dot_ry,
        facecolor='#00D4FF', edgecolor='none', zorder=8,
    ))

    # 框内右侧数字：居中于框右 2/3 区域，保证文字整体在框内
    ax.text(box_left + box_w * 0.62, dot_y, str(v),
            fontsize=12, color='#FFFFFF', ha='center', va='center', zorder=8)

# ---------- 7. 三处文字：复用 chart01 的左对齐参数（figure 坐标 x=0.042616） ----------
# 主标题 y=0.95 / 副标题 y=0.885 / 底部注释 y=0.055，三者 ha='left'
# 与 Y 轴数值标签左边缘严格垂直对齐（同 chart01 参数体系）
fig.text(0.042616, 0.95, '3月商品销量对比',
         fontsize=26, fontweight='bold', color='#FFFFFF',
         ha='left', va='top')
fig.text(0.042616, 0.885, '防晒销量最多，3月销量856；面膜最少，3月销量523',
         fontsize=20, fontweight='normal', color='#FFFFFF',
         ha='left', va='top')
fig.text(0.042616, 0.055, '*注：数据来源于公司销售系统，统计日期截至2022.03.31',
         fontsize=14, color='#A0A8B8',
         ha='left', va='bottom')

# ---------- 8. 保存 ----------
output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'output')
os.makedirs(output_dir, exist_ok=True)
out_path = os.path.join(output_dir, 'chart03_渐变圆角柱形图.png')
fig.savefig(out_path, facecolor=fig.get_facecolor())
plt.close(fig)
print('saved:', out_path)
print('align_x (figure coords): 0.042616')
