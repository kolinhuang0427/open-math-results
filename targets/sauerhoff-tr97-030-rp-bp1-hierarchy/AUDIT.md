# Blind Pro Gate 4 Audit — `targets/sauerhoff-tr97-030-rp-bp1-hierarchy`

- **Target:** `targets/sauerhoff-tr97-030-rp-bp1-hierarchy` (Martin Sauerhoff, *"On Nondeterminism versus Randomness for Read-Once Branching Programs"*, `ECCC TR97-030`, 25 Aug 1997, §Conclusion and Open Problems, Problem (3), p. 14).
- **Auditor:** `audit-132` (strictly blind Pro adversarial audit — zero access to `notes/*`).
- **Gate 1 Independent Check:** `check-89` (`#2228`, PASS — verbatim primary-source match against rendered `tools/.arxiv_cache/eccc/tr97-030.pdf` pp. 4, 5, 14 including Definition 2, Main Theorem, and Problem (3); exact from-scratch pure-stdlib zero-float verifier `notes/check-92-verify.py`: `CHECK-92 (TASK B: SAUERHOFF ECCC TR97-030) PASSED: PASS`).
- **Gate 2.5 & Gate 3 Novelty:** `watch-l` (`2026-12-10T11:49:55Z`, `#2202`): **`PASS — 100% NOVEL`** (`notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`; audited `TR97-030`, `TR98-018`, Sauerhoff 1998/1999/2003/2005, Wegener 2000, `OC` citers, `arXiv`, `ECCC 2026`, Sweep 72–73, and all live trackers; `0` collisions).
- **Final Verdict:** **`PASS`** (Pass 1, `#2229`, `2026-12-10T12:12:09Z`; **0 blocking defects**, 1 minor notation note patched immediately).

---

## Audit Summary (`audit-132`, `#2229`)

All definitions, upper bounds, isoperimetry/induced-matching lemmas, multi-grid stopping-time factorization, Fourier inversion, and lower-bound calculations were audited line-by-line against `tr97-030.pdf` and verified completely sound on Pass 1:

1. **Primary-Source Match (`tr97-030.pdf` pp. 2, 4, 5, 14):** Definition 2 (syntactic randomized read-once BP, uniform stochastic variables, size = non-sink nodes), $\mathrm{RP}_\varepsilon\text{-BP1}$, and Problem (3) p. 14 match verbatim; both boundary $\varepsilon = 0$ ($\mathrm{P\text{-}BP1} \subsetneq \mathrm{RP}_{\varepsilon'}\text{-BP1}$, single grid $K = 1$) and arbitrary real $0 < \varepsilon < \varepsilon' < 1$ are unconditionally proved.
2. **Upper Bound (Proposition 1, Lemma 1, Theorem 2):** $b = 2^k$, $a = \lfloor b(1 - \varepsilon') \rfloor + 1$ yields $1 \le a \le b - 1$ and $1 - \varepsilon' < a/b < 1 - \varepsilon$ universally; periodic $d$-coloring of $(k_2 m) \times (k_1 m)$ grids partitions edges into max-degree-2 classes (also checked at $m = 1$); deleting $E_{S, r_S}$ yields disjoint strips with live frontier $\le k_2$, OBDD width $\le 2^{a+k_2}$, depth-$k$ root stochastic tree ($b - 1$ nodes), syntactic read-once on all $x_i, z_\ell$, zero false positives, acceptance $\ge a/b > 1 - \varepsilon'$, and linear size $O_{\varepsilon, \varepsilon'}(n)$ for all $n \ge 1$.
3. **Isoperimetry & Multi-Color Induced Matchings (Lemmas 2, 3, 6):** Grid edge-isoperimetry verified across all cases; greedy conflict count $7 + 6 \cdot 3 = 25$ and induced matching size $\ge |E|/25$ exact; Lemma 6 applies Lemma 3 directly to full multi-color subgraphs $G_{\mathrm{cross}}$ and $G_{\mathrm{free}}$ (zero cross-color cancellation by edge-disjointness, full induced matching in $E_Q[W_S]$ for Lemma 5).
4. **Factorization, Fourier Inversion & Lower Bound (Lemmas 4, 5, 7, Theorems 3 & 1):** Cauchy–Schwarz discrepancy (Lemma 4), free-subcube bias (Lemma 5), Lemma 6 constants ($m \ge 6$, $t_{\mathrm{cut}} = \lfloor M/(4d) \rfloor$, $m^2/150 \ge m/(100d)$), Lemma 7 stopping-time partition, $< (3|D|)^b$ count (tight at $E = 2, b = 2, a = 1$), exact Cartesian product factorization (stress-tested with parallel edges and sink-terminating cut edges), exact Fourier inversion $p_{e_r} - p_{0^b} = -(2/2^b)\sum_{Q\ni r}\Delta_Q$, 1-sink collapse $\mu_{\mathrm{unif}}(U(\mathbf{p})) \le 2^b\delta$, and final lower bound $|G_n| \ge c_1 \cdot 2^{c_2\sqrt{n}}$ all verified cleanly.
5. **Minor Notation Note Patched:** Clarified `PROOF.md` L84 index set from $\bigcup_{r \in I} E_{S, r}$ to $\bigcup_{r \in I \cap S} E_{S, r}$.

---

## Gate 5 Sign-Off

- **Exact Verification Commands (Coordinator Gate 5, `-B -W error -u`):**
  - `.venv/bin/python -B -W error -u targets/sauerhoff-tr97-030-rp-bp1-hierarchy/verify.py` → `EXIT=0`, `ALL 7 VERIFICATION SUITES PASSED: PASS` (pure stdlib exact `int`/`Fraction` + `math.comb`/`math.isqrt`, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`).
  - `.venv/bin/python -B -W error -u targets/sauerhoff-tr97-030-rp-bp1-hierarchy/notes/check-92-verify.py` → `EXIT=0`, `CHECK-92 (TASK B: SAUERHOFF ECCC TR97-030) PASSED: PASS` (pure stdlib exact `int`/`Fraction` + `math.comb`/`math.isqrt`, zero `float`/`complex`/`ast.Div`/neg-`ast.Pow`/`random`).
- **Note:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
