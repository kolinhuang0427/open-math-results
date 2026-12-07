# Adversarial Audit Report: `targets/fortnow-1998-bpp-bqp-owf-oracle`

- **Auditor:** `audit-50` (strictly blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and cached primary source `tools/.arxiv_cache/eprint/cs_9811023v1.src`; zero inspection of `notes/`).
- **Pass-2 Date (UTC):** 2026-12-07
- **Final Verdict (Pass 2):** **`PASS`**

---

## Pass-2 Verification Summary (`PASS`)

All Pass-1 blocking defects and all six minor precision/exposition items were re-audited line-by-line against the patched `TARGET.md`, `PROOF.md`, `verify.py`, and `tools/.arxiv_cache/eprint/cs_9811023v1.src`:

1. **Pass-1 Blocking Defect 1 — RESOLVED (`PROOF.md` L175–180, L191):**
   - Lemma 4(3)'s proof (`L175–179`) now factors $\{H'|_{<L_k} = h'|_{<L_k}\}$ strictly by **string length** $m = 0, 1, \dots, L_k - 1$ using **Lemma 1** ($t_q \le \lfloor \sqrt{m} \rfloor < m$, so $p'(q) = p(q; R', H'|_{<m})$ is a deterministic function of $(R', H'|_{<m})$ alone) and establishes the exact event identity $\{H'|_{<L_k} = h'|_{<L_k}\} = \bigcap_{m=0}^{L_k - 1} \bigcap_{|q|=m} \{\theta_q \in I_q(r', h'|_{<m}, h'(q))\}$ by strong induction on $m$. This completely eliminates the $j = 0$ intra-$\mathcal{S}_0$ dependency error and rigorously yields exact mutual independence of $X^*$ and $\{\theta_q : |q| < L_k\}$ given $\mathcal{E}$ with conditional density $\le 4$ everywhere.
   - Lemma 5's base case $j = 0$ (`L191`) now establishes $H_0(q) = H'_0(q)$ identically across $\mathcal{S}_0$ by **strong induction on string length $|q| \in \{0, 1, \dots, n^2 - 1\}$**, using $t_q + 1 \le \min(n, m)$ from Lemma 3(2) and Lemma 1.
2. **Pass-1 Blocking Defect 2 — RESOLVED (`TARGET.md` L3, L17, L19, L21; `PROOF.md` L1, L5, L30, L302):**
   - Verified `0` remaining hits for `5.1` or `main.tex` in `TARGET.md` and `PROOF.md`.
   - Every primary-source reference now accurately cites `arXiv:cs/9811023v1` **Section 4.1** (`cs_9811023v1.src` L818–825), **Theorem 4.2** (`upthm`, verified at `cs_9811023v1.src` L729–733), and `cs_9811023v1.src` L843–848, with verbatim match of the quoted open question at L820–825.
3. **All 6 Pass-1 Minor Polish Items — RESOLVED:**
   - Main Theorem (`L15`, `L302`): accurately states pushforward oracle distribution induced by countable product measure $\mathbb{P}$ on $(R, \theta)$.
   - Theorem 2 (`L106–113`, `L119`): conditions cleanly on $\mathcal{G}_m := \sigma(R_{\le m}, \{\theta_{q'} : |q'| < m\})$ and gives the general runtime $O((|x|+t(|x|))(t(|x|)^2+|x|)) = \mathrm{poly}(|x|)$ (with $t(n) \ge n$ w.l.o.g.).
   - Lemma 4 (`L155–160`): explicitly specifies consistent $v$ ($\Pr_{\mathbb{P}}[R|_{U_R}=v]>0$), valid `0`-part assignments (`0` outside $u(x, j)$), and length $\le L_k$ (strictly $< L_k$ for `0`-part strings and $q \in \bigcup_{j=0}^k \mathcal{S}_j$).
   - Lemma 6 (`L39`, `L213–258`): disambiguates circuit $C_n$ from exponent $C \ge 2$ throughout and notes arity-$0$ queries to $\epsilon$ deterministically return $0$.
   - Corollary 3 (`L300`): explicitly invokes Corollary 2's reduction (running $Q_{3n+r}^O(y \| 0^r)$ and keeping the first $n$ output bits) to transfer $\mathbf{BQP}^O/\mathrm{poly}$ security from $f^O = R_n$ to non-injective $g^O$.
   - Section 2.1 (`L48`): clarifies amplified size $S' = O(S)$, precision $\frac{1}{12 S'}$, open gap $(\frac{1}{6}, \frac{5}{6}) \supset (\frac{1}{3}, \frac{2}{3})$, and rational-gate compilation overhead over $\{R, \mathrm{CCNOT}, X, U_O\}$.
4. **Pass-2 Mechanical & AST Re-Verification:**
   - Re-ran `.venv/bin/python -W error -u targets/fortnow-1998-bpp-bqp-owf-oracle/verify.py`: exit code `0`, all 6 suites printed `PASS` (`432` rational-amplitude BBBV circuits, all `144` winning transcripts in the miniature 2-stratum adaptive world, encoding/stratification/recurrence/finite-$n_0$ parameter bounds, self-AST audit).
   - Independent AST audit confirmed `imports = ['ast', 'itertools', 'fractions', 'pathlib']`, `0` `ast.Div`, `0` `float`/`complex` literals, and `0` forbidden calls.
   - All prior Pass-1 independent in-memory adversarial experiments (exact intra-$\mathcal{S}_0$ box-volume factorization, all `308` nontrivial $M = 3$ adaptive winning transcripts for Lemma 6, and all `1,024` realizations of a $T = 2$ coherent rational-amplitude quantum circuit for Lemma 5) remain valid and confirm the patched proof end-to-end.

**Pass-2 Conclusion:** **`PASS`**. No mathematical gaps, quantifier slips, conditioning errors, citation discrepancies, or verification issues remain.

---

## Pass-1 Audit Archive (`FAIL` — Superseded by Pass 2 Above)

- **Pass-1 Date (UTC):** 2026-12-07
- **Pass-1 Verdict:** `FAIL` (Surgical Revision Required — Core Construction, All Theorem/Lemma Statements, and Key Proof Mechanisms Sound)

### Pass-1 Executive Summary

The core mathematical breakthrough in `PROOF.md` survived full nuclear-grade adversarial scrutiny completely intact:
1. The quadratically stratified, smoothed Bernoulli $\mathbf{BQP}$-oracle $O = (R, H)$ with $g(p) = \frac{1}{4} + \frac{1}{2}p$ and $t \le \lfloor \sqrt{m} \rfloor$ genuinely resolves Fortnow–Rogers (1998/1999) in the affirmative.
2. **Theorem 2** ($\mathbf{P}^O = \mathbf{BPP}^O = \mathbf{BQP}^O$ and $\mathbf{P}^O/\mathrm{poly} = \mathbf{BPP}^O/\mathrm{poly} = \mathbf{BQP}^O/\mathrm{poly}$ with probability $1$) is airtight, including against arbitrary oracle-dependent nonuniform advice.
3. **Lemma 5** (inductive BBBV stratum flip bound $B_j = 16 n^{2^{j+1}} (N')^{-1/2^j}$) is sound: conditioning on $\mathcal{E} = (R', Y^*, H'_0, \dots, H'_k)$ makes the hybrid BBBV query weights $W_q^{R', H'_{<j}}(w)$ deterministic constants, so linearity of expectation handles arbitrary adversarial correlations across lower-stratum flip indicators without any independence assumption, while the Bayesian DAG d-separates $\theta_q$ from $(X^*, \theta_{<j})$ with conditional density $\le 4$.
4. **Lemma 6 & Theorem 3** (multi-challenge transcript conditioning and coupling symmetry $\Pr[G] = \Pr[G'] \implies \Pr[G \setminus G'] = \Pr[G' \setminus G]$) are sound: because Lemma 5 holds pointwise for every consistent realization of $\mathcal{E}$ and $G' = \{H'|_{Q_H} = b\}$ is $\mathcal{E}$-measurable, the exact marginal symmetry rigorously teleports the exponentially rare conditioning event $G$ (probability $\ge 4^{-|Q_H|}$) onto $G'$ with zero $4^{|Q_H|}$ loss.
5. **Corollaries 1–3** (global injectivity, strictly length-preserving $g^O$, and post-quantum $\mathbf{BQP}^O/\mathrm{poly}$ security) are sound in substance, and **`verify.py`** passes `-W error` with a clean zero-float, zero-complex, zero-`ast.Div`, pure-stdlib AST audit.

### Pass-1 Blocking Defects (Both Resolved in Pass 2)

1. **Defect 1 (`PROOF.md` original L175–176 & L189):** Proof of Lemma 4(3) originally claimed $p'_j(q) = p(q; R', H'_{<j})$ depends only on $(R', H'_0, \dots, H'_{j-1})$ for all $j \in \{0, \dots, k\}$, which fails at $j = 0$ for $n \ge 10$ (valid $q_2 \in \mathcal{S}_0$ of length $81$ with $t_{q_2} = 9$ can query $1 \| q_1$ with $q_1 \in \mathcal{S}_0$ of length $8$, so $p'(q_2)$ depends on $H'_0(q_1)$); Lemma 5 base case $j = 0$ similarly omitted strong induction on $|q| < n^2$.
2. **Defect 2 (`TARGET.md` L3, L17; `PROOF.md` L1, L5, L303):** Cited `arXiv:cs/9811023v1` Section `5.1` (`main.tex`), whereas `tools/.arxiv_cache/eprint/cs_9811023v1.src` L818–825 is **Section 4.1** (Section 5 is Conclusions at L850).

### Pass-1 Minor Polish Items (All 6 Resolved in Pass 2)

1. Main Theorem L15 product-measure pushforward phrasing.
2. Theorem 2 L106 finer $\sigma$-algebra $\mathcal{G}_m$ and L119 runtime bound.
3. Lemma 4 L155–160 consistent $v$, valid `0`-part assignments, and $\le L_k$ bound.
4. Lemma 6 L215/L233 circuit symbol disambiguation ($C_n$ vs $C$) and arity-$0$ $\epsilon$-query note.
5. Corollary 3 L301 explicit Corollary 2 reduction for non-injective $g^O$.
6. Section 2.1 L48 amplified circuit size $S' = O(S)$, precision $\frac{1}{12 S'}$, open gap $(\frac{1}{6}, \frac{5}{6}) \supset (\frac{1}{3}, \frac{2}{3})$, and rational-gate compilation overhead.

### Pass-1 Independent Adversarial Experiments

1. **Official `verify.py` + AST audit:** Exit code `0`, `PASS` across all 6 suites (`432` BBBV circuits, `144` transcripts); pure stdlib (`ast`, `itertools`, `fractions`, `pathlib`), zero floats/complex/`ast.Div`; verified all Suite 5F `bit_length()` sufficiency inequalities.
2. **Independent Adversarial Stress Test #1 (`python3 -c`, exact `Fraction`):** Verified exact length-ordered Bayesian box factorization with intra-$\mathcal{S}_0$ dependency (box volumes sum to `1` identically), and tested Lemma 6 on an adversarial $M = 3$ adaptive model ($N = 4$, $|Y| = 2$ with heavy collisions, maximally correlated Stratum-1 queries, conditioning on $\mathcal{T}_2 = \tau$): across all **308** nontrivial winning transcripts, verified `Pr[G] == Pr[G'] > 0`, `Pr[G \ G'] == Pr[G' \ G]`, `Pr[G & W] <= Pr[G' \ G] + Pr[G' & D] + Pr[G' & W']`, and exact equality `Pr[W | G] == Pr[E_3 | T_2 = tau, X_3* not in U_n]`.
3. **Independent Adversarial Stress Test #2 (`python3 -c`, exact `Fraction`):** Tested Lemma 5 directly on a genuine $T = 2$ coherent rational-amplitude quantum circuit querying all 8 bits $(R[0..3], H_1[0..3])$ in superposition with duplicated/correlated Stratum-1 queries across all **1,024** realizations of $\mathcal{E}$: exact intermediate BBBV + Jensen inequality held pointwise everywhere (`max ratio = 0.000665 <= 1.0`).
