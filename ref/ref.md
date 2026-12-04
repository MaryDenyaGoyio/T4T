# 선행연구 (ref/)

✅ 서지 확인 · ⚠️ 저널 정보 미확인(arXiv·투고판만 확인) · PDF는 로컬 폴더에만 있음, 받은 곳은 [ref/links.md](https://github.com/MaryDenyaGoyio/T4T/blob/main/ref/links.md)

## 1. 한눈에

**Question axis × Conclusion type**: 무엇을 묻고(행), 어떤 종류의 결론을 냈나(열).

칸의 숫자 = PRE·PRR 표본 155편 중 그 칸에 드는 편수(2.2절). 이름 = 우리 ref에서 그 칸에 드는 논문(→ 는 다른 폴더에 있는 것).

| | Phase transition·universality | Phase diagram | Effect of structure | Scaling law | Order·pattern | Mechanism effect |
|---|---|---|---|---|---|---|
| **Q1** Critical mass | **1** · Szabó 2000 → | **0** | **1** | **1** · Nakajima 2014, Xie 2011 | **2** · He 2024, Cardillo 2020, Centola 2018, Yang 2015 | **1** · Masuda 2012 |
| **Q2** Time scale | **0** | **0** | **0** | **7** · Kim 2002 | **4** | **4** · Szolnoki 2013, Zagorsky 2013 → |
| **Q3** Individual influence | **0** | **0** | **2** · Fowler 2010, Simko 2013 | **0** · Kim 2002 → | **0** | **2** |
| 그 외 (어느 Q에도 안 맞음) | **7** | **9** | **23** | **5** | **28** | **48** |

- 표본에서 Method·concept 논문 10편은 결론 축 밖이라 표에서 뺐다. 행 합계: Q1 6, Q2 15, Q3 4, 그 외 120편.
- 한계: 표본은 arXiv에 올라온 PRE·PRR 논문뿐이고, Q 태그와 결론 종류 모두 초록을 보고 Claude가 붙였다.

**Question axis (Q)**: 무엇을 묻나

| 폴더 | 내용 | 선행연구 밀도 |
|---|---|---|
| `Q1_critical_mass/` | **Critical mass**: 고정된 소수가 몇 %면 전체가 바뀌나 | 붐빔 (Q1.1, Q1.2, Q1.3, S1.2) |
| `Q2_payoff_timescale/` | **Time scale**: 붕괴·회복·보상까지 걸리는 시간 | 직접 다룬 논문 못 찾음 (가까운 것 Q2.1, S2.4) |
| `Q3_individual_legacy/` | **Individual influence**: 한 사람이 전체에 남기는 영향 | 실험(Q3.1)·배신자 중심성(Q3.2)만; 협력자 한 명을 시뮬레이션으로 잰 것은 못 찾음 |

**Strategy axis (S)**: 어떤 strategy를 넣나

| 폴더 | 내용 |
|---|---|
| `S1_TFT_ALLD_ALLC/` | **Three strategies**: TFT·ALLD·ALLC를 함께 |
| `S2_forgiveness/` | **Forgiveness**: GTFT, 사과·용서 전략 |

**Background (1–3)**: 주제와 무관한 기초

| 폴더 | 내용 |
|---|---|
| `1_classics/` | **Classics**: network 위 협력 진화의 출발점, network 모형 |
| `2_reviews/` | **Reviews**: Phys. Rep. 리뷰 |
| `3_theory_tools/` | **Theory tools**: absorbing transition scaling, external field, fixation |

- 한 논문이 두 곳에 걸치면 한 곳에 두고, 다른 곳에는 (번호)로 가리킨다.

## 2. Conclusion types

논문이 어떤 종류의 physical result를 내는지로 본 축이다. Q·S가 "무엇을 묻고 넣나"(입력)라면, 이건 "무엇을 내놓나"(출력)라서 Q와 교차해 본다.

### 2.1 종류와 정의

PRE 논문은 보통 아래 중 하나 이상을 정량적으로 낸다.

| Conclusion type | 꼴 | 논문 |
|---|---|---|
| Phase transition & universality class | 협력 소멸 전이 $b_c$의 critical exponent, 어느 universality class(주로 DP)에 속하나, 조건이 붙으면 바뀌나 | 3.5 Szabó & Tőke 1998 ($\beta\approx0.58$), S1.2 Szabó 2000 (C·D·TFT, $d=1,2,3$), 3.1–3.3 (이론) |
| Phase diagram | $b$, noise $K$, 비용 공간에서 coexistence·absorbing·oscillation 영역의 지도 | 3.6 Szabó 2005 ($b_c(K)$의 격자 의존), S1.1 Szolnoki 2009 (3전략) |
| Effect of structure | 이질적 network가 협력을 돕나, 협력 조건의 닫힌 꼴, mean-field이 언제 틀리나, 차원 의존 | 1.3 Santos & Pacheco 2005, 1.4 Santos 2006, 1.5 Ohtsuki 2006 ($b/c>k$), 1.7 Allen 2017, S1.2 Szabó 2000 |
| Scaling law (time·size) | fixation 확률·시간의 $N$ 의존, 합의 시간, 침투 속도, 붕괴·회복 시간의 비대칭 | 3.4 Traulsen 2006, Q1.5 Xie 2011 (≈10%에서 합의 시간 급감), Q2.1 Kim 2002, Q2.2 Szolnoki 2013 |
| Order of transition & patterns | 연속 대 불연속, tipping point 유무, cycle·limit cycle, 협력 덩어리의 percolation, 공간 패턴 | Q1.2 Cardillo 2020 (stag hunt엔 있고 PD엔 없음), S1.3 Imhof 2005, S1.5 Toupo 2015, Q1.7 Yang 2015, 1.2 Nowak & May 1992, Q2.2 Szolnoki 2013 |

이 다섯 개에 **Mechanism effect**(어떤 장치가 협력 수준을 올리거나 내린다, 최적값이 있다)를 더해 여섯 종류로 본다. Mechanism effect는 분야에서 가장 흔한 결론이다(2.2). 실험·리뷰·지표 제안 같은 것은 결론이 아니라 방법이라 이 축에 넣지 않는다; 실험 논문은 그 결과로 분류하고 (실험)이라 적는다.

새 주제를 고를 때는 그 현상에서 이 중 무엇(phase diagram, exponent·universality class, scaling law)이 나올 수 있는지를 함께 본다.

### 2.2 분야 전체에서의 비율 (PRE·PRR 155편)

arXiv에서 초록에 evolutionary game / prisoner's dilemma / public goods game / snowdrift가 들어 있고(분야 physics.soc-ph, q-bio.PE, cond-mat.stat-mech, nlin.AO), DOI나 journal_ref로 PRE·PRR 출판이 확인된 논문 전부(1999–2026, 155편)를 초록으로 분류했다. 한 편에 주된 결론 하나만 셌다. 위 다섯 종류에 안 맞는 것이 많아 두 칸을 더했다(Method·concept는 결론이 아니라 방법이라 결론 축에서는 뺀다): **Mechanism effect**(어떤 장치가 협력 수준을 올리거나 내리거나 최적값을 갖는다는 결론), **Method·concept**(분석 기법, 안정성 개념, network 추론 등).

| Main conclusion | 1999–2026 (155편) | 2015–2026 (71편) |
|---|---|---|
| Phase transition·universality | 8 (5%) | 3 (4%) |
| Phase diagram | 9 (6%) | 2 (3%) |
| Effect of structure | 26 (17%) | 13 (18%) |
| Scaling (time·size) | 13 (8%) | 4 (6%) |
| Order of transition·patterns | 34 (22%) | 20 (28%) |
| Mechanism effect | 55 (35%) | 20 (28%) |
| *(결론 축 밖)* Method·concept | 10 (6%) | 9 (13%) |

- 가장 많은 것은 Mechanism effect(35%)와 Order of transition·patterns(22%; cycle·oscillation·bistability·percolation·tipping point 포함)이다.
- Phase transition·universality(지수를 잰 것)와 phase diagram은 합쳐 11%로 적다. 2015년 이후엔 7%.
- 한계: arXiv에 올라와 출판 정보가 적힌 논문만 들어가므로 PRE 전체의 표본이 아니다. 분류는 초록만 보고 한 사람(Claude)이 했고, 경계에 걸친 논문이 적지 않다(예: Mechanism effect를 패턴으로 설명한 논문).

<details><summary>분류한 155편 목록 (결론 종류, Q 태그)</summary>

| 연도 | 제목 | 결론 종류 | Q |
|---|---|---|---|
| 1999 | [Spatial evolutionary prisoner's dilemma game with three strategies and external constraints](http://arxiv.org/abs/cond-mat/9911408v2) | Phase transition·universality | Q1 |
| 2000 | [Social games in a social network](http://arxiv.org/abs/nlin/0010015v1) | Effect of structure |  |
| 2001 | [Disordered Environments in Spatial Games](http://arxiv.org/abs/cond-mat/0107565v1) | Mechanism effect |  |
| 2002 | [Co-evolutionary games on networks](http://arxiv.org/abs/cond-mat/0208273v1) | Phase transition·universality |  |
| 2002 | [Evolutionary prisoner's dilemma games with optional participation](http://arxiv.org/abs/cond-mat/0208478v1) | Order of transition·patterns |  |
| 2003 | [Cooperation and Self-Regulation in a Model of Agents Playing Different Games](http://arxiv.org/abs/cond-mat/0306578v1) | Mechanism effect |  |
| 2003 | [Self-organization in a simple model of adaptive agents playing 2X2 games with arbitrary payoff matrices](http://arxiv.org/abs/physics/0312010v1) | Mechanism effect |  |
| 2003 | [Adaptation and enslavement in endosymbiont-host associations](http://arxiv.org/abs/q-bio/0312014v3) | Mechanism effect |  |
| 2004 | [Nongaussian fluctuations arising from finite populations: Exact results for the evolutionary Moran process](http://arxiv.org/abs/cond-mat/0409656v2) | Scaling (time·size) |  |
| 2004 | [Evolutionary prisoner's dilemma game on hierarchical lattices](http://arxiv.org/abs/cond-mat/0411124v2) | Effect of structure |  |
| 2005 | [Spatial prisoner's dilemma game with volunteering in Newman-Watts small-world networks](http://arxiv.org/abs/cond-mat/0504255v1) | Order of transition·patterns |  |
| 2005 | [Evolutionary prisoner's dilemma game with dynamic preferential selection](http://arxiv.org/abs/physics/0504174v3) | Mechanism effect |  |
| 2005 | [Phase diagrams for Prisoner's Dilemma game on two-dimensional lattices](http://arxiv.org/abs/cond-mat/0506433v1) | Phase diagram |  |
| 2006 | [Cooperation in noisy case: prisoner's dilemma game on two types of regular random graphs](http://arxiv.org/abs/cond-mat/0603419v1) | Phase diagram |  |
| 2006 | [Memory-Based Snowdrift Game on Networks](http://arxiv.org/abs/physics/0604103v2) | Mechanism effect |  |
| 2006 | [Randomness enhances cooperation: a resonance type phenomenon in evolutionary games](http://arxiv.org/abs/cond-mat/0607457v2) | Mechanism effect |  |
| 2006 | [Stochasticity and evolutionary stability](http://arxiv.org/abs/q-bio/0609021v1) | Scaling (time·size) |  |
| 2006 | [Stochastic Dynamics of Invasion and Fixation](http://arxiv.org/abs/q-bio/0609020v1) | Scaling (time·size) |  |
| 2007 | [Evolutionary games on minimally structured populations](http://arxiv.org/abs/0704.0357v3) | Effect of structure |  |
| 2007 | [Emergence of synchronization induced by the interplay between two prisoner's dilemma games with volunteering in small-world networks](http://arxiv.org/abs/0708.0612v2) | Order of transition·patterns |  |
| 2007 | [Social diversity and promotion of cooperation in the spatial prisoner's dilemma game](http://arxiv.org/abs/0708.1746v2) | Mechanism effect | Q3 |
| 2007 | [Evolutionary Prisoner's Dilemma game on the Newman-Watts networks](http://arxiv.org/abs/0709.0316v2) | Phase diagram |  |
| 2007 | [Effects of inhomogeneous activity of players and noise on cooperation in spatial public goods games](http://arxiv.org/abs/0711.1654v1) | Mechanism effect |  |
| 2007 | [Cooperation enhanced by the difference between interaction and learning neighborhoods for evolutionary spatial prisoner's dilemma games](http://arxiv.org/abs/0711.1652v1) | Mechanism effect |  |
| 2007 | [The prisoners dilemma on a stochastic non-growth network evolution model](http://arxiv.org/abs/0711.4887v1) | Scaling (time·size) |  |
| 2008 | [Enhancement of cooperation in highly clustered scale-free networks](http://arxiv.org/abs/0801.2146v2) | Effect of structure |  |
| 2008 | [Effect of memory on the prisoner's dilemma game in a square lattice](http://arxiv.org/abs/0801.2827v2) | Mechanism effect |  |
| 2008 | [Social Network Reciprocity as a Phase Transition in Evolutionary Cooperation](http://arxiv.org/abs/0806.4962v1) | Phase transition·universality |  |
| 2008 | [Intelligent tit-for-tat in the iterated prisoner's dilemma game](http://arxiv.org/abs/0807.2105v2) | Mechanism effect |  |
| 2008 | [Restricted connections among distinguished players support cooperation](http://arxiv.org/abs/0811.3090v1) | Mechanism effect | Q3 |
| 2008 | [Cooperation in spatial Prisoner's Dilemma with two types of players for increasing number of neighbors](http://arxiv.org/abs/0812.3244v1) | Effect of structure | Q3 |
| 2009 | [Effects of mobility in a population of Prisoner's Dilemma players](http://arxiv.org/abs/0905.3189v1) | Mechanism effect |  |
| 2009 | [On Phase Transitions to Cooperation in the Prisoner's Dilemma](http://arxiv.org/abs/0905.3671v2) | Order of transition·patterns |  |
| 2009 | [Conformity Hinders the Evolution of Cooperation on Scale-Free Networks](http://arxiv.org/abs/0906.2046v1) | Effect of structure |  |
| 2009 | [Deterministic evolutionary game dynamics in finite populations](http://arxiv.org/abs/0906.3672v2) | Scaling (time·size) | Q2 |
| 2009 | [Impact of aging on the evolution of cooperation in the spatial prisoner's dilemma game](http://arxiv.org/abs/0907.2233v1) | Mechanism effect |  |
| 2009 | [Partner selections in public goods games with constant group size](http://arxiv.org/abs/0907.2638v1) | Mechanism effect |  |
| 2009 | [Effects of strategy-migration direction and noise in the evolutionary spatial prisoner's dilemma](http://arxiv.org/abs/0907.3287v1) | Mechanism effect |  |
| 2009 | [Diversity of reproduction time scale promotes cooperation in spatial prisoner's dilemma games](http://arxiv.org/abs/0908.1855v1) | Mechanism effect | Q2 |
| 2009 | [Topology independent impact of noise on cooperation in spatial public goods games](http://arxiv.org/abs/0908.3763v1) | Effect of structure |  |
| 2009 | [Phase diagrams for three-strategy evolutionary prisoner's dilemma games on regular graphs](http://arxiv.org/abs/0910.4150v1) | Phase diagram |  |
| 2009 | [Evolutionary Dynamics of Populations with Conflicting Interactions: Classification and Analytical Treatment Considering Asymmetry and Power](http://arxiv.org/abs/0911.0359v2) | Phase diagram |  |
| 2009 | [Selection of noise level in strategy adoption for spatial social dilemmas](http://arxiv.org/abs/0911.1981v1) | Mechanism effect |  |
| 2010 | [Distinguishing the opponents in the prisoner dilemma in well-mixed populations](http://arxiv.org/abs/1001.1397v1) | Mechanism effect |  |
| 2010 | [Impact of critical mass on the evolution of cooperation in spatial public goods games](http://arxiv.org/abs/1004.2064v1) | Mechanism effect |  |
| 2010 | [Defector-accelerated cooperativeness and punishment in public goods games with mutations](http://arxiv.org/abs/1005.2028v1) | Scaling (time·size) | Q2 |
| 2010 | [Evolutionary dynamics, intrinsic noise and cycles of co-operation](http://arxiv.org/abs/1006.0825v1) | Order of transition·patterns |  |
| 2010 | [Diversity and critical behavior in prisoner's dilemma game](http://arxiv.org/abs/1006.3607v1) | Order of transition·patterns |  |
| 2010 | [Aspiring to the fittest and promotion of cooperation in the prisoner's dilemma game](http://arxiv.org/abs/1007.4113v1) | Mechanism effect |  |
| 2010 | [Dynamically generated cyclic dominance in spatial prisoner's dilemma games](http://arxiv.org/abs/1009.0513v2) | Order of transition·patterns |  |
| 2010 | [Universality of weak selection](http://arxiv.org/abs/1010.2105v1) | Scaling (time·size) | Q2 |
| 2010 | [Evolution and stability of altruist strategies in microbial games](http://arxiv.org/abs/1012.0276v3) | Order of transition·patterns |  |
| 2011 | [Phase diagrams for the spatial public goods game with pool-punishment](http://arxiv.org/abs/1102.0624v1) | Phase diagram |  |
| 2011 | [Learning to play public good games](http://arxiv.org/abs/1107.0878v1) | Order of transition·patterns |  |
| 2011 | [Competition of individual and institutional punishments in spatial public goods games](http://arxiv.org/abs/1110.0365v1) | Phase diagram |  |
| 2011 | [Le Chatelier principle in replicator dynamics](http://arxiv.org/abs/1110.5812v1) | Method·concept |  |
| 2011 | [Group-size effects on the evolution of cooperation in the spatial public goods game](http://arxiv.org/abs/1112.3025v1) | Effect of structure |  |
| 2012 | [Conditional strategies and the evolution of cooperation in spatial public goods games](http://arxiv.org/abs/1201.5626v1) | Mechanism effect |  |
| 2012 | [Supercooperation in Evolutionary Games on Correlated Weighted Networks](http://arxiv.org/abs/1201.6257v1) | Effect of structure |  |
| 2012 | [Velocity-enhanced Cooperation of Moving Agents playing Public Goods Games](http://arxiv.org/abs/1203.1768v2) | Mechanism effect |  |
| 2012 | [Stochastic dynamics of the prisoner's dilemma with cooperation facilitators](http://arxiv.org/abs/1207.2072v2) | Scaling (time·size) | Q1 |
| 2012 | [Building Cooperative Networks](http://arxiv.org/abs/1208.1376v1) | Effect of structure |  |
| 2012 | [Stability and robustness analysis of cooperation cycles driven by destructive agents in finite populations](http://arxiv.org/abs/1210.7085v1) | Order of transition·patterns |  |
| 2012 | [Evolution of Cooperation on Spatially Embedded Networks](http://arxiv.org/abs/1212.2788v2) | Effect of structure |  |
| 2012 | [Spatial Pattern Dynamics due to the Fitness Gradient Flux in Evolutionary Games](http://arxiv.org/abs/1212.3098v1) | Order of transition·patterns |  |
| 2013 | [Mobility, fitness collection, and the breakdown of cooperation](http://arxiv.org/abs/1301.7682v3) | Phase transition·universality |  |
| 2013 | [Decelerated invasion and waning moon patterns in public goods games with delayed distribution](http://arxiv.org/abs/1305.1288v1) | Mechanism effect | Q2 |
| 2013 | [Robustness of cooperation on scale-free networks under continuous topological change](http://arxiv.org/abs/1306.3007v2) | Effect of structure |  |
| 2013 | [Pattern formation in individual-based systems with time-varying parameters](http://arxiv.org/abs/1308.6101v3) | Order of transition·patterns | Q2 |
| 2013 | [Opportunistic Migration in Spatial Evolutionary Games](http://arxiv.org/abs/1309.5229v1) | Mechanism effect |  |
| 2013 | [Game theory in models of pedestrian room evacuation](http://arxiv.org/abs/1311.1708v1) | Mechanism effect |  |
| 2014 | [Social dilemma alleviated by sharing the gains with immediate neighbors](http://arxiv.org/abs/1401.1259v1) | Mechanism effect |  |
| 2014 | [Mobility-Dependent Selection of Competing Strategy Associations](http://arxiv.org/abs/1401.1755v1) | Order of transition·patterns |  |
| 2014 | [Evolution of extortion in structured populations](http://arxiv.org/abs/1401.8294v1) | Mechanism effect |  |
| 2014 | [Fence-sitters Protect Cooperation in Complex Networks](http://arxiv.org/abs/1405.0754v1) | Mechanism effect |  |
| 2014 | [Social imitation vs strategic choice, or consensus vs cooperation in the networked Prisoner's Dilemma](http://arxiv.org/abs/1405.4997v3) | Mechanism effect |  |
| 2014 | [Spreading of intolerance under economic stress: results from a model with reputation](http://arxiv.org/abs/1407.5521v1) | Mechanism effect |  |
| 2014 | [Inter-groups information exchange drives Cooperation in the Public Goods Game](http://arxiv.org/abs/1408.0910v1) | Mechanism effect |  |
| 2014 | [Boosting cooperation by involving extortion in spatial Prisoner's dilemma](http://arxiv.org/abs/1408.1793v1) | Mechanism effect |  |
| 2014 | [Community structure benefits the fixation of cooperation under strong selection](http://arxiv.org/abs/1408.3267v1) | Effect of structure |  |
| 2014 | [Percolation and cooperation with mobile agents: Geometric and strategy clusters](http://arxiv.org/abs/1408.6258v1) | Order of transition·patterns |  |
| 2014 | [Imitation versus payoff - duality of the decision-making process demonstrates criticality and consensus formation](http://arxiv.org/abs/1409.3162v1) | Phase transition·universality |  |
| 2014 | [Different perceptions of social dilemmas: Evolutionary multigames in structured populations](http://arxiv.org/abs/1410.2598v1) | Mechanism effect |  |
| 2014 | [Evolutionary Dynamics with Fluctuating Population Sizes and Strong Mutualism](http://arxiv.org/abs/1412.6688v2) | Scaling (time·size) |  |
| 2015 | [When the mean is not enough: Calculating fixation time distributions in birth-death processes](http://arxiv.org/abs/1504.04249v2) | Scaling (time·size) | Q2 |
| 2015 | [Evolutionary Dynamics for Persistent Cooperation in Structured Populations](http://arxiv.org/abs/1505.04989v1) | Effect of structure | Q1 |
| 2015 | [Competition and cooperation among different punishing strategies in the spatial public goods game](http://arxiv.org/abs/1508.03325v1) | Mechanism effect |  |
| 2015 | [Peer pressure: enhancement of cooperation through mutual punishment](http://arxiv.org/abs/1509.03795v1) | Mechanism effect |  |
| 2015 | [Benefits of tolerance in public goods games](http://arxiv.org/abs/1510.06729v1) | Phase diagram |  |
| 2016 | [Evolutionary mixed games in structured populations: Cooperation and the benefits of heterogeneity](http://arxiv.org/abs/1605.06491v1) | Mechanism effect |  |
| 2016 | [Influence of trust in the spreading of information](http://arxiv.org/abs/1606.01688v2) | Method·concept |  |
| 2016 | [On the evolution of cooperation under social pressure in multiplex networks](http://arxiv.org/abs/1607.02296v1) | Effect of structure |  |
| 2016 | [Cooperation driven by success-driven group formation](http://arxiv.org/abs/1610.03835v1) | Mechanism effect |  |
| 2016 | [From degree-correlated to payoff-correlated activity for an optimal resolution of social dilemmas](http://arxiv.org/abs/1611.01109v2) | Mechanism effect |  |
| 2017 | [Evolutionary games on cycles with strong selection](http://arxiv.org/abs/1701.06615v1) | Scaling (time·size) | Q2 |
| 2017 | [Role-separating ordering in social dilemmas controlled by topological frustration](http://arxiv.org/abs/1702.08542v1) | Effect of structure |  |
| 2017 | [Topology-dependent rationality and quantal response equilibria in structured populations](http://arxiv.org/abs/1705.04633v1) | Effect of structure |  |
| 2017 | [Thermodynamics of Evolutionary Games](http://arxiv.org/abs/1706.03058v2) | Phase transition·universality |  |
| 2017 | [Single Equalizer Strategy with no Information Transfer for Conflict Escalation](http://arxiv.org/abs/1706.08040v2) | Method·concept |  |
| 2017 | [Extinction dynamics from meta-stable coexistences in an evolutionary game](http://arxiv.org/abs/1710.01339v1) | Scaling (time·size) | Q2 |
| 2017 | [Heterogeneous update mechanisms in evolutionary games: mixing innovative and imitative dynamics](http://arxiv.org/abs/1712.05684v2) | Mechanism effect |  |
| 2017 | [Chaos and unpredictability in evolution of cooperation in continuous time](http://arxiv.org/abs/1712.05906v1) | Order of transition·patterns |  |
| 2018 | [On the role of multiple scales in metapopulations of public good producers](http://arxiv.org/abs/1802.02402v1) | Mechanism effect | Q2 |
| 2018 | [Cooperation dynamics of generalized reciprocity in state-based social dilemmas](http://arxiv.org/abs/1803.00112v3) | Effect of structure | Q3 |
| 2018 | [Topologically robust zero-sum games and Pfaffian orientation -- How network topology determines the long-time dynamics of the antisymmetric Lotka-Volterra equation](http://arxiv.org/abs/1806.07339v1) | Effect of structure |  |
| 2018 | [Individual perception dynamics in drunk games](http://arxiv.org/abs/1807.08635v1) | Order of transition·patterns |  |
| 2018 | [Kuramoto dilemma alleviated by optimizing connectivity and rationality](http://arxiv.org/abs/1808.01395v1) | Effect of structure |  |
| 2018 | [Satisfied-defect, unsatisfied-cooperate: An evolutionary dynamics of cooperation led by aspiration](http://arxiv.org/abs/1808.09957v5) | Mechanism effect |  |
| 2018 | [Reciprocity-based cooperative phalanx maintained by overconfident players](http://arxiv.org/abs/1809.01626v1) | Mechanism effect |  |
| 2018 | [Simple property of heterogeneous aspiration dynamics: Beyond weak selection](http://arxiv.org/abs/1809.01967v2) | Method·concept |  |
| 2018 | [Evolutionary hypergame dynamics](http://arxiv.org/abs/1809.07729v1) | Order of transition·patterns |  |
| 2018 | [Effects of sampling interaction partners and competitors in evolutionary games](http://arxiv.org/abs/1811.07254v1) | Effect of structure |  |
| 2018 | [Long-range prisoner's dilemma game on a cycle](http://arxiv.org/abs/1812.10639v1) | Effect of structure |  |
| 2019 | [Emergence of Exploitation as Symmetry Breaking in Iterated Prisoner's Dilemma](http://arxiv.org/abs/1905.06602v1) | Order of transition·patterns |  |
| 2019 | [Replicator population dynamics of group ($n$-agent) interactions. Broken symmetry, thresholds for metastability and macroscopic behavior](http://arxiv.org/abs/1909.06858v1) | Order of transition·patterns |  |
| 2019 | [Polymorphism in rapidly-changing cyclic environment](http://arxiv.org/abs/1910.11628v1) | Order of transition·patterns | Q2 |
| 2019 | [Critical mass effect in evolutionary games triggered by zealots](http://arxiv.org/abs/1912.00400v2) | Order of transition·patterns | Q1 |
| 2019 | [Cipolla' s game: playing under the laws of human stupidity](http://arxiv.org/abs/1912.03268v2) | Mechanism effect |  |
| 2020 | [Strategy equilibrium in dilemma games with off-diagonal payoff perturbations](http://arxiv.org/abs/2003.12823v1) | Mechanism effect |  |
| 2020 | [Diverse strategic identities induce dynamical states in evolutionary games](http://arxiv.org/abs/2006.09798v1) | Order of transition·patterns |  |
| 2020 | [Stochastic Evolutionary Dynamics of Trust Games with Asymmetric Parameters](http://arxiv.org/abs/2010.11903v3) | Mechanism effect |  |
| 2020 | [Moderate immigration may promote a peak of cooperation among natives](http://arxiv.org/abs/2011.15105v3) | Mechanism effect | Q1 |
| 2020 | [Chiral edge modes in evolutionary game theory: a kagome network of rock-paper-scissors](http://arxiv.org/abs/2012.05562v2) | Order of transition·patterns |  |
| 2021 | [Energy cost study for controlling complex social networks with conformity behavior](http://arxiv.org/abs/2101.03828v6) | Method·concept |  |
| 2021 | [Dynamical reciprocity in interacting games: numerical results and mechanism analysis](http://arxiv.org/abs/2102.00360v2) | Mechanism effect |  |
| 2021 | [Evolution of populations with strategy-dependent time delays](http://arxiv.org/abs/2102.03823v1) | Order of transition·patterns | Q2 |
| 2021 | [Evolutionary dynamics of the delayed replicator-mutator equation: Limit cycle and cooperation](http://arxiv.org/abs/2102.10103v1) | Order of transition·patterns | Q2 |
| 2021 | [Cooperators overcome migration dilemma through synchronization](http://arxiv.org/abs/2102.10041v1) | Order of transition·patterns |  |
| 2021 | [Inferring Network Structures via Signal Lasso](http://arxiv.org/abs/2104.02320v2) | Method·concept |  |
| 2021 | [Mean-field interactions in evolutionary spatial games](http://arxiv.org/abs/2107.11088v2) | Order of transition·patterns |  |
| 2021 | [Criticality and Griffiths phases in random games with quenched disorder](http://arxiv.org/abs/2108.09341v3) | Phase transition·universality |  |
| 2021 | [Amplitude death in coupled replicator map lattice: averting migration dilemma](http://arxiv.org/abs/2109.11402v1) | Order of transition·patterns |  |
| 2022 | [Co-evolution of Vaccination Behavior and Perceived Vaccination Risk can lead to a Stag-Hunt like Game](http://arxiv.org/abs/2207.05964v1) | Order of transition·patterns |  |
| 2022 | [Periodic orbits in deterministic discrete-time evolutionary game dynamics: An information-theoretic perspective](http://arxiv.org/abs/2210.00520v3) | Method·concept |  |
| 2022 | [Robust and Efficient Network Reconstruction in Complex System via Adaptive Signal Lasso](http://arxiv.org/abs/2211.11494v1) | Method·concept |  |
| 2023 | [Evolution of cooperation under a generalized death-birth process](http://arxiv.org/abs/2301.10205v1) | Effect of structure |  |
| 2023 | [Heterogeneous contributions can jeopardize cooperation in the Public Goods Game](http://arxiv.org/abs/2305.11257v2) | Mechanism effect |  |
| 2023 | [Element-wise and Recursive Solutions for the Power Spectral Density of Biological Stochastic Dynamical Systems at Fixed Points](http://arxiv.org/abs/2305.19890v4) | Method·concept |  |
| 2023 | [Impact of Committed Minorities: Unveiling Critical Mass of Cooperation in the Iterated Prisoner's Dilemma Game](http://arxiv.org/abs/2307.08502v1) | Order of transition·patterns | Q1 |
| 2023 | [Cooperation transitions in social games induced by aspiration-driven players](http://arxiv.org/abs/2308.00860v2) | Order of transition·patterns |  |
| 2023 | [Evolution of cooperation in deme-structured populations on graphs](http://arxiv.org/abs/2309.09876v2) | Effect of structure |  |
| 2023 | [Hamming distance as a measure of spatial chaos in evolutionary games](http://arxiv.org/abs/2311.08119v2) | Order of transition·patterns |  |
| 2023 | [Evolutionary game selection creates cooperative environments](http://arxiv.org/abs/2311.11128v2) | Effect of structure |  |
| 2024 | [Temporal Interaction and its Role in the Evolution of Cooperation](http://arxiv.org/abs/2401.11782v3) | Mechanism effect | Q2 |
| 2024 | [Game susceptibility, Correlation and Payoff capacity as a measure of Cooperative behavior in the thermodynamic limit of some Social dilemmas](http://arxiv.org/abs/2401.18065v2) | Method·concept |  |
| 2024 | [Stability of pairwise social dilemma games: destructive agents, constructive agents, and their joint effects](http://arxiv.org/abs/2402.12809v1) | Order of transition·patterns |  |
| 2024 | [q-deformed evolutionary dynamics in simple matrix games](http://arxiv.org/abs/2407.16380v1) | Scaling (time·size) | Q2 |
| 2024 | [Coevolutionary game dynamics with localized environmental resource feedback](http://arxiv.org/abs/2407.18494v2) | Phase transition·universality |  |
| 2024 | [The Co-evolution of Cooperation and Epidemic Spreading](http://arxiv.org/abs/2411.19375v2) | Mechanism effect |  |
| 2025 | [Bayesian eco-evolutionary game dynamics](http://arxiv.org/abs/2504.02399v1) | Mechanism effect |  |
| 2025 | [Higher-order evolutionary dynamics with game transitions](http://arxiv.org/abs/2504.11911v2) | Order of transition·patterns |  |
| 2025 | [Sensitivity-Driven Migration and the Evolution of Cooperation in Multi-Player Games on Structured Populations](http://arxiv.org/abs/2509.01126v1) | Mechanism effect |  |
| 2026 | [Hostility prevents the tragedy of the commons in metapopulation with asymmetric migration: A lesson from queenless ants](http://arxiv.org/abs/2603.00457v1) | Mechanism effect |  |
| 2026 | [Approximate master equations for the spatial public goods game](http://arxiv.org/abs/2603.05001v1) | Phase diagram |  |
| 2026 | [Long-range social pressure and the evolution of cooperation in multiplex networks](http://arxiv.org/abs/2607.06056v2) | Effect of structure |  |

</details>

### 2.3 우리 ref(Q·S 24편)의 분포

초록을 보고 주된 결론 하나만 붙였다(Claude 판단; 원문 PDF가 없는 S1.3·S1.4·S2.1·S2.2·S2.3·Q3.1은 서지와 알려진 내용으로).

| Conclusion type | 편수 | 논문 |
|---|---|---|
| Phase transition·universality | 1 | S1.2 |
| Phase diagram | 1 | S1.1 |
| Effect of structure | 3 | Q3.1, Q3.2, S2.7 |
| Scaling law | 4 | Q1.4, Q1.5, Q2.1, S1.4 |
| Order·pattern | 6 | Q1.1, Q1.2, Q1.6, Q1.7, S1.3, S1.5 |
| Mechanism effect | 8 | Q1.3, Q2.2, S1.6, S2.1, S2.2, S2.3, S2.4, S2.5 |
| — (리뷰) | 1 | S2.6 |

실험 논문(Q1.6, Q3.1, S2.3)은 그 결과로 넣었다. Q3.1(협력이 세 단계까지 전파)은 딱 맞는 칸이 없어 가장 가까운 Effect of structure에 ?로 넣었다.

## 3. Question axis

### Q1. Critical mass

고정된 협력자가 몇 %면 사회가 바뀌나. 가장 붐비는 곳이라 차별점이 반드시 필요하다.

| # | 논문 | 핵심 | 결론 종류 | PDF |
|---|---|---|---|---|
| Q1.1 ✅ | **He 2024**<br>He, Shen, Shi, Tanimoto, *Phys. Rev. Research* **6**, 013062 (2024) | 반복 PD + committed minority. 무조건 협력자 소수가 약한 모방에서 전체 협력 유도; 구조 집단에서 committed 조건부 협력자가 너무 많으면 오히려 방해. **critical mass를 반복 PD에서 다룸** | Order·pattern | 있음 |
| Q1.2 ✅ | **Cardillo 2020**<br>Cardillo & Masuda, *Phys. Rev. Research* **2**, 023305 (2020) | Stag hunt엔 tipping point, **잘 섞인 PD·hawk-dove엔 (Fermi rule, 선택을 약하게 해도) critical mass 없음**; PD도 BA network에선 zealot ≳25%에서 협력 증가. | Order·pattern | 있음 |
| Q1.3 ✅ | **Masuda 2012**<br>Masuda, *Sci. Rep.* **2**, 646 (2012) | 소수의 (불완전) zealous cooperator로 집단 협력. 원조 격 | Mechanism effect | 있음 |
| Q1.4 ✅ | **Nakajima 2014**<br>Nakajima & Masuda, *J. Math. Biol.* (2014) | Q1.3의 유한 집단판 | Scaling law | 있음 |
| Q1.5 ✅ | **Xie 2011**<br>Xie, Sreenivasan, Korniss et al., *Phys. Rev. E* **84**, 011130 (2011) | 의견 동역학, committed ≈10% 넘으면 합의 시간 급감. PRE의 "10%" 고전, Intro 동기 | Scaling law | 있음 |
| Q1.6 ✅ | **Centola 2018**<br>Centola, Becker, Brackbill, Baronchelli, *Science* **360**, 1116 (2018) | 실험: 약 25%에서 tipping point. Intro·Discussion | Order·pattern (실험) | 있음 |
| Q1.7 ⚠️ | **Yang 2015**<br>Yang, Rong, Wang, "Cooperation percolation in spatial PD game", arXiv:1503.00143 | 초기 협력 비율 임계값 넘으면 spanning cluster → 협력 덩어리 형성을 percolation으로 본 예 | Order·pattern | 있음 |
| (S1.2) | **Szabó 2000** → S1 | 격자에서 확률 $p$로 협력을 강제 → DP 전이 | Phase transition·universality | |

### Q2. Time scale

협력의 붕괴·회복과 보상까지 걸리는 시간. 같은 질문을 직접 한 논문은 못 찾았다.

| # | 논문 | 핵심 | 결론 종류 | PDF |
|---|---|---|---|---|
| Q2.1 ✅ | **Kim 2002**<br>Kim, Trusina, Holme, Minnhagen, Chung, Choi, *Phys. Rev. E* **66**, 021907 (2002) | small-world PD + 영향력 큰 노드. **협력 붕괴는 갑자기, 회복은 오래**. 회복 시간이 장거리 연결 수에 비단조. | Scaling law | 있음 |
| Q2.2 ⚠️ | **Szolnoki 2013**<br>Szolnoki & Perc, "Decelerated invasion and waning moon patterns in PGG with delayed distribution", arXiv:1305.1288 | 보상이 늦게 오면 중간 지연에서 협력 증가, 긴 지연은 역효과 | Mechanism effect | 있음 |
| (S2.4) | **Zagorsky 2013** → S2 | 용서는 단기 손해 → 장기 이득 | Mechanism effect | |

### Q3. Individual influence

한 사람(한 자리)의 행동이 집단 전체의 협력에 얼마나 퍼지나.

| # | 논문 | 핵심 | 결론 종류 | PDF |
|---|---|---|---|---|
| Q3.1 ✅ | **Fowler 2010**<br>Fowler & Christakis, *PNAS* **107**, 5334 (2010) "Cooperative behavior cascades in human social networks", doi:10.1073/pnas.0913149107 | 실험: 협력이 **3단계 거리까지** 전파. 비협력도 똑같이 전파 | Effect of structure ? (실험) | 없음 (PNAS 차단) |
| Q3.2 ✅ | **Simko 2013**<br>Simko & Csermely, *PLoS ONE* **8**, e67159 (2013) | 한 노드의 배신이 전체 협력을 깨는 능력 = game centrality. | Effect of structure | 있음 |
| (Q2.1) | **Kim 2002** → Q2 | 영향력 있는 한 노드가 전체 협력을 흔든다 | Scaling law | |

## 4. Strategy axis

### S1. Three strategies: TFT · ALLD · ALLC

반복 게임의 세 전략(조건부 협력, 무조건 배신, 무조건 협력)을 함께 다룬 연구.

| # | 논문 | 핵심 | 결론 종류 | PDF |
|---|---|---|---|---|
| S1.1 ✅ | **Szolnoki 2009**<br>Szolnoki, Perc, Szabó, *Phys. Rev. E* **80**, 056104 (2009) | 격자·random regular graph b–c phase diagram: coexistence·absorbing·oscillation. 감시 비용 있으면 협력자 한 명이 TFT 집단 침투 | Phase diagram | 있음 |
| S1.2 ✅ | **Szabó 2000**<br>Szabó, Antal, Szabó, Droz, *Phys. Rev. E* **62**, 1095 (2000) | C·D·TFT를 d=1,2,3 격자에. **확률 p로 무조건 협력시키는 external constraint** → 전략 소멸 phase transition, **directed percolation universality class**. "협력을 강제해도 늘 좋아지진 않는다" | Phase transition·universality | 있음 |
| S1.3 ✅ | **Imhof 2005**<br>Imhof, Fudenberg, Nowak, *PNAS* **102**, 10797 (2005), doi:10.1073/pnas.0502589102 | ALLD→TFT→ALLC→ALLD cycle. **ALLC가 TFT 사이에 neutral drift로 퍼지면 ALLD가 들어온다** | Order·pattern | 없음 (PNAS가 자동 다운로드 차단) |
| S1.4 ✅ | **Nowak 2004**<br>Nowak, Sasaki, Taylor, Fudenberg, *Nature* **428**, 646 (2004) | 유한 집단에서 TFT가 ALLD를 이길 조건, 1/3 rule | Scaling law | 없음 (Nature 유료) |
| S1.5 ⚠️ | **Toupo 2015**<br>Toupo, Rand 외, "Limit cycles sparked by mutation in the repeated PD", arXiv:1501.05715 | S1.3의 cycle이 mutation 모형과 무관하게 유지 | Order·pattern | 있음 |
| S1.6 ⚠️ | **Yi 2016**<br>Yi, Baek, Choi, "Combination with anti-tit-for-tat remedies problems of tit-for-tat", arXiv:1610.07406 (J. Theor. Biol. 투고판) | TFT 집단이 ALLC로 표류하는 문제와 교정 전략. | Mechanism effect | 있음 |

> **S1.2**: C·D·TFT 격자에서 확률 $p$로 무조건 협력을 강제한다(고정된 ALLC 비율과 같은 장치). 고정된 협력자가 만드는 전이를 DP universality class로 말한 선례.
>
> **S1.3·S1.6 주의**: 늘 협력하는 ALLC는 오히려 배신자를 부른다. "ALLC가 협력을 돕는다"는 쪽의 주제를 잡으면 정면으로 부딪치는 결과.

### S2. Forgiveness

상대의 배신을 일부 넘겨 주는 전략(GTFT, 사과·용서 등) 자체를 다룬 연구.

| # | 논문 | 핵심 | 결론 종류 | PDF |
|---|---|---|---|---|
| S2.1 ✅ | **Nowak & Sigmund 1992**<br>Nowak & Sigmund, *Nature* **355**, 250 (1992) "Tit for tat in heterogeneous populations" | TFT는 Generous TFT로 가는 축 | Mechanism effect | 없음 (Nature 유료) |
| S2.2 ✅ | **Wu & Axelrod 1995**<br>Wu & Axelrod, *J. Conflict Resolut.* **39**, 183 (1995) | 잡음 속 IPD: generous·contrite TFT, Pavlov | Mechanism effect | 없음 (유료) |
| S2.3 ✅ | **Fudenberg 2012**<br>Fudenberg, Rand, Dreber, *Am. Econ. Rev.* **102**, 720 (2012) "Slow to anger and fast to forgive" | 인간 실험: 성공 전략은 첫 배신에 관대하고 용서함 | Mechanism effect (실험) | 없음 (Harvard DASH 차단) |
| S2.4 ✅ | **Zagorsky 2013**<br>Zagorsky, Reiter, Chatterjee, Nowak, *PLoS ONE* (2013) "Forgiver triumphs in alternating PD" | 용서는 단기 손해·장기 이득 → **용서의 시간 척도에 가장 가까운 결과** | Mechanism effect | 있음 |
| S2.5 ✅ | **Martinez-Vaquero 2015**<br>Martinez-Vaquero, Han, Pereira, Lenaerts, *Sci. Rep.* **5**, 10639 (2015) | 사과 비용·진정성 임계값 | Mechanism effect | 있음 |
| S2.6 ✅ | **Hilbe 2018**<br>Hilbe, Chatterjee, Nowak, *Nat. Hum. Behav.* **2**, 469 (2018) | 리뷰: partner 전략만 협력 진화 허용 | — (리뷰) | 있음 |
| S2.7 ✅ | **Gianetto 2015**<br>Gianetto & Heydari, *Sci. Rep.* **5**, 9340 (2015) "Network modularity is essential for evolution of cooperation under uncertainty" | 네트워크에서 trust·reciprocity·forgiveness; 잡음 속에서 용서가 먼저 출현 | Effect of structure | 있음 |

## 5. Background

### 5.1 Classics

| # | 논문 | 핵심 | PDF |
|---|---|---|---|
| 1.1 ✅ | **Axelrod & Hamilton 1981**<br>Axelrod & Hamilton, *Science* **211**, 1390 (1981) |  | 있음 |
| 1.2 ✅ | **Nowak & May 1992**<br>Nowak & May, *Nature* **359**, 826 (1992) "Evolutionary games and spatial chaos" |  | 없음 (Nature 유료) |
| 1.3 ✅ | **Santos & Pacheco 2005**<br>Santos & Pacheco, *Phys. Rev. Lett.* **95**, 098104 (2005) | scale-free network가 협력 촉진 | 없음 |
| 1.4 ✅ | **Santos 2006**<br>Santos, Pacheco, Lenaerts, *PNAS* **103**, 3490 (2006) "Evolutionary dynamics of social dilemmas in structured heterogeneous populations" |  | 있음 |
| 1.5 ✅ | **Ohtsuki 2006**<br>Ohtsuki, Hauert, Lieberman, Nowak, *Nature* **441**, 502 (2006) | b/c > k | 있음 |
| 1.6 ✅ | **Nowak 2006**<br>Nowak, *Science* **314**, 1560 (2006) "Five rules for the evolution of cooperation" |  | 없음 (Science 유료) |
| 1.7 ✅ | **Allen 2017**<br>Allen et al., *Nature* **544**, 227 (2017) |  | 있음 |
| 1.8 ✅ | **Rand & Nowak 2013**<br>Rand & Nowak, *Trends Cogn. Sci.* **17**, 413 (2013) |  | 있음 |
| 1.9 ✅ | **Hauert & Szabó 2025**<br>Hauert & Szabó, *Phys. Rev. E* **111**, 054308 (2025) | 최근 PRE 양식 참고용 | 있음 |
| 1.10 ✅ | **Molander 1985**<br>Molander, *J. Conflict Resolut.* **29**, 611 (1985) "The optimal level of generosity in a selfish, uncertain environment" | 잡음 속 관용의 최적값 | 없음 |
| 1.11 ✅ | **Watts & Strogatz 1998**<br>Watts & Strogatz, *Nature* **393**, 440 (1998) | small-world | 없음 |
| 1.12 ✅ | **Barabási & Albert 1999**<br>Barabási & Albert, *Science* **286**, 509 (1999) | scale-free | 없음 |
| 1.13 ⚠️ | **Erdős & Rényi 1959**<br>Erdős & Rényi, *Publ. Math. Debrecen* **6**, 290 (1959) | random graph (서지는 표준 인용, 원문 미확인) | 없음 |

### 5.2 Reviews

| # | 논문 | 핵심 | PDF |
|---|---|---|---|
| 2.1 ✅ | **Szabó & Fáth 2007**<br>Szabó & Fáth, *Phys. Rep.* **446**, 97 (2007) |  | 있음 |
| 2.2 ✅ | **Perc 2017**<br>Perc, Jordan, Rand, Wang, Boccaletti, Szolnoki, *Phys. Rep.* **687**, 1 (2017) |  | 있음 |

### 5.3 Theory tools

게임과 무관하게 쓰는 계산 도구.

| # | 논문 | 핵심 | PDF |
|---|---|---|---|
| 3.1 ✅ | **Hinrichsen 2000**<br>Hinrichsen, *Adv. Phys.* **49**, 815 (2000) | DP 지수 표(2차원: β=0.584, ν⊥=0.734, ν∥=1.295, δ=0.451, θ=0.230, σ=2.18), spreading, cluster mass $M$, external field $\rho\simeq hM$ | 있음 |
| 3.2 ⚠️ | **Lübeck 2004**<br>Lübeck, "Universal scaling behavior of non-equilibrium phase transitions", Int. J. Mod. Phys. B (2004), arXiv:cond-mat/0501259 | 같은 지수의 정밀값, field scaling | 있음 |
| 3.3 ⚠️ | **Lübeck & Willmann 2002**<br>Lübeck & Willmann, J. Phys. A (2002), arXiv:cond-mat/0210403 | $\rho\sim h^{\beta/\sigma}$, $\gamma=\sigma-\beta$ | 있음 |
| 3.4 ✅ | **Traulsen 2006**<br>Traulsen, Nowak, Pacheco, *Phys. Rev. E* **74**, 011909 (2006) | Fermi mean-field $\dot x=x(1-x)\tanh[(\pi_C-\pi_D)/2K]$, fixation probability | 있음 |
| 3.5 ✅ | **Szabó & Tőke 1998**<br>Szabó & Tőke, *Phys. Rev. E* **58**, 69 (1998) | Fermi rule의 공간 PD 원조, DP 전이 | 있음 |
| 3.6 ⚠️ | **Szabó 2005**<br>Szabó, Vukov, Szolnoki, Phys. Rev. E (2005), arXiv:cond-mat/0506433 | noise $K$와 격자 구조에 따른 $b_c(K)$ | 있음 |
| 3.7 ✅ | **Press & Dyson 2012**<br>Press & Dyson, *PNAS* **109**, 10409 (2012) | Zero-determinant 전략 | 없음 (PNAS 차단) |

## 6. 모델로 다시 보기

같은 논문들을 model.md의 틀로 다시 묶은 것이다. **\*** = zealot·committed·강제 협력처럼 strategy가 고정된 협력자가 있음.

### 6.1 Model axis: Game × Population structure

| Game \ Structure | Well-mixed (infinite·finite) | Lattice | Complex network |
|---|---|---|---|
| One-shot PD (C/D) & other 2×2 games | Q1.2 Cardillo 2020\*, Q1.3 Masuda 2012\*, Q1.4 Nakajima 2014\*, 3.4 Traulsen 2006 | 1.2 Nowak & May 1992, 1.9 Hauert & Szabó 2025, 3.5 Szabó & Tőke 1998, 3.6 Szabó 2005, Q2.1 Kim 2002, Q2.2 Szolnoki 2013(public goods), Q1.7 Yang 2015 | Q1.2 Cardillo 2020\*, 1.3 Santos & Pacheco 2005, 1.4 Santos 2006, 1.5 Ohtsuki 2006, 1.7 Allen 2017, Q3.2 Simko 2013 |
| Iterated-game strategies (TFT·ALLC·ALLD·GTFT·reactive) | S1.3 Imhof 2005, S1.4 Nowak 2004, S1.5 Toupo 2015, S1.6 Yi 2016, S2.1 Nowak & Sigmund 1992, S2.4 Zagorsky 2013, S2.5 Martinez-Vaquero 2015, 1.1 Axelrod & Hamilton 1981, 1.10 Molander 1985, 3.7 Press & Dyson 2012 | S1.1 Szolnoki 2009, **S1.2 Szabó 2000\*** | **Q1.1 He 2024\***, S2.7 Gianetto 2015 |
| Opinion·convention models | Q1.5 Xie 2011\* | | Q1.5 Xie 2011\* (ER·SF) |

**그 밖**: 실험 Q1.6 Centola 2018\*, S2.3 Fudenberg 2012, Q3.1 Fowler 2010 / 이론 도구 3.1–3.3 / 리뷰 2.1 Szabó & Fáth 2007, 2.2 Perc 2017, 1.6 Nowak 2006, 1.8 Rand & Nowak 2013, S2.6 Hilbe 2018 / network 모형 1.11–1.13 / 잡음 토너먼트 S2.2 Wu & Axelrod 1995.

**아직 빈 칸**: 모델은 아직 정하지 않았다. TFT·ALLD 사이에 늘 협력하는 ALLC를 고정해 두고 격자·network에서 보는 설정은 이 표에서 "반복 게임 전략 × 격자·network, \*" 칸에 해당하며, 이 칸에는 S1.2 Szabó 2000(격자, 확률 $p$로 협력 강제, DP)와 Q1.1 He 2024(구조 집단의 committed minority)만 있다.

### 6.2 Update rule

한 사람이 언제, 누구를 보고 strategy를 바꾸는지 정하는 규칙(model 4.2절). 원문에서 확인한 것만.

| Update rule | 논문 |
|---|---|
| Fermi rule (pairwise comparison) | Q1.2 Cardillo 2020, S1.1 Szolnoki 2009, 3.4 Traulsen 2006, 3.5 Szabó & Tőke 1998, 3.6 Szabó 2005 (Masuda는 Moran과 같은 결과임을 확인용으로) |
| Imitate the best (deterministic) | 1.2 Nowak & May 1992, S1.2 Szabó 2000, Q2.1 Kim 2002 (Kim은 mutation 추가) |
| Moran / Death–Birth / Birth–Death | Q1.3 Masuda 2012, Q1.4 Nakajima 2014, 1.5 Ohtsuki 2006 |
| Replicator (infinite population) | S1.5 Toupo 2015, S2.4 Zagorsky 2013 |
| Speaker–listener (opinion) | Q1.5 Xie 2011 |
| Comparison of rules | Q1.1 He 2024, Q1.2 Cardillo 2020 (부록 BD), 1.5 Ohtsuki 2006 |

## 7. 기타

- **PDF 없는 것 (9편)**: S1.3, S1.4, S2.1, S2.2, S2.3, Q3.1, 1.2, 1.3, 1.6. 유료이거나 출판사가 자동 다운로드를 막음. 학교 망에서 DOI로 받아 같은 폴더에 같은 번호로 넣으면 된다.
- **확인 못 해서 뺀 것**: APS DOI 10.1103/rc7n-bwr1 (committed cooperators가 oscillating tragedy of the commons를 없앤다는 초록): 저널·연도 확인 실패.

_정리: 2026-12-04_
