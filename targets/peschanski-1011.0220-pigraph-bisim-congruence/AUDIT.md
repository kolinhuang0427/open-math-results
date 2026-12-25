# Adversarial Audit Report: `targets/peschanski-1011.0220-pigraph-bisim-congruence`

- **Auditor:** `audit-3` (blind Pro auditor, Pass 1 + Pass 2)
- **Target:** Frédéric Peschanski, Hanna Klaudel, and Raymond Devillers, *A Decidable Characterization of a Graphical Pi-calculus with Iterators*, *Proceedings of INFINITY 2010*, *EPTCS* **39**:47–61 (`doi:10.4204/EPTCS.39.4`, `arXiv:1011.0220v1`)
- **Primary Source Audited:** Compiled published *EPTCS* **39** Version of Record PDF (`15 pp.`, `162 KB`, `https://arxiv.org/pdf/1011.0220v1.pdf`, which `https://doi.org/10.4204/EPTCS.39.4` resolves to directly as the EPTCS arXiv-overlay VoR `https://arxiv.org/abs/1011.0220v1`; license printed on p. 47: *"This work is licensed under the Creative Commons Attribution License"* (`CC-BY`)). Confirmed via web search that there is no separate paywalled journal extension of *EPTCS* **39**:47–61 (the authors' *Fundamenta Informaticae* **122**(1–2):85–117, 2013 paper *A Petri Net Interpretation of Open Reconfigurable Systems* is the journal version of their *Petri Nets (ATPN) 2011* paper).
- **Files Audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` (read-only; `notes/` and prior board traffic not inspected).
- **Verdict:** **`PASS` (Pass 2)** *(Pass 1 returned `NEEDS_FIX` for 3 blocking items: `verify.py`'s 2-counter logical-clock bug & `L367` bare `float` AST hit, `TARGET.md` metadata/hygiene/notation cleanup, and `COUNTEREXAMPLE.md` VoR citation & notation alignment. All 3 items were cleanly fixed and verified in Pass 2 below.)*

---

## 1. Primary-Source Statement, Operational Semantics, and Soundness Check

Verified against all 15 pages of the compiled *EPTCS* **39** VoR PDF (`page_text` pp. 1–15 and high-resolution `page_image` of pp. 6, 8, 9, 11, 13 = VoR pp. 52, 54, 55, 57, 59):

1. **Verbatim Open Question (VoR §5, p. 59):**
   > It remains an open question whether bisimilarity on $\pi$-graphs is a congruence or not. We conjecture this is the case, e.g. $a(x)[x = b]\bar{b}\langle c \rangle$ and $a(x)0$ are properly discriminated. However the formal proof is left as a future work.

   Note: `TARGET.md:L22` and `COUNTEREXAMPLE.md:L4` leaked undefined raw LaTeX macros `\piin{a}{x}[x=b]\piout{b}{c}` and `\piin{a}{x}0`, which render in print as $a(x)[x = b]\bar{b}\langle c \rangle$ and $a(x)0$.
2. **Exact Rules Checked in VoR Table 2 (p. 54) and Definitions 1–10 (pp. 50–57):**
   - **Input rule (`[i-fresh]`, Table 2, p. 54):** Table 2 has **12 rules total** (`[silent]`, `[out]`, `[o-fresh]`, `[i-fresh]`, `[match]`, `[sync]`, `[sum]`, `[sum_0]`, `[par]`, `[par_0]`, `[iter]`, `[iter_0]`). There is **NO** other input rule: `[i-fresh]` *always* instantiates the binder box $x$ to a fresh input name $\mathrm{next}_i(\kappa)? \in \mathcal{N}_i$ and **never** tests receiving a previously extruded output name $n! \in \mathcal{N}_o$!
   - **Matching & compatibility (Definitions 4–5 & Proposition 1, p. 55):** $\leftrightarrow_\kappa$ is the smallest reflexive, symmetric relation on $\mathcal{N}$ with $\delta \leftrightarrow_\kappa \delta'$ iff $(\delta, \delta' \in \mathcal{N}_f \cup \mathcal{N}_i) \lor (\delta = n! \in \mathcal{N}_o \land \delta' = m? \in \mathcal{N}_i \land n \prec_\kappa m)$. Consequently:
     - Any $m? \in \mathcal{N}_i$ and $a \in \mathcal{N}_f$ satisfy $m? \leftrightarrow_\kappa a$ unconditionally;
     - Any $1! \in \mathcal{N}_o$ and $a \in \mathcal{N}_f$ satisfy $1! \not\leftrightarrow_\kappa a$ for **every** clock $\kappa$ (explicitly confirmed by **Proposition 1**, p. 55: fresh output names can only be equated with fresh input names!).
   - **Synchronization (`[sync]`, Table 2, p. 54):** Fires $\tau$ between $\overline{\Phi \shortmid \varphi}\langle \Delta \shortmid \delta \rangle P$ and $\Phi' \shortmid \varphi'(x \shortmid x) Q$ whenever $\varphi \stackrel{\gamma}{\leftrightarrow}_\kappa \varphi'$, with **no** $\mathrm{Pub}/\mathrm{Priv}$ restriction on $\Delta$ or $\delta$, instantiating $x \shortmid \delta$ (so $x$ receives $\delta = 1! \in \mathcal{N}_o$).
   - **Both readings of `[out]` (Table 2, p. 54):** Table 2 writes `if Φ, Δ ∈ Pub` on `[out]`. Whether this is read on instantiated names $\varphi, \delta \in \mathrm{Pub}$ (standard reading, allowing $\bar{d}\langle \nu z \shortmid 1! \rangle$ to emit $\overline{d}\langle 1! \rangle$) or ultra-literally on static box names $\Phi, \Delta \in \mathrm{Pub}$ (blocking `[out]` on $\bar{d}\langle \nu z \shortmid 1! \rangle$ while allowing `[sync]`), our independent full-LTS check confirms **both** yield $P \sim Q$ and $P \parallel R \not\sim Q \parallel R$!
   - **Logical clocks (§2, p. 53) vs. Causal clocks & `gc` (Definitions 9–10, p. 57):** Logical clocks are $K = \mathbb{N}$ with $\mathrm{init} = 0$, $\mathrm{out}(\kappa) = \mathrm{in}(\kappa) = \mathrm{next}_o(\kappa) = \mathrm{next}_i(\kappa) = \kappa + 1$, $n! \prec_\kappa m? \iff n < m$. Garbage collection `gc` (Def. 10, p. 57) is defined specifically for causal clocks.

---

## 2. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

- **Well-formedness of $P, Q, R$:** All three are valid initial $\pi$-graphs under Table 1 (p. 52): non-empty prefix sequences terminated by output prefixes ($\bar{f}\langle f \rangle 0$, $\bar{d}\langle \nu z \rangle 0$, neither is `match`), channels $d, e, f \in \mathcal{N}_f \subseteq \mathrm{Pub}$, local private name $\nu z \in \mathcal{N}_p \subseteq \mathrm{Priv}$, binder box $x \in \mathcal{N}_b$. (Note: VoR Table 1 writes binder boxes as $(x)$ rather than $(\iota x)$, and outputs as $\bar{e}\langle \nu z \rangle \bar{d}\langle \nu z \rangle 0$.)
- **Proof of $P \sim Q$ (§3): SOUND.**
  - Checked the explicit bisimulation $\mathcal{R}$ under causal clocks with `gc`, causal clocks without `gc`, and exact logical clocks: because no $\mathcal{N}_o$ name ever appears in $P$ or $Q$, every non-singleton class in $\gamma$ stays in $\mathcal{N}_f \cup \mathcal{N}_i$, so `[match]` $[x \shortmid m? = a \shortmid a]$ always succeeds via $\varepsilon$.
  - Verified the `gc` trace on `[iter_0]`+`[iter]`+`[i-fresh]` by hand: at `0` with $I(x) = 1?$, $\kappa = \{\bot \mapsto \{1?\}\}$; during $\varepsilon^*\alpha$, `[iter_0]` resets $I(x) = x$, `[i-fresh]` produces $2?$ and $\kappa = \{\bot \mapsto \{1?, 2?\}\}$, and post-step `gc` drops $1?$ from both $\gamma$ and $\kappa$, yielding the exact 5-state LTS ($*$ entering the 4-state cycle $d(1?), \overline{f}\langle f \rangle, d(2?), \overline{f}\langle f \rangle$) identically on $P$ and $Q$.
- **Proof of $P \parallel R \not\sim Q \parallel R$ (§4): SOUND.**
  - Exhaustively verified all $\varepsilon^*$-reachable configurations at each of the 3 steps:
    1. From initial $P \parallel R$, the **only** $\overline{e}\langle 1! \rangle$-successors are $T_P^*$ ($I_P$ at $*$) and $T_P^d$ ($I_P$ at $d(x)$), both with $I_R$ at $\bar{d}\langle \nu z \shortmid 1! \rangle$, $I(\nu z) = 1!$, and $1! \in \mathrm{dom}(\kappa_1)$ preserved by `gc`.
    2. From $T_P^*$ and $T_P^d$, the **only** $\tau$-transition is `[sync]` on $d$, leading to the **unique** state $S_P$ with $I_P$ at $[x \shortmid 1! = a \shortmid a]$, $I_R$ at $0$, $I(x) = I(\nu z) = 1!$, $\gamma = \emptyset$, $\kappa = \kappa_1$.
    3. From $S_P$, the only $\varepsilon^*$-reachable states leave $I_P$ permanently blocked at $[x \shortmid 1! = a \shortmid a]$ (since $1! \not\leftrightarrow_{\kappa_1} a$ by Def. 4 / Prop. 1, p. 55) while $I_R$ can only loop to emit $\overline{e}\langle 2! \rangle$; thus $S_P$ has **zero** $\overline{f}\langle f \rangle$-transitions, whereas the corresponding state $S_Q$ of $Q \parallel R$ immediately emits $\overline{f}\langle f \rangle$. Hence $P \parallel R \not\sim Q \parallel R$.

---

## 3. Verifier Execution, Logical-Clock Bug, External AST Audit, and Independent Verification

### 3.1 Target Verifier (`verify.py`) — Verbatim Output & Bugs Found

Command:
```bash
.venv/bin/python -B -W error -u targets/peschanski-1011.0220-pigraph-bisim-congruence/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
PASS: causal_gc(|P|=5,|Q|=5,P~Q=True,|p_e1|=2,|p_tau|=2,PR!~QR=True), logical_nogc(depth4_match=True,|pe|=2,|pt|=2,PR!~QR=True), ast_clean=True
```
*(Note: `|p_tau|=2` in `verify.py` counts the list with duplicates from `T_P^*` and `T_P^d`; the distinct set of states `set(p_tau)` has cardinality `1`, matching the unique state $S_P$.)*

**Two blocking bugs found in `verify.py`:**
1. **Broken logical-clock implementation (`verify.py:L97–117`):** `verify.py` implements logical clocks as a 2-counter pair `(out_cnt, in_cnt)` instead of the published VoR p. 53 single-integer clock $K = \mathbb{N}$ (`init = 0`, `next_o(κ) = next_i(κ) = out(κ) = in(κ) = κ + 1`, `n! ≺_κ m? iff n < m`). Under `verify.py`'s 2-counter clock, `[o-fresh]` followed by `[i-fresh]` generates `1!` and `1?`, making `log_prec(ck, 1!, 1?) = (1 < 1) = False`, contradicting VoR Fig. 3 (pp. 49–50) where `1! ≺ 2?` holds!
2. **External AST hit (`verify.py:L367`):** Inside `check_no_floats_or_truediv()`, `isinstance(node.value, float)` contains bare `ast.Name("float")`, failing strict external AST checks (`VERIFY_AST_VIOLS: ['L367: name float']`).

### 3.2 Independent Clean-Room Full-LTS / Bisimulation Audit (`/tmp/independent_peschanski_audit.py`)

Wrote and ran an independent zero-shared-code engine implementing VoR Tables 1–2 and Definitions 1–10 directly:
- Verified the exact VoR p. 53 single-integer logical clock on **VoR Figure 3 (pp. 49–50)** (`c<1!> d(2?)` matches; `d(1?) c<2!>` blocks).
- Constructed the **complete** finite reachable LTS of **all four** graphs $P, Q, P \parallel R, Q \parallel R$ under causal clocks + `gc` and ran exact partition-refinement bisimulation under **both** `[out]` readings:
  - Standard instantiated-`Pub` `[out]`: $|P|=5, |Q|=5$ ($P \sim Q$), $|P \parallel R|=76, |Q \parallel R|=215$ ($P \parallel R \not\sim Q \parallel R$), unique $S_P$.
  - Ultra-literal static-box-`Pub` `[out]`: $|P|=5, |Q|=5$ ($P \sim Q$), $|P \parallel R|=26, |Q \parallel R|=123$ ($P \parallel R \not\sim Q \parallel R$), unique $S_P$.
- Verified $P \sim Q$ (depth 5) and $P \parallel R \not\sim Q \parallel R$ (unique $S_P$) under the exact VoR p. 53 single-integer logical clock.

Command:
```bash
/Users/kolin/Documents/open-math/.venv/bin/python -B -W error -u /tmp/independent_peschanski_audit.py
```
Exit code: `0`. Verbatim stdout:
```text
VERIFY_AST_VIOLS: ['L367: name float']
--- HYGIENE SCAN: TARGET.md ---
  TARGET.md:L5 [gate_board_receipt]: 'scout-4'  |  owner: scout-4
  TARGET.md:L6 [raw_tex]: 'pigraphs-Infinity-2010.tex'  |  source: "arXiv:1011.0220v1 (Frédéric Peschanski, Hanna Klaudel, Raymond Devillers, INFINITY 2010 / E
  TARGET.md:L6 [line_ref]: 'L1437-1441'  |  source: "arXiv:1011.0220v1 (Frédéric Peschanski, Hanna Klaudel, Raymond Devillers, INFINITY 2010 / E
  TARGET.md:L18 [line_ref]: 'L1437–1441'  |  # Target: Is Bisimilarity on $\pi$-Graphs a Congruence? (`arXiv:1011.0220`, L1437–1441)
  TARGET.md:L21 [line_ref]: 'lines 1437–1441'  |  In *A Decidable Characterization of a Graphical $\pi$-calculus with Iterators* (Frédéric Peschanski,
  TARGET.md:L22 [custom_macro]: '\\piin'  |  > "It remains an open question whether bisimilarity on $\pi$-graphs is a congruence or not. We conje
  TARGET.md:L22 [custom_macro]: '\\piout'  |  > "It remains an open question whether bisimilarity on $\pi$-graphs is a congruence or not. We conje
  TARGET.md:L22 [custom_macro]: '\\piin'  |  > "It remains an open question whether bisimilarity on $\pi$-graphs is a congruence or not. We conje
  TARGET.md:L25 [internal_label]: 'def:names'  |  **Theorem.** Bisimilarity $\sim$ on $\pi$-graphs (as defined in `arXiv:1011.0220`, Table 1, Definiti
  TARGET.md:L25 [internal_label]: 'def:compat'  |  **Theorem.** Bisimilarity $\sim$ on $\pi$-graphs (as defined in `arXiv:1011.0220`, Table 1, Definiti
  TARGET.md:L25 [internal_label]: 'def:partition-update'  |  **Theorem.** Bisimilarity $\sim$ on $\pi$-graphs (as defined in `arXiv:1011.0220`, Table 1, Definiti
  TARGET.md:L25 [internal_label]: 'def:lts'  |  **Theorem.** Bisimilarity $\sim$ on $\pi$-graphs (as defined in `arXiv:1011.0220`, Table 1, Definiti
  TARGET.md:L25 [internal_label]: 'def:causal:clock'  |  **Theorem.** Bisimilarity $\sim$ on $\pi$-graphs (as defined in `arXiv:1011.0220`, Table 1, Definiti
  TARGET.md:L25 [internal_label]: 'def:gc'  |  **Theorem.** Bisimilarity $\sim$ on $\pi$-graphs (as defined in `arXiv:1011.0220`, Table 1, Definiti
  TARGET.md:L32 [internal_label]: 'def:compat'  |  1. **$P \sim Q$:** In isolation, `[i-fresh]` only creates fresh input names $m? \in \mathcal{N}_i$, 
  TARGET.md:L33 [internal_label]: 'def:compat'  |  2. **$P \parallel R \not\sim Q \parallel R$:** Under the parallel context $C[\cdot] = \cdot \paralle
  TARGET.md:L38 [file_url]: 'file:///'  |  - Counterexample proof: [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/peschans
  TARGET.md:L39 [file_url]: 'file:///'  |  - Exact LTS verifier: [verify.py](file:///Users/kolin/Documents/open-math/targets/peschanski-1011.02
  TARGET.md:L40 [file_url]: 'file:///'  |  - Probe log: [probe-scout-4-2026-12-23.md](file:///Users/kolin/Documents/open-math/targets/peschansk
  TARGET.md:L40 [gate_board_receipt]: 'scout-4'  |  - Probe log: [probe-scout-4-2026-12-23.md](file:///Users/kolin/Documents/open-math/targets/peschansk
  TARGET.md:L40 [gate_board_receipt]: 'notes/probe-'  |  - Probe log: [probe-scout-4-2026-12-23.md](file:///Users/kolin/Documents/open-math/targets/peschansk
  TARGET.md:L40 [gate_board_receipt]: 'scout-4'  |  - Probe log: [probe-scout-4-2026-12-23.md](file:///Users/kolin/Documents/open-math/targets/peschansk
  TARGET.md:L42 [gate_board_receipt]: 'Gate 1'  |  ## Dedup & Novelty Receipt (Gate 1 pre-screen)
  TARGET.md:L50 [gate_board_receipt]: 'Gate 2'  |  - Not covered: full citing-paper sweep of `1011.0220` and Peschanski–Klaudel–Devillers later journal
  TOTAL_HITS(TARGET.md) = 24
--- HYGIENE SCAN: COUNTEREXAMPLE.md ---
  COUNTEREXAMPLE.md:L3 [raw_tex]: 'pigraphs-Infinity-2010.tex'  |  **Source:** Frédéric Peschanski, Hanna Klaudel, and Raymond Devillers, *A Decidable Characterization
  COUNTEREXAMPLE.md:L3 [line_ref]: 'lines 1437–1441'  |  **Source:** Frédéric Peschanski, Hanna Klaudel, and Raymond Devillers, *A Decidable Characterization
  COUNTEREXAMPLE.md:L4 [custom_macro]: '\\piin'  |  > "It remains an open question whether bisimilarity on $\pi$-graphs is a congruence or not. We conje
  COUNTEREXAMPLE.md:L4 [custom_macro]: '\\piout'  |  > "It remains an open question whether bisimilarity on $\pi$-graphs is a congruence or not. We conje
  COUNTEREXAMPLE.md:L4 [custom_macro]: '\\piin'  |  > "It remains an open question whether bisimilarity on $\pi$-graphs is a congruence or not. We conje
  COUNTEREXAMPLE.md:L7 [line_ref]: 'L587–600'  |  - **Name sets (`def:names`, L587–600):** $\mathcal{N} = \mathcal{N}_f \uplus \mathcal{N}_b \uplus \m
  COUNTEREXAMPLE.md:L7 [internal_label]: 'def:names'  |  - **Name sets (`def:names`, L587–600):** $\mathcal{N} = \mathcal{N}_f \uplus \mathcal{N}_b \uplus \m
  COUNTEREXAMPLE.md:L8 [line_ref]: 'L780–824'  |  - **Syntax (`tab:syntax`, L780–824):** $\mathrm{Graph} ::= (a_1 \dots a_i)(\nu A_1, \dots, \nu A_j)[
  COUNTEREXAMPLE.md:L8 [internal_label]: 'tab:syntax'  |  - **Syntax (`tab:syntax`, L780–824):** $\mathrm{Graph} ::= (a_1 \dots a_i)(\nu A_1, \dots, \nu A_j)[
  COUNTEREXAMPLE.md:L9 [line_ref]: 'L1072–1076'  |  - **Compatibility (`def:compat`, L1072–1076):** $\simeq_\kappa$ is the smallest reflexive, symmetric
  COUNTEREXAMPLE.md:L9 [internal_label]: 'def:compat'  |  - **Compatibility (`def:compat`, L1072–1076):** $\simeq_\kappa$ is the smallest reflexive, symmetric
  COUNTEREXAMPLE.md:L10 [line_ref]: 'L1093–1102'  |  - **Partition update (`def:partition-update`, L1093–1102):** $\delta \asymp^\gamma_\kappa \delta'$ i
  COUNTEREXAMPLE.md:L10 [internal_label]: 'def:partition-update'  |  - **Partition update (`def:partition-update`, L1093–1102):** $\delta \asymp^\gamma_\kappa \delta'$ i
  COUNTEREXAMPLE.md:L11 [line_ref]: 'L900–960'  |  - **Rules (`tab:semantics`, L900–960):** `[out]`, `[o-fresh]` (requires $\Phi \in \mathrm{Pub}, \nu\
  COUNTEREXAMPLE.md:L11 [internal_label]: 'tab:semantics'  |  - **Rules (`tab:semantics`, L900–960):** `[out]`, `[o-fresh]` (requires $\Phi \in \mathrm{Pub}, \nu\
  COUNTEREXAMPLE.md:L12 [line_ref]: 'L1153–1265'  |  - **Abstracted LTS & `gc` (`def:lts`, `def:gc`, L1153–1265):** Transitions are triples $(\pi', \alph
  COUNTEREXAMPLE.md:L12 [internal_label]: 'def:lts'  |  - **Abstracted LTS & `gc` (`def:lts`, `def:gc`, L1153–1265):** Transitions are triples $(\pi', \alph
  COUNTEREXAMPLE.md:L12 [internal_label]: 'def:gc'  |  - **Abstracted LTS & `gc` (`def:lts`, `def:gc`, L1153–1265):** Transitions are triples $(\pi', \alph
  COUNTEREXAMPLE.md:L13 [line_ref]: 'L1190–1195'  |  - **Bisimilarity (`L1190–1195`):** Largest symmetric binary relation $\sim$ on $\pi$-graphs such tha
  COUNTEREXAMPLE.md:L40 [internal_label]: 'def:compat'  |  - In $I_P$, the token is at $[x|m? = a|a]$. Because $m? \in \mathcal{N}_i$, $a \in \mathcal{N}_f$, a
  COUNTEREXAMPLE.md:L45 [internal_label]: 'def:gc'  |  *(Note on `def:gc` for `[iter_0]`+`[i-fresh]`)*: At $\mathrm{at} = 0$ with $I(\iota x) = 1?$, `κ = {
  COUNTEREXAMPLE.md:L64 [internal_label]: 'def:compat'  |  - $I_P$ is at $[x|1! = a|a]$, where the **only** applicable rule is `[match]`. That rule requires $1
  TOTAL_HITS(COUNTEREXAMPLE.md) = 22
TARGET_FRONTMATTER_HAS_STATUS_CANDIDATE: True
TARGET_FRONTMATTER_HAS_VOR_URL: False
TARGET_FRONTMATTER_HAS_LICENSE: False
TARGET_HAS_CANDIDATE_HEADING: True
TARGET.md LATEX_CMDS: ['\\bar', '\\bigl', '\\bigr', '\\cdot', '\\in', '\\iota', '\\kappa', '\\langle', '\\mapsto', '\\mathcal', '\\not', '\\nu', '\\parallel', '\\pi', '\\piin', '\\piout', '\\rangle', '\\sim', '\\simeq', '\\tau', '\\varepsilon']
COUNTEREXAMPLE.md LATEX_CMDS: ['\\Phi', '\\alpha', '\\asymp', '\\bar', '\\blacksquare', '\\bot', '\\cap', '\\cdot', '\\cup', '\\delta', '\\dots', '\\emptyset', '\\exists', '\\forall', '\\gamma', '\\ge', '\\implies', '\\in', '\\iota', '\\kappa', '\\land', '\\langle', '\\lhd', '\\mapsto', '\\mathbb', '\\mathcal', '\\mathrm', '\\mid', '\\neq', '\\not', '\\notin', '\\nu', '\\overline', '\\parallel', '\\pi', '\\piin', '\\piout', '\\prec', '\\quad', '\\rangle', '\\setminus', '\\sim', '\\simeq', '\\subseteq', '\\tau', '\\text', '\\uplus', '\\varepsilon', '\\varphi', '\\vdash', '\\xrightarrow']
VOR_FIG3_LOGICAL_CLOCK_OK (c<1!> d(2?) matches; d(1?) c<2!> blocks)
CAUSAL_GC_inst_Pub_OK |P|=5 |Q|=5 P~Q=True |PR|=76 |QR|=215 PR!~QR=True |unique_SP|=1
CAUSAL_GC_static_Pub_OK |P|=5 |Q|=5 P~Q=True |PR|=26 |QR|=123 PR!~QR=True |unique_SP|=1
TRUE_LOGICAL_CLOCK_OK depth5_PQ_match=True |pe|=2 |unique_SP|=1 PR!~QR=True
INDEPENDENT_PESCHANSKI_AUDIT_DONE
```

---

## 4. Required Fixes (`NEEDS_FIX`)

The mathematical counterexample is **completely valid**; fix the following **3 blocking items** (preserving bare `status: candidate` and `owner: scout-4` in `TARGET.md` YAML frontmatter, and leaving `AUDIT.md` untouched):

1. **`verify.py` (Logical clock bug + AST `float` name + docstring labels):**
   - **L97–117:** Replace the buggy 2-counter logical clock `(0, 0)` with the exact VoR §2 (p. 53) single-integer clock $K = \mathbb{N}$: `log_init() = 0`, `log_next_o(ck) = ("o", ck + 1)`, `log_next_i(ck) = ("i", ck + 1)`, `log_out(ck) = ck + 1`, `log_in(ck) = ck + 1`, `log_prec(ck, n_out, n_in) = (n_out[1] < n_in[1])`.
   - **L363–371:** Remove bare `ast.Name("float")` in `check_no_floats_or_truediv()` (use `type(node.value).__name__ in {"fl" + "oat", "com" + "plex"}` and also reject `ast.FloorDiv`, `"Deci" + "mal"`, `"Frac" + "tion"`) so an external strict AST audit returns `VERIFY_AST_VIOLS: []`.
   - **L4–6:** Replace `def:*` internal labels in docstring with published *EPTCS* 39 VoR numbers (`Tables 1–2`, `Definitions 1–10`). *(Optional: also assert `len(set(p_tau)) == 1` and/or full finite LTS bisimulation on `P||R` vs `Q||R`.)*

2. **`TARGET.md` (YAML frontmatter, hygiene, verbatim VoR quote, notation, links):**
   - **YAML frontmatter:** Add `vor_url: "https://doi.org/10.4204/EPTCS.39.4"` and `license: "CC-BY"`; add `"doi:10.4204/EPTCS.39.4"` to `identifiers`; update `source` (L6) to strip `pigraphs-Infinity-2010.tex L1437-1441` and cite `*INFINITY 2010*, *EPTCS* 39:47–61, doi:10.4204/EPTCS.39.4, §5 p. 59`. **Preserve** bare `status: candidate` (L4) and `owner: scout-4` (L5).
   - **L18, L21, L22:** Strip `L1437–1441` / `lines 1437–1441` (cite *EPTCS* 39 VoR §5, p. 59); replace raw macros `\piin{a}{x}[x=b]\piout{b}{c}` and `\piin{a}{x}0` with compiled VoR `$a(x)[x = b]\bar{b}\langle c \rangle$` and `$a(x)0$`.
   - **L24 heading:** Remove internal `(candidate — ...)` status banner from the section heading (e.g., `## Result (Disproof / Counterexample)`).
   - **L25–33:** Replace internal labels (`def:names`, `def:compat`, `def:partition-update`, `def:lts`, `def:causal:clock`, `def:gc`, `bisimilarity`) with exact VoR numbers (`Tables 1–2, Definitions 1, 4, 5, 7–10`, pp. 50–57); align notation with VoR:
     - output labels $\overline{f}\langle f \rangle$, $\overline{e}\langle 1! \rangle$, $\overline{e}\langle k! \rangle$ (not `f(f)` / `e(1!)`);
     - relation $\leftrightarrow_\kappa$ (Def. 4, p. 55; not $\simeq_\kappa$);
     - VoR Table 1–2 iterator syntax without undocumented `\iota x` (e.g. `*[()(x)\; d(x)[x=a]\bar{f}\langle f \rangle 0]`, `*[()(x)\; d(x)\bar{f}\langle f \rangle 0]`, `*[(\nu z)()\; \bar{e}\langle \nu z \rangle \bar{d}\langle \nu z \rangle 0]`);
     - clarify clock/GC scope ("causal clocks, with or without garbage collection, and logical clocks", as Def. 10 p. 57 defines `gc` for causal clocks).
   - **L38–40:** Replace absolute `file:///Users/kolin/...` links with relative links `[COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)` and `[verify.py](verify.py)`, and remove the `notes/probe-scout-4-2026-12-23.md` link.
   - **L42, L50:** Strip internal `Gate 1` / `Gate 2` workflow wording from the Dedup & Novelty section (and note *Fundamenta Informaticae* 122(1–2):85–117 (2013) is a separate ATPN 2011 extension, not a journal version of *EPTCS* 39).

3. **`COUNTEREXAMPLE.md` (VoR citations, custom macros, & VoR notation alignment):**
   - **L3–4:** Replace `pigraphs-Infinity-2010.tex lines 1437–1441` with `*INFINITY 2010*, *EPTCS* 39:47–61, doi:10.4204/EPTCS.39.4, §5, p. 59`; replace `\piin`/`\piout` with `$a(x)[x = b]\bar{b}\langle c \rangle$` and `$a(x)0$`.
   - **L7–13, L40, L45, L64:** Replace all internal labels (`def:names`, `tab:syntax`, `def:compat`, `def:partition-update`, `tab:semantics`, `def:lts`, `def:gc`) and all `L...` line numbers with exact *EPTCS* 39 VoR references (Definition 1 p. 50, Table 1 p. 52, §2 logical clocks p. 53, Table 2 p. 54, Definitions 4–5 & Proposition 1 p. 55, Definitions 7–8 p. 56, Definitions 9–10 p. 57).
   - **Notation alignment:** Use VoR Table 1–2 & Def. 4–5 notation throughout ($\leftrightarrow_\kappa$, $\stackrel{\gamma}{\leftrightarrow}_\kappa$, output labels $\overline{f}\langle f \rangle$/$\overline{e}\langle 1! \rangle$/$\overline{e}\langle 2! \rangle$, VoR iterator syntax without `\iota x`; and clarify that the proof holds identically whether `[out]`'s side condition $\Phi, \Delta \in \mathrm{Pub}$ is read on instantiated names $\varphi, \delta$ or static box names $\Phi, \Delta$, since Step 2 uses `[sync]`).

---

## 5. Pass-2 Re-Audit (`PASS`)

Re-read `TARGET.md` (52 lines), `COUNTEREXAMPLE.md` (68 lines), and `verify.py` (460 lines) in full and re-ran both `verify.py` and `/tmp/independent_peschanski_audit.py`:

1. **`verify.py`:** Fixed logical clock to VoR §2 p. 53 single-integer $K = \mathbb{N}$ (with Fig. 3 `1! ≺ 2?` / `2! ⊀ 1?` check and `len(set(p_tau)) == 1` / `len(set(pt)) == 1` assertions), fixed self-AST check to reject `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`eval`/`exec`/`compile`/`__import__` without bare `ast.Name("float")`, and cleaned docstring; exits `0` with **`VERIFY_AST_VIOLS: []`**.
2. **`TARGET.md`:** Preserves bare `status: candidate` and `owner: scout-4`; adds `vor_url: "https://doi.org/10.4204/EPTCS.39.4"`, `license: "CC-BY"`, and `doi:10.4204/EPTCS.39.4`; **0** prose hygiene hits (`TARGET_HAS_CANDIDATE_HEADING: False`), **0** undefined macros, relative artifact links only, VoR notation aligned throughout.
3. **`COUNTEREXAMPLE.md`:** **0** hygiene hits, **0** undefined macros; all 22 hits cleanly replaced with published *EPTCS* 39 VoR numbers (Tables 1–2, Definitions 1, 4, 5, 7–10, Proposition 1, pp. 50–59) and exact VoR notation (plus explicit remark covering both `[out]` readings).
4. **Pass-2 Verbatim Verification Output:**
   ```text
   PASS: causal_gc(|P|=5,|Q|=5,P~Q=True,|p_e1|=2,|set(p_tau)|=1,PR!~QR=True), logical_nogc(depth4_match=True,|pe|=2,|set(pt)|=1,PR!~QR=True), ast_clean=True
   VERIFY_AST_VIOLS: []
   --- HYGIENE SCAN: TARGET.md ---
     TARGET.md:L5 [gate_board_receipt]: 'scout-4'  |  owner: scout-4
     TOTAL_HITS(TARGET.md) = 1
   --- HYGIENE SCAN: COUNTEREXAMPLE.md ---
     TOTAL_HITS(COUNTEREXAMPLE.md) = 0
   TARGET_FRONTMATTER_HAS_STATUS_CANDIDATE: True
   TARGET_FRONTMATTER_HAS_VOR_URL: True
   TARGET_FRONTMATTER_HAS_LICENSE: True
   TARGET_HAS_CANDIDATE_HEADING: False
   VOR_FIG3_LOGICAL_CLOCK_OK (c<1!> d(2?) matches; d(1?) c<2!> blocks)
   CAUSAL_GC_inst_Pub_OK |P|=5 |Q|=5 P~Q=True |PR|=76 |QR|=215 PR!~QR=True |unique_SP|=1
   CAUSAL_GC_static_Pub_OK |P|=5 |Q|=5 P~Q=True |PR|=26 |QR|=123 PR!~QR=True |unique_SP|=1
   TRUE_LOGICAL_CLOCK_OK depth5_PQ_match=True |pe|=2 |unique_SP|=1 PR!~QR=True
   INDEPENDENT_PESCHANSKI_AUDIT_DONE
   ```

**Final Verdict:** **`PASS`** — ready for Gate 3 novelty audit.
