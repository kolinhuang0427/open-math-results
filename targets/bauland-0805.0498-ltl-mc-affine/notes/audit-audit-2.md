# Blind Pro Gate 3 Adversarial Audit — `bauland-0805.0498-ltl-mc-affine` (Pass 2 — PASS)

- **Auditor:** `audit-2` (independent blind Pro audit)
- **Target:** [`targets/bauland-0805.0498-ltl-mc-affine/`](../)
- **Primary Source Audited Verbatim:** `tools/.arxiv_cache/eprint/0805.0498/ltl_modelchecking.tex` (`L90–490`, `L1750–1960` — Bauland, Mundhenk, Schneider, Schnoor, Schnoor, & Vollmer, `arXiv:0805.0498v1` / *ACM TOCL* **12**(2):13, 2011, `doi:10.1145/1877714.1877719`)
- **Files Audited:** [`TARGET.md`](../TARGET.md), [`PROOF.md`](../PROOF.md), [`verify.py`](../verify.py) (`682` lines in Pass 2), [`notes/indep_check_check-2.py`](indep_check_check-2.py), [`notes/watch-2-prior-art.md`](watch-2-prior-art.md), [`notes/novelty-gate2-watch-6.md`](novelty-gate2-watch-6.md)
- **Verdict:** **PASS (Pass 2 — `0` blocking defects remaining; Pass-1 `B1`, `B2`, and both §4 nits cleanly resolved and verified)**

---

## Pass-2 Verification Summary (PASS)

All Pass-1 blocking defects (`B1`, `B2`) and both §4 wording nits were independently verified fixed across `TARGET.md`, `PROOF.md`, and `verify.py`:

1. **B1 (`PROOF.md` `L115, L129, L135, L148` & `verify.py` `L568, L661–672`) — FIXED:**
   - Replaced $\max(1, k|W|)$ with **$\max(1, k)|W|$** throughout Lemma 2 (`L115, L129, L135`) and updated `L148` to $L = P + C \le (k + 1 + \max(1, k))|W| \le (2k + 2)|W| = O(|\varphi| \cdot |W|)$, holding across all $k \ge 0$ and $|W| \ge 1$.
   - Updated `verify.py` `L568` to `max(1, k) * W_cnt` and added explicit $k = 0$ directed-cycle regression tests on both $K = C_2$ (`c2_C == 2`) and $K = C_4$ (`c4_C == 4`) at `L661–672` (`43` cyclic Kripke structures total in Suite 3). *(Note: `notes/indep_check_check-2.py` `L504` was intentionally left untouched as `check-2`'s independent Pass-1 artifact and still exits `0`.)*
2. **B2 (`TARGET.md` `L19, L26–29`, `PROOF.md` `L5–24, L67, L102–106, L150`, `verify.py` `L139–147`) — FIXED:**
   - Cleanly upgraded the theorem and Steps 1–3 to **all five affine clones $\mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$** (equivalently $[B \cup \{0, 1\}] = \mathcal{L}$ in Post's lattice: $\mathcal{L}_2, \mathcal{L}_3, \mathcal{L}_1, \mathcal{L}_0, \mathcal{L}$) by routing Step 2 through $B' := B \cup \{0, 1\}$ (`[B'] = \mathcal{L} \supseteq \mathcal{L}_0`, single-occurrence $\mathrm{xor}_{B'}$ via Lemma 1) and composing with `Lemma \ref{lemma:const}` (`arXiv:0805.0498` `L353–367`, $\mathrm{MC}(\{\mathrm{F}\}, B') \le_m^{\log} \mathrm{MC}(\{\mathrm{F}\}, B)$).
   - Now genuinely settles **every** open cell in Table 1's $\mathcal{L}$-column (exact `NP`-completeness for $\{\mathrm{F}\}, \{\mathrm{G}\}, \{\mathrm{F},\mathrm{G}\}$ and `NP`-hardness for $\{\mathrm{F},\mathrm{X}\}, \{\mathrm{G},\mathrm{X}\}, \{\mathrm{F},\mathrm{G},\mathrm{X}\}$ across all five clones $\mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$).
   - `verify.py` Suite 1 (`L139–147`) now verifies `8` representative bases spanning all five clones $\mathcal{L}_0, \mathcal{L}, \mathcal{L}_1, \mathcal{L}_2, \mathcal{L}_3$.
3. **Both §4 nits (`PROOF.md` `L104`, `L148`) — FIXED:**
   - `L104` clarified to *"by at most a constant factor depending only on $B'$ (at most $5$ over $\{\oplus, 1\}$)"*.
   - `L148` clarified to *"nondeterministic polynomial time $\mathrm{poly}(|\varphi|, |K|)$ (specifically $O_B(|\varphi|^2 |W|)$ formula-evaluation steps given random-access transition and labeling tables of size $O(|W|^2 + |W||\mathrm{VAR}(\varphi)|)$)"*.
4. **Direct Pass-2 Verifier Execution & AST Purity — PASS:**
   - `.venv/bin/python -u targets/bauland-0805.0498-ltl-mc-affine/verify.py`: **`exit 0`** (`Suites 0–3 PASS`, `8` bases $\mathcal{L}_2..\mathcal{L}$, `23` 3SAT/MC cases, `43` cyclic Kripke structures incl. $k = 0$ on $C_2, C_4$).
   - Independent AST check on `verify.py` (`682` lines): **`floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]`** (pure stdlib `ast, collections, itertools, os, sys`).
5. **Required `RESULTS.md` Disclosures (for publication):**
   - Report the upgraded **full 5-clone scope $\mathcal{L}_2 \subseteq [B] \subseteq \mathcal{L}$** (superseding the earlier Pass-1 $\mathcal{L}_0 \subseteq [B] \subseteq \mathcal{L}$ note in `watch-2-prior-art.md`).
   - Disclose that the *ACM TOCL* **12**(2), Art. 13 (2011) VoR (`doi:10.1145/1877714.1877719`) is paywalled (`HTTP 403` / closed access, not bypassed), with openness confirmed via `arXiv:0805.0498v1` and 2025–2026 surveys (`arXiv:2512.17378v1`, `arXiv:2603.05055v1`), and note the clean complementary split with Settlement #111 [`targets/bauland-0805.0498-ltl-fx-pspace/`](../../bauland-0805.0498-ltl-fx-pspace/) (which upgrades `{F,X}, {G,X}, {F,G,X}` from `NP`-hard to exact `PSPACE`-complete and proves general `MC(T, B) ∈ PSPACE`).

---

## Pass-1 Detailed Audit Record (Historical; B1, B2 & §4 Nits Fixed in Pass 2)

---

## 1. Executive Summary

The core mathematical proof in [`PROOF.md`](../PROOF.md) — single-occurrence $\mathrm{xor}_B$ construction (`Lemma 1`), the logspace $\mathrm{3SAT} \le_m^{\log} \mathrm{MC}(\{\F\}, \{\oplus\})$ reduction via the eventuality commutator $E(X, Y) = \F X \oplus \F Y \oplus \F(X \oplus Y)$ and its balanced step-function tree (`Step 2`), the $\F$/$\G$ duality reduction (`Step 3`), and the compressed-lasso witness construction (`Step 4`) — is **mathematically sound and genuinely elegant**, and the prior-art / novelty checks (`notes/watch-2-prior-art.md`, `notes/novelty-gate2-watch-6.md`) confirm the problem remained genuinely open through Nov 2026.

However, blind adversarial auditing uncovered **two objective blocking defects**:
1. **B1 (Literal false inequality in Lemma 2 & `verify.py`, falsified at $k = 0$ on $K = C_2$):** `PROOF.md` `L115, L129, L135` claim period $1 \le C \le \max(1, k|W|)$ and `L148` claims $L = P + C \le (2k + 1)|W| + 1$. On the valid total Kripke structure $K = C_2$ ($W = \{0, 1\}$, $R = \{(0, 1), (1, 0)\}$) with $\varphi = x$ ($k = 0$ temporal subformulas), $\max(1, k|W|) = 1$, yet $K$ has no self-loop so every lasso has $C \ge 2$. Directly running `verify.py`'s `compress_lasso` on this instance crashes with `AssertionError: C_new=2 > 1` (`verify.py` `L563`; same bug in `indep_check_check-2.py` `L504`). The true bound is $1 \le C \le \max(1, k)|W|$ and $L = P + C \le (k + 1 + \max(1, k))|W| \le (2k + 2)|W|$.
2. **B2 (Clone-range contradiction between Theorem $\cL_0 \subseteq [B] \subseteq \cL$ and Table 1 `\cL`-column completeness claims):** In `arXiv:0805.0498` (`L349–367`), Table 1's $\cL$-column covers **all five** affine clones with $[B \cup \{0, 1\}] = \cL$, i.e., **$\cL_2 \subseteq [B] \subseteq \cL$** ($\cL_2 = [x\oplus y\oplus z]$, $\cL_3 = [x\oplus y\oplus z\oplus 1]$, $\cL_1 = [x\leftrightarrow y]$, $\cL_0 = [\oplus]$, $\cL = [\oplus, 1]$). `PROOF.md` `L5–8` and `TARGET.md` `L28–29` prove the result only for $\cL_0 \subseteq [B] \subseteq \cL$ (omitting $\cL_1, \cL_2, \cL_3$), yet `PROOF.md` `L10` and `TARGET.md` `L26, L29` claim to settle **every** open entry in Table 1's $\cL$-column and complete the full tractable-vs-intractable dichotomy. Routing Step 2 through $B' := B \cup \{0, 1\}$ and `Lemma \ref{lemma:const}` (exactly as Step 3 already does!) upgrades the entire proof cleanly to **all five affine clones $\cL_2 \subseteq [B] \subseteq \cL$** in ~3 lines.

---

## 2. Primary Source & Definition Verification (`arXiv:0805.0498`)

Audited verbatim in `tools/.arxiv_cache/eprint/0805.0498/ltl_modelchecking.tex`:
- **Model-checking definition (`L266–311`):** Finite total Kripke structure $K = (W, R, \eta)$, infinite path $p = (p_0, p_1, \dots)$, reflexive future $\F$ and globally $\G$ (`L292–293`), existential path question $\mathrm{MC}(T, B)$ (`L310–311`): *"Is there a path $p$ in $K$ such that $p_0 = a$ and $(K, p), 0 \vDash \varphi$?"* Matches `PROOF.md` `L5` verbatim.
- **Table 1 (`tab:overview`, `L159–183`) & Conclusions (`L112–115, L1906–1923`):** Under column `\cL`, exactly six cells are blank (open): $T \in \{\{\G\}, \{\F\}, \{\F,\G\}, \{\F,\X\}, \{\G,\X\}, \{\F,\G,\X\}\}$.
- **Constant-equivalence lemma (`Lemma \ref{lemma:const}`, `L353–367`):** $\mathrm{MC}(T, B \cup \{0, 1\}) \equiv_m^{\log} \mathrm{MC}(T, B)$ for every finite $B$ and every $T$. Hence column `\cL` covers all finite bases $B$ with $[B \cup \{0, 1\}] = \cL$, i.e., all five affine clones $\cL_2 \subseteq [B] \subseteq \cL$.

---

## 3. Blocking Defects (FAIL)

### B1. False Period & Length Bounds in Lemma 2 (`PROOF.md` `L115, L129, L135, L148` & `verify.py` `L563`)
- **Locations:**
  - `PROOF.md` `L115`: *"$1 \le C \le \max(1, k|W|)$"*
  - `PROOF.md` `L129`: *"if there is at most one distinct witness (so $q^*$ already covers it or $k=0$), take any shortest nontrivial cycle from $q^*$ back to $q^*$ in $W_\infty$, which has length $1 \le C \le |W_\infty| \le |W|$. In all cases, $1 \le C \le \max(1, k|W|)$."*
  - `PROOF.md` `L135`: *"period $1 \le C \le \max(1, k|W|)$"*
  - `PROOF.md` `L148`: *"total length $L = P + C \le (2k+1)|W| + 1$"*
  - `verify.py` `L563`: `assert 1 <= C_new <= max(1, k * W_cnt)` (and `indep_check_check-2.py` `L504`: `assert len(l_new) <= max(1, k * W_size)`).
- **Explicit Counterexample:**
  - Let $K = (W, R, \eta)$ be the directed 2-cycle $W = \{w_0, w_1\}$, $R = \{(w_0, w_1), (w_1, w_0)\}$ (total, zero self-loops), $\eta(w_0) = \{x\}$, $\eta(w_1) = \emptyset$, start state $a = w_0$, and $\varphi = x \in \mathcal{L}(\{\F, \G\}, B)$ ($k = 0$ temporal subformulas).
  - Clearly $\langle x, K, w_0 \rangle \in \mathrm{MC}(\{\F, \G\}, B)$ (witnessed by $(w_0, w_1)^\omega$).
  - At $k = 0, |W| = 2$, Lemma 2 claims a lasso with $1 \le C \le \max(1, 0 \cdot 2) = 1$, which is **impossible** because $K$ has no cycle of length $1$ (every lasso has $C \ge 2$). The deduction $|W| \le \max(1, k|W|)$ at `L129` fails for every $k = 0$ and $|W| \ge 2$.
  - Direct test against `verify.py`'s `compress_lasso(edges, labels, ["w0", "w1"], 0, ("var", "x"))` confirmed crash: `AssertionError: C_new=2 > 1`.
  - Similarly at `L148`, on $K = C_4$ ($W = \{0, 1, 2, 3\}$, directed 4-cycle) with $k = 0$ and $T = 3$, Lemma 2's construction yields $P = 3, C = 4 \implies P + C = 7 > 5 = (2(0) + 1)|W| + 1$.
- **Required Fix:**
  1. Replace $\max(1, k|W|)$ with **$\max(1, k)|W|$** (equivalently $\max(|W|, k|W|)$) in `PROOF.md` `L115`, `L129`, and `L135`.
  2. Replace $L = P + C \le (2k + 1)|W| + 1$ with **$L = P + C \le (k + 1 + \max(1, k))|W| \le (2k + 2)|W|$** in `PROOF.md` `L148`.
  3. Update `verify.py` `L563` to `max(1, k) * W_cnt` and add the $k = 0$, $K = C_2$ regression test to Suite 3 (and have `check-2` align `indep_check_check-2.py` `L504` if re-run).

### B2. Clone-Range Contradiction (`\cL_0 \subseteq [B] \subseteq \cL` vs. Full Table 1 `\cL`-Column `\cL_2 \subseteq [B] \subseteq \cL`)
- **Locations:** `PROOF.md` `L5–10`, `TARGET.md` `L26–29`.
- **Defect:** `PROOF.md` `L5–8` and `TARGET.md` `L28–29` state the theorem only for $\cL_0 \subseteq [B] \subseteq \cL$ (2 of the 5 affine clones: $\cL_0$ and $\cL$), omitting $\cL_1 = [x \leftrightarrow y]$, $\cL_2 = [x \oplus y \oplus z]$, and $\cL_3 = [x \oplus y \oplus z \oplus 1]$. Yet `PROOF.md` `L10` claims *"every open entry in the $\cL$-column of Table 1 is intractable ($\mathrm{NP}$-hard), completing the separation of all LTL fragments $\mathrm{MC}(T, B)$ into tractable and intractable cases"* (and similarly `TARGET.md` `L26, L29`), whereas Table 1's $\cL$-column in `arXiv:0805.0498` (`L349–367`) represents all five clones with $[B \cup \{0, 1\}] = \cL$, namely $\cL_2 \subseteq [B] \subseteq \cL$.
- **Required Fix (Strongly Recommended 3-Line Upgrade):**
  - Upgrade the Theorem in `PROOF.md` (`L5–8`, `L14–25`, `L67`, `L102–106`, `L150`) and `TARGET.md` (`L26–29`) to **all five affine clones $\cL_2 \subseteq [B] \subseteq \cL$** (equivalently $[B \cup \{0, 1\}] = \cL$):
    - Given any finite $B$ with $\cL_2 \subseteq [B] \subseteq \cL$, let $B' := B \cup \{0, 1\}$. Then $B'$ is finite and $[B'] = \cL \supseteq \cL_0$ (indeed $0 \in B'$ directly serves as $\mathbf{0}_{B'}$ in Lemma 1!).
    - Applying Lemma 1 + Step 2 to $B'$ gives $\mathrm{3SAT} \le_m^{\log} \mathrm{MC}(\{\F\}, \{\oplus\}) \le_m^{\log} \mathrm{MC}(\{\F\}, B')$, and `Lemma \ref{lemma:const}` (`arXiv:0805.0498` `L353–367`) gives $\mathrm{MC}(\{\F\}, B') \le_m^{\log} \mathrm{MC}(\{\F\}, B)$ (identical to Step 3 item 2!).
    - Add representative $\cL_1 = \{\leftrightarrow\}$, $\cL_2 = \{x \oplus y \oplus z\}$, and $\cL_3 = \{x \oplus y \oplus z \oplus 1\}$ bases (via $B' = B \cup \{0, 1\}$ + `lemma:const`) to `verify.py` Suite 1.
  - *(Alternative if keeping $\cL_0 \subseteq [B] \subseteq \cL$: explicitly narrow `PROOF.md` `L10` and `TARGET.md` `L26, L29` so they do not claim to complete the full $\cL$-column / all LTL fragments, explicitly disclosing $\cL_1, \cL_2, \cL_3$ as outside scope.)*

---

## 4. Non-Blocking Nits (Clean Up in Pass 2)

1. **`PROOF.md` `L104` constant factor `5`:** States *"replacing $\oplus$ by $\mathrm{xor}_{B'}$ and each $\F\alpha$ by $1 \oplus \G(1 \oplus \alpha)$ without duplicating $\alpha$) enlarges the $\oplus$-expanded formula by at most a constant factor $5$"*. Over $\{\oplus, 1\}$ the factor is $\le 5$, whereas over an arbitrary finite base $B'$ the factor is a constant depending on $B'$ (at most $O_{B'}(1)$ per gate, specifically $\le 2|\mathrm{xor}_{B'}| + 1$ per $\F$). Clarify phrasing to *"by a constant factor depending only on $B'$ (factor $\le 5$ over $\{\oplus, 1\}$)"*.
2. **`PROOF.md` `L148` NP runtime accounting:** States *"runs in nondeterministic polynomial time $O(|\varphi|^2 |W|)$"*. Strictly, checking $L$ transitions in $R$ and evaluating atomic propositions against $\eta$ also depends on the encoding size of $K$ (giving $O_B(|\varphi|^2 |W|)$ evaluation steps with random-access tables of size $|W|^2 + |W||\mathrm{VAR}(\varphi)|$, and $\mathrm{poly}(|\varphi|, |K|)$ overall). Clarify to avoid overclaiming sublinear-in-$|R|$ runtime.

---

## 5. Verification of All Sound Proof Components & Scripts

### 5.1 Proof Audit (All Other Steps PASS)
- **Step 1 (`Lemma 1`, `L18–24`):** Completely sound. Every $g \in B \subseteq \cL$ is affine $c_0 \oplus \bigoplus_{j \in S} x_j$; since $[B] \not\subseteq \cN$, some $g \in B$ has $|S| \ge 2$. Substituting $\mathbf{0}_B(u)$ in all positions except $j_1, j_2 \in S$ yields single-occurrence $h_2(x, y) \equiv c_0 \oplus x \oplus y$, and if $c_0 = 1$, $h_1(z) \equiv 1 \oplus z$ gives single-occurrence $h_1(h_2(x, y)) \equiv x \oplus y$.
- **Step 2 ($\mathrm{3SAT} \le_m^{\log} \mathrm{MC}(\{\F\}, \{\oplus\})$, `L28–97`):** Completely sound across all $m \ge 1, n \ge 1$ (including $m = 1$, non-powers of 2, repeated/complementary literals in a clause). Verified:
  - $K(\psi)$ has $4m + 3n + 1$ states, $6m + 4n + 1$ transitions, total relation $R$, exact bijection between infinite paths from $s_0$ and $((r_1, \dots, r_m), \alpha)$.
  - **Claim 1:** $(S_p, t) \models E(X, Y) \implies (S_p, t) \models \F X \land \F Y$ is airtight.
  - **Claim 2:** $(S_p, t) \models \Psi_j \iff (b_j = 1 \land t \le 2j - 1)$ holds for all $t \ge 0$ since $2j - 1 < 2m + 2i - 1 = t^*$.
  - **Soundness & Completeness:** Exact commutator step-function identity $E(\mathbf{1}_{[0, A]}, \mathbf{1}_{[0, B]}) = \mathbf{1}_{[0, A]}$ for $0 \le A < B$ makes balanced $\mathrm{Tree}_E$ evaluate to $\mathbf{1}_{[0, 1]}$ at root on satisfying paths; Claim 1 structural induction gives soundness.
  - **Logspace & quadratic formula size:** Balanced binary tree depth $d = \lceil \log_2 m \rceil$ with 4-way branching gives $|\Phi_\psi| = O(m^2)$ leaves and $2d = O(\log m)$ stack bits for deterministic logspace streaming.
- **Step 3 ($\{\G\}, \{\F,\G\}, \{\F,\X\}, \{\G,\X\}, \{\F,\G,\X\}$, `L100–106`):** Completely sound via $\F \alpha \equiv 1 \oplus \G(1 \oplus \alpha)$ without duplicating $\alpha$, composed with `Lemma \ref{lemma:const}`.
- **Step 4 (`Lemma 2` & $\mathrm{NP}$ upper bound, `L110–149`):** Aside from B1's $k = 0$ formula error ($\max(1, k|W|)$ vs $\max(1, k)|W|$), the mathematical compression argument is completely sound: monotonicity of $\F/\G$ bounds block count $r \le k$; strong connectivity of $(W_\infty, R|_{W_\infty})$ yields valid loop $L$ of length $1 \le C \le \max(1, k)|W|$ (for $d \ge 2$ distinct witnesses, $C \le d(|W_\infty| - 1) \le k|W|$; for $d \le 1$, $1 \le C \le |W_\infty| \le |W|$); cycle deletion yields $P \le (r + 1)|W| \le (k + 1)|W|$; backward block induction with inner subformula-height induction preserves $v(t)$ with zero circularity, including the $t_r = T$ empty-$B'_r$ and $P = 0$ boundary cases.

### 5.2 Direct Verifier Execution & AST Purity
- `.venv/bin/python -u targets/bauland-0805.0498-ltl-mc-affine/verify.py`: `exit 0` (`Suites 0–3 PASS`, `664` lines; AST pure: `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]`; pure stdlib `ast, collections, itertools, os, sys`). *Note: Suite 3 did not test $k = 0$, missing B1.*
- `.venv/bin/python -u targets/bauland-0805.0498-ltl-mc-affine/notes/indep_check_check-2.py`: `exit 0` (`[1/3]–[3/3] ALL INDEPENDENT CHECKS PASSED`, `529` lines; AST pure: `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]`; pure stdlib `collections, itertools`). *Same missing $k = 0$ coverage at `L504`.*

### 5.3 Prior-Art & Novelty Reports
- [`notes/watch-2-prior-art.md`](watch-2-prior-art.md) and [`notes/novelty-gate2-watch-6.md`](novelty-gate2-watch-6.md) confirm **GENUINELY OPEN** across 2008–Nov 2026 (including *ACM TOCL* 2011 citations in OpenCitations `12`, OpenAlex `29`, Semantic Scholar `40`, and explicit open-problem listings in `arXiv:2512.17378v1` `L125–127` and `arXiv:2603.05055v1` `L2241, L2316–2320`).
- **Required `RESULTS.md` disclosures (once Pass 2 passes):** (1) paywalled *ACM TOCL* 2011 VoR (`doi:10.1145/1877714.1877719`, closed access / `HTTP 403`) was not bypassed, with openness confirmed via `arXiv:0805.0498v1` and 2025–2026 surveys; (2) complementary split with `targets/bauland-0805.0498-ltl-fx-pspace/` (which establishes exact `PSPACE`-completeness of `{F,X}, {G,X}, {F,G,X}` and `MC(T, B) ∈ PSPACE`).
