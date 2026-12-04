# 선행연구 (ref/)

✅ 서지 확인 · ⚠️ 저널 정보 미확인(arXiv·투고판만 확인) · PDF는 로컬 폴더에만 있음, 받은 곳은 [ref/links.md](https://github.com/MaryDenyaGoyio/T4T/blob/main/ref/links.md)

## 1. 한눈에

**Question × Conclusion type**: 무엇을 바꿔 보며 묻고(행), 어떤 종류의 결론을 냈나(열).

숫자 = PRE·PRR 표본 155편 중 그 칸의 편수(2.2절). 이름 = 우리 ref 중 그 칸에 드는 논문.

| Question | 표본 | Phase transition·universality | Phase diagram | Effect of structure | Scaling law | Order·pattern | Mechanism effect |
|---|---|---|---|---|---|---|---|
| **Q1** Mechanism | 29 | **1** | **0** | **2** | **0** | **4** | **22** · Martinez-Vaquero 2015 |
| **Q2** Structure | 31 | **0** | **3** | **20** · Fowler 2010, Simko 2013, Gianetto 2015 | **1** | **5** | **2** |
| **Q3** Strategy set | 22 | **0** | **4** · Szolnoki 2009 | **0** | **1** · Nowak 2004 | **9** · Imhof 2005, Toupo 2015 | **7** · Yi 2016, Nowak & Sigmund 1992, Wu & Axelrod 1995, Fudenberg 2012, Zagorsky 2013 |
| **Q4** Heterogeneity | 19 | **1** | **0** | **1** | **0** · Kim 2002 | **3** | **13** |
| **Q5** Coupled dynamics | 12 | **2** | **0** | **2** | **0** | **2** | **5** |
| **Q6** Time | 8 | **0** | **0** | **0** | **0** | **4** | **4** · Szolnoki 2013 |
| **Q7** Fixed agents | 6 | **1** · Szabó 2000 | **0** | **1** | **1** · Nakajima 2014, Xie 2011 | **2** · He 2024, Cardillo 2020, Centola 2018 | **1** · Masuda 2012 |
| **Q8** Transition itself | 4 | **3** | **0** | **0** | **0** | **1** · Yang 2015 | **0** |
| *이론* 유한·잘 섞인 집단의 확률 이론 | 17 | 0 | 1 | 0 | 10 | 3 | 1 |
| *이론* 방법 | 7 | 0 | 1 | 0 | 0 | 1 | 0 |

- 표본에서 결론이 방법·지표인 논문(Method·concept) 10편은 열에서 뺐다. 표본 편수에는 들어 있다.
- 행은 표본 155편에 "무엇을 바꿔 보며 묻나"를 하나씩 붙여 묶은 것이다. 한 논문은 주된 것 하나에만 센다.
- 한계: 표본은 arXiv에 올라온 PRE·PRR 논문뿐이고, 행·열 태그 모두 초록을 보고 Claude가 붙였다.

**Question axis (Q)**: 무엇을 바꿔 보며 묻나 (우리 ref가 있는 것만 폴더)

| 폴더 | 질문 | 우리 ref |
|---|---|---|
| `Q1_mechanism/` | **Mechanism**: 행동 규칙을 추가하면 협력이 어떻게 되나 (punishment, reputation, mobility, memory, aspiration, apology…) | 1편 |
| `Q2_structure/` | **Structure**: 누가 누구와 상호작용하나 (network, lattice, multiplex, group size, modularity…) | 3편 |
| `Q3_strategy_set/` | **Strategy set**: 어떤 전략들이 경쟁하나 (TFT·ALLC·ALLD, GTFT, loner·punisher, extortion, cyclic dominance…) | 10편 |
| `Q4_heterogeneity/` | **Heterogeneity**: 개인마다 다르면 (payoff·게임·update rule·영향력·activity가 다른 사람들) | 1편 |
| `Q6_time/` | **Time**: 시간 구조를 바꾸면 (delay, 서로 다른 시간 척도, 변하는 환경) | 1편 |
| `Q7_fixed_agents/` | **Fixed agents**: 바뀌지 않는 사람이 있으면 (zealot, committed minority, 강제 협력) — critical mass | 7편 |
| `Q8_transition/` | **Transition itself**: 전이 자체의 성격 (universality, percolation, criticality, 열역학 대응) | 1편 |

**Background (1–3)**: 질문과 무관한 기초

| 폴더 | 내용 |
|---|---|
| `1_classics/` | **Classics**: network 위 협력 진화의 출발점, network 모형 |
| `2_reviews/` | **Reviews**: Phys. Rep. 리뷰 |
| `3_theory_tools/` | **Theory tools**: absorbing transition scaling, external field, fixation |

## 2. Conclusion types

논문이 어떤 종류의 physical result를 내는지로 본 축이다. Question이 "무엇을 바꿔 보나"(입력)라면, 이건 "무엇을 내놓나"(출력)라서 Q와 교차해 본다.

### 2.1 종류와 정의

PRE 논문은 보통 아래 중 하나 이상을 정량적으로 낸다.

| Conclusion type | 꼴 | 논문 |
|---|---|---|
| Phase transition & universality class | 협력 소멸 전이 $b_c$의 critical exponent, 어느 universality class(주로 DP)에 속하나, 조건이 붙으면 바뀌나 | 3.5 Szabó & Tőke 1998 ($\beta\approx0.58$), Q7.7 Szabó 2000 (C·D·TFT, $d=1,2,3$), 3.1–3.3 (이론) |
| Phase diagram | $b$, noise $K$, 비용 공간에서 coexistence·absorbing·oscillation 영역의 지도 | 3.6 Szabó 2005 ($b_c(K)$의 격자 의존), Q3.1 Szolnoki 2009 (3전략) |
| Effect of structure | 이질적 network가 협력을 돕나, 협력 조건의 닫힌 꼴, mean-field이 언제 틀리나, 차원 의존 | 1.3 Santos & Pacheco 2005, 1.4 Santos 2006, 1.5 Ohtsuki 2006 ($b/c>k$), 1.7 Allen 2017, Q7.7 Szabó 2000 |
| Scaling law (time·size) | fixation 확률·시간의 $N$ 의존, 합의 시간, 침투 속도, 붕괴·회복 시간의 비대칭 | 3.4 Traulsen 2006, Q7.5 Xie 2011 (≈10%에서 합의 시간 급감), Q4.1 Kim 2002, Q6.1 Szolnoki 2013 |
| Order of transition & patterns | 연속 대 불연속, tipping point 유무, cycle·limit cycle, 협력 덩어리의 percolation, 공간 패턴 | Q7.2 Cardillo 2020 (stag hunt엔 있고 PD엔 없음), Q3.2 Imhof 2005, Q3.4 Toupo 2015, Q8.1 Yang 2015, 1.2 Nowak & May 1992, Q6.1 Szolnoki 2013 |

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

<details><summary>분류한 155편 목록 (결론 종류, Question)</summary>

| 연도 | 제목 | 결론 종류 | Question |
|---|---|---|---|
| 1999 | [Spatial evolutionary prisoner's dilemma game with three strategies and external constraints](http://arxiv.org/abs/cond-mat/9911408v2) | Phase transition·universality | Q7 Fixed agents |
| 2000 | [Social games in a social network](http://arxiv.org/abs/nlin/0010015v1) | Effect of structure | Q2 Structure |
| 2001 | [Disordered Environments in Spatial Games](http://arxiv.org/abs/cond-mat/0107565v1) | Mechanism effect | Q2 Structure |
| 2002 | [Co-evolutionary games on networks](http://arxiv.org/abs/cond-mat/0208273v1) | Phase transition·universality | Q8 Transition itself |
| 2002 | [Evolutionary prisoner's dilemma games with optional participation](http://arxiv.org/abs/cond-mat/0208478v1) | Order of transition·patterns | Q3 Strategy set |
| 2003 | [Cooperation and Self-Regulation in a Model of Agents Playing Different Games](http://arxiv.org/abs/cond-mat/0306578v1) | Mechanism effect | Q4 Heterogeneity |
| 2003 | [Self-organization in a simple model of adaptive agents playing 2X2 games with arbitrary payoff matrices](http://arxiv.org/abs/physics/0312010v1) | Mechanism effect | Q4 Heterogeneity |
| 2003 | [Adaptation and enslavement in endosymbiont-host associations](http://arxiv.org/abs/q-bio/0312014v3) | Mechanism effect | Q5 Coupled dynamics |
| 2004 | [Nongaussian fluctuations arising from finite populations: Exact results for the evolutionary Moran process](http://arxiv.org/abs/cond-mat/0409656v2) | Scaling (time·size) | 이론: 확률 이론 |
| 2004 | [Evolutionary prisoner's dilemma game on hierarchical lattices](http://arxiv.org/abs/cond-mat/0411124v2) | Effect of structure | Q2 Structure |
| 2005 | [Spatial prisoner's dilemma game with volunteering in Newman-Watts small-world networks](http://arxiv.org/abs/cond-mat/0504255v1) | Order of transition·patterns | Q3 Strategy set |
| 2005 | [Evolutionary prisoner's dilemma game with dynamic preferential selection](http://arxiv.org/abs/physics/0504174v3) | Mechanism effect | Q1 Mechanism |
| 2005 | [Phase diagrams for Prisoner's Dilemma game on two-dimensional lattices](http://arxiv.org/abs/cond-mat/0506433v1) | Phase diagram | Q2 Structure |
| 2006 | [Cooperation in noisy case: prisoner's dilemma game on two types of regular random graphs](http://arxiv.org/abs/cond-mat/0603419v1) | Phase diagram | Q2 Structure |
| 2006 | [Memory-Based Snowdrift Game on Networks](http://arxiv.org/abs/physics/0604103v2) | Mechanism effect | Q1 Mechanism |
| 2006 | [Randomness enhances cooperation: a resonance type phenomenon in evolutionary games](http://arxiv.org/abs/cond-mat/0607457v2) | Mechanism effect | Q1 Mechanism |
| 2006 | [Stochasticity and evolutionary stability](http://arxiv.org/abs/q-bio/0609021v1) | Scaling (time·size) | 이론: 확률 이론 |
| 2006 | [Stochastic Dynamics of Invasion and Fixation](http://arxiv.org/abs/q-bio/0609020v1) | Scaling (time·size) | 이론: 확률 이론 |
| 2007 | [Evolutionary games on minimally structured populations](http://arxiv.org/abs/0704.0357v3) | Effect of structure | Q2 Structure |
| 2007 | [Emergence of synchronization induced by the interplay between two prisoner's dilemma games with volunteering in small-world networks](http://arxiv.org/abs/0708.0612v2) | Order of transition·patterns | Q5 Coupled dynamics |
| 2007 | [Social diversity and promotion of cooperation in the spatial prisoner's dilemma game](http://arxiv.org/abs/0708.1746v2) | Mechanism effect | Q4 Heterogeneity |
| 2007 | [Evolutionary Prisoner's Dilemma game on the Newman-Watts networks](http://arxiv.org/abs/0709.0316v2) | Phase diagram | Q2 Structure |
| 2007 | [Effects of inhomogeneous activity of players and noise on cooperation in spatial public goods games](http://arxiv.org/abs/0711.1654v1) | Mechanism effect | Q4 Heterogeneity |
| 2007 | [Cooperation enhanced by the difference between interaction and learning neighborhoods for evolutionary spatial prisoner's dilemma games](http://arxiv.org/abs/0711.1652v1) | Mechanism effect | Q2 Structure |
| 2007 | [The prisoners dilemma on a stochastic non-growth network evolution model](http://arxiv.org/abs/0711.4887v1) | Scaling (time·size) | Q2 Structure |
| 2008 | [Enhancement of cooperation in highly clustered scale-free networks](http://arxiv.org/abs/0801.2146v2) | Effect of structure | Q2 Structure |
| 2008 | [Effect of memory on the prisoner's dilemma game in a square lattice](http://arxiv.org/abs/0801.2827v2) | Mechanism effect | Q1 Mechanism |
| 2008 | [Social Network Reciprocity as a Phase Transition in Evolutionary Cooperation](http://arxiv.org/abs/0806.4962v1) | Phase transition·universality | Q8 Transition itself |
| 2008 | [Intelligent tit-for-tat in the iterated prisoner's dilemma game](http://arxiv.org/abs/0807.2105v2) | Mechanism effect | Q3 Strategy set |
| 2008 | [Restricted connections among distinguished players support cooperation](http://arxiv.org/abs/0811.3090v1) | Mechanism effect | Q4 Heterogeneity |
| 2008 | [Cooperation in spatial Prisoner's Dilemma with two types of players for increasing number of neighbors](http://arxiv.org/abs/0812.3244v1) | Effect of structure | Q4 Heterogeneity |
| 2009 | [Effects of mobility in a population of Prisoner's Dilemma players](http://arxiv.org/abs/0905.3189v1) | Mechanism effect | Q1 Mechanism |
| 2009 | [On Phase Transitions to Cooperation in the Prisoner's Dilemma](http://arxiv.org/abs/0905.3671v2) | Order of transition·patterns | Q8 Transition itself |
| 2009 | [Conformity Hinders the Evolution of Cooperation on Scale-Free Networks](http://arxiv.org/abs/0906.2046v1) | Effect of structure | Q1 Mechanism |
| 2009 | [Deterministic evolutionary game dynamics in finite populations](http://arxiv.org/abs/0906.3672v2) | Scaling (time·size) | 이론: 확률 이론 |
| 2009 | [Impact of aging on the evolution of cooperation in the spatial prisoner's dilemma game](http://arxiv.org/abs/0907.2233v1) | Mechanism effect | Q4 Heterogeneity |
| 2009 | [Partner selections in public goods games with constant group size](http://arxiv.org/abs/0907.2638v1) | Mechanism effect | Q1 Mechanism |
| 2009 | [Effects of strategy-migration direction and noise in the evolutionary spatial prisoner's dilemma](http://arxiv.org/abs/0907.3287v1) | Mechanism effect | Q1 Mechanism |
| 2009 | [Diversity of reproduction time scale promotes cooperation in spatial prisoner's dilemma games](http://arxiv.org/abs/0908.1855v1) | Mechanism effect | Q6 Time |
| 2009 | [Topology independent impact of noise on cooperation in spatial public goods games](http://arxiv.org/abs/0908.3763v1) | Effect of structure | Q2 Structure |
| 2009 | [Phase diagrams for three-strategy evolutionary prisoner's dilemma games on regular graphs](http://arxiv.org/abs/0910.4150v1) | Phase diagram | Q3 Strategy set |
| 2009 | [Evolutionary Dynamics of Populations with Conflicting Interactions: Classification and Analytical Treatment Considering Asymmetry and Power](http://arxiv.org/abs/0911.0359v2) | Phase diagram | 이론: 확률 이론 |
| 2009 | [Selection of noise level in strategy adoption for spatial social dilemmas](http://arxiv.org/abs/0911.1981v1) | Mechanism effect | Q1 Mechanism |
| 2010 | [Distinguishing the opponents in the prisoner dilemma in well-mixed populations](http://arxiv.org/abs/1001.1397v1) | Mechanism effect | Q1 Mechanism |
| 2010 | [Impact of critical mass on the evolution of cooperation in spatial public goods games](http://arxiv.org/abs/1004.2064v1) | Mechanism effect | Q1 Mechanism |
| 2010 | [Defector-accelerated cooperativeness and punishment in public goods games with mutations](http://arxiv.org/abs/1005.2028v1) | Scaling (time·size) | Q3 Strategy set |
| 2010 | [Evolutionary dynamics, intrinsic noise and cycles of co-operation](http://arxiv.org/abs/1006.0825v1) | Order of transition·patterns | 이론: 확률 이론 |
| 2010 | [Diversity and critical behavior in prisoner's dilemma game](http://arxiv.org/abs/1006.3607v1) | Order of transition·patterns | Q2 Structure |
| 2010 | [Aspiring to the fittest and promotion of cooperation in the prisoner's dilemma game](http://arxiv.org/abs/1007.4113v1) | Mechanism effect | Q1 Mechanism |
| 2010 | [Dynamically generated cyclic dominance in spatial prisoner's dilemma games](http://arxiv.org/abs/1009.0513v2) | Order of transition·patterns | Q1 Mechanism |
| 2010 | [Universality of weak selection](http://arxiv.org/abs/1010.2105v1) | Scaling (time·size) | 이론: 확률 이론 |
| 2010 | [Evolution and stability of altruist strategies in microbial games](http://arxiv.org/abs/1012.0276v3) | Order of transition·patterns | Q3 Strategy set |
| 2011 | [Phase diagrams for the spatial public goods game with pool-punishment](http://arxiv.org/abs/1102.0624v1) | Phase diagram | Q3 Strategy set |
| 2011 | [Learning to play public good games](http://arxiv.org/abs/1107.0878v1) | Order of transition·patterns | 이론: 확률 이론 |
| 2011 | [Competition of individual and institutional punishments in spatial public goods games](http://arxiv.org/abs/1110.0365v1) | Phase diagram | Q3 Strategy set |
| 2011 | [Le Chatelier principle in replicator dynamics](http://arxiv.org/abs/1110.5812v1) | Method·concept | 이론: 확률 이론 |
| 2011 | [Group-size effects on the evolution of cooperation in the spatial public goods game](http://arxiv.org/abs/1112.3025v1) | Effect of structure | Q2 Structure |
| 2012 | [Conditional strategies and the evolution of cooperation in spatial public goods games](http://arxiv.org/abs/1201.5626v1) | Mechanism effect | Q3 Strategy set |
| 2012 | [Supercooperation in Evolutionary Games on Correlated Weighted Networks](http://arxiv.org/abs/1201.6257v1) | Effect of structure | Q2 Structure |
| 2012 | [Velocity-enhanced Cooperation of Moving Agents playing Public Goods Games](http://arxiv.org/abs/1203.1768v2) | Mechanism effect | Q1 Mechanism |
| 2012 | [Stochastic dynamics of the prisoner's dilemma with cooperation facilitators](http://arxiv.org/abs/1207.2072v2) | Scaling (time·size) | Q7 Fixed agents |
| 2012 | [Building Cooperative Networks](http://arxiv.org/abs/1208.1376v1) | Effect of structure | Q2 Structure |
| 2012 | [Stability and robustness analysis of cooperation cycles driven by destructive agents in finite populations](http://arxiv.org/abs/1210.7085v1) | Order of transition·patterns | Q3 Strategy set |
| 2012 | [Evolution of Cooperation on Spatially Embedded Networks](http://arxiv.org/abs/1212.2788v2) | Effect of structure | Q2 Structure |
| 2012 | [Spatial Pattern Dynamics due to the Fitness Gradient Flux in Evolutionary Games](http://arxiv.org/abs/1212.3098v1) | Order of transition·patterns | Q2 Structure |
| 2013 | [Mobility, fitness collection, and the breakdown of cooperation](http://arxiv.org/abs/1301.7682v3) | Phase transition·universality | Q1 Mechanism |
| 2013 | [Decelerated invasion and waning moon patterns in public goods games with delayed distribution](http://arxiv.org/abs/1305.1288v1) | Mechanism effect | Q6 Time |
| 2013 | [Robustness of cooperation on scale-free networks under continuous topological change](http://arxiv.org/abs/1306.3007v2) | Effect of structure | Q2 Structure |
| 2013 | [Pattern formation in individual-based systems with time-varying parameters](http://arxiv.org/abs/1308.6101v3) | Order of transition·patterns | Q6 Time |
| 2013 | [Opportunistic Migration in Spatial Evolutionary Games](http://arxiv.org/abs/1309.5229v1) | Mechanism effect | Q1 Mechanism |
| 2013 | [Game theory in models of pedestrian room evacuation](http://arxiv.org/abs/1311.1708v1) | Mechanism effect | Q5 Coupled dynamics |
| 2014 | [Social dilemma alleviated by sharing the gains with immediate neighbors](http://arxiv.org/abs/1401.1259v1) | Mechanism effect | Q1 Mechanism |
| 2014 | [Mobility-Dependent Selection of Competing Strategy Associations](http://arxiv.org/abs/1401.1755v1) | Order of transition·patterns | Q3 Strategy set |
| 2014 | [Evolution of extortion in structured populations](http://arxiv.org/abs/1401.8294v1) | Mechanism effect | Q3 Strategy set |
| 2014 | [Fence-sitters Protect Cooperation in Complex Networks](http://arxiv.org/abs/1405.0754v1) | Mechanism effect | Q3 Strategy set |
| 2014 | [Social imitation vs strategic choice, or consensus vs cooperation in the networked Prisoner's Dilemma](http://arxiv.org/abs/1405.4997v3) | Mechanism effect | Q1 Mechanism |
| 2014 | [Spreading of intolerance under economic stress: results from a model with reputation](http://arxiv.org/abs/1407.5521v1) | Mechanism effect | Q1 Mechanism |
| 2014 | [Inter-groups information exchange drives Cooperation in the Public Goods Game](http://arxiv.org/abs/1408.0910v1) | Mechanism effect | Q1 Mechanism |
| 2014 | [Boosting cooperation by involving extortion in spatial Prisoner's dilemma](http://arxiv.org/abs/1408.1793v1) | Mechanism effect | Q3 Strategy set |
| 2014 | [Community structure benefits the fixation of cooperation under strong selection](http://arxiv.org/abs/1408.3267v1) | Effect of structure | Q2 Structure |
| 2014 | [Percolation and cooperation with mobile agents: Geometric and strategy clusters](http://arxiv.org/abs/1408.6258v1) | Order of transition·patterns | Q2 Structure |
| 2014 | [Imitation versus payoff - duality of the decision-making process demonstrates criticality and consensus formation](http://arxiv.org/abs/1409.3162v1) | Phase transition·universality | Q5 Coupled dynamics |
| 2014 | [Different perceptions of social dilemmas: Evolutionary multigames in structured populations](http://arxiv.org/abs/1410.2598v1) | Mechanism effect | Q4 Heterogeneity |
| 2014 | [Evolutionary Dynamics with Fluctuating Population Sizes and Strong Mutualism](http://arxiv.org/abs/1412.6688v2) | Scaling (time·size) | 이론: 확률 이론 |
| 2015 | [When the mean is not enough: Calculating fixation time distributions in birth-death processes](http://arxiv.org/abs/1504.04249v2) | Scaling (time·size) | 이론: 확률 이론 |
| 2015 | [Evolutionary Dynamics for Persistent Cooperation in Structured Populations](http://arxiv.org/abs/1505.04989v1) | Effect of structure | Q7 Fixed agents |
| 2015 | [Competition and cooperation among different punishing strategies in the spatial public goods game](http://arxiv.org/abs/1508.03325v1) | Mechanism effect | Q3 Strategy set |
| 2015 | [Peer pressure: enhancement of cooperation through mutual punishment](http://arxiv.org/abs/1509.03795v1) | Mechanism effect | Q1 Mechanism |
| 2015 | [Benefits of tolerance in public goods games](http://arxiv.org/abs/1510.06729v1) | Phase diagram | Q3 Strategy set |
| 2016 | [Evolutionary mixed games in structured populations: Cooperation and the benefits of heterogeneity](http://arxiv.org/abs/1605.06491v1) | Mechanism effect | Q4 Heterogeneity |
| 2016 | [Influence of trust in the spreading of information](http://arxiv.org/abs/1606.01688v2) | Method·concept | Q5 Coupled dynamics |
| 2016 | [On the evolution of cooperation under social pressure in multiplex networks](http://arxiv.org/abs/1607.02296v1) | Effect of structure | Q2 Structure |
| 2016 | [Cooperation driven by success-driven group formation](http://arxiv.org/abs/1610.03835v1) | Mechanism effect | Q1 Mechanism |
| 2016 | [From degree-correlated to payoff-correlated activity for an optimal resolution of social dilemmas](http://arxiv.org/abs/1611.01109v2) | Mechanism effect | Q4 Heterogeneity |
| 2017 | [Evolutionary games on cycles with strong selection](http://arxiv.org/abs/1701.06615v1) | Scaling (time·size) | 이론: 확률 이론 |
| 2017 | [Role-separating ordering in social dilemmas controlled by topological frustration](http://arxiv.org/abs/1702.08542v1) | Effect of structure | Q2 Structure |
| 2017 | [Topology-dependent rationality and quantal response equilibria in structured populations](http://arxiv.org/abs/1705.04633v1) | Effect of structure | Q2 Structure |
| 2017 | [Thermodynamics of Evolutionary Games](http://arxiv.org/abs/1706.03058v2) | Phase transition·universality | Q8 Transition itself |
| 2017 | [Single Equalizer Strategy with no Information Transfer for Conflict Escalation](http://arxiv.org/abs/1706.08040v2) | Method·concept | Q3 Strategy set |
| 2017 | [Extinction dynamics from meta-stable coexistences in an evolutionary game](http://arxiv.org/abs/1710.01339v1) | Scaling (time·size) | 이론: 확률 이론 |
| 2017 | [Heterogeneous update mechanisms in evolutionary games: mixing innovative and imitative dynamics](http://arxiv.org/abs/1712.05684v2) | Mechanism effect | Q4 Heterogeneity |
| 2017 | [Chaos and unpredictability in evolution of cooperation in continuous time](http://arxiv.org/abs/1712.05906v1) | Order of transition·patterns | Q3 Strategy set |
| 2018 | [On the role of multiple scales in metapopulations of public good producers](http://arxiv.org/abs/1802.02402v1) | Mechanism effect | Q6 Time |
| 2018 | [Cooperation dynamics of generalized reciprocity in state-based social dilemmas](http://arxiv.org/abs/1803.00112v3) | Effect of structure | Q2 Structure |
| 2018 | [Topologically robust zero-sum games and Pfaffian orientation -- How network topology determines the long-time dynamics of the antisymmetric Lotka-Volterra equation](http://arxiv.org/abs/1806.07339v1) | Effect of structure | Q2 Structure |
| 2018 | [Individual perception dynamics in drunk games](http://arxiv.org/abs/1807.08635v1) | Order of transition·patterns | Q4 Heterogeneity |
| 2018 | [Kuramoto dilemma alleviated by optimizing connectivity and rationality](http://arxiv.org/abs/1808.01395v1) | Effect of structure | Q5 Coupled dynamics |
| 2018 | [Satisfied-defect, unsatisfied-cooperate: An evolutionary dynamics of cooperation led by aspiration](http://arxiv.org/abs/1808.09957v5) | Mechanism effect | Q1 Mechanism |
| 2018 | [Reciprocity-based cooperative phalanx maintained by overconfident players](http://arxiv.org/abs/1809.01626v1) | Mechanism effect | Q4 Heterogeneity |
| 2018 | [Simple property of heterogeneous aspiration dynamics: Beyond weak selection](http://arxiv.org/abs/1809.01967v2) | Method·concept | Q4 Heterogeneity |
| 2018 | [Evolutionary hypergame dynamics](http://arxiv.org/abs/1809.07729v1) | Order of transition·patterns | Q4 Heterogeneity |
| 2018 | [Effects of sampling interaction partners and competitors in evolutionary games](http://arxiv.org/abs/1811.07254v1) | Effect of structure | Q2 Structure |
| 2018 | [Long-range prisoner's dilemma game on a cycle](http://arxiv.org/abs/1812.10639v1) | Effect of structure | Q2 Structure |
| 2019 | [Emergence of Exploitation as Symmetry Breaking in Iterated Prisoner's Dilemma](http://arxiv.org/abs/1905.06602v1) | Order of transition·patterns | Q3 Strategy set |
| 2019 | [Replicator population dynamics of group ($n$-agent) interactions. Broken symmetry, thresholds for metastability and macroscopic behavior](http://arxiv.org/abs/1909.06858v1) | Order of transition·patterns | 이론: 확률 이론 |
| 2019 | [Polymorphism in rapidly-changing cyclic environment](http://arxiv.org/abs/1910.11628v1) | Order of transition·patterns | Q6 Time |
| 2019 | [Critical mass effect in evolutionary games triggered by zealots](http://arxiv.org/abs/1912.00400v2) | Order of transition·patterns | Q7 Fixed agents |
| 2019 | [Cipolla' s game: playing under the laws of human stupidity](http://arxiv.org/abs/1912.03268v2) | Mechanism effect | Q3 Strategy set |
| 2020 | [Strategy equilibrium in dilemma games with off-diagonal payoff perturbations](http://arxiv.org/abs/2003.12823v1) | Mechanism effect | Q4 Heterogeneity |
| 2020 | [Diverse strategic identities induce dynamical states in evolutionary games](http://arxiv.org/abs/2006.09798v1) | Order of transition·patterns | Q4 Heterogeneity |
| 2020 | [Stochastic Evolutionary Dynamics of Trust Games with Asymmetric Parameters](http://arxiv.org/abs/2010.11903v3) | Mechanism effect | 이론: 확률 이론 |
| 2020 | [Moderate immigration may promote a peak of cooperation among natives](http://arxiv.org/abs/2011.15105v3) | Mechanism effect | Q7 Fixed agents |
| 2020 | [Chiral edge modes in evolutionary game theory: a kagome network of rock-paper-scissors](http://arxiv.org/abs/2012.05562v2) | Order of transition·patterns | Q3 Strategy set |
| 2021 | [Energy cost study for controlling complex social networks with conformity behavior](http://arxiv.org/abs/2101.03828v6) | Method·concept | 이론: 방법 |
| 2021 | [Dynamical reciprocity in interacting games: numerical results and mechanism analysis](http://arxiv.org/abs/2102.00360v2) | Mechanism effect | Q5 Coupled dynamics |
| 2021 | [Evolution of populations with strategy-dependent time delays](http://arxiv.org/abs/2102.03823v1) | Order of transition·patterns | Q6 Time |
| 2021 | [Evolutionary dynamics of the delayed replicator-mutator equation: Limit cycle and cooperation](http://arxiv.org/abs/2102.10103v1) | Order of transition·patterns | Q6 Time |
| 2021 | [Cooperators overcome migration dilemma through synchronization](http://arxiv.org/abs/2102.10041v1) | Order of transition·patterns | Q1 Mechanism |
| 2021 | [Inferring Network Structures via Signal Lasso](http://arxiv.org/abs/2104.02320v2) | Method·concept | 이론: 방법 |
| 2021 | [Mean-field interactions in evolutionary spatial games](http://arxiv.org/abs/2107.11088v2) | Order of transition·patterns | Q2 Structure |
| 2021 | [Criticality and Griffiths phases in random games with quenched disorder](http://arxiv.org/abs/2108.09341v3) | Phase transition·universality | Q4 Heterogeneity |
| 2021 | [Amplitude death in coupled replicator map lattice: averting migration dilemma](http://arxiv.org/abs/2109.11402v1) | Order of transition·patterns | Q1 Mechanism |
| 2022 | [Co-evolution of Vaccination Behavior and Perceived Vaccination Risk can lead to a Stag-Hunt like Game](http://arxiv.org/abs/2207.05964v1) | Order of transition·patterns | Q5 Coupled dynamics |
| 2022 | [Periodic orbits in deterministic discrete-time evolutionary game dynamics: An information-theoretic perspective](http://arxiv.org/abs/2210.00520v3) | Method·concept | 이론: 확률 이론 |
| 2022 | [Robust and Efficient Network Reconstruction in Complex System via Adaptive Signal Lasso](http://arxiv.org/abs/2211.11494v1) | Method·concept | 이론: 방법 |
| 2023 | [Evolution of cooperation under a generalized death-birth process](http://arxiv.org/abs/2301.10205v1) | Effect of structure | Q1 Mechanism |
| 2023 | [Heterogeneous contributions can jeopardize cooperation in the Public Goods Game](http://arxiv.org/abs/2305.11257v2) | Mechanism effect | Q4 Heterogeneity |
| 2023 | [Element-wise and Recursive Solutions for the Power Spectral Density of Biological Stochastic Dynamical Systems at Fixed Points](http://arxiv.org/abs/2305.19890v4) | Method·concept | 이론: 방법 |
| 2023 | [Impact of Committed Minorities: Unveiling Critical Mass of Cooperation in the Iterated Prisoner's Dilemma Game](http://arxiv.org/abs/2307.08502v1) | Order of transition·patterns | Q7 Fixed agents |
| 2023 | [Cooperation transitions in social games induced by aspiration-driven players](http://arxiv.org/abs/2308.00860v2) | Order of transition·patterns | Q1 Mechanism |
| 2023 | [Evolution of cooperation in deme-structured populations on graphs](http://arxiv.org/abs/2309.09876v2) | Effect of structure | Q2 Structure |
| 2023 | [Hamming distance as a measure of spatial chaos in evolutionary games](http://arxiv.org/abs/2311.08119v2) | Order of transition·patterns | 이론: 방법 |
| 2023 | [Evolutionary game selection creates cooperative environments](http://arxiv.org/abs/2311.11128v2) | Effect of structure | Q5 Coupled dynamics |
| 2024 | [Temporal Interaction and its Role in the Evolution of Cooperation](http://arxiv.org/abs/2401.11782v3) | Mechanism effect | Q6 Time |
| 2024 | [Game susceptibility, Correlation and Payoff capacity as a measure of Cooperative behavior in the thermodynamic limit of some Social dilemmas](http://arxiv.org/abs/2401.18065v2) | Method·concept | 이론: 방법 |
| 2024 | [Stability of pairwise social dilemma games: destructive agents, constructive agents, and their joint effects](http://arxiv.org/abs/2402.12809v1) | Order of transition·patterns | Q3 Strategy set |
| 2024 | [q-deformed evolutionary dynamics in simple matrix games](http://arxiv.org/abs/2407.16380v1) | Scaling (time·size) | 이론: 확률 이론 |
| 2024 | [Coevolutionary game dynamics with localized environmental resource feedback](http://arxiv.org/abs/2407.18494v2) | Phase transition·universality | Q5 Coupled dynamics |
| 2024 | [The Co-evolution of Cooperation and Epidemic Spreading](http://arxiv.org/abs/2411.19375v2) | Mechanism effect | Q5 Coupled dynamics |
| 2025 | [Bayesian eco-evolutionary game dynamics](http://arxiv.org/abs/2504.02399v1) | Mechanism effect | Q5 Coupled dynamics |
| 2025 | [Higher-order evolutionary dynamics with game transitions](http://arxiv.org/abs/2504.11911v2) | Order of transition·patterns | Q2 Structure |
| 2025 | [Sensitivity-Driven Migration and the Evolution of Cooperation in Multi-Player Games on Structured Populations](http://arxiv.org/abs/2509.01126v1) | Mechanism effect | Q1 Mechanism |
| 2026 | [Hostility prevents the tragedy of the commons in metapopulation with asymmetric migration: A lesson from queenless ants](http://arxiv.org/abs/2603.00457v1) | Mechanism effect | Q1 Mechanism |
| 2026 | [Approximate master equations for the spatial public goods game](http://arxiv.org/abs/2603.05001v1) | Phase diagram | 이론: 방법 |
| 2026 | [Long-range social pressure and the evolution of cooperation in multiplex networks](http://arxiv.org/abs/2607.06056v2) | Effect of structure | Q2 Structure |

</details>

### 2.3 우리 ref(24편)의 분포

초록을 보고 주된 결론 하나만 붙였다(Claude 판단; 원문 PDF가 없는 논문은 서지와 알려진 내용으로). 실험 논문은 그 결과로 넣고 (실험)이라 적었다.

| Conclusion type | 편수 | 논문 |
|---|---|---|
| Phase transition·universality | 1 | Q7.7 Szabó 2000 |
| Phase diagram | 1 | Q3.1 Szolnoki 2009 |
| Effect of structure | 3 | Q2.1 Fowler 2010, Q2.2 Simko 2013, Q2.3 Gianetto 2015 |
| Scaling law | 4 | Q3.3 Nowak 2004, Q4.1 Kim 2002, Q7.4 Nakajima 2014, Q7.5 Xie 2011 |
| Order·pattern | 6 | Q3.2 Imhof 2005, Q3.4 Toupo 2015, Q7.1 He 2024, Q7.2 Cardillo 2020, Q7.6 Centola 2018, Q8.1 Yang 2015 |
| Mechanism effect | 8 | Q1.1 Martinez-Vaquero 2015, Q3.5 Yi 2016, Q3.6 Nowak & Sigmund 1992, Q3.7 Wu & Axelrod 1995, Q3.8 Fudenberg 2012, Q3.9 Zagorsky 2013, Q6.1 Szolnoki 2013, Q7.3 Masuda 2012 |
| — (리뷰) | 1 | Q3.10 Hilbe 2018 |

## 3. Question axis

폴더가 있는 질문만 싣는다. 번호는 1절 표의 행 번호와 같다.

### Q1. Mechanism

행동 규칙을 추가하면 협력이 어떻게 되나 (punishment, reputation, mobility, memory, aspiration, apology…)

| # | 논문 | 핵심 | 결론 종류 | PDF |
|---|---|---|---|---|
| Q1.1 ✅ | **Martinez-Vaquero 2015**<br>Martinez-Vaquero, Han, Pereira, Lenaerts, *Sci. Rep.* **5**, 10639 (2015) | 사과 비용·진정성 임계값 | Mechanism effect | 있음 |

### Q2. Structure

누가 누구와 상호작용하나 (network, lattice, multiplex, group size, modularity…)

| # | 논문 | 핵심 | 결론 종류 | PDF |
|---|---|---|---|---|
| Q2.1 ✅ | **Fowler 2010**<br>Fowler & Christakis, *PNAS* **107**, 5334 (2010) "Cooperative behavior cascades in human social networks", doi:10.1073/pnas.0913149107 | 실험: 협력이 **3단계 거리까지** 전파. 비협력도 똑같이 전파 | Effect of structure ? (실험) | 없음 (PNAS 차단) |
| Q2.2 ✅ | **Simko 2013**<br>Simko & Csermely, *PLoS ONE* **8**, e67159 (2013) | 한 노드의 배신이 전체 협력을 깨는 능력 = game centrality. | Effect of structure | 있음 |
| Q2.3 ✅ | **Gianetto 2015**<br>Gianetto & Heydari, *Sci. Rep.* **5**, 9340 (2015) "Network modularity is essential for evolution of cooperation under uncertainty" | 네트워크에서 trust·reciprocity·forgiveness; 잡음 속에서 용서가 먼저 출현 | Effect of structure | 있음 |

### Q3. Strategy set

어떤 전략들이 경쟁하나 (TFT·ALLC·ALLD, GTFT, loner·punisher, extortion, cyclic dominance…)

| # | 논문 | 핵심 | 결론 종류 | PDF |
|---|---|---|---|---|
| Q3.1 ✅ | **Szolnoki 2009**<br>Szolnoki, Perc, Szabó, *Phys. Rev. E* **80**, 056104 (2009) | 격자·random regular graph b–c phase diagram: coexistence·absorbing·oscillation. 감시 비용 있으면 협력자 한 명이 TFT 집단 침투 | Phase diagram | 있음 |
| Q3.2 ✅ | **Imhof 2005**<br>Imhof, Fudenberg, Nowak, *PNAS* **102**, 10797 (2005), doi:10.1073/pnas.0502589102 | ALLD→TFT→ALLC→ALLD cycle. **ALLC가 TFT 사이에 neutral drift로 퍼지면 ALLD가 들어온다** | Order·pattern | 없음 (PNAS가 자동 다운로드 차단) |
| Q3.3 ✅ | **Nowak 2004**<br>Nowak, Sasaki, Taylor, Fudenberg, *Nature* **428**, 646 (2004) | 유한 집단에서 TFT가 ALLD를 이길 조건, 1/3 rule | Scaling law | 없음 (Nature 유료) |
| Q3.4 ⚠️ | **Toupo 2015**<br>Toupo, Rand 외, "Limit cycles sparked by mutation in the repeated PD", arXiv:1501.05715 | Q3.2의 cycle이 mutation 모형과 무관하게 유지 | Order·pattern | 있음 |
| Q3.5 ⚠️ | **Yi 2016**<br>Yi, Baek, Choi, "Combination with anti-tit-for-tat remedies problems of tit-for-tat", arXiv:1610.07406 (J. Theor. Biol. 투고판) | TFT 집단이 ALLC로 표류하는 문제와 교정 전략. | Mechanism effect | 있음 |
| Q3.6 ✅ | **Nowak & Sigmund 1992**<br>Nowak & Sigmund, *Nature* **355**, 250 (1992) "Tit for tat in heterogeneous populations" | TFT는 Generous TFT로 가는 축 | Mechanism effect | 없음 (Nature 유료) |
| Q3.7 ✅ | **Wu & Axelrod 1995**<br>Wu & Axelrod, *J. Conflict Resolut.* **39**, 183 (1995) | 잡음 속 IPD: generous·contrite TFT, Pavlov | Mechanism effect | 없음 (유료) |
| Q3.8 ✅ | **Fudenberg 2012**<br>Fudenberg, Rand, Dreber, *Am. Econ. Rev.* **102**, 720 (2012) "Slow to anger and fast to forgive" | 인간 실험: 성공 전략은 첫 배신에 관대하고 용서함 | Mechanism effect (실험) | 없음 (Harvard DASH 차단) |
| Q3.9 ✅ | **Zagorsky 2013**<br>Zagorsky, Reiter, Chatterjee, Nowak, *PLoS ONE* (2013) "Forgiver triumphs in alternating PD" | 용서는 단기 손해·장기 이득 → **용서의 시간 척도에 가장 가까운 결과** | Mechanism effect | 있음 |
| Q3.10 ✅ | **Hilbe 2018**<br>Hilbe, Chatterjee, Nowak, *Nat. Hum. Behav.* **2**, 469 (2018) | 리뷰: partner 전략만 협력 진화 허용 | — (리뷰) | 있음 |

> **Q7.7 Szabó 2000**(Q7)도 C·D·TFT 3전략이다. 확률 $p$로 무조건 협력을 강제해 고정된 ALLC 비율과 같은 장치를 만들었고, 그 전이를 DP universality class로 말한 선례다.
>
> **Q3.2·Q3.5 주의**: 늘 협력하는 ALLC는 오히려 배신자를 부른다. "ALLC가 협력을 돕는다"는 쪽의 주제를 잡으면 정면으로 부딪치는 결과.

### Q4. Heterogeneity

개인마다 다르면 (payoff·게임·update rule·영향력·activity가 다른 사람들)

| # | 논문 | 핵심 | 결론 종류 | PDF |
|---|---|---|---|---|
| Q4.1 ✅ | **Kim 2002**<br>Kim, Trusina, Holme, Minnhagen, Chung, Choi, *Phys. Rev. E* **66**, 021907 (2002) | small-world PD + 영향력 큰 노드. **협력 붕괴는 갑자기, 회복은 오래**. 회복 시간이 장거리 연결 수에 비단조. | Scaling law | 있음 |

### Q6. Time

시간 구조를 바꾸면 (delay, 서로 다른 시간 척도, 변하는 환경)

| # | 논문 | 핵심 | 결론 종류 | PDF |
|---|---|---|---|---|
| Q6.1 ⚠️ | **Szolnoki 2013**<br>Szolnoki & Perc, "Decelerated invasion and waning moon patterns in PGG with delayed distribution", arXiv:1305.1288 | 보상이 늦게 오면 중간 지연에서 협력 증가, 긴 지연은 역효과 | Mechanism effect | 있음 |

### Q7. Fixed agents

바뀌지 않는 사람이 있으면 (zealot, committed minority, 강제 협력) — critical mass

우리 ref에서 가장 많이 모은 곳이다(전에는 Critical mass로 따로 봄). 분야 표본에서는 6편이지만 PRR·Science급 최근 연구가 몰려 있어 차별점이 반드시 필요하다.

| # | 논문 | 핵심 | 결론 종류 | PDF |
|---|---|---|---|---|
| Q7.1 ✅ | **He 2024**<br>He, Shen, Shi, Tanimoto, *Phys. Rev. Research* **6**, 013062 (2024) | 반복 PD + committed minority. 무조건 협력자 소수가 약한 모방에서 전체 협력 유도; 구조 집단에서 committed 조건부 협력자가 너무 많으면 오히려 방해. **critical mass를 반복 PD에서 다룸** | Order·pattern | 있음 |
| Q7.2 ✅ | **Cardillo 2020**<br>Cardillo & Masuda, *Phys. Rev. Research* **2**, 023305 (2020) | Stag hunt엔 tipping point, **잘 섞인 PD·hawk-dove엔 (Fermi rule, 선택을 약하게 해도) critical mass 없음**; PD도 BA network에선 zealot ≳25%에서 협력 증가. | Order·pattern | 있음 |
| Q7.3 ✅ | **Masuda 2012**<br>Masuda, *Sci. Rep.* **2**, 646 (2012) | 소수의 (불완전) zealous cooperator로 집단 협력. 원조 격 | Mechanism effect | 있음 |
| Q7.4 ✅ | **Nakajima 2014**<br>Nakajima & Masuda, *J. Math. Biol.* (2014) | Q7.3의 유한 집단판 | Scaling law | 있음 |
| Q7.5 ✅ | **Xie 2011**<br>Xie, Sreenivasan, Korniss et al., *Phys. Rev. E* **84**, 011130 (2011) | 의견 동역학, committed ≈10% 넘으면 합의 시간 급감. PRE의 "10%" 고전, Intro 동기 | Scaling law | 있음 |
| Q7.6 ✅ | **Centola 2018**<br>Centola, Becker, Brackbill, Baronchelli, *Science* **360**, 1116 (2018) | 실험: 약 25%에서 tipping point. Intro·Discussion | Order·pattern (실험) | 있음 |
| Q7.7 ✅ | **Szabó 2000**<br>Szabó, Antal, Szabó, Droz, *Phys. Rev. E* **62**, 1095 (2000) | C·D·TFT를 d=1,2,3 격자에. **확률 p로 무조건 협력시키는 external constraint** → 전략 소멸 phase transition, **directed percolation universality class**. "협력을 강제해도 늘 좋아지진 않는다" | Phase transition·universality | 있음 |

### Q8. Transition itself

전이 자체의 성격 (universality, percolation, criticality, 열역학 대응)

| # | 논문 | 핵심 | 결론 종류 | PDF |
|---|---|---|---|---|
| Q8.1 ⚠️ | **Yang 2015**<br>Yang, Rong, Wang, "Cooperation percolation in spatial PD game", arXiv:1503.00143 | 초기 협력 비율 임계값 넘으면 spanning cluster → 협력 덩어리 형성을 percolation으로 본 예 | Order·pattern | 있음 |

## 4. Background

### 4.1 Classics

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

### 4.2 Reviews

| # | 논문 | 핵심 | PDF |
|---|---|---|---|
| 2.1 ✅ | **Szabó & Fáth 2007**<br>Szabó & Fáth, *Phys. Rep.* **446**, 97 (2007) |  | 있음 |
| 2.2 ✅ | **Perc 2017**<br>Perc, Jordan, Rand, Wang, Boccaletti, Szolnoki, *Phys. Rep.* **687**, 1 (2017) |  | 있음 |

### 4.3 Theory tools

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

## 5. 모델로 다시 보기

같은 논문들을 model.md의 틀로 다시 묶은 것이다. **\*** = zealot·committed·강제 협력처럼 strategy가 고정된 협력자가 있음.

### 5.1 Model axis: Game × Population structure

| Game \ Structure | Well-mixed (infinite·finite) | Lattice | Complex network |
|---|---|---|---|
| One-shot PD (C/D) & other 2×2 games | Q7.2 Cardillo 2020\*, Q7.3 Masuda 2012\*, Q7.4 Nakajima 2014\*, 3.4 Traulsen 2006 | 1.2 Nowak & May 1992, 1.9 Hauert & Szabó 2025, 3.5 Szabó & Tőke 1998, 3.6 Szabó 2005, Q4.1 Kim 2002, Q6.1 Szolnoki 2013(public goods), Q8.1 Yang 2015 | Q7.2 Cardillo 2020\*, 1.3 Santos & Pacheco 2005, 1.4 Santos 2006, 1.5 Ohtsuki 2006, 1.7 Allen 2017, Q2.2 Simko 2013 |
| Iterated-game strategies (TFT·ALLC·ALLD·GTFT·reactive) | Q3.2 Imhof 2005, Q3.3 Nowak 2004, Q3.4 Toupo 2015, Q3.5 Yi 2016, Q3.6 Nowak & Sigmund 1992, Q3.9 Zagorsky 2013, Q1.1 Martinez-Vaquero 2015, 1.1 Axelrod & Hamilton 1981, 1.10 Molander 1985, 3.7 Press & Dyson 2012 | Q3.1 Szolnoki 2009, **Q7.7 Szabó 2000\*** | **Q7.1 He 2024\***, Q2.3 Gianetto 2015 |
| Opinion·convention models | Q7.5 Xie 2011\* | | Q7.5 Xie 2011\* (ER·SF) |

**그 밖**: 실험 Q7.6 Centola 2018\*, Q3.8 Fudenberg 2012, Q2.1 Fowler 2010 / 이론 도구 3.1–3.3 / 리뷰 2.1 Szabó & Fáth 2007, 2.2 Perc 2017, 1.6 Nowak 2006, 1.8 Rand & Nowak 2013, Q3.10 Hilbe 2018 / network 모형 1.11–1.13 / 잡음 토너먼트 Q3.7 Wu & Axelrod 1995.

**아직 빈 칸**: 모델은 아직 정하지 않았다. TFT·ALLD 사이에 늘 협력하는 ALLC를 고정해 두고 격자·network에서 보는 설정은 이 표에서 "반복 게임 전략 × 격자·network, \*" 칸에 해당하며, 이 칸에는 Q7.7 Szabó 2000(격자, 확률 $p$로 협력 강제, DP)와 Q7.1 He 2024(구조 집단의 committed minority)만 있다.

### 5.2 Update rule

한 사람이 언제, 누구를 보고 strategy를 바꾸는지 정하는 규칙(model 4.2절). 원문에서 확인한 것만.

| Update rule | 논문 |
|---|---|
| Fermi rule (pairwise comparison) | Q7.2 Cardillo 2020, Q3.1 Szolnoki 2009, 3.4 Traulsen 2006, 3.5 Szabó & Tőke 1998, 3.6 Szabó 2005 (Masuda는 Moran과 같은 결과임을 확인용으로) |
| Imitate the best (deterministic) | 1.2 Nowak & May 1992, Q7.7 Szabó 2000, Q4.1 Kim 2002 (Kim은 mutation 추가) |
| Moran / Death–Birth / Birth–Death | Q7.3 Masuda 2012, Q7.4 Nakajima 2014, 1.5 Ohtsuki 2006 |
| Replicator (infinite population) | Q3.4 Toupo 2015, Q3.9 Zagorsky 2013 |
| Speaker–listener (opinion) | Q7.5 Xie 2011 |
| Comparison of rules | Q7.1 He 2024, Q7.2 Cardillo 2020 (부록 BD), 1.5 Ohtsuki 2006 |

## 6. 기타

- **PDF 없는 것 (14편)**: Q2.1, Q3.2, Q3.3, Q3.6, Q3.7, Q3.8, 1.2, 1.3, 1.6, 1.10, 1.11, 1.12, 1.13, 3.7. 유료이거나 출판사가 자동 다운로드를 막음. 학교 망에서 DOI로 받아 같은 폴더에 같은 번호로 넣으면 된다.
- **확인 못 해서 뺀 것**: APS DOI 10.1103/rc7n-bwr1 (committed cooperators가 oscillating tragedy of the commons를 없앤다는 초록): 저널·연도 확인 실패.

_정리: 2026-12-04_
