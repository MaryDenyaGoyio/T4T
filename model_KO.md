# 개요

1–3부: 분야의 배경. 4부: 모델을 정하는 일반 틀.

- **1. 게임**: 단판의 배신, 반복, 오류와 용서.
  - 1.1 사회적 딜레마. 1.2 3전략 동역학. 1.3 Markov chain으로서의 반복 게임.
- **2. 집단 동역학**: 전략 확산의 도구.
  - 2.1 다섯 메커니즘. 2.2 평균장과 쌍 근사. 2.3 유한 집단.
- **3. 네트워크와 상전이**: 공간 호혜와 흡수 상전이.
  - 3.1 그래프 위의 결과. 3.2 비평형 상전이. 3.3 흡수 상전이 스케일링.
- **4. 모델**: 그래프 위의 게임, 갱신 동역학, 관측량.
  - 4.1 그래프 위의 게임. 4.2 갱신 동역학. 4.3 관측량.

# 1. 게임

**단판에서는 배신이 유리하지만, 반복하면 호혜와 용서가 역할을 갖는다.**

## 1.1 사회적 딜레마

**단판 PD에서는 배신이 우월하므로, 잘 섞인 집단에서 협력은 사라진다.**

단판 PD: $T>R,\ P>S \Rightarrow$ D가 강우월전략; 유일한 내쉬 균형 $(D,D)$; $R>P \Rightarrow$ 파레토 비효율.

잘 섞인 집단, $\mathcal S=\{C,D\}$, replicator 방정식: $f_D>f_C\ \forall x_C\in(0,1) \Rightarrow x_C\to0$.

## 1.2 3전략 동역학 ($\{\text{ALLC},\text{ALLD},\text{TFT}\}$)

**ALLC, ALLD, TFT는 순환을 이루며, 무조건 협력자는 배신자에게 문을 열어 줄 수 있다.**

- **중립 표류 (neutral drift)**: ALLD가 없으면 $A_{\text{ALLC},\cdot}=A_{\text{TFT},\cdot}$ (4.1절) $\Rightarrow$ ALLC와 TFT는 선택적으로 중립.
- **진화적 순환** (Imhof, Fudenberg, Nowak 2005): ALLD $\to$ TFT $\to$ ALLC $\to$ ALLD.
- **순환 우위 (cyclic dominance)** (Szolnoki, Perc, Szabó 2009): 감시 비용 $c>0$ $\Rightarrow$ D가 ALLC를, TFT가 D를, ALLC가 TFT를 침투. 상: 정상 공존, 흡수, 진동.
- **외부 강제** (Szabó et al. 2000): 확률 $p$로 C를 강제하면 $p<p_c$에서 협력이 줄어든다.

## 1.3 Markov chain으로서의 반복 게임

**실행 오류가 있으면 TFT 쌍은 보복에 빠지고, 관용이 협력을 회복시킨다.**

기억 1 전략 $\mathbf p,\mathbf q$; 상태(X 기준) $\{CC,CD,DC,DD\}$; Y 기준 $\mathbf q'=(q_{CC},q_{DC},q_{CD},q_{DD})$.

전이 행렬:
$$M_{k\cdot}=\big(p_kq'_k,\ p_k(1-q'_k),\ (1-p_k)q'_k,\ (1-p_k)(1-q'_k)\big).$$

실행 오류 $\epsilon$: $\mathbf p\to(1-\epsilon)\mathbf p+\epsilon(\mathbf 1-\mathbf p)$.

보수 벡터 $\mathbf u=(R,S,T,P)$.
- 무한 반복: $\mathbf vM=\mathbf v$, $\sum_k v_k=1$, $\ \pi_X=\mathbf v\cdot\mathbf u$.
- 계속 확률 $w$: $\ \pi_X=(1-w)\,\mathbf v_0(I-wM)^{-1}\mathbf u$.

결과:
- 방법: Zagorsky et al. 2013; Yi, Baek, Choi 2016.
- TFT 대 TFT, $\epsilon>0$: $\mathbf v=(\tfrac14,\tfrac14,\tfrac14,\tfrac14)$, $\pi=(R+S+T+P)/4$.
- Generous TFT (GTFT): $\mathbf p=(1,q,1,q)$, $q>0$ (Molander 1985; Nowak & Sigmund 1992).
- Zero-determinant (ZD) 전략 (Press & Dyson 2012): $\tilde{\mathbf p}=(p_{CC}-1,\ p_{CD}-1,\ p_{DC},\ p_{DD})=\alpha\mathbf u_X+\beta\mathbf u_Y+\gamma\mathbf 1 \Rightarrow \alpha\pi_X+\beta\pi_Y+\gamma=0$.

# 2. 집단 동역학

**보수에 따른 모방이 잘 섞인 집단과 유한 집단에서 살아남는 전략을 정한다.**

## 2.1 협력 진화의 다섯 메커니즘 (Nowak 2006)

**협력을 유지하는 메커니즘은 다섯 가지이며, 이 문서는 네트워크 호혜를 다룬다.**

| 메커니즘 | 조건 |
|---|---|
| 혈연 선택 (kin selection) | $r>c/b$ ($r$: 근연도) |
| 직접 호혜 (direct reciprocity) | $w>c/b$ ($w$: 다음 판이 있을 확률) |
| 간접 호혜 (indirect reciprocity) | $q>c/b$ ($q$: 평판을 알 확률) |
| **네트워크 호혜 (network reciprocity)** | $b/c>k$ |
| 집단 선택 (group selection) | $b/c>1+n/m$ ($n$: 집단 크기, $m$: 집단 수) |

네트워크 호혜: 협력자가 클러스터를 이뤄 살아남는다.

## 2.2 평균장과 쌍 근사

**공간 구조가 없으면 PD에서 협력자는 늘 감소한다.**

- 다전략 replicator 방정식: $x_\alpha=|\{i:s_i=\alpha\}|/N$,
  $$\dot x_\alpha=x_\alpha\,(f_\alpha-\bar f),\qquad f_\alpha=\sum_\gamma A_{\alpha\gamma}x_\gamma,\qquad \bar f=\sum_\alpha x_\alpha f_\alpha.$$
- Pairwise comparison, 잘 섞인 집단, $N\to\infty$ (Traulsen, Nowak, Pacheco 2006):
  $$\dot x=x(1-x)\tanh\frac{\pi_C-\pi_D}{2K}.$$
  $K\gg|\pi_C-\pi_D|$: $\dot x\approx x(1-x)(\pi_C-\pi_D)/2K$ (replicator 방정식, 시간 재척도).
- 쌍 근사 (pair approximation) (Szabó & Tőke 1998; Szabó & Fáth 2007): 이웃 쌍 변수 $p(\alpha,\beta)$; 닫음
  $$p(\alpha,\beta,\gamma)\approx\frac{p(\alpha,\beta)\,p(\beta,\gamma)}{p(\beta)}.$$

## 2.3 유한 집단: 고정 확률 (fixation probability)

**유한 집단에서 돌연변이는 고정 확률이 1/N보다 크면 선택이 선호한다.**

크기 $N$의 잘 섞인 집단, 두 전략 $A,B$, $j$ = $A$의 수. $T_j^{\pm}=\Pr[j\to j\pm1]$인 birth–death 연쇄.

$$\phi_A=\frac{1}{1+\sum_{k=1}^{N-1}\prod_{j=1}^{k}T_j^-/T_j^+}\quad\text{(Nowak et al. 2004; Traulsen, Nowak, Pacheco 2006)}.$$

- 중립 표류: $\phi_A=1/N$. $\phi_A>1/N$ 이면 선택이 $A$를 선호.
- Pairwise comparison (Fermi): $T_j^-/T_j^+=\exp\{-[\pi_A(j)-\pi_B(j)]/K\}$ (Traulsen, Nowak, Pacheco 2006).
- 1/3 규칙 (Nowak et al. 2004): 약한 선택, $N\to\infty$, 내부 평형 $x^*$를 갖는 쌍안정 $A$ 대 $B$: $x^*<1/3 \Rightarrow \phi_A>1/N$.

# 3. 네트워크와 상전이

**공간 구조는 협력을 유지할 수 있으며, 협력의 소멸은 비평형 상전이이다.**

## 3.1 그래프 위의 확립된 결과

**그래프 위에서 협력자는 클러스터로 살아남으며, 그 조건은 차수와 갱신 규칙에 의존한다.**

- **Nowak & May (1992)**: weak PD, 정사각 격자, unconditional imitation. 협력자 클러스터로 C와 D 공존; $b$의 일정 범위에서 공간적 혼돈(spatial chaos).
- **Ohtsuki et al. (2006)**: $k$-정규 그래프, 약한 선택, $N\gg k$. 협력이 선택되는 조건 ($\phi_C>1/N>\phi_D$, $\phi$: 고정 확률)
  - Death–Birth: $b/c>k$
  - Imitation: $b/c>k+2$
  - Birth–Death: 없음.
- **Santos & Pacheco (2005)**: Barabási–Albert 네트워크, 누적 보수. PD 전 범위에서 협력 우세; 차수 이질성이 협력을 촉진. 이 이점은 누적(평균이 아닌) 보수에 의존.

## 3.2 비평형 상전이

**협력자의 소멸은 흡수 상태로의 비평형 상전이이며, 일반적으로 DP 보편성류에 속한다.**

- **흡수 상태 (absorbing state)**: 빠져나갈 확률이 0인 상태 (예: 모방 동역학에서 all-D).
- **Directed percolation (DP) 보편성류**: 단거리 상호작용, 추가 대칭 없는 단일 흡수 상태로의 연속 전이 (Janssen–Grassberger 추측). 공간 PD에서 C의 소멸은 DP에 속함 (Szabó & Tőke 1998, PRE 58, 69; Szabó et al. 2000, PRE 62, 1095).
- **잡음 $K$**: $b_c(K)$는 격자 위상에 의존. 삼각형 퍼콜레이션이 있으면(예: Kagome) $K\to0$에서 협력 최대; 없으면(정사각 격자) 최적 $K>0$ (Szabó, Vukov, Szolnoki 2005).

## 3.3 흡수 상전이: 스케일링 (Hinrichsen 2000; Lübeck 2004)

**임계점 근처에서 관측량은 거듭제곱 법칙을 따르며, 씨앗에서의 퍼짐과 외부 장에 대한 응답이 핵심 측정이다.**

임계점까지의 거리 $\Delta$ ($\Delta>0$: 활성 상).

| 양 | 스케일링 | 지수 (DP, $d=2$) |
|---|---|---|
| 정상 밀도 | $\rho\sim\Delta^{\beta}$ | $\beta=0.584$ |
| 공간 상관 길이 | $\xi_\perp\sim|\Delta|^{-\nu_\perp}$ | $\nu_\perp=0.734$ |
| 시간 상관 길이 | $\xi_\parallel\sim|\Delta|^{-\nu_\parallel}$ | $\nu_\parallel=1.295$ |
| 동역학 지수 | $z=\nu_\parallel/\nu_\perp$ | $z=1.76$ |
| 생존 확률 (씨앗, $\Delta=0$) | $P(t)\sim t^{-\delta}$ | $\delta=0.451$ |
| 활성 자리 수 (씨앗, $\Delta=0$) | $N(t)\sim t^{\theta}$ | $\theta=0.230$ |
| 장에 대한 응답 ($\Delta=0$) | $\rho\sim h^{\beta/\sigma}$ | $\sigma=2.18$ |

유한 크기 스케일링: $\rho(\Delta,L)=L^{-\beta/\nu_\perp}\,F(\Delta L^{1/\nu_\perp})$.

비활성 상 ($\Delta<0$), 씨앗에서의 퍼짐:
- 평균 클러스터 질량 $M\sim|\Delta|^{-\nu_\parallel(1+\theta)}$.
- 평균 생존 시간 $\tau\sim|\Delta|^{-\nu_\parallel(1-\delta)}$.

외부 장 $h$ (비율 $h$로 활성 자리가 자발 생성): 흡수 상태 없음.
- $\Delta<0$, 작은 $h$: $\rho_{\text{stat}}\simeq h\,M(\Delta)$.
- 감수율 $\chi=\partial\rho/\partial h\sim|\Delta|^{-\gamma}$, $\gamma=\sigma-\beta$.


# 4. 모델 (일반 틀)

**모델은 그래프 위의 게임, 갱신 동역학, 관측량으로 정해진다.**

## 4.1 그래프 위의 게임

**그래프 위의 개체는 이웃과 반복 PD를 하고, 보수는 이웃에 대해 합한다.**

*그래프.* $G=(V,E)$, $|V|=N$, $\mathcal N(i)=\{j:(i,j)\in E\}$, $k_i=|\mathcal N(i)|$.

예: 정사각 격자(주기 경계), 소세계 (Watts & Strogatz 1998), 무작위 그래프 (Erdős & Rényi 1959), 척도없는 네트워크 (Barabási & Albert 1999).

*단판 게임.* 보수: 보상 $R$, 호구 보수 $S$, 유혹 $T$, 처벌 $P$,
$$T>R>P>S,\qquad 2R>T+S.$$

| 매개변수화 | $R$ | $S$ | $T$ | $P$ |
|---|---|---|---|---|
| Weak PD (Nowak–May) | $1$ | $0$ | $b$ | $0$ |
| Donation game | $b-c$ | $-c$ | $b$ | $0$ |

*전략.* $\mathbf p=(p_R,p_S,p_T,p_P)\in[0,1]^4$, $p_X$: 직전 판 결과가 $X$일 때 협력할 확률.

$$
\text{ALLC (늘 협력)}=(1,1,1,1),\quad
\text{ALLD (늘 배신)}=(0,0,0,0),\quad
\text{TFT (Tit-for-Tat)}=(1,0,1,0).
$$

$\mathcal S\subseteq[0,1]^4$, $s_i(t)\in\mathcal S$.

*보수 행렬.* $A_{\mathbf p\mathbf q}$: 반복 PD에서 $\mathbf p$가 $\mathbf q$를 상대로 얻는 평균 보수 ($m$판, 또는 계속 확률 $w$).

예 (Szabó et al. 2000): $\mathcal S=\{\text{ALLC},\text{ALLD},\text{TFT}\}$, weak PD, 첫 판 무시 (정상 보수):
$$
A=\begin{array}{c|ccc}
 & \text{ALLC} & \text{ALLD} & \text{TFT}\\\hline
\text{ALLC} & 1 & 0 & 1\\
\text{ALLD} & b & 0 & 0\\
\text{TFT} & 1 & 0 & 1
\end{array}
$$

누적 보수:
$$\Pi_i(t)=\sum_{j\in\mathcal N(i)}A_{s_i(t)\,s_j(t)}.$$

## 4.2 갱신 동역학

**개체는 보수 차이가 클수록 높은 확률로 이웃의 전략을 복사한다.**

*갱신 규칙.* 무작위 순차 갱신 (random sequential update). $i\in V$를 균등 무작위 추출.

- **Fermi 규칙 (pairwise comparison)** (Szabó & Tőke 1998): $j\in\mathcal N(i)$를 균등 무작위 추출,
  $$\Pr[s_i\leftarrow s_j]=\frac{1}{1+\exp[(\Pi_i-\Pi_j)/K]},$$
  $K$: 잡음 (선택 강도 $=1/K$).
- **무조건 모방 (unconditional imitation, 결정론적)** (Nowak & May 1992): $j\in\mathcal N(i)$를 균등 무작위 추출, $\Pi_j>\Pi_i \Rightarrow s_i\leftarrow s_j$.
- **Death–Birth (DB) 갱신** (Ohtsuki et al. 2006): $i$가 죽고, 이웃 $j$가 $\propto f_j$ 확률로 자리를 채운다.
- **Birth–Death (BD) 갱신** (Ohtsuki et al. 2006): $j$가 $\propto f_j$ 확률로 번식; 자손이 무작위 이웃 하나를 대체.

약한 선택에서의 적합도: $f_i=1-w_s+w_s\,\Pi_i$, $w_s\ll1$.

1 Monte Carlo step (MCS) $=N$ 회 기본 갱신.

## 4.3 관측량

**협력자 비율이 질서 변수이며, 임계점과 지수는 그 스케일링, 퍼짐 실험, 유한 크기 스케일링으로 정해진다.**

*절차.* 무작위 초기 상태; $t_{\rm tr}$ MCS 버림 (과도 구간); 이후 $t_{\rm av}$ MCS 시간 평균; 독립 실현에 대한 앙상블 평균; $L$을 바꿔 유한 크기 효과 통제 ($\xi_\perp\ll L$).

*질서 변수.*
$$\rho_C=\Big\langle \frac1N\sum_{i\in V}\mathbb 1[s_i \text{ 협력}]\Big\rangle_t.$$
임계점 $b_c$, 임계 지수 $\beta$:
$$\rho_C(b)\sim(b_c-b)^{\beta}.$$
요동 $\chi=N\big(\langle\rho_C^2\rangle-\langle\rho_C\rangle^2\big)$은 $b_c$에서 최대이다.

*퍼짐.* 전부 D인 상태에 협력자 씨앗 하나; $P_s(t)$, $n(t)$는 $b=b_c$에서만 순수한 거듭제곱 법칙 (3.3절).

*유한 크기 스케일링* (Lübeck 2004). $b=b_c$에서 (준정상 상태):
$$\rho_C\sim L^{-\beta/\nu_\perp}.$$

근사: 2.2절.
