/* Spatial weak PD (R=1, T=b, P=S=0) on an LxL periodic square lattice,
   Fermi rule with noise K, random sequential update.

   mode 0 (stationary): random initial state (C with prob 1/2).
     prints: b rho_C   (averaged over the last `avg` MCS)
   mode 1 (spreading): all D except a 2x2 block of C in the centre.
     runs `runs` independent trials; prints per MCS t:  t P(t) N(t)
     P(t) = fraction of runs with at least one C, N(t) = mean number of C over all runs.

   usage: pdsim mode L b K mcs avg_or_runs seed
   build: gcc -O2 -o pdsim pdsim.c -lm                                              */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static uint64_t rs;
static inline uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline double urand(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

static int L, N, *nb;
static char *s;
static double b, K;

static double pay(int i) {
    int nc = s[nb[4*i]] + s[nb[4*i+1]] + s[nb[4*i+2]] + s[nb[4*i+3]];
    return s[i] ? (double)nc : b * nc;
}

static long step(void) {  /* one elementary update; returns change in #C */
    int i = rnd() % N;
    int j = nb[4*i + (rnd() & 3)];
    if (s[i] == s[j]) return 0;
    if (urand() < 1.0 / (1.0 + exp((pay(i) - pay(j)) / K))) { s[i] = s[j]; return s[i] ? 1 : -1; }
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 8) { fprintf(stderr, "usage: pdsim mode L b K mcs avg_or_runs seed\n"); return 1; }
    int mode = atoi(argv[1]); L = atoi(argv[2]); b = atof(argv[3]); K = atof(argv[4]);
    int mcs = atoi(argv[5]); int ar = atoi(argv[6]);
    rs = 88172645463325252ULL ^ (uint64_t)atoll(argv[7]) * 2654435761ULL; for (int k = 0; k < 10; k++) rnd();
    N = L * L;
    nb = malloc(sizeof(int) * 4 * N); s = malloc(N);
    for (int x = 0; x < L; x++) for (int y = 0; y < L; y++) {
        int i = x * L + y;
        nb[4*i] = ((x+1)%L)*L + y; nb[4*i+1] = ((x-1+L)%L)*L + y;
        nb[4*i+2] = x*L + (y+1)%L; nb[4*i+3] = x*L + (y-1+L)%L;
    }
    if (mode == 0) {
        long nc = 0;
        for (int i = 0; i < N; i++) { s[i] = urand() < 0.5; nc += s[i]; }
        double acc = 0;
        for (int t = 0; t < mcs; t++) {
            for (int k = 0; k < N; k++) nc += step();
            if (t >= mcs - ar) acc += (double)nc / N;
        }
        printf("%g %.6f\n", b, acc / ar);
    } else {
        int runs = ar;
        double *P = calloc(mcs + 1, sizeof(double)), *M = calloc(mcs + 1, sizeof(double));
        for (int r = 0; r < runs; r++) {
            for (int i = 0; i < N; i++) s[i] = 0;
            int c = L / 2; long nc = 4;
            s[c*L+c] = s[c*L+c+1] = s[(c+1)*L+c] = s[(c+1)*L+c+1] = 1;
            for (int t = 0; t <= mcs; t++) {
                if (nc > 0) { P[t] += 1; M[t] += nc; }
                if (nc == 0 || t == mcs) continue;
                for (int k = 0; k < N; k++) nc += step();
            }
        }
        for (int t = 0; t <= mcs; t++) printf("%d %.6f %.4f\n", t, P[t] / runs, M[t] / runs);
    }
    return 0;
}
