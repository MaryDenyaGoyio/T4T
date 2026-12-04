# Overview

Parts 1–3: background of the field. Part 4: general framework for specifying a model.

- **1. Game**: one-shot defection, repetition, error and forgiveness.
  - 1.1 Social dilemma. 1.2 Three-strategy dynamics. 1.3 Iterated games as Markov chains.
- **2. Population dynamics**: tools for strategy spreading.
  - 2.1 Five mechanisms. 2.2 Mean-field and pair approximation. 2.3 Finite populations.
- **3. Networks and phase transitions**: spatial reciprocity and absorbing-state transitions.
  - 3.1 Results on graphs. 3.2 Nonequilibrium phase transitions. 3.3 Absorbing-transition scaling.
- **4. Model**: game on a graph, update dynamics, observables.
  - 4.1 Game on a graph. 4.2 Update dynamics. 4.3 Observables.

# 1. Game

**One-shot play favors defection; repetition gives reciprocity and forgiveness their role.**

## 1.1 Social dilemma

**In the one-shot PD defection dominates, so cooperation vanishes in a well-mixed population.**

One-shot PD: $T>R,\ P>S \Rightarrow$ D is a strictly dominant strategy; unique Nash equilibrium $(D,D)$; $R>P \Rightarrow$ Pareto-inefficient.

Well-mixed population, $\mathcal S=\{C,D\}$, replicator equation: $f_D>f_C\ \forall x_C\in(0,1) \Rightarrow x_C\to0$.

## 1.2 Three-strategy dynamics ($\{\text{ALLC},\text{ALLD},\text{TFT}\}$)

**ALLC, ALLD and TFT form a cycle; unconditional cooperators can open the door to defectors.**

- **Neutral drift**: in the absence of ALLD, $A_{\text{ALLC},\cdot}=A_{\text{TFT},\cdot}$ (Sec. 4.1) $\Rightarrow$ ALLC and TFT are selectively neutral.
- **Evolutionary cycle** (Imhof, Fudenberg, Nowak 2005): ALLD $\to$ TFT $\to$ ALLC $\to$ ALLD.
- **Cyclic dominance** (Szolnoki, Perc, Szabó 2009): monitoring cost $c>0$ $\Rightarrow$ D invades ALLC, TFT invades D, ALLC invades TFT. Phases: stationary coexistence, absorbing, oscillatory.
- **External forcing** (Szabó et al. 2000): forcing C with probability $p$ reduces cooperation for $p<p_c$.

## 1.3 Iterated games as Markov chains

**With execution errors, TFT pairs fall into retaliation; generosity restores cooperation.**

Memory-one strategies $\mathbf p,\mathbf q$; states (from X's view) $\{CC,CD,DC,DD\}$; Y's view $\mathbf q'=(q_{CC},q_{DC},q_{CD},q_{DD})$.

Transition matrix:
$$M_{k\cdot}=\big(p_kq'_k,\ p_k(1-q'_k),\ (1-p_k)q'_k,\ (1-p_k)(1-q'_k)\big).$$

Execution error $\epsilon$: $\mathbf p\to(1-\epsilon)\mathbf p+\epsilon(\mathbf 1-\mathbf p)$.

Payoff vector $\mathbf u=(R,S,T,P)$.
- Infinitely repeated: $\mathbf vM=\mathbf v$, $\sum_k v_k=1$, $\ \pi_X=\mathbf v\cdot\mathbf u$.
- Continuation probability $w$: $\ \pi_X=(1-w)\,\mathbf v_0(I-wM)^{-1}\mathbf u$.

Results:
- Method: Zagorsky et al. 2013; Yi, Baek, Choi 2016.
- TFT vs TFT, $\epsilon>0$: $\mathbf v=(\tfrac14,\tfrac14,\tfrac14,\tfrac14)$, $\pi=(R+S+T+P)/4$.
- Generous TFT (GTFT): $\mathbf p=(1,q,1,q)$, $q>0$ (Molander 1985; Nowak & Sigmund 1992).
- Zero-determinant (ZD) strategies (Press & Dyson 2012): $\tilde{\mathbf p}=(p_{CC}-1,\ p_{CD}-1,\ p_{DC},\ p_{DD})=\alpha\mathbf u_X+\beta\mathbf u_Y+\gamma\mathbf 1 \Rightarrow \alpha\pi_X+\beta\pi_Y+\gamma=0$.

# 2. Population dynamics

**Payoff-driven imitation determines which strategies survive in well-mixed and finite populations.**

## 2.1 Five mechanisms for the evolution of cooperation (Nowak 2006)

**Five mechanisms can sustain cooperation; this document concerns network reciprocity.**

| Mechanism | Condition |
|---|---|
| Kin selection | $r>c/b$ ($r$: relatedness) |
| Direct reciprocity | $w>c/b$ ($w$: probability of another round) |
| Indirect reciprocity | $q>c/b$ ($q$: probability of knowing reputation) |
| **Network reciprocity** | $b/c>k$ |
| Group selection | $b/c>1+n/m$ ($n$: group size, $m$: number of groups) |

Network reciprocity: cooperators survive by forming clusters.

## 2.2 Mean-field and pair approximation

**Without spatial structure, cooperators always decline in the PD.**

- Multi-strategy replicator equation: $x_\alpha=|\{i:s_i=\alpha\}|/N$,
  $$\dot x_\alpha=x_\alpha\,(f_\alpha-\bar f),\qquad f_\alpha=\sum_\gamma A_{\alpha\gamma}x_\gamma,\qquad \bar f=\sum_\alpha x_\alpha f_\alpha.$$
- Pairwise comparison, well-mixed, $N\to\infty$ (Traulsen, Nowak, Pacheco 2006):
  $$\dot x=x(1-x)\tanh\frac{\pi_C-\pi_D}{2K}.$$
  $K\gg|\pi_C-\pi_D|$: $\dot x\approx x(1-x)(\pi_C-\pi_D)/2K$ (replicator equation, rescaled time).
- Pair approximation (Szabó & Tőke 1998; Szabó & Fáth 2007): variables $p(\alpha,\beta)$ for neighboring pairs; closure
  $$p(\alpha,\beta,\gamma)\approx\frac{p(\alpha,\beta)\,p(\beta,\gamma)}{p(\beta)}.$$

## 2.3 Finite populations: fixation probability

**In a finite population, a mutant is favored by selection if its fixation probability exceeds 1/N.**

Well-mixed population of size $N$, two strategies $A,B$, $j$ = number of $A$. Birth–death chain with $T_j^{\pm}=\Pr[j\to j\pm1]$.

$$\phi_A=\frac{1}{1+\sum_{k=1}^{N-1}\prod_{j=1}^{k}T_j^-/T_j^+}\quad\text{(Nowak et al. 2004; Traulsen, Nowak, Pacheco 2006)}.$$

- Neutral drift: $\phi_A=1/N$. Selection favors $A$ if $\phi_A>1/N$.
- Pairwise comparison (Fermi): $T_j^-/T_j^+=\exp\{-[\pi_A(j)-\pi_B(j)]/K\}$ (Traulsen, Nowak, Pacheco 2006).
- One-third rule (Nowak et al. 2004): weak selection, $N\to\infty$, bistable $A$ vs $B$ with interior equilibrium $x^*$: $\phi_A>1/N$ if $x^*<1/3$.

# 3. Networks and phase transitions

**Spatial structure can sustain cooperation, and its extinction is a nonequilibrium phase transition.**

## 3.1 Established results on graphs

**On graphs, cooperators survive in clusters; the condition depends on degree and update rule.**

- **Nowak & May (1992)**: weak PD, square lattice, unconditional imitation. C and D coexist via cooperator clusters; spatial chaos in a range of $b$.
- **Ohtsuki et al. (2006)**: $k$-regular graph, weak selection, $N\gg k$. Cooperation favored ($\phi_C>1/N>\phi_D$, $\phi$: fixation probability) if
  - Death–Birth: $b/c>k$
  - Imitation: $b/c>k+2$
  - Birth–Death: never.
- **Santos & Pacheco (2005)**: Barabási–Albert network, accumulated payoff. Cooperation dominates over the full PD range; degree heterogeneity promotes cooperation. Advantage depends on accumulated (vs. averaged) payoff.

## 3.2 Nonequilibrium phase transitions

**Extinction of cooperators is a nonequilibrium phase transition into an absorbing state, generically in the DP class.**

- **Absorbing state**: configuration with zero exit probability (e.g. all-D under imitation dynamics).
- **Directed percolation (DP) universality class**: continuous transition into a single absorbing state with short-range interactions and no additional symmetry (Janssen–Grassberger conjecture). Extinction of C in the spatial PD belongs to DP (Szabó & Tőke 1998, PRE 58, 69; Szabó et al. 2000, PRE 62, 1095).
- **Noise $K$**: $b_c(K)$ depends on lattice topology. With triangle percolation (e.g. Kagome), cooperation is maximal at $K\to0$; without (square lattice), optimal $K>0$ (Szabó, Vukov, Szolnoki 2005).

## 3.3 Absorbing phase transitions: scaling (Hinrichsen 2000; Lübeck 2004)

**Near criticality, observables obey power laws; spreading from a seed and the response to an external field are the key measurements.**

Distance to criticality $\Delta$ ($\Delta>0$: active phase).

| Quantity | Scaling | Exponent (DP, $d=2$) |
|---|---|---|
| Stationary density | $\rho\sim\Delta^{\beta}$ | $\beta=0.584$ |
| Spatial correlation length | $\xi_\perp\sim|\Delta|^{-\nu_\perp}$ | $\nu_\perp=0.734$ |
| Temporal correlation length | $\xi_\parallel\sim|\Delta|^{-\nu_\parallel}$ | $\nu_\parallel=1.295$ |
| Dynamic exponent | $z=\nu_\parallel/\nu_\perp$ | $z=1.76$ |
| Survival probability (seed, $\Delta=0$) | $P(t)\sim t^{-\delta}$ | $\delta=0.451$ |
| Number of active sites (seed, $\Delta=0$) | $N(t)\sim t^{\theta}$ | $\theta=0.230$ |
| Response to field ($\Delta=0$) | $\rho\sim h^{\beta/\sigma}$ | $\sigma=2.18$ |

Finite-size scaling: $\rho(\Delta,L)=L^{-\beta/\nu_\perp}\,F(\Delta L^{1/\nu_\perp})$.

Inactive phase ($\Delta<0$), spreading from a seed:
- Mean cluster mass $M\sim|\Delta|^{-\nu_\parallel(1+\theta)}$.
- Mean survival time $\tau\sim|\Delta|^{-\nu_\parallel(1-\delta)}$.

External field $h$ (spontaneous creation of active sites at rate $h$): no absorbing state.
- $\Delta<0$, small $h$: $\rho_{\text{stat}}\simeq h\,M(\Delta)$.
- Susceptibility $\chi=\partial\rho/\partial h\sim|\Delta|^{-\gamma}$, $\gamma=\sigma-\beta$.


# 4. Model (general framework)

**The model is specified by the game on a graph, the update dynamics, and the observables.**

## 4.1 Game on a graph

**Individuals on a graph play an iterated PD with their neighbors; payoffs are summed over neighbors.**

*Graph.* $G=(V,E)$, $|V|=N$, $\mathcal N(i)=\{j:(i,j)\in E\}$, $k_i=|\mathcal N(i)|$.

Examples: square lattice (periodic boundary), small-world (Watts & Strogatz 1998), random graph (Erdős & Rényi 1959), scale-free network (Barabási & Albert 1999).

*Stage game.* Payoff: reward $R$, sucker's payoff $S$, temptation $T$, punishment $P$,
$$T>R>P>S,\qquad 2R>T+S.$$

| Parametrization | $R$ | $S$ | $T$ | $P$ |
|---|---|---|---|---|
| Weak PD (Nowak–May) | $1$ | $0$ | $b$ | $0$ |
| Donation game | $b-c$ | $-c$ | $b$ | $0$ |

*Strategies.* $\mathbf p=(p_R,p_S,p_T,p_P)\in[0,1]^4$, $p_X$: probability of cooperating after outcome $X$ in the previous round.

$$
\text{ALLC (Always Cooperate)}=(1,1,1,1),\quad
\text{ALLD (Always Defect)}=(0,0,0,0),\quad
\text{TFT (Tit-for-Tat)}=(1,0,1,0).
$$

$\mathcal S\subseteq[0,1]^4$, $s_i(t)\in\mathcal S$.

*Payoff matrix.* $A_{\mathbf p\mathbf q}$: mean payoff of $\mathbf p$ against $\mathbf q$ in the iterated PD ($m$ rounds, or continuation probability $w$).

Example (Szabó et al. 2000): $\mathcal S=\{\text{ALLC},\text{ALLD},\text{TFT}\}$, weak PD, first round neglected (stationary payoff):
$$
A=\begin{array}{c|ccc}
 & \text{ALLC} & \text{ALLD} & \text{TFT}\\\hline
\text{ALLC} & 1 & 0 & 1\\
\text{ALLD} & b & 0 & 0\\
\text{TFT} & 1 & 0 & 1
\end{array}
$$

Accumulated payoff:
$$\Pi_i(t)=\sum_{j\in\mathcal N(i)}A_{s_i(t)\,s_j(t)}.$$

## 4.2 Update dynamics

**Each player copies a neighbor's strategy with a probability that increases with the payoff difference.**

*Update rule.* Random sequential update. $i\in V$ chosen uniformly at random.

- **Fermi rule (pairwise comparison)** (Szabó & Tőke 1998): $j\in\mathcal N(i)$ chosen uniformly at random,
  $$\Pr[s_i\leftarrow s_j]=\frac{1}{1+\exp[(\Pi_i-\Pi_j)/K]},$$
  $K$: noise (intensity of selection $=1/K$).
- **Unconditional imitation (deterministic)** (Nowak & May 1992): $j\in\mathcal N(i)$ chosen uniformly at random, $\Pi_j>\Pi_i \Rightarrow s_i\leftarrow s_j$.
- **Death–Birth (DB) update** (Ohtsuki et al. 2006): $i$ dies; neighbor $j$ fills the site with probability $\propto f_j$.
- **Birth–Death (BD) update** (Ohtsuki et al. 2006): $j$ reproduces with probability $\propto f_j$; offspring replaces a random neighbor.

Fitness under weak selection: $f_i=1-w_s+w_s\,\Pi_i$, $w_s\ll1$.

1 Monte Carlo step (MCS) $=N$ elementary updates.

## 4.3 Observables

**The fraction of cooperators is the order parameter; the critical point and exponents follow from its scaling, spreading experiments and finite-size scaling.**

*Protocol.* Random initial condition; discard $t_{\rm tr}$ MCS (transient); time average over the next $t_{\rm av}$ MCS; ensemble average over independent realizations; vary $L$ to control finite-size effects ($\xi_\perp\ll L$).

*Order parameter.*
$$\rho_C=\Big\langle \frac1N\sum_{i\in V}\mathbb 1[s_i \text{ cooperates}]\Big\rangle_t.$$
Critical point $b_c$, critical exponent $\beta$:
$$\rho_C(b)\sim(b_c-b)^{\beta}.$$
Fluctuations $\chi=N\big(\langle\rho_C^2\rangle-\langle\rho_C\rangle^2\big)$ are maximal at $b_c$.

*Spreading.* Single cooperator seed in the all-D state; $P_s(t)$, $n(t)$ are pure power laws only at $b=b_c$ (Sec. 3.3).

*Finite-size scaling* (Lübeck 2004). At $b=b_c$ (quasi-stationary state):
$$\rho_C\sim L^{-\beta/\nu_\perp}.$$

Approximations: Sec. 2.2.
