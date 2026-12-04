# 쉽게 읽는 Background와 Model

사람들이 이웃과 "협력할까, 배신할까" 게임을 계속하고, 돈을 더 번 이웃을 따라 한다(정확한 뜻은 4.2절). 그러면 사회 전체의 cooperation level이 어떻게 되는지를 보는 것이 evolutionary game theory on networks다.

# 읽는 순서

1–3부는 이 분야의 기초이고, 4부는 시뮬레이션 모델을 정하는 일반 틀이다.

- **1. Game**: 한 판이면 배신이 이기지만, 반복하면 되갚기와 용서가 의미를 갖는다.
  - 1.1 Social Dilemma: 왜 배신이 이기는가.
  - 1.2 세 전략: ALLC·ALLD·TFT는 가위바위보처럼 돈다.
  - 1.3 실수가 있는 반복 게임: 실수가 TFT를 무너뜨리고, 용서가 이를 고친다.
- **2. Population Dynamics**: 전략이 집단에 어떻게 퍼지는지 계산하는 도구.
  - 2.1 Five Mechanisms: 협력이 살아남는 다섯 길 중 이 문서는 network.
  - 2.2 평균장: network가 없으면 협력은 사라진다.
  - 2.3 유한 집단: 사람이 적으면 우연이 크게 작용한다.
- **3. Network와 Phase Transition**: network가 협력을 살리고, 그 생사는 상전이의 언어로 말한다.
  - 3.1 Network 결과: 협력자는 cluster로 버틴다.
  - 3.2 Phase Transition: 유혹이 커지면 협력이 갑자기 사라진다.
  - 3.3 Absorbing Transition의 언어: 임계점 근처를 재는 법.
- **4. Model**: 위 도구로 시뮬레이션 모델을 정하는 틀.
  - 4.1 Network와 Game: 누가 누구와 어떤 게임을 하나.
  - 4.2 Update Dynamics: 누가 누구를 따라 하나.
  - 4.3 Observables: 무엇을 어떻게 재나.

# 1. Game: 한 판과 반복 게임

**한 판에서는 배신이 이기지만, 같은 상대와 반복하면 되갚기와 용서가 의미를 갖는다.**

## 1.1 왜 Social Dilemma인가

**Prisoner's Dilemma에서는 상대가 무엇을 하든 배신이 이득이라, 섞여 사는 사회에서는 협력자가 사라진다.**

Prisoner's Dilemma(PD)의 payoff는 둘 다 협력하면 reward $R$, 둘 다 배신하면 punishment $P$, 나만 배신하면 temptation $T$, 나만 협력하면 sucker's payoff $S$이고, 크기 순서는

$$T>R>P>S,\qquad 2R>T+S.$$

두 번째 조건은 번갈아 가며 한 번씩 배신해 $T$와 $S$를 나눠 먹는 것보다 늘 함께 협력하는 편이 낫다는 뜻이다. 상대가 협력하든($T>R$) 배신하든($P>S$) 나는 배신하는 편이 이득이므로 defection이 dominant strategy다. 그래서 둘 다 배신해 $P$를 받는데, 이는 둘 다 협력했다면 받았을 $R$보다 작다. 모두가 아무하고나 섞여 만나는 well-mixed population에서는, 평균보다 잘 버는 전략이 늘어난다는 규칙(2.2절)에 따라 협력자 비율 $x$가 결국 0이 된다.

## 1.2 세 전략: ALLC, ALLD, TFT

**ALLC·ALLD·TFT는 가위바위보처럼 돌며, 늘 협력하는 ALLC가 늘면 배신자가 들어올 틈이 생긴다.**

전략은 직전 판 결과(내가 $R,S,T,P$ 중 무엇을 받았나)마다 이번에 협력할 확률을 적은 $\mathbf p=(p_R,p_S,p_T,p_P)$로 쓴다(memory-one strategy; Press & Dyson 2012, Hilbe 외 2018).

- ALLC (늘 협력): $(1,1,1,1)$
- ALLD (늘 배신): $(0,0,0,0)$
- Tit-for-Tat, TFT (당한 대로 되갚기): $(1,0,1,0)$

이 셋이 섞이면 묘한 일이 생긴다. ALLD가 없으면 ALLC와 TFT는 똑같이 행동하므로 ALLC가 우연히 늘어나도 아무도 막지 않는다(neutral drift). 그렇게 ALLC가 많아지면 ALLD가 들어와 등쳐 먹고, ALLD가 많아지면 TFT가 이기고, TFT 사이에서 다시 ALLC가 늘어나는 식으로

$$\text{ALLD}\to\text{TFT}\to\text{ALLC}\to\text{ALLD}$$

가위바위보처럼 돈다(evolutionary cycle, Imhof 외 2005). 또 매 순간 확률 $p$로 아무나 골라 억지로 협력시킬 때(위의 $\mathbf p$와는 다른 것), $p$가 작으면 오히려 협력이 줄고 문턱 $p_c$를 넘어야 늘어난다는 결과도 있다(Szabó 외 2000).

<p align="center"><img src="fig/fig1_cycle.png" alt="cycle" width="240"></p>

<p align="center"><sub>그림 1. 세 전략의 evolutionary cycle.</sub></p>

## 1.3 실수가 있는 반복 게임: Markov chain으로 계산하기

**실수가 있으면 TFT끼리는 보복의 악순환에 빠지고, 가끔 용서하는 전략이 이를 끊는다.**

반복 게임의 점수를 셀 때 흔히 쓰는 평균 점수표(4.1절)는 "아무도 실수하지 않는다"는 가정 위에 있다. 실제로는 손이 미끄러질 수 있으니, 확률 $\epsilon$으로 의도와 반대로 행동한다고 하자. 그러면 점수를 어떻게 계산할까?

두 사람이 한 판 하면 결과는 $CC$(둘 다 협력), $CD$, $DC$, $DD$ 넷 중 하나다. 1.2절의 전략은 직전 결과만 보고 이번 행동을 정하므로, 이번 결과의 확률도 직전 결과만으로 정해진다. 이렇게 "지금 상태가 다음 상태의 확률을 정하는" 과정을 Markov chain이라 한다. 직전 결과가 $k$일 때 내가 협력할 확률을 $p_k$, 상대가 협력할 확률을 $q_k$라 하면(상대 눈에는 $CD$가 $DC$로 보인다는 점만 주의), 다음 판이 $CC$일 확률은 $p_kq_k$, $CD$일 확률은 $p_k(1-q_k)$, 하는 식이다. 이 확률들을 $4\times4$ 표로 모은 것이 전이 행렬 $\mathbf Q$다(이 계산법: Zagorsky 외 2013; Yi, Baek, Choi 2016).

오래 반복하면 네 결과가 나오는 비율이 일정해진다. 이 비율 $\mathbf v=(v_{CC},v_{CD},v_{DC},v_{DD})$는 $\mathbf v\mathbf Q=\mathbf v$, 즉 "한 판 더 해도 비율이 그대로"라는 식을 풀어 구하고(stationary distribution), 한 판당 평균 점수는

$$\pi=v_{CC}R+v_{CD}S+v_{DC}T+v_{DD}P$$

이다.

TFT끼리 해 보면 약점이 보인다. 한쪽이 실수로 배신하면 상대가 다음 판에 되갚고, 그걸 또 되갚아 $CD$와 $DC$가 번갈아 나온다. 다시 실수가 나야 이 사슬에서 빠져나오는데, $CC$로 갈지 $DD$로 갈지도 반반이다. 결국 네 결과가 1/4씩 나와서(Yi, Baek, Choi 2016; 그림 2는 위 식을 직접 계산한 것), $\epsilon$이 아무리 작아도(0만 아니면) 평균 점수가 $(R+S+T+P)/4$다. 그림 2의 값($R=3,S=0,T=5,P=1$)이면 서로 협력할 때의 3이 아니라 2.25다.

상대가 배신해도 확률 $g$로 협력해 주는 TFT를 Generous TFT(GTFT)라 한다. 이 용서가 보복 사슬을 끊어 $CC$로 돌아오게 한다(Molander 1985; Nowak & Sigmund 1992; Wu & Axelrod 1995). 용서가 이득이 될 수 있는 이유가 여기 있다. 참고로 같은 계산 틀에서 Press와 Dyson(2012)은, 상대가 무엇을 하든 내 점수와 상대 점수 사이에 원하는 일차식 관계를 강제하는 zero-determinant(ZD) 전략을 찾았다.

<p align="center"><img src="fig/fig2_noise.png" alt="" width="340"></p>

<p align="center"><sub>그림 2. 실수 확률에 따른 한 판당 평균 점수 (정확한 계산). TFT끼리는 실수가 조금만 있어도 2.25로 떨어진다.</sub></p>

# 2. Population Dynamics: 전략이 집단에 퍼지는 법

**잘 버는 전략이 늘어난다는 규칙 하나로, 섞인 집단과 유한 집단에서 무엇이 살아남는지 계산할 수 있다.**

## 2.1 그런데 현실엔 협력이 있다: Five Mechanisms (Nowak 2006)

**협력이 살아남는 길은 다섯 가지이고, 이 문서는 협력자끼리 뭉쳐서 사는 network reciprocity를 다룬다.**

Nowak(2006)은 협력이 살아남는 이유를 다섯 가지로 정리하고, 각각 협력이 이기는 조건을 식 하나로 줬다. 여기서 협력은 "비용 $c$를 내서 상대에게 이득 $b$를 준다"는 뜻이다.

| Mechanism | 뜻 | 조건 |
|---|---|---|
| Kin selection | 가족이라 돕는다 | $r>c/b$ ($r$: 근연도) |
| Direct reciprocity | 또 만날 사이라 돕는다 | $w>c/b$ ($w$: 다음 판이 있을 확률) |
| Indirect reciprocity | 평판이 퍼지니 돕는다 | $q>c/b$ ($q$: 평판을 알 확률) |
| **Network reciprocity** | 협력자끼리 뭉치면 산다 | $b/c>k$ ($k$: 이웃 수) |
| Group selection | 협력하는 집단이 이긴다 | $b/c>1+n/m$ ($n$: 집단 크기, $m$: 집단 수) |

이 문서는 network reciprocity 쪽이고, 핵심은 협력자끼리 cluster(서로 이웃한 협력자 덩어리)를 이루면 배신자에게 먹히지 않는다는 것이다.

## 2.2 평균장으로 손계산하기

**network를 무시한 평균장 계산에서는 PD의 협력자가 늘 줄어든다.**

평균장(mean field)은 network를 지우고 "모두가 모두를 만난다"고 치는 근사다. 그러면 사회 상태는 협력자 비율 $x$ 하나로 요약되고, 협력자의 평균 점수 $\pi_C$와 배신자의 평균 점수 $\pi_D$도 $x$만으로 계산된다. 갱신 규칙이 Fermi rule(4.2절: 이웃이 더 벌었을수록 따라 할 확률이 커지고, $K$는 그 무작위성의 크기)이면

$$\dot x=x(1-x)\tanh\frac{\pi_C-\pi_D}{2K}$$

이다(Traulsen, Nowak, Pacheco 2006). $\dot x$는 $x$가 시간에 따라 변하는 속도다. $x(1-x)$는 협력자와 배신자가 마주칠 기회이고, $\tanh$는 부호만 보면 되는 함수라 협력자가 더 벌면($\pi_C>\pi_D$) $x$가 늘고 덜 벌면 준다. PD에서는 상대가 누구든 배신이 더 버니 늘 $\pi_C<\pi_D$이고, $x$는 줄기만 한다(그림 3). 1.1절의 "well-mixed에서는 협력이 죽는다"가 바로 이 식이다.

평균장은 "내 이웃이 협력자면 그 이웃의 이웃도 협력자일 가능성이 크다"는 상관을 버린다. pair approximation은 이웃한 두 사람의 상태 확률 $\Pr(s,s')$(예: $\Pr(C,D)$ = 이웃한 쌍이 협력자–배신자일 확률)까지 따라가며 이 상관을 일부 살린다. 그런데 쌍이 어떻게 바뀌는지 계산하려면 세 사람이 나란히 선 확률 $\Pr(s,s',s'')$가 필요해서, 이를 다시 쌍으로 근사해 계산을 끝맺는다.

$$\Pr(s,s',s'')\approx\frac{\Pr(s,s')\,\Pr(s',s'')}{\Pr(s')}$$

여기서 $s,s',s''$는 각자 C 또는 D이고, $\Pr(s')$는 한 사람이 $s'$일 확률이다. 가운데 사람을 공유하는 두 쌍이 서로 독립이라고 보는 근사다. 격자 위 PD에서는 pair approximation이 시뮬레이션과 꽤 어긋나서, 더 큰 덩어리로 닫는 근사가 쓰인다(Szabó & Tőke 1998; 정리는 Szabó & Fáth 2007).

<p align="center"><img src="fig/fig3_meanfield.png" alt="" width="340"></p>

<p align="center"><sub>그림 3. well-mixed 평균장. 협력자 비율은 어디서 시작해도 줄어든다.</sub></p>

## 2.3 유한 집단: Fixation probability

**유한 집단에서는 우연이 크게 작용하며, 새 전략이 전체를 차지할 확률이 1/N보다 크면 선택된 것이다.**

사람 수 $N$이 유한하면 우연이 크게 작용한다. 동전을 10번 던지면 앞면이 7번 나오는 일이 흔하듯, 조금 불리한 전략도 운으로 퍼질 수 있고 유리한 전략도 운으로 사라질 수 있다. 그래서 묻는 질문이 "새 전략 $A$를 쓰는 사람 한 명이 들어왔을 때, 결국 모두가 $A$가 될 확률은?"이고, 이를 fixation probability $\phi_A$라 한다.

$A$를 쓰는 사람이 $j$명일 때 한 번의 갱신에서 $j$가 하나 늘 확률을 $T_j^+$, 하나 줄 확률을 $T_j^-$라 하자(temptation $T$와는 상관없는 기호다). $j$는 한 칸씩 오르내리다 0($A$ 소멸)이나 $N$($A$ 장악)에서 멈추고, 장악할 확률은

$$\phi_A=\frac{1}{1+\sum_{k=1}^{N-1}\prod_{j=1}^{k}T_j^-/T_j^+}$$

이다(Nowak 외 2004; Traulsen, Nowak, Pacheco 2006). $T_j^-/T_j^+$는 "줄 확률 ÷ 늘 확률"이라, $A$가 불리할수록 분모가 커지고 $\phi_A$는 작아진다.

아무 유불리가 없으면(중립) $N$명 중 누구의 전략이 결국 전체를 차지할지 공평하므로 $\phi_A=1/N$이다. 그래서 $\phi_A>1/N$이면 "선택(selection, 점수 차에 따른 따라 하기)이 $A$를 밀어준다"고 말한다. Fermi rule에서는 $T_j^-/T_j^+=\exp\{-[\pi_A(j)-\pi_B(j)]/K\}$로 간단해진다. 여기서 $\pi_A(j)$, $\pi_B(j)$는 $A$가 $j$명일 때 $A$와 기존 전략 $B$의 평균 점수다(Traulsen, Nowak, Pacheco 2006). Nowak 외(2004)는 이 틀로, 무한 집단에서는 ALLD를 못 이기는 TFT도 유한 집단에서는 선택될 수 있음을 보였다(그림 4).

<p align="center"><img src="fig/fig4_fixation.png" alt="" width="340"></p>

<p align="center"><sub>그림 4. ALLD 집단에 들어온 TFT 한 명이 전체를 차지할 확률 × <i>N</i>. 1보다 크면 선택이 TFT를 밀어준다.</sub></p>

# 3. Network와 Phase Transition

**이웃이 정해지면 협력이 살아날 수 있고, 그 생사가 갈리는 지점은 물리의 상전이와 같은 법칙을 따른다.**

## 3.1 Network 위의 주요 결과

**이웃이 정해진 network에서는 협력자가 cluster로 버티며, 그 조건은 이웃 수와 update rule에 달려 있다.**

Nowak과 May(1992)는 바둑판처럼 각자 상하좌우 이웃 4명과만 만나는 square lattice 위에서는 협력자가 cluster로 버틴다는 것을 보였다. Ohtsuki 외(2006)는 이웃이 $k$명인 network에서 협력이 이기는 조건이 update rule, 즉 누가 누구의 전략을 따라 하는 방식(4.2절)에 따라 다르다는 것을 보였다.

- Death–Birth (한 명이 빠지고 이웃 중 잘 번 쪽이 그 자리를 채움): $b/c>k$
- Imitation (자기 전략을 유지하거나, 잘 번 이웃을 확률적으로 따라 함): $b/c>k+2$
- Birth–Death (잘 번 사람이 번식해 이웃 하나를 대체): 협력이 이기지 못함

Santos와 Pacheco(2005)는 대부분은 이웃이 적고 소수의 hub(마당발)만 이웃이 아주 많은 scale-free network가 협력에 유리하다는 것을 보였다. hub가 협력하면 그 주변이 다 협력으로 물들기 때문이다.

<p align="center"><img src="fig/fig5_cluster.png" alt="cluster" width="380"></p>

<p align="center"><sub>그림 5. Square lattice 시뮬레이션. <i>b</i>가 작으면 협력자(파랑)가 cluster로 살아남는다.</sub></p>

## 3.2 물리학자가 보는 방식: Phase Transition

**배신의 유혹이 어느 값을 넘으면 협력자가 갑자기 사라지는 phase transition이 일어난다.**

사회가 "모두 배신" 상태에 한번 빠지면 다시 나오지 못한다. 이런 상태를 absorbing state라 한다. 배신의 유혹 $b$(혼자 배신했을 때의 payoff $T$, 4.1절)를 조금씩 키우면 어느 값 $b_c$에서 협력자가 뚝 사라지는데, 물이 0도에서 얼듯 상태가 바뀌는 이 현상이 phase transition이다. 그 근처에서 협력자 비율 $\rho_C$(network 위에서 잰 값; 2.2절의 $x$와 같은 양)는

$$\rho_C\sim(b_c-b)^{\beta}$$

처럼 power law로 줄어든다. 격자 위 PD에서 잰 이 지수 $\beta$는 약 0.58로(Szabó & Tőke 1998), 산불 번짐이나 전염병 소멸 모델과 같은 값이다. 이런 무리를 directed percolation(DP) universality class라 부른다(Hinrichsen 2000). 사람들이 가끔 못한 이웃을 따라 하는 정도인 noise $K$도 $b_c$를 바꾼다. square lattice에서는 $b_c$가 적당한 $K$에서 가장 크고 $K\to0$이나 $K\to\infty$에서는 1로 떨어지지만, 삼각형 고리가 많은 격자(triangular, kagome)에서는 $K\to0$에서도 협력이 유지된다(Szabó, Vukov, Szolnoki 2005; Szabó & Fáth 2007).

<p align="center"><img src="fig/fig6_phase.png" alt="phase" width="340"></p>

<p align="center"><sub>그림 6. <i>b</i>에 따른 협력자 비율. <i>b</i> ≈ 1.04에서 absorbing state로 넘어간다.</sub></p>

## 3.3 Absorbing Phase Transition의 언어 (Hinrichsen 2000; Lübeck 2004)

**임계점 근처의 거듭제곱 법칙이 결과를 말하는 언어이고, 씨앗 하나의 퍼짐과 외부 장에 대한 응답이 핵심 측정이다.**

3.2절의 power law를 넓힌 것이 이 절이고, PRE 논문은 결과를 이 언어로 말한다. 임계점까지의 거리를 $\Delta=b_c-b$로 쓴다. $\Delta>0$이면 협력이 살아 있는 쪽(active phase), $\Delta<0$이면 결국 모두 배신하는 쪽(absorbing phase)이다. 임계점에 다가갈수록($|\Delta|\to0$) 여러 양이 0으로 가거나 한없이 커지는데, 모두 $|\Delta|$나 시간 $t$의 거듭제곱을 따른다. 그 지수는 모델의 세부(PD인지 전염병인지)와 상관없이 같은 경우가 많아서, 지수로 모델들을 무리 짓는다(universality class). 2차원 DP의 값은 다음과 같다.

| 양 | 뜻 | 법칙 | 지수 |
|---|---|---|---|
| 협력자 비율 $\rho_C$ | 오래 돌린 뒤의 협력자 비율 | $\Delta^{\beta}$ | $\beta=0.584$ |
| 상관 길이 $\xi_\perp$ | 협력 덩어리의 전형적 크기 | $|\Delta|^{-\nu_\perp}$ | $\nu_\perp=0.734$ |
| 완화 시간 $\xi_\parallel$ | 상태가 자리 잡는 데 걸리는 시간 | $|\Delta|^{-\nu_\parallel}$ | $\nu_\parallel=1.295$ |
| 생존 확률 $P_s(t)$ | 씨앗이 $t$까지 살아 있을 확률 ($b=b_c$) | $t^{-\delta}$ | $\delta=0.451$ |
| 퍼진 수 $n(t)$ | 씨앗에서 생긴 협력자 수의 평균 ($b=b_c$) | $t^{\theta}$ | $\theta=0.230$ |
| 장에 대한 응답 | 장의 세기 $h$에 따른 $\rho_C$ ($b=b_c$) | $h^{\beta/\sigma}$ | $\sigma=2.18$ |

첫째 측정이 **spreading experiment**다. 모두 배신하는 사회 한가운데 협력자 씨앗(2×2 덩어리)을 심고 지켜본다. $b<b_c$면 퍼지고, $b>b_c$면 금방 죽고, $b=b_c$에서는 $P_s(t)$와 $n(t)$가 표의 거듭제곱대로 천천히 변한다(그림 7). $b>b_c$에서 씨앗은 결국 죽지만, 죽기 전까지 만든 협력자 수를 시간에 걸쳐 모두 더한 총량(cluster mass) $\mathcal M$과 평균 수명 $\tau$는 임계점에 가까울수록 커진다.

$$\mathcal M\sim|\Delta|^{-\nu_\parallel(1+\theta)},\qquad \tau\sim|\Delta|^{-\nu_\parallel(1-\delta)}$$

<p align="center"><img src="fig/fig7_spreading.png" alt="" width="520"></p>

<p align="center"><sub>그림 7. Spreading experiment (실제 시뮬레이션). 왼쪽: 씨앗이 살아 있을 확률, 오른쪽: 협력자 수.</sub></p>

둘째가 **external field**(외부 장)다. 바깥에서 협력자를 계속 만들어 넣는 것으로, 매 순간 아무 자리에서나 비율 $h$로 사람이 저절로 협력자로 바뀐다고 하자. 그러면 "모두 배신"에 빠져도 다시 씨앗이 생기므로 absorbing state가 사라지고, 날카롭던 전이가 흐려진다. $b>b_c$에서는 생긴 씨앗들이 각자 $\mathcal M$만큼 협력을 만들고 죽으므로, 협력자 비율은 대략

$$\rho_C\simeq h\,\mathcal M$$

즉 "씨앗이 생기는 빈도 × 씨앗 하나가 만드는 총량"이다(Hinrichsen 2000).

# 4. Model: 무엇을 정해야 시뮬레이션이 돌아가나

**시뮬레이션 모델은 network와 게임, 따라 하기 규칙, 측정량으로 정해진다.**

여기서는 PRE 같은 통계물리 쪽에서 표준으로 쓰는 설정(Szabó 그룹; 정리는 Szabó & Fáth 2007)을 따른다. weak PD, 첫 판을 무시한 평균 payoff, Fermi rule, lattice 위 Monte Carlo 시뮬레이션, phase transition 측정이 그것이다. 이 분야에는 다른 흐름도 있다. Nowak·Ohtsuki 쪽(수리생물학; 예: Nowak 외 2004, Ohtsuki 외 2006)은 donation game과 약한 선택(weak selection, 점수 차가 번식에 아주 조금만 영향을 주는 경우)을 쓰고, 돌연변이 하나가 집단 전체를 차지할 확률인 fixation probability를 계산하며, Death–Birth rule을 많이 쓴다. Imhof·Hilbe 쪽(예: Imhof 외 2005, Hilbe 외 2018)은 반복 게임을 제대로 다뤄, 다음 판이 있을 확률 $w$와 행동 실수(의도와 다르게 행동할 확률)까지 넣고 평균 payoff를 직접 계산한다. 첫 판도 무시하지 않는다. 아래 설정은 이 중 하나를 고른 것이지 이 분야의 일반론은 아니다.

## 4.1 Network와 Game (Szabó et al. 2000)

**사람은 network의 점이고, 이웃과 반복 게임을 해서 평균 점수표대로 점수를 모은다.**

사람 $N$명을 node, 아는 사이를 edge로 그린 network $G=(V,E)$($V$: node 모음, $E$: edge 모음)에서 이웃 $\mathcal N(i)$하고만 게임한다. network는 square lattice, lattice에 먼 지름길을 조금 더한 small-world(Watts & Strogatz 1998), 무작위로 선을 이은 random graph(Erdős & Rényi 1959), 이웃이 아주 많은 hub가 있는 scale-free network(Barabási & Albert 1999) 중에서 고르며, 보통 이웃 수는 $k=4$ 정도로 둔다.

<p align="center"><img src="fig/fig8_networks.png" alt="networks" width="520"></p>

<p align="center"><sub>그림 8. 자주 쓰는 network (점 크기 = 이웃 수).</sub></p>

한 판의 payoff는 weak PD(Nowak–May) 설정 $R=1,\ T=b,\ P=S=0\ (1<b\le2)$을 가장 많이 쓴다. $P=S$라서 $P>S$가 등호로 겨우 걸리는 "약한" 딜레마이고, 변수가 $b$ 하나뿐이라 다루기 쉽다. (2.1절의 $b$는 이득, 여기서 $b$는 유혹으로 뜻이 다르다.) 같은 이웃과 여러 판을 하면 전략끼리의 평균 payoff matrix $A$를 만들 수 있다.

| 나 \ 상대 | ALLC | ALLD | TFT |
|---|---|---|---|
| ALLC | 1 | 0 | 1 |
| ALLD | $b$ | 0 | 0 |
| TFT | 1 | 0 | 1 |

ALLD는 ALLC를 만나면 $b$를 뜯어간다. TFT는 ALLD를 만나면 첫 판에 협력해 ALLD에게 $b$를 내주고, 그 뒤로는 서로 배신해 둘 다 0이 된다. 여러 판의 평균에서 이 첫 판 몫은 작으므로 보통 무시해 둘 다 0으로 쓴다. $s_i$를 $i$의 전략이라 하면, 내 점수는 이웃 모두와 한 게임 점수의 합인 accumulated payoff

$$\Pi_i=\sum_{j\in\mathcal N(i)}A_{s_i s_j}$$

이다.

## 4.2 Update Dynamics: 누가 누구를 따라 하나

**한 번의 갱신에서 무작위로 고른 사람이 이웃과 점수를 비교해 확률적으로 그 전략을 따라 한다.**

"따라 한다"는 내 전략을 이웃의 전략으로 바꾼다는 뜻이다. 한 번의 갱신은 다음과 같다. 무작위로 한 사람 $i$와 그 이웃 $j$를 하나 고르고, 확률 $W$로

$$s_i\leftarrow s_j$$

로 바꾸며, 확률 $1-W$로는 그대로 둔다. $W$는 점수 차 $\Pi_j-\Pi_i$가 클수록, 즉 이웃이 나보다 더 벌었을수록 커진다. 가장 많이 쓰는 Fermi rule(Szabó & Tőke 1998)에서는

<p align="center"><img src="fig/fig9_update.png" alt="update" width="340"></p>

<p align="center"><sub>그림 9. 갱신 한 번: 확률 <i>W</i>로 <i>i</i>가 <i>j</i>의 전략을 따른다.</sub></p>

$$W=\frac{1}{1+\exp[(\Pi_i-\Pi_j)/K]}$$

이다. 이웃이 더 벌었을수록 따라 할 확률이 1에 가깝지만 가끔 못한 이웃도 따라 하며, 그 실수 정도가 noise $K$다($K\to0$이면 무조건 잘 번 쪽을 따라 한다). 이 외에 쓰이는 rule은 다음과 같다.

<p align="center"><img src="fig/fig10_fermi.png" alt="Fermi rule" width="340"></p>

<p align="center"><sub>그림 10. Fermi rule. <i>K</i>가 작을수록 더 번 쪽을 확실히 따른다.</sub></p>

- Unconditional imitation: 이웃이 더 벌었으면 무조건 따라 한다(Nowak & May 1992).
- Death–Birth: 한 명이 빠지고, 잘 번 이웃의 전략이 그 자리를 채운다.
- Birth–Death: 잘 번 사람이 번식해 이웃 하나를 대체한다.

(뒤의 둘은 Ohtsuki 외 2006의 정의를 따른다.)

모든 사람이 평균 한 번씩 기회를 받으면 시간이 한 칸(1 Monte Carlo step, MCS) 간다.

## 4.3 Observables: 무엇을 재고 어떻게 푸나

**오래 돌린 뒤의 협력자 비율을 재고, 그것이 $b$에 따라 어디서 0이 되는지와 그 근처의 스케일링을 본다.**

시뮬레이션은 무작위 상태에서 시작하므로 처음 얼마간은 그 흔적이 남는다. 이 구간(transient)은 버리고, 값이 일정한 높이에서 흔들리기 시작한 뒤의 구간만 평균한다(그림 11). 같은 설정을 seed만 바꿔 여러 번 돌려 평균하고, 격자 크기 $L$을 바꿔도 값이 같은지 확인한다.

<p align="center"><img src="fig/fig11_timeseries.png" alt="" width="340"></p>

<p align="center"><sub>그림 11. 협력자 비율의 시간 변화 (실제 시뮬레이션). 회색 구간은 버리고 나머지를 평균한다.</sub></p>

재는 양은 오래 돌린 뒤 협력하는 사람의 비율인 order parameter $\rho_C$다. 유혹 $b$를 바꿔 가며 $\rho_C$가 0이 되는 critical point $b_c$를 찾고, 그 근처에서

$$\rho_C\sim(b_c-b)^{\beta}$$

의 critical exponent $\beta$를 본다. 임계점에서는 run마다 값이 크게 흔들리므로, 흔들림의 크기 $\chi=N\big(\langle\rho_C^2\rangle-\langle\rho_C\rangle^2\big)$($\langle\cdot\rangle$는 여러 run의 평균)가 가장 큰 곳으로 $b_c$를 잡을 수 있다. 3.3절의 spreading experiment도 $b_c$를 찾는 방법이다. $b=b_c$에서만 $P_s(t)$와 $n(t)$가 곧은 거듭제곱 법칙을 따르기 때문이다.

임계점 근처에서는 협력 덩어리의 크기 $\xi_\perp$가 커져 격자 크기 $L$에 닿는다. 그래서 $b=b_c$에서는 협력자 비율이 $L$에 따라

$$\rho_C\sim L^{-\beta/\nu_\perp}$$

로 줄어들고(Lübeck 2004; 유한한 격자는 결국 "모두 배신"에 빠지므로 빠지기 전의 값으로 잰다), 여러 $L$에서 잰 값을 이 꼴로 겹쳐 보면 지수를 확인할 수 있다(finite-size scaling).

손으로 계산하는 방법(평균장, pair approximation)은 2.2절에 있다.
