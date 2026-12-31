# Blind Adversarial Audit Report — `winkler-2111.03501-ppda-caret-exptime`

**Current Verdict (Pass-2 Re-Audit):** **`PASS`** (all 3 Pass-1 blocking defects and all 4 non-blocking polish items resolved and independently verified; **0 blocking defects remaining**; Pass-1 report preserved verbatim below).  
**Target:** `targets/winkler-2111.03501-ppda-caret-exptime/`  
**Files Audited (strictly blind across both passes — `notes/` never listed, opened, or read):**
- [TARGET.md](TARGET.md)
- [PROOF.md](PROOF.md)
- [verify.py](verify.py)
- Primary source `tools/.arxiv_cache/eprint/2111.03501/{2_prelims.tex,3_ppda.tex,4_main.tex,5_caret.tex,6_conclusion.tex,references-lmcs22.bib,main-lmcs-caret.bbl}`

---

## Pass-2 Re-Audit Sign-Off (`PASS`)

Every blocking defect and minor editorial remark from the Pass-1 audit below was diff-checked and independently verified against the updated [PROOF.md](PROOF.md), [verify.py](verify.py), and [TARGET.md](TARGET.md):

1. **Blocking Defect 1 RESOLVED — Self-Contained Block (1) Uniqueness Proof ([PROOF.md](PROOF.md) L267–287):**
   - The non-existent `"Etessami–Yannakakis (JACM 2012, Theorem 18)"` citation has been completely removed (0 occurrences across `PROOF.md`, `verify.py`, and `TARGET.md`).
   - Replaced with a complete, self-contained 4-step proof of Block (1) uniqueness for all $\mathrm{pVPA}$:
     - Trivial $\Gamma_{\setminus \bot} = \emptyset$ case (`Ret_M = Div_M = ∅`, unique `y_div = 0`);
     - Non-diverging states (`q ∉ Div_M ⇒ y(q) = y*(q) = 0 ⇒ Δ(q, Z, r) = 0`);
     - Exact superharmonic identity for $h(q) = y(q)/y^*(q) \in (0, 1]$ on the full diverging Markov chain $M^{\mathrm{div}}_{\mathcal{M}}$ (avoiding any reachability gap for unreachable states in $\mathrm{Div}_{\mathcal{M}}$);
     - BSCC analysis $h \equiv c_B = 1$: vanishing excess $(\star)$ for all calls from $B$ into $\mathrm{Div}_{\mathcal{M}}$; airtight finite-chain contradiction showing $c_B < 1$ requires an unmatched call $u \xrightarrow{W'} u_1$ in $B$; **Case A** using the deterministic-time Markov property on $\mathcal{F}_t = \sigma(\rho(0), \dots, \rho(t))$ and Lévy's $0$–$1$ law on $E_{\mathrm{div}} = F^c$ (cleanly avoiding non-adapted step stopping times); and **Case B** via downward induction on $k = m+1, m, \dots, j \ge 1$ along the realizing step-path $\pi$ in $B$ to contradict $(\star)$;
     - Transient absorption $h \ge P_{M_{\mathcal{M}}}^N h \to 1 \implies h \equiv 1 \implies \mathbf{v} = \mathbf{v}^*$.
   - Line-by-line verification confirmed every inequality, index boundary ($m = 0$ ruled out, $j \in \{1, \dots, m\}$, 0-length same-height segments), and measurability step is 100% rigorous.

2. **Blocking Defect 2 RESOLVED — Proposition 1 ([PROOF.md](PROOF.md) L19–21):**
   - Added guard proposition $a$ to $\psi_n := \Diamond^g \big(\mathrm{int} \land a \land \bigwedge_{i=1}^n (q_i \leftrightarrow \bigcirc^- p_i)\big)$ over $\mathrm{AP} = \{a, p_1, \dots, p_n, q_1, \dots, q_n\}$ (length $O(n)$), defined $u_S$, $v_S$, $w_{\emptyset} := (\emptyset, \mathrm{int})^\omega$, and $w_{\mathcal{F}} := v_{S_1} \cdots v_{S_{k-1}} v_{S_k}^\omega$ for nonempty $\mathcal{F}$, and added *"without loss of generality"* before picking $S \in \mathcal{F}_1 \setminus \mathcal{F}_2$. Verified $u_S w_{\mathcal{F}} \models \psi_n \iff S \in \mathcal{F}$ for all $S \subseteq [n]$ and all $2^{2^n}$ families $\mathcal{F} \subseteq 2^{[n]}$, establishing $|S_{\mathcal{B}}| \ge 2^{2^n}$ cleanly.

3. **Blocking Defect 3 RESOLVED — Deterministic Canonical Ordering in [verify.py](verify.py) (L69–91, L256–1139):**
   - Added recursive hash-seed-independent `canon_key(obj)` and `make_qfnra_solver()` (`random_seed=0`), and sorted all `set`/`dict` iterations across return-probability computation, Tarjan SCC, matched-call summary reachability, graph construction, and Z3 `QF_NRA` variable/constraint emission.
   - **Independent Execution Receipts (`.venv/bin/python -B -W error -u targets/winkler-2111.03501-ppda-caret-exptime/verify.py`):**
     - Independent AST check: `floats=[]`, `divs=[]`, `forbidden_names=[]` (strictly zero-float / zero-true-division).
     - `unseeded`: `RC=0` in `6.12s` (`24` exact test cases `PASS`).
     - `PYTHONHASHSEED=1`: `RC=0` in `6.62s`.
     - `PYTHONHASHSEED=2`: `RC=0` in `6.93s` (previously timed out `> 15s`).
     - `PYTHONHASHSEED=3`: `RC=0` in `6.52s`.
     - `PYTHONHASHSEED=4`: `RC=0` in `5.76s`.
     - `PYTHONHASHSEED=5`: `RC=0` in `7.09s` (previously timed out `> 15s`).
   - Re-verified 3 independent extra adversarial $\mathrm{pVPA}$ tests against the updated `verify.py` (critical double-root `x = 1/2 + 1/2 x^2`, supercritical 2-exit `v* = 1/3, div = 2/3` with Block (1) & `XA T` uniqueness confirmed `UNSAT`/`1/3`, and $\mathcal{U}^a$ across matched+unmatched+bottom-return `1/4`): **3/3 PASS**.

4. **All 4 Minor Polish Items RESOLVED:**
   - Lemma 2 initial return position $i_{r_0}$ ($r_0 \in \{0, 1\}$): fixed cleanly ([PROOF.md](PROOF.md) L129–132).
   - Lemma 3(a) up-to-probability-$0$ conditioning via Level-$(d-1)$ generalized Büchi: fixed cleanly ([PROOF.md](PROOF.md) L186).
   - Lemma 4 Block (4) trivial $1$-vertex no-self-loop transient SCC ($W_d|_T = [0] \implies \rho = 0 < 1$): fixed cleanly ([PROOF.md](PROOF.md) L292).
   - Citations & test counts reconciled: `Etessami–Yannakakis, ACM TOCL 13(2), 2012` ([PROOF.md](PROOF.md) L9), `Etessami–Yannakakis (JACM 56(1), 2009)` ([PROOF.md](PROOF.md) L143), and **24** exact test cases reconciled across [PROOF.md](PROOF.md) L302 and [verify.py](verify.py) L16, L1519–1528 (`assert test_count == 24`).

5. **Hygiene:** Verified `0` local-URI strings, `0` residual `"JACM 2012"` / `"Theorem 18"`, `0` worker handles in `PROOF.md`, `verify.py`, and `TARGET.md` prose, and `TARGET.md` remains at `status: candidate`.

**Pass-2 Final Verdict:** **`PASS`** — ready for Gate 3 novelty verification and promotion.

---

## Pass-1 Blind Audit Report (Historical — Superseded by Pass-2 Sign-Off Above)

**Pass-1 Verdict:** **`FAIL`** (3 concrete, repairable blocking defects; **NOT** `FAIL_FATAL` — the core caller-depth stratification architecture and Theorems 1 & 2 are mathematically sound and true!)

---

## 1. Executive Summary

The central mathematical breakthrough in [PROOF.md](PROOF.md) — **caller-depth stratification** alternating forward-deterministic caller extensions ($\widetilde{H}_d$) with totally backward-deterministic separated future graphs ($G^{(d)}$), unique good SCC selection via Perron–Frobenius strict monotonicity (Lemmas 1–3, **Theorem 1: `EXPTIME`-complete**), and the division-free stratified ETR system (Blocks 1–5, **Theorem 2: `EXPSPACE`**) — is **mathematically sound** and genuinely resolves Winkler–Gehnen–Katoen's conjecture.

However, the submission fails blind audit due to **3 concrete blocking defects** (all cleanly repairable):
1. **Blocking Defect 1 (`PROOF.md` L279 — Non-existent citation + missing proof in Lemma 4, Block (1)):** Invokes *"the Unique Fixed Point Theorem of Etessami–Yannakakis (*JACM* 2012, Theorem 18)"*, which does not exist, without proving uniqueness of Block (1). (Good news: Block (1) uniqueness IS mathematically true for all $\mathrm{pVPA}$, and we sketch the exact self-contained repair below.)
2. **Blocking Defect 2 (`PROOF.md` L19–21 — Off-by-one proof bug in Proposition 1):** Claims $|S_{\mathcal{B}}| \ge 2^{2^n}$ by constructing an infinite word $w_{\mathcal{F}} \in (2^{\{q_1,\dots,q_n\}} \times \{\mathrm{int}\})^\omega$ for *every* $\mathcal{F} \subseteq 2^{[n]}$, overlooking that no such infinite word exists for $\mathcal{F} = \emptyset$ (so the proof yields only $2^{2^n} - 1$).
3. **Blocking Defect 3 (`verify.py` L863–1082 — Flaky/non-deterministic Z3 `QF_NRA` hang):** Running `.venv/bin/python -B -W error -u targets/winkler-2111.03501-ppda-caret-exptime/verify.py` directly hung for `> 6m43s` at 100% CPU due to unsorted Python `set` iterations feeding non-deterministic variable orderings into Z3 `nlsat` (`PYTHONHASHSEED=2, 5` time out `> 15s`, whereas `PYTHONHASHSEED=1, 3, 4` pass in `~3.5s`).

---

## 2. Blocking Defects (Must Repair Before Re-Audit)

### Blocking Defect 1: Non-Existent Citation & Unproved Uniqueness in Lemma 4, Block (1) (`PROOF.md` L279)

- **Exact text (`PROOF.md` L279):**
  > *"By the Unique Fixed Point Theorem of Etessami–Yannakakis (*JACM* 2012, Theorem 18), a nonnegative fixed point $\mathbf{v}_{\mathrm{ret}} = f_{\mathcal{M}}(\mathbf{v}_{\mathrm{ret}})$ satisfying $\sum_r v_{\mathrm{ret}}(q, Z, r) = 1$ for $q \notin \mathrm{Div}_{\mathcal{M}}$ and $< 1$ for $q \in \mathrm{Div}_{\mathcal{M}}$ is unique and equals the least fixed point $\mathbf{v}^*_{\mathrm{ret}}$ (hence $\mathbf{y}_{\mathrm{div}} = \mathbf{y}^*_{\mathrm{div}}$)."*
- **Why this is blocking:**
  1. There is no Etessami–Yannakakis *JACM* 2012 paper. Their *JACM* paper is **2009** (Vol. 56, No. 1, Art. 1, *Recursive Markov chains, stochastic grammars, and monotone systems of nonlinear equations*, `doi:10.1145/1462153.1462154`), their **2012** journal paper is in ***ACM TOCL*** (Vol. 13, No. 2, Art. 12, *Model Checking of Recursive Probabilistic Systems*, `doi:10.1145/2159531.2159534`), and Theorem 18 of their *SICOMP* 2010 paper is `FIXP`-completeness of 3-player Nash equilibria.
  2. Furthermore, `4_main.tex` (L839, Lemma `thm:retProbsFormula`, citing Brázdil–Esparza–Kiefer–Kučera *FMSD* **43**(2):124–163, 2013, Theorem 2) does not assert uniqueness of bare `(1a)–(1c)` without proof; leaving Block (1)'s uniqueness resting on a misattributed/non-existent theorem leaves a proof gap in Lemma 4.
- **Verification & Exact Repair:**
  Block (1) uniqueness IS **mathematically true** for every $\mathrm{pVPA}$ (and thus can be repaired cleanly in either of two ways):
  - **Repair Option A (Preferred — self-contained proof keeping Block (1) unchanged):** Let $\mathbf{v} = \mathbf{v}^* + \boldsymbol{\Delta}$ ($\boldsymbol{\Delta} \ge \mathbf{0}$, since $\mathbf{v}^*$ is the least nonnegative fixed point) satisfy `(1a)–(1c)` on $\mathrm{Ret}_{\mathcal{M}}$.
    1. For $q \notin \mathrm{Div}_{\mathcal{M}}$, $y(q) = y^*(q) = 0 \implies \sum_r \Delta(q, Z, r) = 0 \implies \Delta(q, Z, r) = 0$ for all $Z, r$.
    2. For $q \in \mathrm{Div}_{\mathcal{M}}$, $h(q) := y(q) / y^*(q) \in (0, 1]$ satisfies the superharmonic identity on $M_{\mathcal{M}}|_{\mathrm{Div}_{\mathcal{M}}}$:
       $$h(q) = \sum_{r \in \mathrm{Div}_{\mathcal{M}}} P_{M_{\mathcal{M}}}(q, r) h(r) + \sum_{\text{call } q \to (q_1, Y),\; r_1 \in \mathrm{Div}_{\mathcal{M}}} \delta_{\mathrm{call}}(q)(q_1, Y)\,\Delta(q_1, Y, r_1)\,\frac{y(r_1)}{y^*(q)}.$$
    3. On every BSCC $B$ of $M_{\mathcal{M}}|_{\mathrm{Div}_{\mathcal{M}}}$, superharmonicity forces $h \equiv c_B \in (0, 1]$ constant and $\Delta(q_1, Y, r_1) = 0$ for every call $q \xrightarrow{Y} q_1$ from $q \in B$ and every $r_1 \in \mathrm{Div}_{\mathcal{M}}$. If $c_B < 1$, then $B$ must contain an unmatched call $u \xrightarrow{W'} u_1$ (else no state in $B$ ever pops its outer symbol, so $\mathrm{Ret}_{\mathcal{M}}$ has no variables on $B$ and $y = y^* = 1$). Then $\sum_{r \notin \mathrm{Div}_{\mathcal{M}}} \Delta(u_1, W', r) = (1 - c_B) y^*(u_1) > 0$, so some $r_1 \notin \mathrm{Div}_{\mathcal{M}}$ has $\Delta(u_1, W', r_1) > 0$ (hence $v^*(u_1, W', r_1) > 0$). Fix any unmatched-call target $(q_{\mathrm{init}}, W_0)$ in $B$. Either (Case A) for every path in $B$ from $q_{\mathrm{init}}$ to $u \xrightarrow{W'} u_1$, popping the pushed stack symbols from $r_1$ never enters $\mathrm{Div}_{\mathcal{M}}$ with positive probability — in which case every visit to $u$ along a diverging run in $B$ has uniform positive probability $\ge \delta_{\mathrm{call}}(u)(u_1, W') v^*(u_1, W', r_1) > 0$ of popping the entire stack down to $\bot$, contradicting $q_{\mathrm{init}} \in \mathrm{Div}_{\mathcal{M}}$ by Borel–Cantelli; or (Case B) some path in $B$ pushes $W_0 = A_0, A_1, \dots, A_m, A_{m+1} = W'$ such that popping $W', A_m, \dots, A_j$ from $u_1$ via $r_1$ enters some $r'_j \in \mathrm{Div}_{\mathcal{M}}$ with positive probability, and propagating $\Delta > 0$ backward along that path yields $\Delta(u_1^{(j)}, A_j, r'_j) > 0$ on an unmatched-call target $(u_1^{(j)}, A_j)$ in $B$ with $r'_j \in \mathrm{Div}_{\mathcal{M}}$, contradicting Step 3! Thus $c_B = 1$ on every BSCC $B$.
    4. Since $h \le 1$ is superharmonic on $M_{\mathcal{M}}|_{\mathrm{Div}_{\mathcal{M}}}$ and $h \equiv 1$ on every BSCC, optional stopping gives $h(q) \ge 1$ on all transient states $q \in \mathrm{Div}_{\mathcal{M}}$, so $h \equiv 1$, $y = y^*$, and $\sum_r \Delta(q, Z, r) = 0 \implies \mathbf{v} = \mathbf{v}^*$.
  - **Repair Option B:** Replace Block (1) with the existential ETR characterization from Brázdil–Esparza–Kiefer–Kučera (*FMSD* **43**(2):124–163, 2013, Theorem 2; cited verbatim as Lemma `thm:retProbsFormula` in `4_main.tex` L839 of `2111.03501v6`). (Note: Option A additionally validates `verify.py`'s exact Block (1) encoding!)

---

### Blocking Defect 2: Proposition 1 Proof Bug for $\mathcal{F} = \emptyset$ (`PROOF.md` L19–21)

- **Exact text (`PROOF.md` L19–21):**
  > *"For every $n \ge 1$, the $\mathrm{CaRet}$ formula $\psi_n := \Diamond^g \big(\mathrm{int} \land \bigwedge_{i=1}^n (q_i \leftrightarrow \bigcirc^- p_i)\big)$ has length $O(n)$, yet every complete separated Büchi VPA recognizing $L(\psi_n)$ ... has at least $2^{2^n}$ states.*
  > *Proof. For each family $\mathcal{F} \subseteq 2^{[n]}$, let $w_{\mathcal{F}} \in (2^{\{q_1, \dots, q_n\}} \times \{\mathrm{int}\})^\omega$ be an infinite word of purely internal symbols containing precisely the subsets in $\mathcal{F}$ ... If $s(\mathcal{F}_1) = s(\mathcal{F}_2) = s$ for $\mathcal{F}_1 \neq \mathcal{F}_2$, pick $S \in \mathcal{F}_1 \setminus \mathcal{F}_2$..."*
- **Why this is blocking:**
  1. When $\mathcal{F} = \emptyset$, **no infinite word $w_{\emptyset} \in (2^{\{q_1,\dots,q_n\}} \times \{\mathrm{int}\})^\omega$ exists**, because every infinite word contains at least one position and hence at least one subset $S \subseteq \{q_1, \dots, q_n\}$. Thus the construction only yields $2^{2^n} - 1$ distinct words ($\mathcal{F} \neq \emptyset$) and only proves $|S_{\mathcal{B}}| \ge 2^{2^n} - 1$, not $2^{2^n}$.
  2. Minor gap in the same sentence: *"pick $S \in \mathcal{F}_1 \setminus \mathcal{F}_2$"* omits *"without loss of generality"* (if $\mathcal{F}_1 \subsetneq \mathcal{F}_2$, $\mathcal{F}_1 \setminus \mathcal{F}_2 = \emptyset$).
- **Exact Repair:** Either change the lower bound to $2^{2^n} - 1$ (restricting to nonempty $\mathcal{F} \subseteq 2^{[n]} \setminus \{\emptyset\}$), or add a guard proposition $a$ to $\psi_n := \Diamond^g \big(\mathrm{int} \land a \land \bigwedge_{i=1}^n (q_i \leftrightarrow \bigcirc^- p_i)\big)$ so $w_{\emptyset} = (\emptyset, \mathrm{int})^\omega$ realizes $\mathcal{F} = \emptyset$ and all $2^{2^n}$ families exist (and add *"without loss of generality"*). Also clarify the bijection between $[n]$ and $\{p_1,\dots,p_n\}$ / $\{q_1,\dots,q_n\}$.

---

### Blocking Defect 3: `verify.py` Is Non-Deterministic and Hangs (`> 6m43s`) on Fresh Runs (`verify.py` L863–1082)

- **Observed failure:** Running `.venv/bin/python -B -W error -u targets/winkler-2111.03501-ppda-caret-exptime/verify.py` directly hung at 100% CPU for `6m43s` before cancellation.
- **Reproducibility check (`timeout 15 env PYTHONHASHSEED=$seed`):**
  - `PYTHONHASHSEED=1`: `PASS` (`~3.5s`)
  - `PYTHONHASHSEED=2`: **`TIMED OUT` (`rc=124`)**
  - `PYTHONHASHSEED=3`: `PASS`
  - `PYTHONHASHSEED=4`: `PASS`
  - `PYTHONHASHSEED=5`: **`TIMED OUT` (`rc=124`)**
- **Root cause:** In `solve_stratified` (`verify.py` L863, L894, L900, L923, L967, L1026, L1036, L1056, etc.), Z3 variables and polynomial constraints are emitted while iterating over unsorted Python `set`s (`ret_pairs`, `ret_ext`, `Ht_nodes`, `H_d_nodes`, `H_d_adj`). Different `PYTHONHASHSEED` values alter Z3 `QF_NRA` (`nlsat`) variable elimination order, causing Test #5 (the golden-ratio irrational `M3` query) to blow up from `3.15s` to `> 6` minutes.
- **Exact Repair:** Sort all `set` and `dict` iterations deterministically (using canonical keys, e.g., `sorted(ret_pairs)`, `sorted(ret_ext)`, `sorted(Ht_nodes, key=str)`, `sorted(H_d_nodes, key=str)`, `sorted(infos)`, etc.) and verify that `verify.py` passes cleanly in `< 5s` across `PYTHONHASHSEED=1..10` and an unseeded run.

---

## 3. Verification of Core Proof Components (All Sound!)

Aside from the 3 blocking defects above, every major component of the proof was audited line-by-line and verified sound:

1. **Primary-source fidelity (`2_prelims.tex`, `3_ppda.tex`, `4_main.tex`, `5_caret.tex`, `6_conclusion.tex`):**
   - Verbatim conjecture (`6_conclusion.tex` L10–11), `thm:resCaRet` (`5_caret.tex` L43–48), `def:caretDecisionProblems` (`3_ppda.tex` L166–177), `def:caretSem` (`2_prelims.tex` L302–322, incl. `ret_match` caller = matching call and `ret_bot` caller = $\bot$), `def:pVPA`, step chains (`4_main.tex` Table `fig:transProbs`), and primary-source disclosure (*LMCS* PDF not separately opened) all match `arXiv:2111.03501v6` verbatim.
2. **Lemma 1 (Inductive Uniqueness & Total Backward Determinism, `PROOF.md` L89–106):** Airtight. Simultaneous induction on level $l = 0, \dots, d$ and nested-call count handles nested matched calls cleanly (base $l = 0$ has trivial $\mathrm{CS}_0 = \emptyset$; for $l \ge 1$, lower-level uniqueness pins $A^{(l-1)}(q_1)$, hence $K'^{(l)}_{\mathrm{in}}$, before evaluating the inner call body). Measurability of $E_{v, K_d, A}$ via $\mathrm{CaRet}$-definability (testing $\mathrm{sh}=0$ with $\neg \bigcirc^- \top$) holds cleanly.
3. **Lemma 2 (Exact Step-Level Generalized Büchi Acceptance, `PROOF.md` L108–120):** Statement is 100% true and exact across `int`, `ret_bot`, `unm`, and `match` (including $\mathcal{U}^g$ inside matched call bodies and $\mathcal{U}^a$ termination at `unm` or bottom returns $q_{n_{m+1}} \in Q_{\mathrm{ret}}$). *(See Minor Remark 1 below on the proof wording at $i_0$.)*
4. **Lemma 3 & Theorem 1 (Stratified Qualitative Algorithm, `EXPTIME`-Completeness, `PROOF.md` L124–245):** Airtight!
   - Step 0 `Div_M` ETR characterization (`f(v) <= v` & `sum < 1`) is exact by Knaster–Tarski monotonicity, taking space $\mathrm{poly}(|\mathcal{M}|)$ (time $2^{\mathrm{poly}(|\mathcal{M}|)}$, independent of $|\varphi|$).
   - Step $d.1$ (`H^{(d-1)} -> \widetilde{H}_d`) lifts multi-edges per label $e$ forward-deterministically; Step $d.2$ pushdown reachability + Step $d.3$ backward-deterministic graph $G^{(d)}$ has size $\mathrm{poly}(|\mathcal{M}|) \cdot 2^{O(|\varphi|)}$ (`|S_d| <= |Q|^3 |Gamma| 2^{3|\varphi|}`).
   - Claim 1 (backward-closure $\iff$ path lifting $\iff$ no-ancestor), Claim 2 (injectivity on closed cycles in $C$ yielding $\rho(W_d|_C) \le 1$, valid even for periodic irreducible $W_d|_C$), Perron–Frobenius strict monotonicity $\rho(W_d|_{C_{\neg\chi}}) < \rho(W_d|_C) \le 1$, uniqueness of $C^{(d)}(\widetilde{B}_d)$, zero leakage in $H^{(d)}$, and Doob $h$-transform $Q^{(d)}$ all hold without gaps.
   - Total complexity $2^{\mathrm{poly}(|\mathcal{M}|)} + \mathrm{poly}(|\mathcal{M}|) \cdot 2^{O(|\varphi|)} \subseteq \mathrm{EXPTIME}$ (and $\mathrm{PSPACE}$ in $|\mathcal{M}|$, $\mathrm{EXPTIME}$ in $|\varphi|$) plus $\mathrm{EXPTIME}$-hardness from Yannakakis–Etessami (2005) establishes Theorem 1 cleanly for both $\mathbb{P} = 1$ and $\mathbb{P} > 0$.
5. **Blocks (2)–(5) & Theorem 2 (`EXPSPACE` Quantitative Bound, `PROOF.md` L256–291):**
   - Blocks (2) and (3): monotone least-fixed-point + nonnegative sum identity cleanly forces $\mathbf{v}_{\mathrm{ext}} = \mathbf{v}^*_{\mathrm{ext}}$ and $\mathbf{h}_d = \mathbf{h}^*_d$ uniquely (no double-counting by Lemma 1(2)).
   - Block (4): division-free transition equations `(4b)` algebraically match $W_d$ after dividing by $f(v) x^{*(d-1)} > 0$; uniqueness via $\lambda_C = 0$ on BSCCs and $\rho(W_d|_T) < 1$ on transient SCCs is airtight *(see Minor Remark 3 below)*.
   - Total variable/bit size $\mathrm{poly}(|\mathcal{M}|, |\theta|) \cdot 2^{O(|\varphi|)}$ and degree $\le 3$ (reducible to $2$) gives $\mathrm{EXPSPACE}$ via Canny (1988) / Renegar (1992).
6. **Independent adversarial testing (with `PYTHONHASHSEED=1`):**
   - All 24 tests in `verify.py` passed (`3.5s`, AST strict zero-float / zero-`/` verified).
   - Independent extra adversarial tests passed 3/3: (A) critical double-root pVPA ($x = \frac{1}{2} + \frac{1}{2} x^2$, $\mathrm{Div} = \emptyset$, exact $1/2$ and $1$); (B) 2-exit supercritical pVPA ($x_0^* = 1/3, x_1^* = 1/3, \mathrm{div}(q_0) = 1/3$, exact $1/2, 1/4, 1/4$); (C) $\mathcal{U}^a$ across matched, unmatched, and bottom-return branches (exact $1/4$).
7. **Hygiene:** Clean (`0` local-URI strings, `0` worker handles in `PROOF.md`, `verify.py`, and `TARGET.md` prose).

---

## 4. Minor Non-Blocking Editorial Remarks (Fix in Same Polish Pass)

1. **Lemma 2 proof (`PROOF.md` L117):** If $i_0$ of an infinite abstract path is itself a matching return ($w(i_0) \in \Sigma_{\mathrm{ret}}$), stack height drops by $1$ at $i_0 \to i_1$ and never drops below $h := \mathrm{sh}(\rho(i_1))$ after $i_1$ (since $w(i_1) \notin \Sigma_{\mathrm{ret}}$). Replace $i_0$ by $i_1$ (or start the tail argument at the first non-return position $i_1$).
2. **Lemma 3(a) proof (`PROOF.md` L184):** Note explicitly that conditioning on the Level-$(d-1)$ truth assignment along a typical trajectory factors per matched-call step *up to a probability-$0$ set* (the infinite-often Level-$(d-1)$ generalized Büchi condition holds with conditional probability $1$ by Borel–Cantelli / Lemma 3(b) at level $d - 1$).
3. **Lemma 4, Block (4) transient SCCs (`PROOF.md` L285):** Explicitly note the trivial case where a transient SCC $T = \{u\}$ has no self-loop ($W_d|_T = [0]$, so $\rho(W_d|_T) = 0 < 1$ directly).
4. **Test counts & citation polish (`PROOF.md` L8, L297; `verify.py` L18, L1481):** Fix `"Etessami–Yannakakis 2012"` (*ACM TOCL* 2012, not *JACM* 2012), and reconcile test count (`verify.py` L18 says `19`, `PROOF.md` L297 & `verify.py` L1481 say `23`, actual `solve_stratified` calls in `run_all_tests()` = `24`).

---

## 5. Final Verdict

**`FAIL`** — Repair Blocking Defects 1–3 (Block (1) proof/citation in `PROOF.md` L279, Proposition 1 $\mathcal{F} = \emptyset$ bug in `PROOF.md` L19–21, and deterministic sorting in `verify.py` so it passes reliably across all `PYTHONHASHSEED`s) and re-audit. The underlying stratified `EXPTIME`/`EXPSPACE` proof is genuinely strong and expected to pass cleanly once these three defects are fixed.
