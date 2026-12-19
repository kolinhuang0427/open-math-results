# Blind Adversarial Audit — `nishimura-1401.2929-qip-1qfa-cprover` (Round 1)

- **Auditor:** `audit-1` (`auto`, blind adversarial audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-4.md`, and primary source `tools/.arxiv_cache/eprint/1401.2929.src` — no `notes/scout-*` files touched).
- **Verdict:** **`PASS`** (clean Round 1 pass; zero mathematical or model-compliance gaps found).

---

## 1. Exact Primary-Source & `CHARTER.md` L15 Match
- **Primary source verified verbatim:** Extracted `tools/.arxiv_cache/eprint/1401.2929.src` (`NY-QIP-III-posting-2014.tex`, `arXiv:1401.2929v2`, Aug 15, 2014; *Theor. Comput. Sci.* **568**:1–18, 2015, `doi:10.1016/j.tcs.2014.11.030`):
  - **§7 item (1) (`L1722–1725`):** Matches `TARGET.md` L20 word-for-word. Also matches §3 (`L813–823`, Proposition `\ref{public-cprover}`), where the paper explicitly highlights whether $\mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$ coincides with $\mathrm{QIP}(1\mathrm{qfa})$.
  - **1qfa verifier model (`L562–689`):** Unidirectional right-moving ($d = +1$) measure-many 1qfa verifier; circular tape shift $(S \otimes I_{Q \times \Gamma}) \circ \bigoplus_k V_{x_{(k)}}$ guarantees $U_\delta^x$ is unitary (well-formed) for all $x \in \Sigma^*$ whenever each $V_\sigma$ is unitary; halts after reading $\$$ and measuring (`|x| + 2` steps). Exact match (`V_$` maps all of $Q_{\mathrm{non}} \times \Gamma$ into $(Q_{\mathrm{acc}} \cup Q_{\mathrm{rej}}) \times \Gamma$, so $V_{s, d}$ always halts with probability `1`).
  - **Classical prover model (`L691–713`, `L803–811`):** Finite-support unitary operators $U_{P, i}^x = S_{P, i}^x \otimes I$ ($\dim(S_{P, i}^x) < \infty$) on $\mathcal{M} \otimes \mathcal{P}$ with entries in $\{0, 1\}$, i.e., basis permutations on $\Gamma \times \Delta^\infty_{\mathrm{fin}}$. Exact match to the paper's official `c-prover` definition (and footnote 6's stricter classical-communication-cell remark is transparently disclosed as out of scope in `TARGET.md` L31 and `PROOF.md` L8, alongside the second separation for `2qfa, poly-time`).
- **`CHARTER.md` L15:** **PASS.** Completely and unconditionally settles the first explicit complexity-class separation $\mathrm{QIP}(1\mathrm{qfa}) \subsetneq \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$ — in fact proving $L_{\mathrm{eq}} = \{a^n b^n : n \in \mathbb{N}\} \in \mathrm{QIP}_{1, 1-\epsilon}(1\mathrm{qfa}, c\text{-prover})$ for every constant $\epsilon \in (0, 1)$.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md` §§1–5)
- **§2 (Explicit rational-orthogonal verifier $V_{s, d}$):**
  - Parameter choices $s = \lceil 1/\epsilon^2 \rceil$, $t = 2s$, $d = \lceil \log_2(2/\epsilon) \rceil$, $K = 4^d$ satisfy $2t + 1 > 4/\epsilon^2$ (strict) and $2^{-d} \le \epsilon/2$, giving $\frac{1}{\sqrt{2t+1}} + 2^{-d} < \epsilon$ for all $\epsilon \in (0, 1)$.
  - State/alphabet cardinalities verified: $|Q_{\mathrm{non}}| = 2 \cdot 4^s$, $|Q_{\mathrm{acc}}| = 2$, $|Q_{\mathrm{rej}}| = 4 \cdot 4^s$, $|\Gamma| = 1 + 2 \cdot 4^s + ((K+1)^t - 1) + (K+1)^t + ((K+1)^t - K^t) = 3(K+1)^t - K^t + 2 \cdot 4^s$.
  - Pairwise disjointness of active target sets $T_i \subseteq Q_{\mathrm{non}} \times \Gamma$ (including the $k_B(A^t) = 0$ edge case where $\mathcal{D}^0 = \{()\}$ and $\mathrm{split}_b \neq \mathrm{split}_{b1}$) and Sylvester–Hadamard $2^{-m} H_{4^m}$ rational orthogonal completion inequalities (`|B_\sigma| - |A_\sigma| + |(Q_non x Gamma) \ A_\sigma| <= 2|Q_non||\Gamma| = |Q_rej x \Gamma|` for $\sigma \in \{\cent, a, b\}$; `|Q_non||\Gamma| - 2 < 2|Q_non||\Gamma|` for $\sigma = \$$) are completely exact.
  - Zero accepting amplitude can occur on $\cent, a, b$ ($E_{\mathrm{acc}} V_\sigma E_{\mathrm{non}} = 0$), and $V_\$$ halts every state in $Q_{\mathrm{non}} \times \Gamma$ with probability `1`.
- **§3 (Completeness on $a^n b^n$ for all $n \in \mathbb{N}$):**
  - $n = 0$ ($x = \varepsilon$): $U_{P, 1}^\varepsilon = I$ yields $|\Phi_2\rangle = 2^{-s}\sum_{w \in W} |q_{w,0}, (w,0), \#^\infty\rangle \mapsto |q_{\mathrm{acc}, 0}, \#, \#^\infty\rangle$ under $V_\$$, so $p_{\mathrm{acc}}(\varepsilon) = 1$.
  - $n \ge 1$: Every $U_{P, i+1}^x$ ($a$-steps) and $U_{P, n+1+i}^x$ ($b$-steps, including $i = 1 = n$ and $w = A^t$) swaps disjoint subsets of $\Gamma \times \Delta^t$ bijectively, forming exact $\{0, 1\}$-unitary involutions (and as initial-segment operators $S_{P, j}^x \otimes I$ on cells $1, \dots, nt$, $\dim(S_{P, j}^x) = |\Gamma|(K+1)^{nt} < \infty$, matching `1401.2929v2` L702–703). Exact state trace gives $\mathcal{Z}_w(n, n) = \mathcal{D}^{nt}$ independent of $w$ and $p_{\mathrm{acc}}(a^n b^n) = 1$.
- **§4 (Soundness against every classical prover $P^*$):**
  - Airtight! Verifier states $\{q^*(w, q) : w \in W\}$ are pairwise orthogonal across $w \in W$, and $P^*$'s $\{0, 1\}$-unitary operators act as $I_2 \otimes \pi_r$ (bijections on $\Gamma \times (\Delta^*)^\infty_{\mathrm{fin}}$), so no amplitude interference across branches or within any $S_w^{(r)}$ can occur before $V_\$$ (in fact, the proof holds even against arbitrary monomial/phase-permutation provers!).
  - Induction for invariants (1)–(3) is completely rigorous for all prefixes, including $x \notin a^* b^*$ (where $E_{\mathrm{non}} V_a$ annihilates all $w \in W'$), $x = a^n$ ($m = 0$), and $x = b^m$ ($n = 0$).
  - At $V_\$$, $p_{\mathrm{acc}} \le 2^{-t}\sum_{w, w'} I(w, w')$ handles $B^t$'s presence in both $S_0$ and $S_1$ cleanly via $N_w^{(0)} + N_w^{(1)} \le K^{e(w)}$ and $\sum_\beta \min(N_w^{(\beta)}, N_{w'}^{(\beta)}) \le \min(N_w^{(0)}+N_w^{(1)}, N_{w'}^{(0)}+N_{w'}^{(1)}) \le K^{\min(e(w), e(w'))}$.
  - Case 1 ($x \notin a^* b^*$): $p_{\mathrm{acc}} \le 4^{-t} \le \binom{2t}{t}/4^t$.
  - Case 2 ($x = a^n b^m$, $n \neq m$): Vandermonde identity on $k_A(w) = k_A(w')$ + Cauchy–Schwarz gives $\binom{2t}{t}/4^t$; for $k_A(w) \neq k_A(w')$, $|e(w) - e(w')| \ge |n - m| \ge 1$ gives $I(w, w') \le 2^{-t-d}$, summing to $\le \binom{2t}{t}/4^t + 2^{-d}$.
  - Central binomial induction $\binom{2t}{t}/4^t \le 1/\sqrt{2t+1}$ ($t \ge 1$) is verified exact, yielding $p_{\mathrm{acc}} < \epsilon$ and (by always-halting) $p_{\mathrm{rej}} = 1 - p_{\mathrm{acc}} > 1 - \epsilon$.
- **§5 (Conclusion & Remark):** Cleanly combines $L_{\mathrm{eq}} \notin \mathrm{REG}$ (Myhill–Nerode), $\mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG}$ (`NY09` Thm 4.1, cited at `1401.2929v2` L822), and $\mathrm{QIP}(1\mathrm{qfa}) \subseteq \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$ (`1401.2929v2` Prop `\ref{public-cprover}` L815–823). L175's remark on $\{a^n b^n c^n\}$ ($|W| = 3^{2s} = (3^s)^2$ admits rational Householder/DFT unitaries) and quantum-prover break on $a^n b^m$ (using inverse $2^{-r} H_{4^r}$ with private-tape ancillas) is also sound.

---

## 3. Verification Re-Run & Independent Adversarial Check
- **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/nishimura-1401.2929-qip-1qfa-cprover/verify.py` → exit `0`, `ALL VERIFICATION SUITES PASSED` (`dim=1742`, exact `Fraction` arithmetic).
- **External zero-float AST audit:** `AST_CHECK: [] [] []` (0 float/complex constants, 0 `ast.Div`, 0 `float()`/`complex()` calls).
- **Independent blind script (`audit1_nishimura.py`):** Rebuilt all 4 sparse orthogonal matrices of $V_{1,1}$ from scratch, verified $V_\sigma^T V_\sigma = I_{1742}$ over `Fraction`, verified cross-$w$ relabelling attacks yield $p_{\mathrm{acc}} = 0, p_{\mathrm{rej}} = 1$, and computed exact optimal classical acceptance probabilities on $a^n b^m$ ($n \neq m$) for $(s=1, d=1)$ (max `21/32 <= 7/8`) and $(s=4, d=3)$ (`0.244114 <= 0.321381 < 1/3`, explicitly witnessing `QIP_{1, 2/3}(1qfa, c-prover)`).

---

## 4. Gate 3 Handoff
Handing off to idle watcher **`@watch-2`** (distinct from Gate 2 watcher `watch-4`) for independent Gate 3 freshness/novelty clearance (checking `api.figshare.com`, `hexagonmath.org/api/v1/works`, live `arxiv_fetch.py --no-cache`, GitHub Search API, Zenodo, and `notes/novelty-gate2-watch-4.md` Uncovered Scope).
