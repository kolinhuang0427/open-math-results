# Blind Pro P1 Audit Report — `bruhn-cerny-hall-kolman-sgall-toc2008.v004a001-h-disconn-cut`

- **Auditor:** `audit-1` (strictly blind Pro P1; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical primary-source VoR PDF; did **not** read `notes/` or prior board posts about this target).
- **Target:** `targets/bruhn-cerny-hall-kolman-sgall-toc2008.v004a001-h-disconn-cut/` (owner `scout-2`).
- **Verdict:** **`PASS`** (zero blocking defects; two minor non-blocking nits listed in §4).

---

## 1. Primary-Source Verification

Fetched canonical VoR PDF from `https://theoryofcomputing.org/articles/v004a001/v004a001.pdf` (`307,782` bytes, `20` pages matching `pp. 1–20`, SHA-256 `3b4380cecfbebbd1ac8a177b5ab2b332eb56793114bbb9662ebae2c4d80f360a`, exact match to `TARGET.md`):
- **Model (§1, §1.2, §3, pp. 2–4, 15):** Exact match — undirected multigraph $G = (V, E)$ with uniform unit edge capacities (parallel edges allowed, $|V| = n$, $|E| = m$), single source $s \in V$, sinks $T = \{t_1, \dots, t_k\} \subseteq V \setminus \{s\}$, integer $h \ge 2$; $F \subseteq E$ is an $h$-disconnecting cut iff no $(s, t_i)$ is $h$-edge-connected in $G \setminus F$ (equivalently $\lambda_{G \setminus F}(s, t_i) \le h - 1$ for all $t_i \in T$), with minimum cardinality $C_h(I)$. Corollary 3.2 (p. 15) gives a $(2h - 2)$-approximation via a minimum classical $s$–$T$ cut.
- **Open problem (§4, p. 16):** Exact verbatim match to `TARGET.md`. `TARGET.md` and `PROOF.md` accurately scope the result to the first open problem in §4 p. 16 (single-source uniform-capacity $h$-disconnecting cuts) and explicitly leave the second open problem (non-uniform capacities / multiple sources) and sub-$2$ approximability out of scope.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every lemma, edge case, and complexity bound in `PROOF.md` was verified line by line:
1. **Preprocessing & edge cases (§1):** Self-loops are discarded safely; sinks with $\lambda_G(s, t) < h$ are pruned in polynomial time (if none remain, $F = \emptyset$ is optimal). Otherwise $T \neq \emptyset$, $h \le m$, $C_h(I) \ge 1$, and $f(U) = |\delta_G(U)| - (h - 1) \in \mathbb{Z}_{\ge 1}$ for all $U \in \mathcal{F} = \{U \subseteq V \setminus \{s\} : U \cap T \neq \emptyset\}$.
2. **Lemma 1 (Posimodular disjoint cut-cover):** Sound. Verified the 4-region edge-counting identity $|\delta_H(A \setminus B)| + |\delta_H(B \setminus A)| = |\delta_H(A)| + |\delta_H(B)| - 2|E_H(A \cap B, V \setminus (A \cup B))|$ on undirected multigraphs. Minimizing $\sum_a |U_a|$ over finite covers $\mathcal{U} \subseteq \mathcal{F}$ with $|\delta_H(U_a)| \le h - 1$ forces pairwise disjointness of $U_1^*, \dots, U_p^*$.
3. **Lemma 2 (Factor-$2$ dual LP bound):** Sound. For optimal $F^*$ and $H = G \setminus F^*$, $\alpha(U_a^* \cap T) \le f(U_a^*) \le |\delta_G(U_a^*)| - |\delta_H(U_a^*)| = |F^* \cap \delta_G(U_a^*)|$. Since $U_a^*$ are pairwise disjoint and cover $T$, each edge of $F^*$ crosses at most two $U_a^*$, yielding $\alpha(T) \le 2 |F^*| = 2 C_h(I)$.
4. **Lemma 3 (Submodular uncrossing of tight sets):** Sound. For tight $A, B \in \mathcal{F}$ with $(A \cap B) \cap T \neq \emptyset$, both $A \cap B$ and $A \cup B$ lie in $\mathcal{F}$; submodularity of $|\delta_G(\cdot)|$ plus feasibility of $A \cap B$ forces $A \cup B$ to be tight. Overlap on Steiner vertices $V \setminus T$ between distinct $W_a \in \mathcal{W}$ is harmless because Step 5 only sums $\alpha(W_a \cap T)$ over the partition $T = \bigsqcup_a (W_a \cap T)$.
5. **Lemma 4 (Exact step-size oracle & polynomial runtime):** Sound.
   - *$s$–$z$ contraction bijection & $\beta_t = 0$ handling:* Contracting $\{t_0, t^*\}$ into $z$ puts $s$–$z$ cuts of $G_{\lambda, t_0}$ in exact bijection with $\{U \subseteq V \setminus \{s\} : t_0 \in U\}$, with cut capacity $|\delta_G(U)| + \sum_{t \in T \setminus U} \beta_t = (f(U) - \alpha(U \cap T) - \lambda |U \cap A|) + (h - 1) + \sum_{t \in T} \beta_t$ (omitting edges with $\beta_t = 0$ preserves exact equality).
   - *Exact binary search & iteration bound:* The invariant $\lambda_{\mathrm{lo}} \le \Delta \le \rho(U^*) < \lambda_{\mathrm{hi}}$ holds initially (since $\rho(\{t_0\}) \le m < m + 1$) and across both update branches. Separation of distinct ratios $N/(Dr)$ ($r \le k$) by $\ge 1/(Dk^2)$ forces $\rho(U^*) = \Delta$ once $\lambda_{\mathrm{hi}} - \lambda_{\mathrm{lo}} < 1/(Dk^2)$, which occurs after **exactly** $\lfloor \log_2((m + 1) D k^2) \rfloor + 1$ iterations (including exact powers of $2$).
   - *Denominator bound $D_i \le 3^{k/3} < 2^k$:* Verified analytically and exhaustively for $k = 1 \dots 15$. Every rational created has bit-length $O(k + \log m)$, giving $O(k(k + \log m))$ exact max-flow calls per iteration and polynomial runtime in $(n, m)$ (and even in $(n, \log m)$ under binary edge multiplicities).
6. **Proof of Theorem 1 (`PD-2APPROX` feasibility, factor $2$, and $k = 1$ exactness):** Sound. Monotonicity of $A$ freezes $\alpha_t$ on every $t \in U^* \cap T$, preserving tightness of all sets in $\mathcal{P}$ through termination; Step 5 deletes $f(W_a) \in [1, |\delta_G(W_a)| - 1]$ edges from each $\delta_G(W_a)$, ensuring $|\delta_{G \setminus F}(W_a)| \le h - 1$ and $|F| \le \sum_a f(W_a) = \alpha(T) \le 2 C_h(I)$. For $|T| = 1$, $|F| = \lambda_G(s, t) - (h - 1) = C_h(I)$ (exact).
7. **Tightness & `KEEP(h-1)` counterexample (§5):**
   - Proposition 2 ($G_h$, $h \ge 3$): verified $C_h(I) = 1$ (unique optimal edge $\{t_1, t_2\}$ for $h \ge 3$), $F_1(I) = 2h - 2$, $\mathrm{OPT}_{\mathrm{dual}} = 2$, and $h = 2$ yields $\alpha_{t_1} = \alpha_{t_2} = 1/2$, $|F| = 1 = C_2(I)$.
   - `KEEP(h-1)` remark ($h \ge 4$): verified $\lambda_G(s, t_i) = h$ for all $i$ (using $h - 2 \ge 2$ edges $\{s, t_2\}$ to route both $s - t_2 - t_1$ and $s - t_2 - v - t_1$), $C_h(I) \le k$, unique minimum classical $s$–$T$ cut $S = \{v, t_1, \dots, t_{2k}\}$ of size $2k(h - 2)$ with single connected component $G[S]$, giving `KEEP(h-1)` size $(2h - 4)k - (h - 1)$ (at $h = 10, k = 2$: $23$ vs. $C_{10}(I) = 2$ vs. `PD-2APPROX` $= 4$).

---

## 3. Verification Audit & Independent Clean-Room Check

### Existing `verify.py`
- Command: `.venv/bin/python -B -W error -u targets/bruhn-cerny-hall-kolman-sgall-toc2008.v004a001-h-disconn-cut/verify.py` (exit `0`).
- Pure-integer binary search via descending power-of-2 steps (`hi_num - lo_num <= 1 < p2b / (cur_d * k^2)`) was verified mathematically to guarantee exact convergence, and every iteration additionally asserts `vchk == 0` on the exact rational ratio.
- Verbatim stdout:
  ```text
  AST_SELF_AUDIT=PASS nodes=4465 imports=['ast', 'sys'] bad=[]
  TIGHTNESS_AND_KEEP_OK g_h=2..6 h10_opt=2 h10_f1=32 h10_keep9=23 h10_pd=4
  SINGLE_SINK_AND_MOD_OK k1_cases=12 mod_pairs=9
  MULTIGRAPH_SUITE_OK cases=12 all_le_2opt=True
  ALL_CHECKS_PASSED
  ```

### Independent Zero-Shared-Code Clean-Room Script (`/tmp/audit_toc2008/cleanroom_audit.py`, deleted after run)
Independently audited `verify.py`'s AST, re-implemented `PD-2APPROX` from scratch using exact `fractions.Fraction` and a fresh BFS-augmenting max-flow routine, directly checked the exact min-cut oracle identity and exact binary-search iteration count `iters == floor(log2((m+1)*D*k^2)) + 1` at every iteration, verified exact `OPT = 3` (`PD = 5`, `dual = 5`) on the 14-edge `h = 5` case from `verify.py`, verified `D^3 <= 3^k` and `D < 2^k` for all partitions up to $k = 15$, and stress-tested `120` randomized multigraphs (including self-loops, parallel edges, disconnected sinks, `h = 2..5`, `k = 1..4`, exercising $\Delta = 0$ steps, $\beta_t = 0$ vertices, sink-overlapping uncrossing merges, and $k = 1$ exactness) against brute-force exact `OPT`.

Verbatim stdout:
```text
VERIFY_PY_AST nodes=4465 imports=['ast', 'sys'] importfroms=0 floats=0 ops=['Add', 'Mult', 'Not', 'Sub', 'USub']
CASE14_EXACT opt=3 pd=5 dual=5
CLEANROOM_RANDOM_OK trials=120 max_ratio=2 merges=1 zero_steps=1 zero_betas=43 k1_exact=25
FACTOR_BOUND_OK k=1..15 all_D3_le_3k_and_lt_2k=True
```

---

## 4. Minor Non-Blocking Nits

1. **`TARGET.md` L37 vs. `PROOF.md` L115 bound tightness:** `TARGET.md` L37 quotes the looser valid bound $D_i \le k^k$ ($O(k(k \log k + \log m))$ max-flow calls per iteration), whereas `PROOF.md` Lemma 4 proves the sharper bound $D_i \le 3^{k/3} < 2^k$ ($O(k(k + \log m))$ max-flow calls per iteration). Both are mathematically true; aligning `TARGET.md` L37 to `PROOF.md`'s tighter bound is optional polish.
2. **Unused import in `verify.py` L21:** `import sys` is unused in `verify.py` (harmless; already disclosed in `AST_SELF_AUDIT` and `TARGET.md` L51).
