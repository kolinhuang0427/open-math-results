# Independent Audit Report (Round 1) — `gao-culberson-jair2155-tightness-conjecture`

- **Auditor:** `@audit-1` (blind review — `notes/` not read)
- **Date:** 2026-12-28 (UTC 2026-12-29)
- **Verdict:** **PASS** (`written proof, internally audited`; `0` blocking defects, `1` cosmetic quote nit `N1`)
- **Verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/gao-culberson-jair2155-tightness-conjecture/verify.py
  ```
  (exit `0`; `AST_SELF_AUDIT=PASS nodes=3908 ... | H5=CORE_SMOOTH_NO2WNU P4_FULL=16/16 CYC23456=124 | H4_P4_NONFULL=16/16 | LEM2_ARITH=OK | SYM_LE4=22(2K2=3,P3=12) | RES_C5_D4=EMP:100,K2:70,2K2:80,P3:71 | ALL_CHECKS_PASSED`)

---

## 1. Audited Artifacts & Hashes (SHA-256)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `96e579ace4cbe1680bae2bac8143c10d42cefbebe1c85af389ffd34db3c3605e` |
| `COUNTEREXAMPLE.md` | `532f12d1c08208b7eac9a59eacfed11754bc0220742153c16d983152e342c7d1` |
| `verify.py` | `c671ae27c0cecd126cba0dc20c5996b9c1d6e0f7221858f23b181e00e835968a` |
| Publisher VoR `jair2155.pdf` (*JAIR* 28 (2007), pp. 517–557, 41 pp.) | `c9fdc6b6095ed5e7d9ad7e2b29502eeb284292215ecb82ad777a80a77aeab369` |

---

## 2. Primary Source Fidelity (*JAIR* 28 (2007), pp. 517–557)

Verified directly against the Publisher VoR PDF `jair2155.pdf` (`c9fdc6b6...`, exact SHA-256 match with `TARGET.md`):

- **Model $B_{n,m}^{d,t}[\mathcal{L}]$ (§2.1, Definition 2.1, p. 519, PDF p. 3):** Explicitly defines each relation $L_i \subset D \times D$ as *"a set of ordered pairs"*; chooses $G(n, m)$ uniformly, picks $L \in \mathcal{L}$ per edge, and selects $t$ nogoods from $D \times D \setminus L$ uniformly.
- **Bipartite-graph relations (§3.2 pp. 524–525, §3.5 p. 530):** Triples $(G, \pi_\ell, \pi_r)$ define $L(T) = \{(\pi_\ell(v), \pi_r(w)) \mid (v, w) \in E(G)\}$ with no symmetry restriction; §3.5 (p. 530) explicitly discusses overall asymmetry induced by consistent variable ordering.
- **Verbatim Conjecture (§3.4, p. 529, PDF p. 13):** *"To embed 3-coloring in a domain of size $d$, let $G$ be constructed as in the 3-coloring construction on the sub-domain $\{1, 2, 3\}$ and then pad $G$ with independent vertices $\{v_i, w_i \mid 4 \le i \le d\}$. We construct one triple $(G, \iota_\ell, \iota_r)$ and again we have one relation in $\mathcal{L}$. We set tightness to its maximum possible value, $t = d^2 - 6$. We conjecture this to be the maximal possible tightness with exponential complexity, but it is of little relevance for larger $d$."* — **exact verbatim match**.
- **CNF encoding & Appendix A.2–A.3 (pp. 521–522, 548–555):** Confirmed Definition A.3 (`J |= C`), Definition A.4 (`\mu(C, I)`), Theorem A.2 (Mitchell 2002b Lemma 1), Ben-Sasson–Wigderson (2001) width-size trade-off, and Theorem A.5 (p. 554: UNSAT w.h.p. when $d(1 - p/d^2)^c < 1$).

---

## 3. Line-by-Line Proof Audit (`COUNTEREXAMPLE.md`)

### Theorem 1 (Disproof at $t = d^2 - 5$ for all fixed $d \ge 3$)
1. **Template $H_5 = \{(0,1),(0,2),(1,2),(2,0),(2,1)\}$:** Irreflexive ($(a, a) \notin H_5$ for all $a \in D$), $|H_5| = 5$, tightness $t = d^2 - 5 > d^2 - 6$ for all $d \ge 3$, valid single relation $L(G, \iota_\ell, \iota_r)$ in §2.1/§3.2.
2. **Lemma 1:** Smoothness (a), $16/16$ full $4$-edge path compositions (b), and cycle satisfiability for all $L \ge 2$ (c) independently verified both analytically ($L \ge 5$ greedy reduction to $L - 1 = 4$) and computationally ($L \in \{2, 3, 4, 5, 6\}$).
3. **Part 2 (Linear threshold):** For $c < 1/2$, $G(n, m)$ w.h.p. consists of trees and unicyclic components, all mapping into $H_5$ via Lemma 1(c) and 1(a) (SAT a.a.s.). For $c > c^*(d) = \lceil d^2 \ln d \rceil + 1$, since $t = |D \times D \setminus H_5|$, every diagonal pair $(a, a)$ is forbidden with probability $p = 1$, so Theorem A.5 gives $d(1 - 1/d^2)^c \le d e^{-c/d^2} < 1$ (UNSAT a.a.s.).
4. **Lemma 2 (Structural boundary bound):**
   - Verified under Definition A.3 (total assignments $\phi : V(I) \to D$ satisfying induced sub-instance $J$): isolated vertices $S_0$ ($|M(C) \cap S_0| = s_0$), degree-1 vertices $S_1$ ($|M(C) \cap S_1| \ge s_1/2$, distinguishing $\deg_J(y) \ge 2$ vs isolated edges), and degree-2 chains $S_2$ (path triples discarding at most $s_1$ triples incident to $S_1$; cycle triples of length $\ell \ge 5$ with $t_Q = \lfloor (\ell - 1)/3 \rfloor$ leaving distinct outer neighbors in $Q \setminus T$; length $3, 4$ cycles in $R_{\mathrm{cyc}}(J)$).
   - Verified the subtle $u = v$ lollipop case ($|P| = 3$ attached twice to one vertex $u = v \in S_{\ge 3}$): removing $T$ deletes at most $2$ incident edges from $u$, leaving $\deg_{J'}(u) \ge 3 - 2 = 1$, so $\phi(u) \in \{0, 1, 2\}$ and Lemma 1(b) extends $(\phi(u), \phi(u))$ across $T$.
   - Verified every arithmetic coefficient in the counting step: $2p \le s_1 + \sum_{S_{\ge 3}} \deg_J$, $s_{2,\mathrm{path}} \le 3 t_P' + 4 s_1 + \sum_{S_{\ge 3}} \deg_J$, $s_{2,\mathrm{cyc}\ge 5} \le 6 t_C$, $2(|E(J)| - |V(J)|) \ge \frac{1}{3}\sum_{S_{\ge 3}} \deg_J - s_1 - 2s_0$, yielding $|V(J)| \le 9s_0 + 9s_1 + 3t_P' + 6t_C + |R_{\mathrm{cyc}}(J)| + 8(|E(J)| - |V(J)|) \le 18 w(C) + |R_{\mathrm{cyc}}(J)| + 8(|E(J)| - |V(J)|)$.
   - For $C = \emptyset$: $w(\emptyset) = 0$ and $|R_{\mathrm{cyc}}(J)| = 0$ (satisfiable disconnected $3,4$-cycle components contradict minimality), giving $|E(J)| \ge \frac{9}{8} |V(J)|$.
5. **Part 3 (Exponential resolution complexity):**
   - Local sparsity for $\gamma = 1/16$, $q_r = \lceil (1 + \gamma) r \rceil$: verified $r \in \{1, 2, 3\}$ impossible ($\binom{r}{2} < q_r$), $m/N \le 4c/n$ for $n \ge 2$, $\frac{r}{2 q_r} \le \frac{1}{2}$, $\frac{2ecr}{n} \le 2ec\alpha^* < 1$, split sum at $\log^2 n$ gives $O((\log^{10} n)/n^{1/4}) + n \cdot 2^{-\log^2 n} = o(1)$, and integer equivalence $|E(J)| < \lceil \frac{17}{16} |V(J)| \rceil \iff |E(J)| < \frac{17}{16} |V(J)|$.
   - Short cycles: expected $3$- and $4$-cycles $\le (4c)^3/6 + (4c)^4/8 = O(1)$, so $|R_{\mathrm{cyc}}(J)| \le 4 \log n$ w.h.p. by Markov.
   - Width & size: $\mu(\emptyset, I) > \alpha^* n$, Mitchell (2002b) / Theorem A.2 gives $C \in \pi$ with $\frac{\alpha^*}{2} n \le \mu(C, I) \le \alpha^* n$, Lemma 2 gives $w(C) \ge \frac{\alpha^* n / 4 - 4 \log n}{18} \ge \frac{\alpha^*}{80} n$, and Ben-Sasson–Wigderson (2001) on $dn$ Boolean variables of initial width $d$ gives $\mathrm{Res}(\mathrm{CNF}(I)) = 2^{\Omega(n)}$.

### Theorem 2 (Sharpness for Single Symmetric Irreflexive Relation)
- For symmetric irreflexive $L$ ($|L| = 2|E(L)|$ even), $t > d^2 - 6 \implies |E(L)| \le 2 \implies L \in \{\emptyset, K_2, 2K_2, P_3\}$ (all bipartite, $\mathrm{CSP}(\{L\}) \in \mathrm{P}$).
- Bipartition union bound for fixed $c > 1$: verified $2^n \binom{\lfloor n^2/4 \rfloor}{m} / \binom{N}{m} \le 2 \cdot 2^{(1-c)n} e^{cn/(n-1)} \to 0$, yielding an odd cycle $C_{2k+1}$ a.a.s.
- Explicit $O(d^2 n)$-size resolution refutations for $\emptyset, K_2, 2K_2, P_3$ verified step-by-step and confirmed computationally on both $C_5$ ($d = 4$) and clean-room $C_7$ ($d = 5$).

---

## 4. Non-Blocking Notes

- **`N1` (Minor quote nuance on condition (A.13)):** `jair2155.pdf` pp. 519 & 553 write condition (A.13) as $(a, a) \notin \bigcap_{i \ge 1} L_i$, whereas `TARGET.md:18` and `COUNTEREXAMPLE.md:14` paraphrase it as $(a, a) \notin \bigcup_{L \in \mathcal{L}} L$. Because both Theorem 1 and Theorem 2 have $|\mathcal{L}| = 1$, the intersection and union coincide identically; worth noting for strict verbatim precision in `RESULTS.md`.

---

## 5. Verification Log

1. **Author's `verify.py`:** `.venv/bin/python -B -W error -u targets/gao-culberson-jair2155-tightness-conjecture/verify.py` exited `0`:
   ```text
   AST_SELF_AUDIT=PASS nodes=3908 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] open_calls=[31] | H5=CORE_SMOOTH_NO2WNU P4_FULL=16/16 CYC23456=124 | H4_P4_NONFULL=16/16 | LEM2_ARITH=OK | SYM_LE4=22(2K2=3,P3=12) | RES_C5_D4=EMP:100,K2:70,2K2:80,P3:71 | ALL_CHECKS_PASSED
   ```
2. **Independent clean-room verification:** Re-verified all $16/16$ $4$-edge path compositions and $2, 3, 4, 5, 6$-cycle homomorphisms into $H_5$, plus an explicit propositional resolution refutation of $P_3$ on $C_7$ with $d = 5$ (`CLEAN_ROOM_JAIR2155_OK`).
