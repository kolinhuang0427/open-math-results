# Blind Adversarial Mathematical Audit — `levy-lmcs2018-ghost-omega1-conj`

- **Target:** `targets/levy-lmcs2018-ghost-omega1-conj/` ([TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py))
- **Primary Source Audited:** Paul Blain Levy, *"A Ghost at $\omega_1$"*, *Logical Methods in Computer Science*, Vol. 14(3:4), pp. 1–27, 2018 (submitted `2017-01-02`, published `2018-07-26`; `doi:10.23638/LMCS-14(3:4)2018`; compiled published VoR PDF, 27 pp., SHA-256 `84784139a143ffffcc930174b1d8c1b3ef2df122f744851c0f89a64348a94b0a`, CC BY 4.0)
- **Audit Mode:** Strictly blind independent mathematical and computational audit (only target files and the compiled published *LMCS* VoR PDF consulted)
- **Verdict:** **`PASS`** (zero mathematical blockers; three minor non-blocking editorial/verifier-polish nits logged in Section 5)

---

## 1. Executive Summary

[PROOF.md](PROOF.md) gives a completely rigorous, self-contained **ZFC disproof** of Paul Blain Levy's explicit Section 9.2 conjecture (*LMCS* **14**(3:4), PDF p. 25) for all countably branching pointed transition systems $x$ and all $a \in \nu^{(\omega_1)}\mathcal{P}$ (in particular, all $a \in \nu^{(\omega_1)}\mathcal{P}_c$). The proof establishes a uniform single-index rigidity property: for every countably branching pointed system $x$, there is a countable ordinal $\gamma < \omega_1$ (stabilizing $\sim_k$ on $R(x) \times R(x)$) such that for **every** pointed transition system $y$ — regardless of cardinality, uncountable branching, cycles, non-well-foundedness, or duplicate successors — $y \sim_{\gamma + \omega} x$ forces full bisimilarity $y \sim x$ (and hence $y \sim_{\omega_1} x$).

Every step of the proof, every side remark and generalization, every cited proposition from Levy (2018), and [verify.py](verify.py) were audited from scratch:
- **Mathematics:** Zero gaps, zero quantifier slips, zero hidden hypotheses, explicit and accurate Choice accounting, and honest delimitation of the remaining open case ($x$ uncountably branching).
- **Non-triviality:** The conjecture is genuinely open in Levy (2018): Proposition 2.4(1) (PDF p. 4) only gives $x \sim_{\omega_1} y \implies x \sim y$ for a *fixed* $y$, whereas Proposition 9.4's antecedent allows the $\rightsquigarrow_{\omega_1}$-successor $y$ to vary with $j < \omega_1$ and $\nu^{(\omega_1)}\mathcal{P}_c$ is not countably branching (Proposition 4.12, p. 11). The proof resolves this by passing to the uniform countable ordinal $j_0 = \gamma + \omega < \omega_1$ depending only on $x$.
- **Mechanized Verification:** [verify.py](verify.py) is pure-integer, stdlib-only (`ast`, `signal`), guarded by `signal.alarm(30)`, passes its self-AST audit, exits `0` with identical stdout across `PYTHONHASHSEED=1, 2`, and leaves no `__pycache__`.

---

## 2. Primary-Source Alignment (Compiled *LMCS* VoR PDF)

All metadata, definitions, propositions, and quotes were verified directly against the compiled 27-page published VoR PDF (`84784139a143ffffcc930174b1d8c1b3ef2df122f744851c0f89a64348a94b0a`):

- **Metadata (`PROOF.md` L3; `TARGET.md` L1–27):** Author (`Paul Blain Levy`), title (*"A Ghost at $\omega_1$"*), venue (`Logical Methods in Computer Science`, `Vol. 14(3:4)2018, pp. 1–27`), dates (`Submitted Jan. 02, 2017`, `Published Jul. 26, 2018`), DOI (`10.23638/LMCS-14(3:4)2018`), license (`Creative Commons`, PDF p. 1; CC BY 4.0, p. 27), and section/page location (`Section 9.2`, *Saturation*, PDF p. 25, directly following Proposition 9.4 on p. 24) match the VoR PDF exactly. (See Nit 1 regarding the stale parenthetical note about `TARGET.md` at `PROOF.md` L4.)
- **Conjecture Quote (`PROOF.md` L32; `TARGET.md` L33 vs. VoR PDF p. 25):**
  > *"It is not known whether this property holds in the case $i = \omega_1$. We conjecture that it does not, even in the case where $a \in \nu^{(\omega_1)}\mathcal{P}_c$ and $x$ is countably branching."*
  Matches PDF p. 25 word-for-word and punctuation-for-punctuation.
- **Proposition 9.4 Quote (`PROOF.md` L28 vs. VoR PDF p. 24):** Exact word-for-word match with PDF p. 24 (except for substituting $\to_i$ for Levy's squiggly arrow $\rightsquigarrow_i$; see Nit 2).
- **Cited Definitions and Propositions (`PROOF.md` L13–24, L113):**
  - Section 2.1 (p. 3): transition systems, successors, subsystems, embeddings, pointed systems — exact match.
  - Section 2.2 (pp. 3–4): $\aleph_0 = \omega$, $\aleph_1 = \omega_1$, $\mathcal{P}_{<\kappa}$, $\mathcal{P}_c = \mathcal{P}_{<\aleph_1}$, $\mathcal{P} = \mathcal{P}_{<\infty}$, and $< \kappa$-branching (`x ~>* y` implies `y` has $< \kappa$-many successors) — exact match.
  - Proposition 2.1 (p. 4): decreasing $\kappa$-sequences of subsets of a $< \kappa$-sized set $A$ stabilize (for infinite regular $\kappa$) — exact match.
  - Section 2.3 & Proposition 2.4(1) (p. 4): definition of $\sim_i$ (`0` deemed a limit), full bisimilarity $\sim$, and $x \sim y \iff (\forall i < \kappa)\, x \sim_i y$ for $< \kappa$-branching $x$ — exact match.
  - Definitions 4.1–4.2 (p. 9): $\mathrm{pred}(i) = i$ for limit $i$ and transition relation $\rightsquigarrow_i$ on $\nu^{(i)}\mathcal{P}$ — exact match.
  - Proposition 4.4 (p. 9): $a \in \nu^{(i)}\mathcal{P}_{<\kappa}$ and $a \rightsquigarrow_i b \implies b \in \nu^{(\mathrm{pred}(i))}\mathcal{P}_{<\kappa}$ — exact match.
  - Proposition 4.12 (p. 11): $\nu^{(\kappa)}\mathcal{P}_{<\kappa}$ has a $\mathcal{P}_{<\kappa}$-Cauchy element with precisely $\kappa$ successors — exact match.
  - Proposition 8.18 (p. 23): explicit use of the Axiom of Choice in Levy's ambient ZFC framework — exact match.
  - Background bibliography keys cited at `PROOF.md` L113 (`[ALM+15]`, `[BM96]`, `[FH89]`, `[Jec03]`, `[LR96]`) all appear verbatim on VoR PDF p. 26.

---

## 3. Step-by-Step Mathematical Audit

### 3.1 Main Theorem (`PROOF.md` L37–97)
- **Step 1 (`PROOF.md` L42–51):** For countably branching $(M, x)$, $R_0 = \{x\}$ and $R_{n+1} = \{u' : (\exists u \in R_n)\, u \to u'\}$ satisfy $|R_n| \le \aleph_0$ by induction on $n$ (using $\mathsf{AC}_\omega$ for countable unions of countable sets), and one further application of $\mathsf{AC}_\omega$ gives $|R(x)| \le \aleph_0$, hence $|A| = |R(x) \times R(x)| < \aleph_1 = \omega_1$. Closure of $R(x)$ under $\to$ makes $R(x) \hookrightarrow M$ a transition-system embedding, preserving $\sim_k$ for all $k \in \mathrm{Ord}$ (verified by transfinite induction on $k$). Airtight.
- **Step 2 (`PROOF.md` L53–61):** Since $(\sim_k)_{k \in \mathrm{Ord}}$ is decreasing, $(E_k)_{k < \omega_1}$ is a decreasing sequence of subsets of the $< \omega_1$-sized set $A$. Regularity of $\omega_1$ in ZFC via Proposition 2.1 yields $\gamma < \omega_1$ such that $E_k = E_\gamma$ for all $\gamma \le k < \omega_1$; since $\omega_1$ is a limit ordinal, $\gamma + 1 < \omega_1$, so $E_{\gamma + 1} = E_\gamma$. Airtight.
- **Step 3 (`PROOF.md` L63–66):** $j_0 := \gamma + \omega < \omega_1$ is a countable limit ordinal satisfying $\gamma + m < j_0$ for every $m \in \mathbb{N}_0$. Airtight.
- **Step 4 — Single-Index Rigidity Lemma (`PROOF.md` L68–91):**
  - Applies to **every** pointed transition system $(N, y)$ regardless of cardinality, uncountable branching (including $\aleph_1$-branching elements of $\nu^{(\omega_1)}\mathcal{P}_c$ or larger-branching elements of $\nu^{(\omega_1)}\mathcal{P}$), cycles, non-well-founded paths, or duplicate successors.
  - Because $R(y) = \{w \in N \mid y \to^* w\}$ consists of states reachable by *finite* directed paths $y = w_0 \to w_1 \to \dots \to w_n = w$ ($n \in \mathbb{N}_0$), every $w \in R(y)$ is pulled back to some $v_n \in R(x)$ with $w \sim_{\gamma + 1} v_n$ by ordinary finite induction on $t = 0, \dots, n$ (also valid at $n = 0$ where $w = y$ and $v_0 = x$). Ordinal arithmetic is exact: for $0 \le t < n$, $(\gamma + (n - t)) + 1 = \gamma + (n + 1 - t) < \gamma + \omega$ holds for all ordinals $\gamma$ (both limit and successor) by associativity of ordinal addition.
  - No branching bound on $y$ is ever used: the pullback matches only the single edge $w_t \to w_{t+1}$ along a fixed finite path.
  - For any $(u, w) \in S$ (i.e., $u \in R(x)$, $w \in R(y)$, $u \sim_\gamma w$): $w \sim_{\gamma + 1} v_n$ implies $w \sim_\gamma v_n$, so transitivity of $\sim_\gamma$ gives $u \sim_\gamma v_n$, i.e., $(u, v_n) \in E_\gamma = E_{\gamma + 1}$, hence $u \sim_{\gamma + 1} v_n$, and symmetry/transitivity of $\sim_{\gamma + 1}$ gives $u \sim_{\gamma + 1} w$.
  - Transfinite induction on $\alpha \in \mathrm{Ord}$ proves $u \sim_\alpha w$ for all $(u, w) \in S$ (equivalently, $S$ is a bisimulation between $R(x)$ and $R(y)$ containing $(x, y)$). Hence $y \sim x$. Airtight.
- **Step 5 & Choice Accounting (`PROOF.md` L93–97):** Instantiating the hypothesis at the single ordinal $j_0 = \gamma + \omega < \omega_1$ yields a $\rightsquigarrow_{\omega_1}$-successor $y$ of $a$ (automatically in $\nu^{(\omega_1)}\mathcal{P}_c$ by Proposition 4.4 when $a \in \nu^{(\omega_1)}\mathcal{P}_c$) with $y \sim_{\gamma + \omega} x$, hence $y \sim x$ and $y \sim_{\omega_1} x$. If $a$ is a dead ghost, the antecedent fails at $j = 0$ and the implication holds vacuously (`PROOF.md` L34). The Choice remark (`PROOF.md` L97) is completely accurate: Step 1 uses $\mathsf{AC}_\omega$, Step 2 uses regularity of $\omega_1$, and Steps 3–5 use no Axiom of Choice (finite induction in Step 4 and single-ordinal instantiation in Step 5).

### 3.2 Remarks, Generalization, and Scope (`PROOF.md` L99–113)
- **Generalization to uncountable regular cardinals (`PROOF.md` L101–105):** Checked every step. Both *uncountability* ($\mathrm{cf}(\kappa) = \kappa > \omega$ so $|R(x)| = |\bigcup_{n < \omega} R_n| < \kappa$ and $\aleph_0 < \kappa$) and *regularity* ($|R_{n+1}| < \kappa$ and Proposition 2.1) are necessary and sufficient. The cardinal bound $|\gamma + \omega| \le \max(|\gamma|, \aleph_0) < \kappa$ holds for every ordinal $\gamma < \kappa$ (whether finite or infinite), giving $j_0 = \gamma + \omega < \kappa$ since $\kappa$ is an initial ordinal.
- **Necessity of the $+\omega$ shift (`PROOF.md` L106):** Checked for all $m \in \mathbb{N}_0$: for the $1$-cycle $x \to x$ ($\gamma = 0$), the length-$m$ chain $y_m$ satisfies $y_m \sim_m x$ (by downward induction $w_t \sim_{m-t} x$) yet $y_m \not\sim_{m+1} x$ (from $w_m \not\sim_1 x$), hence $y_m \not\sim x$. The deadlocked case $x = 0$ ($\gamma = 0$, $j_0 = \omega$) is likewise exact.
- **Scope & Non-Claims (`PROOF.md` L6, L109–113):** Explicitly and accurately states that the unrestricted case where $x$ is **uncountably branching** remains open and is not claimed, and honestly notes no formal proof-assistant mechanization or external peer review.

---

## 4. Mechanized Verification & Hygiene Receipts

1. **Deterministic execution of [verify.py](verify.py):**
   - Command: `.venv/bin/python -u -B -W error targets/levy-lmcs2018-ghost-omega1-conj/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`.
   - Result: `RC=0` on both runs; byte-identical stdout (`SUITE1_SUBSYS_STAB=PASS rand_pairs=420 subsys_chk=200 max_gamma=8`, `SUITE2_PULLBACK_BISIM=PASS exp_pairs=200 bisim_hits=343 s_pairs=3415 pullbacks=908`, `SUITE3_ADV_BOUNDARY=PASS chains=8 deadlock=OK ghost_approx=6 prop21=20 ord_chk=468`, `ALL_CHECKS_PASSED`).
2. **AST, Purity, and Metadata Audit of [verify.py](verify.py):**
   - SHA-256 `0c0c916dd98a4560d828dfcca85ade3c86bfa682c87e83dc1170aaba6fe7c221` and `4163` AST nodes match [TARGET.md](TARGET.md) L49.
   - Imports: `['ast', 'signal']` only; zero `ImportFrom`, `Div`, `Pow`, `float`, `complex`, `pow`, or CLI flags; `signal.alarm(30)` active (L561); self-AST audit runs in `main()` (L562); zero `__pycache__` in target directory (`NO_PYCACHE=OK`).
   - Exact implementations of $\sim_k$ (`sim_stage_step`, L101–127), independent partition-refinement greatest bisimulation (`greatest_bisim_partition_refinement`, L169–199), subsystem agreement, finite-path pullback (`j_fin = gamma + d_max_y + 1`), bisimulation verification of $S$, adversarial 1-cycle/chain controls, non-saturated finite proxy, branching $\gamma_y > \gamma_x$ control, and ordinal-pair arithmetic match [PROOF.md](PROOF.md) and Levy Section 2.3. (Note: as finite computational code, [verify.py](verify.py) sanity-checks the finite-stage pullback/bisimulation mechanism and boundary controls rather than formalizing transfinite ZFC arguments at $\omega_1$; see Nit 3 on item 5 of Suite 3.)
3. **Leak & Formatting Audit of [PROOF.md](PROOF.md):**
   - Zero internal pipeline/workspace leaks (`PROOF_LEAK_SCAN: {}`: zero hits for internal paths, worker names, sequence numbers, status jargon, local URI schemes, absolute filesystem paths, or stray mentions).
   - Balanced math delimiters (`14` display `$$`, `676` inline `$`, 113 lines).

---

## 5. Non-Blocking Minor Editorial / Polish Nits

None of the following three items affect mathematical validity or completeness:

1. **Stale parenthetical reference to `TARGET.md` (`PROOF.md` L4):** Line 4 contains `(Note: TARGET.md records "Section 9.2 / 9.3 boundary"; in the compiled VoR PDF the conjecture concludes Section 9.2 on p. 25.)`, whereas [TARGET.md](TARGET.md) L27 already records `Section 9.2 (Saturation), PDF p. 25 (p. 25)` and no longer contains `"Section 9.2 / 9.3 boundary"`. Removing that stale parenthetical aligns [PROOF.md](PROOF.md) with [TARGET.md](TARGET.md).
2. **Arrow glyph in verbatim Proposition 9.4 quote (`PROOF.md` L26–28):** Line 26 labels the blockquote `(PDF p. 24, verbatim):`, but line 28 renders Levy's squiggly transition arrow $\rightsquigarrow_i$ as $\to_i$. Every word, symbol, and punctuation mark is otherwise exact.
3. **Tautological loop in `verify.py` Suite 3 Item 5 (`verify.py` L522–530):** The `prop21` check in `suite3_adversarial` decrements an integer `cur` from `sz` to `0` and asserts `steps <= sz` (a trivial counter check rather than a set-level test; genuine decreasing-chain stabilization of $\sim_k$-relations is already tested directly in Suites 1–2).
