"""T4T 쉬운 설명(model_KOsim.md)용 그림. 실행: python3 make_figs.py"""
import numpy as np, matplotlib, networkx as nx
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyArrowPatch, Circle
fm.fontManager.addfont("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc")
plt.rcParams.update({"font.family": "Noto Sans CJK JP", "font.size": 11,
    "axes.edgecolor": "#c2c2c2", "axes.labelcolor": "#666666", "xtick.color": "#666666",
    "ytick.color": "#666666", "axes.spines.top": False, "axes.spines.right": False,
    "savefig.dpi": 160, "savefig.bbox": "tight", "figure.facecolor": "#ffffff"})
INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"
C, D, T = "#257de0", "#f47230", "#00b894"   # ALLC / ALLD / TFT (validated)
OUT = __file__.rsplit("/", 1)[0] + "/"

# 1. network 종류
def fig_networks():
    rng = 1
    G = [("square lattice", nx.grid_2d_graph(6, 6, periodic=False), "grid"),
         ("small-world", nx.watts_strogatz_graph(30, 4, 0.15, seed=rng), "circ"),
         ("random graph", nx.gnm_random_graph(30, 60, seed=rng), "spring"),
         ("scale-free", nx.barabasi_albert_graph(30, 2, seed=rng), "spring")]
    fig, axs = plt.subplots(1, 4, figsize=(12, 3.2))
    for ax, (name, g, lay) in zip(axs, G):
        pos = ({n: n for n in g} if lay == "grid" else
               nx.circular_layout(g) if lay == "circ" else nx.spring_layout(g, seed=3))
        deg = dict(g.degree())
        size = [18 + 10 * deg[n] for n in g] if name == "scale-free" else 40
        nx.draw_networkx_edges(g, pos, ax=ax, edge_color="#c2c2c2", width=1)
        nx.draw_networkx_nodes(g, pos, ax=ax, node_size=size, node_color=C,
                               edgecolors="#ffffff", linewidths=1.5)
        ax.set_title(name, color=INK); ax.axis("off")
    axs[3].annotate("hub", xy=pos[max(deg, key=deg.get)], xytext=(15, 15),
                    textcoords="offset points", color=INK2,
                    arrowprops=dict(arrowstyle="-", color=INK2))
    fig.savefig(OUT + "fig8_networks.png"); plt.close(fig)

# 2. 갱신 한 번: s_i <- s_j
def fig_update():
    fig, ax = plt.subplots(figsize=(7, 3)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 4); ax.set_aspect("equal")
    for x, lab, col, pi in [(2.5, "i", D, r"$\Pi_i = 1.0$"), (7.5, "j", C, r"$\Pi_j = 3.0$")]:
        ax.add_patch(Circle((x, 2), 0.7, color=col))
        ax.text(x, 2, lab, ha="center", va="center", color="#ffffff", fontsize=16, weight="bold")
        ax.text(x, 0.8, pi, ha="center", color=INK)
        ax.text(x, 3.15, "배신(D)" if col == D else "협력(C)", ha="center", color=INK2)
    ax.add_patch(FancyArrowPatch((6.7, 2.2), (3.3, 2.2), arrowstyle="-|>", mutation_scale=18,
                                 color=INK2, connectionstyle="arc3,rad=-0.3"))
    ax.text(5, 3.0, r"확률 $W$ 로  $s_i \leftarrow s_j$", ha="center", color=INK)
    ax.text(5, 1.4, r"(나머지 $1-W$ 는 그대로)", ha="center", color=INK2, fontsize=10)
    fig.savefig(OUT + "fig9_update.png"); plt.close(fig)

# 3. Fermi rule
def fig_fermi():
    x = np.linspace(-3, 3, 400)
    fig, ax = plt.subplots(figsize=(6, 3.6))
    for K, col in [(0.1, C), (0.5, D), (2.0, T)]:
        y = 1 / (1 + np.exp(-x / K)); ax.plot(x, y, color=col, lw=2)
        xl = {0.1: 0.12, 0.5: 1.0, 2.0: 2.2}[K]; yl = 1 / (1 + np.exp(-xl / K))
        dx, ha = ((-10, "right") if K == 0.1 else (8, "left"))
        ax.annotate(f"$K = {K}$", xy=(xl, yl), xytext=(dx, -14 if K != 0.1 else 0), textcoords="offset points", color=INK, ha=ha)
    ax.axvline(0, color=GRID, lw=1); ax.axhline(0.5, color=GRID, lw=1)
    ax.set_xlabel(r"$\Pi_j-\Pi_i$  (이웃이 나보다 더 번 양)"); ax.set_ylabel(r"따라 할 확률 $W$")
    ax.set_ylim(-0.02, 1.02)
    fig.savefig(OUT + "fig10_fermi.png"); plt.close(fig)

# 4. 실제 시뮬레이션: square lattice, weak PD, Fermi K=0.1, C/D 두 전략
def simulate(b, L=60, K=0.1, mcs=1500, seed=0):
    rng = np.random.default_rng(seed); N = L * L
    s = rng.integers(0, 2, N)  # 1=C, 0=D
    idx = np.arange(N).reshape(L, L)
    nb = np.stack([np.roll(idx, 1, 0), np.roll(idx, -1, 0), np.roll(idx, 1, 1), np.roll(idx, -1, 1)], -1).reshape(N, 4)
    def pay(i):
        nc = s[nb[i]].sum()
        return nc * (1.0 if s[i] else b)
    I = rng.integers(0, N, mcs * N); J = rng.integers(0, 4, mcs * N); U = rng.random(mcs * N)
    traj = []
    for t in range(mcs * N):
        if t % N == 0: traj.append(s.mean())
        i = I[t]; j = nb[i, J[t]]
        if s[i] == s[j]: continue
        if U[t] < 1 / (1 + np.exp((pay(i) - pay(j)) / K)): s[i] = s[j]
    return s.reshape(L, L), np.array(traj)

def fig_cluster():
    from matplotlib.colors import ListedColormap
    fig, axs = plt.subplots(1, 2, figsize=(8, 4.3))
    for ax, b in zip(axs, [1.02, 1.06]):
        g, _ = simulate(b)
        ax.imshow(g, cmap=ListedColormap([D, C]), vmin=0, vmax=1, interpolation="nearest")
        ax.set_title(f"b = {b}   협력자 비율 {g.mean():.2f}", color=INK, fontsize=11); ax.axis("off")
    fig.text(0.5, 0.02, "파랑 = 협력(C), 주황 = 배신(D).  실제 시뮬레이션: 60×60 square lattice, Fermi rule K=0.1, 1500 MCS",
             ha="center", color=INK2, fontsize=9)
    fig.savefig(OUT + "fig5_cluster.png"); plt.close(fig)

# 5. phase transition: 실제 시뮬레이션 (fig4와 같은 설정), 마지막 500 MCS 평균
def fig_phase():
    bs = np.round(np.arange(1.00, 1.0601, 0.005), 3)
    rho = [simulate(b, seed=1)[1][-500:].mean() for b in bs]
    np.savetxt(OUT + "fig6_phase.csv", np.c_[bs, rho], delimiter=",", header="b,rho_C", comments="")
    fig, ax = plt.subplots(figsize=(6, 3.6))
    ax.plot(bs, rho, color=C, lw=2, marker="o", ms=5, mec="#ffffff", mew=1.5)
    ax.text(1.05, 0.05, "absorbing state\n(모두 배신)", ha="center", va="bottom", color=INK2, fontsize=10)
    ax.set_xlabel("배신의 유혹 $b$"); ax.set_ylabel(r"협력자 비율 $\rho_C$")
    ax.set_title("실제 시뮬레이션: 60×60 square lattice, Fermi rule K=0.1, 1500 MCS (마지막 500 MCS 평균)",
                 color=INK2, fontsize=9, loc="left")
    fig.savefig(OUT + "fig6_phase.png"); plt.close(fig)

# 6. 세 전략의 순환
def fig_cycle():
    fig, ax = plt.subplots(figsize=(5, 4.6)); ax.axis("off"); ax.set_xlim(-1.8, 1.8); ax.set_ylim(-1.4, 1.6); ax.set_aspect("equal")
    P = {"ALLD": (0, 1.1), "TFT": (1.1, -0.8), "ALLC": (-1.1, -0.8)}
    col = {"ALLD": D, "TFT": T, "ALLC": C}
    for k, (x, y) in P.items():
        ax.add_patch(Circle((x, y), 0.38, color=col[k]))
        ax.text(x, y, k, ha="center", va="center", color="#0b0b0b" if k == "TFT" else "#ffffff", weight="bold")
    edges = [("ALLD", "TFT", "TFT가 ALLD를 이김"), ("TFT", "ALLC", "neutral drift"), ("ALLC", "ALLD", "ALLD가 ALLC를 착취")]
    for a, c, lab in edges:
        (x1, y1), (x2, y2) = P[a], P[c]
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=18, color=INK2,
                                     shrinkA=30, shrinkB=30, connectionstyle="arc3,rad=-0.25"))
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        off = {"ALLD": (0.55, 0.25), "TFT": (0, -0.55), "ALLC": (-0.55, 0.25)}[a]
        ax.text(mx + off[0], my + off[1], lab, ha="center", color=INK, fontsize=10)
    fig.savefig(OUT + "fig1_cycle.png"); plt.close(fig)

# ---------- 추가 그림 (fig7~fig11) ----------
import subprocess, os
SIM = OUT + "pdsim"
def build_sim():
    if not os.path.exists(SIM) or os.path.getmtime(SIM) < os.path.getmtime(OUT + "pdsim.c"):
        subprocess.run(["gcc", "-O2", "-o", SIM, OUT + "pdsim.c", "-lm"], check=True)
def run_sim(*args):
    return subprocess.run([SIM] + [str(a) for a in args], capture_output=True, text=True, check=True).stdout

# 7. 반복 게임: 실수 ε 가 있을 때 정상 상태 평균 보수 (memory-one, Markov chain)
RSTP = dict(R=3, S=0, T=5, P=1)   # Axelrod payoff
def stationary_payoff(p, q, eps):
    p = (1 - eps) * np.array(p) + eps * (1 - np.array(p))
    q = (1 - eps) * np.array(q) + eps * (1 - np.array(q))
    qx = q[[0, 2, 1, 3]]                          # Y 입장에서 CD<->DC
    M = np.array([[p[k]*qx[k], p[k]*(1-qx[k]), (1-p[k])*qx[k], (1-p[k])*(1-qx[k])] for k in range(4)])
    w, v = np.linalg.eig(M.T); v = np.real(v[:, np.argmin(abs(w - 1))]); v /= v.sum()
    return v @ np.array([RSTP["R"], RSTP["S"], RSTP["T"], RSTP["P"]])
def fig_noise():
    eps = np.linspace(0.001, 0.2, 200)
    strat = [("TFT", (1, 0, 1, 0), T), ("GTFT (g=1/3)", (1, 1/3, 1, 1/3), "#f2a600"), ("ALLC", (1, 1, 1, 1), C)]
    fig, ax = plt.subplots(figsize=(6, 3.6))
    for name, st, col in strat:
        y = [stationary_payoff(st, st, e) for e in eps]
        ax.plot(eps, y, color=col, lw=2); ax.text(eps[-1] + 0.004, y[-1], name + " 끼리", color=INK, va="center", fontsize=10)
    ax.text(0.003, 2.29, "TFT 끼리는 ε>0 이면 정확히 (R+S+T+P)/4 = 2.25", color=INK2, fontsize=9)
    ax.set_xlim(0, 0.27); ax.set_ylim(2, 3.05)
    ax.set_xlabel(r"실수 확률 $\epsilon$"); ax.set_ylabel("한 판당 평균 보수")
    ax.set_title("정확한 계산 (Markov chain 정상 분포), T=5, R=3, P=1, S=0", color=INK2, fontsize=9, loc="left")
    fig.savefig(OUT + "fig2_noise.png"); plt.close(fig)

# fig4. fixation probability: ALLD 집단에 TFT 한 명 (pairwise comparison, m판 반복)
def fixation_tft(N, m=10, beta=0.1):
    R_, S_, T_, P_ = 3, 0, 5, 1
    a, bb, c, d = m*R_, S_ + (m-1)*P_, T_ + (m-1)*P_, m*P_   # TFT-TFT, TFT-ALLD, ALLD-TFT, ALLD-ALLD
    j = np.arange(1, N)
    piT = (a*(j-1) + bb*(N-j)) / (N-1); piD = (c*j + d*(N-j-1)) / (N-1)
    alpha = np.exp(-beta * (piT - piD))
    return 1 / (1 + np.cumprod(alpha)[:-1].sum())
def moran_check(N, trials=20000, m=10, beta=0.1, seed=0):
    rng = np.random.default_rng(seed); R_, S_, T_, P_ = 3, 0, 5, 1
    a, bb, c, d = m*R_, S_ + (m-1)*P_, T_ + (m-1)*P_, m*P_; win = 0
    for _ in range(trials):
        k = 1
        while 0 < k < N:
            piT = (a*(k-1) + bb*(N-k)) / (N-1); piD = (c*k + d*(N-k-1)) / (N-1)
            tp = k/N*(N-k)/N / (1 + np.exp(-beta*(piT-piD))); tm = k/N*(N-k)/N / (1 + np.exp(beta*(piT-piD)))
            u = rng.random(); k += 1 if u < tp else (-1 if u < tp + tm else 0)
        win += (k == N)
    return win / trials
def fig_fixation():
    Ns = np.arange(4, 101)
    phi = np.array([fixation_tft(n) for n in Ns])
    chk_N = 30; chk = moran_check(chk_N)
    fig, ax = plt.subplots(figsize=(6, 3.6))
    ax.plot(Ns, phi * Ns, color=T, lw=2); ax.text(Ns[-1] + 1, phi[-1]*Ns[-1], "TFT", color=INK, va="center")
    ax.axhline(1, color=INK2, lw=1, ls="--"); ax.text(5, 1.04, "중립 (φ = 1/N)", color=INK2, fontsize=9)
    ax.plot([chk_N], [chk * chk_N], marker="o", ms=8, color=INK, mfc="none", mew=1.5)
    ax.annotate(f"직접 시뮬레이션 (N={chk_N}, 2만 번)", xy=(chk_N, chk*chk_N), xytext=(12, 10), textcoords="offset points", color=INK2, fontsize=9)
    ax.set_xlabel("집단 크기 N"); ax.set_ylabel(r"$N\times\phi$ (1보다 크면 선택됨)")
    ax.set_title("ALLD 집단에 TFT 한 명: 정확한 공식, m=10판, β=0.1", color=INK2, fontsize=9, loc="left")
    fig.savefig(OUT + "fig4_fixation.png"); plt.close(fig)
    return chk, fixation_tft(chk_N)

# fig3. 평균장: well-mixed C/D, ẋ = x(1-x) tanh[(f_C - f_D)/2K]
def fig_meanfield():
    x = np.linspace(0, 1, 300); b = 1.2
    fig, ax = plt.subplots(figsize=(6, 3.4))
    for K, col in [(0.1, C), (0.5, D)]:
        fC, fD = x * 1, x * b
        ax.plot(x, x*(1-x)*np.tanh((fC - fD)/(2*K)), color=col, lw=2)
        yv = x*(1-x)*np.tanh((fC - fD)/(2*K)); k = np.argmin(yv)
        ax.text(x[k], yv[k] - 0.006, f"$K={K}$", color=INK, ha="center", va="top", fontsize=10)
    ax.axhline(0, color=INK2, lw=1)
    ax.text(0.02, -0.125, r"$\dot x<0$: x 는 늘 줄어 0 으로", color=INK2, ha="left", fontsize=10)
    ax.set_ylim(-0.145, 0.01)
    ax.set_xlabel("협력자 비율 $x$"); ax.set_ylabel(r"$\dot x$")
    ax.set_title("well-mixed, weak PD b=1.2", color=INK2, fontsize=9, loc="left")
    fig.savefig(OUT + "fig3_meanfield.png"); plt.close(fig)

# fig7. spreading experiment: 모두 배신인 격자에 2x2 협력자 씨앗
def fig_spreading():
    build_sim()
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.6))
    for bv, col, lab in [(1.03, C, "b = 1.03 (b_c 아래)"), (1.0375, T, "b = 1.0375 (≈ b_c)"), (1.05, D, "b = 1.05 (b_c 위)")]:
        d = np.loadtxt(run_sim(1, 200, bv, 0.1, 1000, 2000, 7).splitlines())
        np.savetxt(OUT + f"fig7_spreading_b{bv}.csv", d, delimiter=",", header="t,P,N", comments="")
        axs[0].plot(d[:, 0], d[:, 1], color=col, lw=2); axs[1].plot(d[:, 0], d[:, 2], color=col, lw=2, label=lab)
    axs[0].set_xlabel("시간 t (MCS)"); axs[0].set_ylabel(r"살아남을 확률 $P_s(t)$")
    axs[1].set_xlabel("시간 t (MCS)"); axs[1].set_ylabel(r"협력자 수 $n(t)$ (전체 평균)")
    axs[1].legend(frameon=False, fontsize=9)
    fig.suptitle("실제 시뮬레이션: 200×200 square lattice, Fermi K=0.1, 2000회 평균", color=INK2, fontsize=9, x=0.02, ha="left")
    fig.savefig(OUT + "fig7_spreading.png"); plt.close(fig)


# fig11. 관측 절차: rho_C(t) 시계열, 앞부분은 버리고 뒷부분을 평균
def fig_timeseries():
    fig, ax = plt.subplots(figsize=(6, 3.4))
    mcs, avg = 1500, 500
    for seed in range(3):
        _, tr = simulate(1.02, seed=seed, mcs=mcs)
        ax.plot(np.arange(len(tr)), tr, color=C, lw=1.5, alpha=0.9)
    ax.axvspan(0, mcs - avg, color=GRID, alpha=0.6, lw=0)
    ax.text((mcs - avg) / 2, 0.08, "버림 (transient)", ha="center", color=INK2, fontsize=10)
    ax.text(mcs - avg / 2, 0.08, "평균 구간", ha="center", color=INK2, fontsize=10)
    ax.set_xlim(0, mcs); ax.set_ylim(0, 0.6)
    ax.set_xlabel("시간 t (MCS)"); ax.set_ylabel(r"협력자 비율 $\rho_C(t)$")
    ax.set_title("실제 시뮬레이션: 60×60 square lattice, b=1.02, Fermi K=0.1, seed 3개", color=INK2, fontsize=9, loc="left")
    fig.savefig(OUT + "fig11_timeseries.png"); plt.close(fig)


if __name__ == "__main__":
    fig_networks(); fig_update(); fig_fermi(); fig_phase(); fig_cycle(); fig_cluster()
    fig_noise(); print("fixation check (sim, formula):", fig_fixation()); fig_meanfield(); fig_spreading(); fig_timeseries()
