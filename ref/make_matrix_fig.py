# Question × Conclusion type 표를 그림으로 (ref.md 1절). 숫자는 ref.md 표와 같다.
import numpy as np, matplotlib.pyplot as plt, matplotlib as mpl
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle
mpl.rcParams['font.family'] = 'Noto Sans CJK JP'
rows = ['Q1  Mechanism', 'Q2  Structure', 'Q3  Strategy set', 'Q4  Heterogeneity', 'Q5  Coupled dynamics',
        'Q6  Time', 'Q7  Fixed agents', 'Q8  Transition itself', '이론  확률 이론', '이론  방법']
cols = ['Phase transition\n· universality', 'Phase\ndiagram', 'Effect of\nstructure', 'Scaling\nlaw', 'Order\n· pattern', 'Mechanism\neffect']
M = np.array([[1,0,2,0,4,22],[0,3,20,1,5,2],[0,4,0,1,9,7],[1,0,1,0,3,13],[2,0,2,0,2,5],
              [0,0,0,0,4,4],[1,0,1,1,2,1],[3,0,0,0,1,0],[0,1,0,10,3,1],[0,1,0,0,1,0]])
rowtot = [29,31,22,19,12,8,6,4,17,7]
INK, INK2, GRID = '#1a1a1a', '#666666', '#ffffff'
ramp = ['#cce3fd','#9dc8f7','#6aabf1','#338ced','#2370cd','#1757ac','#0e3d7e']
cmap = LinearSegmentedColormap.from_list('blue', ramp)
vmax = M.max()
nr, nc = M.shape
gap_row = 8          # 이론 행 앞 간격
fig, ax = plt.subplots(figsize=(10.2, 6.6), dpi=200)
def y_of(i): return i + (0.35 if i >= gap_row else 0)
for i in range(nr):
    for j in range(nc):
        v = M[i, j]; y = y_of(i)
        fc = '#f3f3f3' if v == 0 else cmap(v / vmax)
        ax.add_patch(Rectangle((j, y), 1, 1, facecolor=fc, edgecolor=GRID, lw=2))
        dark = v > 0 and v / vmax > 0.45
        ax.text(j + .5, y + .5, str(v), ha='center', va='center', fontsize=11,
                color=('#ffffff' if dark else (INK if v else '#b5b5b5')), fontweight=('bold' if v >= 9 else 'normal'))
    # 행 합계 (회색, 간격 띄움)
    ax.add_patch(Rectangle((nc + .25, y_of(i)), 1, 1, facecolor='#e6e6e6', edgecolor=GRID, lw=2))
    ax.text(nc + .75, y_of(i) + .5, str(rowtot[i]), ha='center', va='center', fontsize=11, color=INK)
# 열 합계
yb = y_of(nr - 1) + 1.25
coltot = M.sum(0)
for j in range(nc):
    ax.add_patch(Rectangle((j, yb), 1, 1, facecolor='#e6e6e6', edgecolor=GRID, lw=2))
    ax.text(j + .5, yb + .5, str(coltot[j]), ha='center', va='center', fontsize=11, color=INK)
ax.add_patch(Rectangle((nc + .25, yb), 1, 1, facecolor='#d0d0d0', edgecolor=GRID, lw=2))
ax.text(nc + .75, yb + .5, '155', ha='center', va='center', fontsize=11, color=INK, fontweight='bold')
# 라벨
for i, r in enumerate(rows):
    ax.text(-.15, y_of(i) + .5, r, ha='right', va='center', fontsize=10.5, color=(INK if i < gap_row else INK2))
ax.text(-.15, yb + .5, '합계', ha='right', va='center', fontsize=10.5, color=INK)
for j, c in enumerate(cols):
    ax.text(j + .5, -.2, c, ha='center', va='bottom', fontsize=9.5, color=INK, linespacing=1.1)
ax.text(nc + .75, -.2, '합계', ha='center', va='bottom', fontsize=9.5, color=INK)
ax.text(-.15, -1.25, '무엇을 바꿔 보나 ↓   ·   어떤 결론을 냈나 →', ha='right', va='bottom', fontsize=9, color=INK2)
ax.set_xlim(-3.3, nc + 1.4); ax.set_ylim(yb + 1.9, -1.6); ax.axis('off')
ax.text(-3.2, yb + 1.55, 'PRE·PRR 표본 155편 (arXiv, 1999–2026). 행 합계에는 결론이 Method·concept인 10편이 들어 있어 열 합계(145)보다 크다.',
        fontsize=8.5, color=INK2, va='center')
fig.suptitle('Question × Conclusion type', x=0.03, ha='left', fontsize=14, color=INK, y=0.985)
plt.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig(__file__.replace('make_matrix_fig.py', 'fig_question_conclusion.png'), facecolor='white')
