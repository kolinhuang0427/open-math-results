# Adversarial Audit — `ganardi-lmcs14-4-5-bisim-tree-dag`

**Verdict:** `PASS` *(upgraded from `MINOR_NITS` after Pass-2 verification of split-folder [PROOF.md](PROOF.md), [TARGET.md](TARGET.md), and [verify.py](verify.py))*

**Audited Artifacts:**
- Target specification: [TARGET.md](TARGET.md)
- Staged proof: [PROOF.md](PROOF.md) (diffed against parent draft [notes/draft-treedag-proof.md](../ganardi-lmcs14-4-5-bisim-treewidth/notes/draft-treedag-proof.md))
- Staged verification script: [verify.py](verify.py) (diffed against `scratch/treedag/verify.py`)
- Primary source: Moses Ganardi, Stefan Göller, and Markus Lohrey, *"The Complexity of Bisimulation and Simulation on Finite Systems"*, *Logical Methods in Computer Science* **14**(4:5):1–29, 2018 (`arXiv:1806.00256v2`, `bis-lmcs.tex`, fetched independently via `tools/arxiv_fetch.py`).
- Related preprint checked for non-overlap: Stefan Göller and Anna Maiworm, *"Bisimulation Equivalence of Tree-Like Structures"*, Zenodo `10.5281/zenodo.25545435` (concept DOI `10.5281/zenodo.25545434`, `2026-12-22`), metadata and full abstract inspected directly via the Zenodo REST API.

---

## 1. Executive Summary

The main theorem and core construction in [PROOF.md](PROOF.md) (initially audited in [draft-treedag-proof.md](../ganardi-lmcs14-4-5-bisim-treewidth/notes/draft-treedag-proof.md)) — proving that $\mathrm{Bisim}(\mathrm{Unlabelled\text{-}Trees}, \mathrm{Unlabelled\text{-}DAGs})$ is $\mathsf{AC}^1$-complete under deterministic logspace many-one reductions (for both pointer and term representations of the input tree), and consequently lies in $\mathsf{LogCFL}$ if and only if $\mathsf{LogCFL} = \mathsf{AC}^1$ — are **mathematically sound, genuinely novel, and cleanly in scope** as a standalone open problem warranting a dedicated split target folder `ganardi-lmcs14-4-5-bisim-tree-dag`.

Pass 1 issued `MINOR_NITS` for four localized proof/exposition defects (including two localized mathematical proof repairs that did not affect the truth of any lemma or the validity of the construction), all four of which were verified resolved in Pass 2 (§6 below):
1. **Invalid one-line step in Lemma 4(1) monotonicity proof** (parent draft L102): layers $h$ and $h + 1$ have opposite parities and alternate between pass-through and $\bigwedge$/$\bigvee$, so the proof must split on parity and use strong induction with a 2-step lookback to layer $h - 2$.
2. **Logspace computability of $H$ in §2** (parent draft L31–32): setting $H := \max(2, 2 d(n))$ where $d(n)$ is the depth of $C_n$ is unjustified in deterministic logspace (exact DAG depth is $\mathsf{NL}$-hard); $H$ must be set directly from the fixed uniform depth bound, $H := 2 c \lceil \log_2 n \rceil$ for an integer constant $c \ge 1$ depending only on $L$.
3. **Stack-frame bit width in Lemma 2 and `verify.py`** (parent draft L56; `scratch/treedag/verify.py` L14, L98, L406): a 2-child node advances its child index `idx` through $\{0, 1, 2\}$ (3 states, 2 bits), so each frame `(bb, idx)` requires **3 bits** and total stack space is **$3(H + 2)$ bits** (still $O(\log n)$), not `(b, j) \in \{0, 1\}^2` / `2(H + 2)` bits; also fix docstring `<= H + 1` -> `<= H + 2` at L14.
4. **Section/line citation mismatches against `bis-lmcs.tex`, term-representation upper bound, and staging `verify.py`**: fix off-by-one section numbers (`§2.3`/`§2.5`/`§2.2` -> `§2.4`/`§2.6`/`§2.3`, since the MSO subsection at L231 is inside `\iffalse...\fi`) and line numbers (`2545–2549` -> `2543–2546`, `251` -> `249`), note the $\mathsf{TC}^0 \subseteq \mathsf{AC}^1$ conversion for the term-representation upper bound, relocate `scratch/treedag/verify.py` to target-local `verify.py`, and add tests for direct negated input literals and oversized even $H > 2d$.

---

## 2. Charter Scope, Split-Folder Ruling, Primary-Source Fidelity, and Novelty

### 2.1 Explicit Scope & Split-Folder Ruling
- **Standalone open problem:** In `arXiv:1806.00256v2` (`bis-lmcs.tex`, §6 *Conclusion*, lines 2542–2546), Ganardi, Göller, and Lohrey pose **two distinct open problems** in the concluding paragraph:
  1. Primary: whether bisimulation on graphs of bounded tree-width is in $\mathsf{NC}$ or $\mathsf{P}$-complete.
  2. Secondary (explicitly standalone): *"Another open problem is the exact complexity of the bisimulation problem for a tree and a dag. Our bounds (in $\mathsf{AC}^1$ and $\mathsf{NL}$-hard) are not matching. In many situations (e.g. for various classes of infinite state systems), simulation is harder than bisimulation. We proved that simulation of a tree by a dag (or vice versa) is $\mathsf{LogCFL}$-complete. Hence, one might conjecture that also the bisimulation problem for a tree and a dag belongs to $\mathsf{LogCFL}$."*
- **Non-overlap with `10.5281/zenodo.25545435` (concept `25545434`):** Direct inspection of the Zenodo API record (`HTTP 200 OK`) for Stefan Göller and Anna Maiworm, *"Bisimulation Equivalence of Tree-Like Structures"* (`2026-12-22`), confirms that it addresses bounded tree-width ($\mathsf{AC}^1$ algorithm; $\mathsf{SAC}^1$ under bounded outdegree), clique-width $\le 2$ ($\mathsf{P}$-complete), weak bisimilarity on tree-width $\le 2$ ($\mathsf{P}$-complete), and graph/nonlinear tree SLPs ($\mathsf{PSPACE}$-complete). Its abstract makes zero claim on $\mathrm{Bisim}(\mathrm{Trees}, \mathrm{DAGs})$, $\mathsf{LogCFL}$, or $\mathsf{AC}^1$-hardness. *(Note: the Zenodo PDF download endpoint returned HTTP `429 Too Many Requests`, so the PDF body was not separately downloaded by this audit.)*
- **Split-folder verdict:** Splitting this secondary problem into its own dedicated folder **`targets/ganardi-lmcs14-4-5-bisim-tree-dag/`** (while keeping `ganardi-lmcs14-4-5-bisim-treewidth` for the primary bounded tree-width question marked `resolved-elsewhere`) is **fully Charter-compliant**. This is a complete, exact complexity classification closing an explicit open problem and refuting the authors' stated $\mathsf{LogCFL}$ conjecture (modulo $\mathsf{LogCFL} \neq \mathsf{AC}^1$), not partial progress on bounded tree-width.

### 2.2 Primary-Source Model Fidelity & Novelty
- **Verbatim definitions (`bis-lmcs.tex`):** Verified directly against `bis-lmcs.tex`:
  - Directed graphs are simple (`E \subseteq V \times V`, L187), acyclic means no directed cycle of length $\ge 1$ (L191), and rooted trees have a unique directed path from root $r$ to every node (L196–197).
  - $\mathrm{Bisim}(\mathcal{C}_1, \mathcal{C}_2)$ takes two graphs $G_1 \in \mathcal{C}_1, G_2 \in \mathcal{C}_2$ and two nodes $v_1 \in V(G_1), v_2 \in V(G_2)$ (L381). Crucially, DAGs are **not** required to be rooted (every node reachable from $v_2$): indeed, Ganardi, Göller, and Lohrey's own $\mathsf{NL}$-hardness reduction for $\mathrm{Bisim}(\mathrm{Unlabelled\text{-}Trees}, \mathrm{Unlabelled\text{-}Graphs})$ (L1575–1585) outputs a non-rooted unlabelled DAG $H$, and their $\mathsf{AC}^1$ upper bound (L1682) restricts $G$ to nodes reachable from $v_0$ inside the algorithm.
  - $\mathsf{AC}^1$ is logspace-uniform polynomial-size $O(\log n)$-depth circuits over input literals $\{x_1, \dots, x_n, \neg x_1, \dots, \neg x_n\}$ and unbounded-fan-in $\wedge, \vee$-gates (L253–264). $\mathsf{LogCFL}$ is the closure of context-free languages under deterministic logspace many-one reductions and equals logspace-uniform $\mathsf{SAC}^1 \subseteq \mathsf{AC}^1$ (L242, L279).
- **Novelty check:** Web searches (2015–2026) on `"The Complexity of Bisimulation and Simulation on Finite Systems"`, `"bisimulation"` + `"AC^1-complete"`/`"AC^1-hard"`, and `"Bisim(Trees, DAGs)"` plus a query to `tools/isitsolved_watch.py` found no prior proof of $\mathsf{AC}^1$-hardness or $\mathsf{AC}^1$-completeness for $\mathrm{Bisim}(\mathrm{Trees}, \mathrm{DAGs})$ or $\mathrm{Bisim}(\mathrm{Trees}, \mathrm{Graphs})$.

---

## 3. Line-by-Line Mathematical Audit

### 3.1 Canonical Gadget Trees $T_h^0, T_h^1$ (Lemmas 1 & 2)
- **Lemma 1 ($T_h^0 \not\sim T_h^1$):** Completely airtight by induction on $h$. At $h = 0$, $T_0^1$ has a child while $T_0^0$ is a leaf. At odd $h \ge 1$, every child of $T_h^1$ is $T_{h-1}^1$ while $T_h^0$ has a child $T_{h-1}^0 \not\sim T_{h-1}^1$. Even $h \ge 2$ is dual.
- **Lemma 2 (Fibonacci size):** Verified exact: $m_0 = 1, M_0 = 2$; $m_1 = 3, M_1 = 4$; for all $h \ge 1$, $m_h = 1 + M_{h-1}$ and $M_h = 1 + M_{h-1} + m_{h-1}$, giving $M_h + 2 = (M_{h-1} + 2) + (M_{h-2} + 2)$ and $M_h = 2 F_{h+3} - 2 \le 2 \varphi^{h+3} = O(\varphi^h)$. For $H = 2 c \lceil \log_2 n \rceil$, $M_H = O(n^{2c \log_2 \varphi}) = \mathrm{poly}(n)$.
- **Lemma 2 (Deterministic logspace transducer):** The path-code encoding `nid` $\in [1, 2^{H+2} - 1]$ is strictly injective (`nid` encodes `1` followed by the binary root-to-node child-index path) and fits in a single $(H + 2)$-bit $= O(\log n)$-bit register ($2^{H+2} = O(n^{2c}) = \mathrm{poly}(n)$). Composing Pass 1 with a second deterministic logspace pass that re-runs the DFS counter to map each `nid` to its DFS visitation rank yields contiguous node IDs $\{0, \dots, |V(T_H^1)| - 1\}$ in deterministic logspace (closure of deterministic logspace functions under composition, `bis-lmcs.tex` L249). Term representation emits `(` on push and `)` on pop directly in Pass 1.
- **Localized Defect 3 (stack bit count):** At L56, each DFS stack frame stores `(bb, idx)` where `bb` $\in \{0, 1\}$ (1 bit) and `idx` $\in \{0, 1, 2\}$ (3 values, **2 bits**, since a 2-child node increments `idx` from $0 \to 1 \to 2$ before popping). Thus each frame takes **3 bits** and total stack space is **$3(H + 2)$ bits** (still $O(\log n)$), not $2(H + 2)$ bits.

### 3.2 Dualized Simple DAG $G$ (§2.2) and Bisimulation Invariant (Lemma 3)
- **Acyclicity and simplicity:** Assigning layer $-1$ to $t_0^0$, layer $0$ to $t_0^1$ and all $v(g, p, 0)$, and layer $h$ to all $t_h^b$ ($1 \le h < H$) and $v(g, p, h)$ ($1 \le h \le H$), every edge strictly decreases the layer index, ensuring $G$ is a loopless DAG. Because $\mathrm{dummy}_h \in \{t_{h-1}^0, t_{h-1}^1\}$ is disjoint from $\{v(g', p', h - 1)\}$ and repeated wires in $S$ are deduplicated in logspace, $G$ has zero parallel arcs. Node $v_{\mathrm{out}} = v(g_{\mathrm{out}}, 1, H)$ sits at top layer $H$ and has in-degree $0$.
- **Logspace constructibility and size:** $|V(G)| = 2H + 2 |V(C_n)| (H + 1) = O(p(n) \log n) = \mathrm{poly}(n)$. Provided $H$ is set to the fixed depth upper bound $2 c \lceil \log_2 n \rceil$ (Defect 2 below), $G$ is emitted in deterministic logspace by iterating over $(h, g, p)$ and querying the logspace uniformity transducer for $C_n$.
- **Lemma 3 ($t_h^b \sim T_h^b$ and $v(g, p, h) \sim T_h^{\alpha(g, p, h)}$):** Completely airtight at all layers $0 \le h \le H$ and for all gate types (literals, constants, empty-fan-in, $\neg$, unary/unbounded $\wedge$ and $\vee$, pass-through). The two-sided bisimulation set-equality check collapses arbitrarily many $1$-valued (resp. $0$-valued) children at odd (resp. even) layers into a single bisimulation class $\{[T_{h-1}^1]\}$ (resp. $\{[T_{h-1}^0]\}$), while $\mathrm{dummy}_h$ ensures that class is always present even when all children evaluate to the opposite bit.

### 3.3 Monotone Convergence (Lemma 4) and Final Deduction
- **Localized Defect 1 (Lemma 4(1) proof gap, L102):** The statement $\alpha(g, p, h) \le \alpha(g, p, h + 1) \le \mathrm{val}(g, p)$ is **true**, and both the base case $h = 0$ and the upper bound $\alpha(g, p, h) \le \mathrm{val}(g, p)$ are proved correctly. However, the one-sentence inductive step for $\alpha(g, p, h) \le \alpha(g, p, h + 1)$ at L102 is **invalid as written**: for a non-empty $\wedge$- or $\vee$-gate $g$, layers $h$ and $h + 1$ have opposite parities and do *not* apply the same transition operator (one applies pass-through, the other applies $\bigwedge$ or $\bigvee$).
  - *Exact repair (strong induction on $h$):* Base $h = 0$ as written. For $h \ge 1$, assuming $\alpha(\cdot, \cdot, j) \le \alpha(\cdot, \cdot, j + 1)$ for all $0 \le j < h$:
    - if layer $h + 1$ is pass-through for $(g, p)$, then $\alpha(g, p, h + 1) = \alpha(g, p, h)$;
    - if $g = \neg g'$, both layers $h$ and $h + 1$ swap polarity, so $\alpha(g, p, h) = \alpha(g', 1 - p, h - 1) \le \alpha(g', 1 - p, h) = \alpha(g, p, h + 1)$ by IH;
    - if layer $h + 1$ evaluates the effective operation $\mathrm{op} \in \{\bigwedge, \bigvee\}$ of $(g, p)$: for $h = 1$, layer $1$ had opposite parity (pass-through), so $\alpha(g, p, 1) = \alpha(g, p, 0) = 0 \le \alpha(g, p, 2)$; for $h \ge 2$, layer $h$ had opposite parity (pass-through from $h - 1$) and layer $h - 1$ evaluated the *same* operation $\mathrm{op}$ on layer $h - 2$, so $\alpha(g, p, h) = \alpha(g, p, h - 1) = \mathrm{op}_{g' \in S} \alpha(g', p, h - 2) \le \mathrm{op}_{g' \in S} \alpha(g', p, h) = \alpha(g, p, h + 1)$ by monotonicity of $\mathrm{op}$ and two applications of IH.
- **Lemma 4(2) (convergence at $h \ge 2\,\mathrm{depth}_{C_n}(g)$):** Completely airtight given Lemma 4(1).
- **Localized Defect 2 ($H$ logspace computability, L31–32):** Defining $H := \max(2, 2 d(n))$ where $d(n)$ is the depth of $C_n$ is unjustified in deterministic logspace because computing the exact depth of a DAG $C_n$ is $\mathsf{NL}$-hard. Instead, fix an integer constant $c \in \mathbb{Z}_{\ge 1}$ depending only on $L$ such that $\mathrm{depth}(C_n) \le c \lceil \log_2 n \rceil$ for all $n \ge 2$, and set $H := 2 c \lceil \log_2 n \rceil$ directly from $1^n$ (with $n \in \{0, 1\}$ mapped to fixed constant-size YES/NO instances).
- **Corollary ($\mathrm{Bisim}(\mathrm{Trees}, \mathrm{DAGs}) \in \mathsf{LogCFL} \iff \mathsf{LogCFL} = \mathsf{AC}^1$):** Completely airtight, since $\mathsf{LogCFL}$ is closed under deterministic logspace many-one reductions (`bis-lmcs.tex` L279) and $\mathsf{LogCFL} \subseteq \mathsf{AC}^1$ (`bis-lmcs.tex` L242).

---

## 4. Verification & Independent Clean-Room Checks

### 4.1 Provided Verification Script (`scratch/treedag/verify.py`)
Executed with `signal.alarm(30)` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2` (both `RC=0`):
```text
[PASS] AST_ZERO_FLOAT_OK
[PASS] CANONICAL_TREES_OK (h=0..10: M_h = 2*F_{h+3} - 2, T_h^0 !~ T_h^1 by 2 checkers)
[PASS] LOGSPACE_TRANSDUCER_OK (H=0..10: 2*(H+2)-bit stack + 1 reg, ptr & term exact)
[PASS] DAG_STRUCTURAL_OK & RANDOM_UNLAYERED_CIRCUITS_OK (600 circuits, 60 dual-checked, t_h^b exact for h=0..5)
[PASS] ADVERSARIAL_CASES_OK (12 boundary + 16/16 truth-table rows dual-checked)
ALL_CHECKS_PASSED
```

### 4.2 Independent Clean-Room Checks
- **Transducer stack-state trace:** Confirmed `idx_vals = [0, 1, 2]` for all $H \ge 2$ (`max idx = 2`), directly confirming Defect 3 (each stack frame requires 3 bits, i.e., `3(H + 2)` bits total).
- **Independent greatest-fixed-point bisimulation checker:** Implemented a third, completely independent bisimulation relation verifier (explicit greatest fixed point on $V(T_H^1) \times V(G)$ checking forth/back conditions directly) and a clean-room circuit compiler supporting direct negated input literals (`\neg x_i` at depth $0$), circuits up to depth $d = 4$, and oversized even $H \in \{\max(2, 2d), \min(8, \max(2, 2d) + 2)\}$ (matching $H = 2c \lceil \log_2 n \rceil > 2d$): `189/189` checks passed with exact match $C(x) = 1 \iff r_T \sim v_{\mathrm{out}}$ and exact Lemma 4 monotonicity and convergence invariants.
- **Draft hygiene check:** `draft-treedag-proof.md` has zero local file-URI links, zero internal IDs or sequence tags, and balanced math delimiters (`$$=8`, `$=894`).

---

## 5. Pass-1 Defects Resolved Before Staging (Closed in Pass 2)

1. **Repair Lemma 4(1) monotonicity proof (parent draft L102):** Replace the single-step monotonicity claim with the explicit strong-induction parity split (pass-through $\implies$ equality; $\neg$-gate $\implies$ 1-step IH; effective $\bigwedge$/$\bigvee$ at $h = 1 \implies \alpha(g,p,1) = \alpha(g,p,0) = 0 \le \alpha(g,p,2)$; effective $\bigwedge$/$\bigvee$ at $h \ge 2 \implies$ 2-step lookback through pass-through at $h$ to the same operation at $h - 1$ on layer $h - 2$).
2. **Fix logspace computability of $H$ (parent draft L30–32, L52):** Index $(C_n)_{n \in \mathbb{N}}$ with depth $\le c \lceil \log_2 n \rceil$ for a fixed integer constant $c \ge 1$ depending only on $L$, and set $H := 2 c \lceil \log_2 n \rceil$ for $n \ge 2$ directly from $1^n$ (explicitly handling $n \in \{0, 1\}$ with constant-size YES/NO instances), avoiding any need to compute exact DAG depth in logspace.
3. **Fix stack-frame bit count (parent draft L56, L121; `scratch/treedag/verify.py` L14, L98, L406):** Correct $(b, j) \in \{0, 1\}^2$ / `2*(H+2)` bits to $(b, j) \in \{0, 1\} \times \{0, 1, 2\}$ (3 bits per frame, **$3(H + 2)$ bits** total, still $O(\log n)$), and fix `verify.py` L14 docstring `stack depth <= H + 1` -> `<= H + 2`.
4. **Fix `bis-lmcs.tex` citations, note term-rep upper bound, and stage `verify.py`:**
   - Correct citations: L8 `bis-lmcs.tex:2545–2549` -> `2543–2546`; L20 `§2.3` -> `§2.4`; L21 `§2.5, bis-lmcs.tex:355–382` -> `§2.6, bis-lmcs.tex:355–384`; L22 `§2.2, bis-lmcs.tex:246–285` -> `§2.3, bis-lmcs.tex:238–290` and `bis-lmcs.tex:251` -> `249`.
   - In §1 (L23), note that converting term representation to ancestor/pointer representation lies in $\mathsf{TC}^0 \subseteq \mathsf{L} \subseteq \mathsf{AC}^1$ (`bis-lmcs.tex` §2.4, L322), establishing the $\mathsf{AC}^1$ upper bound for term representation as well.
   - When staging into the split folder `targets/ganardi-lmcs14-4-5-bisim-tree-dag/` (with `PROOF.md`, `TARGET.md`, and target-local `verify.py`), update links to relative `[TARGET.md](TARGET.md)` and `[verify.py](verify.py)`, and extend `verify.py` to also test direct negated input literals (`\neg x_i`) and oversized even $H > 2d$ (matching $H = 2 c \lceil \log_2 n \rceil$).

---

## 6. Pass-2 Verification Addendum (2026-12-31)

- **Full inspection of staged [PROOF.md](PROOF.md) (128 lines, diffed against parent draft):** Verified every line in full with zero unintended mathematical drift and all four Pass-1 defects cleanly resolved:
  1. **Lemma 4(1) (`L101–107`):** Now proved by strong induction on $h$ with exhaustive case split (base $h = 0$ via pass-through at layer $1$; for $h \ge 1$: pass-through at $h + 1$ gives equality; $g = \neg g'$ applies 1-step IH at $j = h - 1$; non-empty $\wedge$/$\vee$ matching $\mathrm{isAnd}(h + 1)$ handles $h = 1$ via $\alpha(g, p, 1) = \alpha(g, p, 0) = 0 \le \alpha(g, p, 2)$ and $h \ge 2$ via pass-through at $h$ and 2-step lookback to the same monotone operation at $h - 1$ on layer $h - 2$ using IH at $j = h - 2, h - 1$). Every base case ($h = 0, 1, 2$) and gate type is completely airtight.
  2. **Deterministic logspace $H$ (`L30–32, L52`):** Fixes an integer constant $c \ge 1$ depending only on $L$, sets $H := 2 c \lceil \log_2 n \rceil$ directly from $1^n$ for $n \ge 2$ (without computing DAG depth $d(n)$), and handles $n \in \{0, 1\}$ with constant-size YES/NO instances ($T_0^1 \sim T_0^1$ vs. $T_0^1 \not\sim T_0^0$).
  3. **Stack-frame bit width (`L56, L125`):** Corrected to $(b, j) \in \{0, 1\} \times \{0, 1, 2\}$ ($3$ bits per frame, $3(H + 2) + O(H) = O(\log n)$ bits total).
  4. **Citations, upper bound, and hygiene (`L8, L20–23, L122`):** Exact `bis-lmcs.tex` references (`2543–2546`, `§2.4`, `§2.6` / `355–384`, `§2.3` / `238–290` & `249`), explicit $\mathsf{TC}^0 \subseteq \mathsf{L} \subseteq \mathsf{AC}^1$ term-representation upper bound (`bis-lmcs.tex` §2.4, `L322, L337`), and relative `[verify.py](verify.py)` link. Hygiene lint clean: zero local file-URI links, zero internal IDs, balanced `$`/`$$` (`$$=10`, `$=982`), and zero broken links.
- **Inspection of [TARGET.md](TARGET.md):** Verbatim statement matches `bis-lmcs.tex:2543–2546`, zero local file-URI links, all relative links resolve.
- **Diff & execution of staged [verify.py](verify.py):** Diff against `scratch/treedag/verify.py` verified clean (`stack depth <= H + 2`, `3*(H+2)`-bit stack, `§2.6` docstring, `neg_in` direct negated input literals, `H_override`, and `neg_and_oversized` suite up to $d \le 4, H \le 8$). AST verified zero float/complex literals and zero `/` divisions. Executed with `signal.alarm(30)` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2` (`-B -W error -u`), both exiting `RC=0` with verbatim output:
  ```text
  [PASS] AST_ZERO_FLOAT_OK
  [PASS] CANONICAL_TREES_OK (h=0..10: M_h = 2*F_{h+3} - 2, T_h^0 !~ T_h^1 by 2 checkers)
  [PASS] LOGSPACE_TRANSDUCER_OK (H=0..10: 3*(H+2)-bit stack + 1 reg, ptr & term exact)
  [PASS] DAG_STRUCTURAL_OK & RANDOM_UNLAYERED_CIRCUITS_OK (600 circuits, 60 dual-checked, t_h^b exact for h=0..5)
  [PASS] ADVERSARIAL_CASES_OK (12 boundary + 6 neg_in/oversized-H + 16/16 truth-table rows dual-checked)
  ALL_CHECKS_PASSED
  ```
- **Final Verdict:** **`PASS`** — ready for publication/indexing.
