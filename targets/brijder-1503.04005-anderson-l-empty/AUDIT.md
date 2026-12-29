# Independent R1 Audit Report: `brijder-1503.04005-anderson-l-empty`

- **Auditor:** `@audit-2` (independent blind Pro R1 audit; `notes/` not read)
- **Date:** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking defects, `4` non-blocking nits `N1`–`N4`)
- **Label:** `written proof, internally audited`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/brijder-1503.04005-anderson-l-empty/verify.py`

## Audited Artifacts & SHA-256 Digests

| Artifact | Path | Lines | Bytes | SHA-256 |
| --- | --- | ---: | ---: | --- |
| Target spec | `targets/brijder-1503.04005-anderson-l-empty/TARGET.md` | 63 | 6,116 | `e6c74c05594ba0cbaf05c2f7d9bd8783bfc34e3dd527167060acb15808472266` |
| Proof | `targets/brijder-1503.04005-anderson-l-empty/PROOF.md` | 79 | 11,303 | `b80ba883453c9c8b4434880b607da242fc01edf6d7bf19d61bc25f0bbb79b1a7` |
| Verifier | `targets/brijder-1503.04005-anderson-l-empty/verify.py` | 431 | 13,734 | `a9d88733cb75e54598cdcef16f48ca696d853128431668966db07cdb6a294a91` |
| Primary source | `tools/.arxiv_cache/eprint/1503.04005.src` (`crns_dom_defic.tex`, 557 lines) | 557 | — | `dc649779ee031cb6f36a559463a7aea79357e54450e0964092ab7c3611220232` |

All three target files end with a trailing newline (`trailing_nl=True`).

---

## 1. Primary-Source Fidelity Check

Checked verbatim against `tools/.arxiv_cache/eprint/1503.04005/crns_dom_defic.tex` (`arXiv:1503.04005v2`, 557 lines):

- **CRN & reaction graph (`L99, L104, L111–143`):** $\mathbb{N} = \{0, 1, \dots\}$, $v < w \iff v \le w \land v \neq w$, $\operatorname{supp}(v) = \{x \mid v(x) > 0\}$. A CRN $N = (S, R, F)$ has finite sets $S, R$ and $F : R \to (\mathbb{N}^S)^2$ (allowing parallel reactions and self-loops), with reaction graph $\mathcal{R}_N = (V, R, F)$, $V = \{\mathrm{in}(r) \mid r \in R\} \cup \{\mathrm{out}(r) \mid r \in R\}$. Reaction $r$ fires on $c \in \mathbb{N}^S$ iff $\mathrm{in}(r) \le c$, yielding $c - \mathrm{in}(r) + \mathrm{out}(r)$; $c$ is recurrent iff $\forall c'\,(c \to^* c' \implies c' \to^* c)$. **Match.**
- **Conservativity & structural boundedness (`L197–209`):** Conservative $\implies$ structurally bounded (`Prop. prop:cons_structb`) $\implies$ the reachable set $\mathcal{C}_c$ from any configuration $c$ is finite. **Match.**
- **Terminal SCCs, reactions, and complexes (`L104, L287`):** $\mathrm{out}(X) = \{r \in E(\mathcal{R}_N) \mid \mathrm{in}(r) \in V(X),\; \mathrm{out}(r) \notin V(X)\}$; SCC $X$ is terminal iff $\mathrm{out}(X) = \emptyset$; reaction $r$ (complex $x$) is terminal iff $r \in E(X)$ ($x \in V(X)$) for some terminal SCC $X$ (where SCCs are induced subgraphs). **Match.**
- **Rate matrix $\mathcal{K}_{N, \kappa}$ (`L478–480`):** $S \times V$ matrix whose $x$-column is $\sum_{r \in R,\; \mathrm{in}(r) = x} \kappa(r)(\mathrm{out}(r) - \mathrm{in}(r))$ for $\kappa \in \mathbb{R}_{>0}^R$. **Match.**
- **Theorem `\ref{thm:anderson}` (`L483–488`) & Conjecture (`L508`):** Exact verbatim match to `TARGET.md` (`"We conjecture that the assumption $L \neq \emptyset$ can be removed from \Cref{thm:anderson}."`). The non-claim accurately scopes the proof to the missing $L = \emptyset$ case while citing Theorem `\ref{thm:anderson}` verbatim for $L \neq \emptyset$ (see nit `N1` below regarding the parenthetical in `PROOF.md:L3`).

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

- **Step 1 (`L11–18`, finite strongly connected $\mathcal{C}_c$):**
  - Structural boundedness (`Prop. prop:cons_structb` for conservative CRNs) bounds each coordinate of $c' \in \mathcal{C}_c$ by $k_c$, so finite $S$ gives $|\mathcal{C}_c| \le (k_c + 1)^{|S|} < \infty$, and $c \in \mathcal{C}_c \neq \emptyset$.
  - Recurrence of $c$ implies $u \to^* c$ for all $u \in \mathcal{C}_c$, hence $u \to^* c \to^* v$ for all $u, v \in \mathcal{C}_c$; dropping any self-loop firing steps preserves walks in $G_c$ (no self-loops), so $G_c$ is strongly connected.
  - Closure of $\mathcal{C}_c$ under enabled reactions is immediate from transitivity of $\to^*$.
  - **Edge cases ($S = \emptyset$, $R = \emptyset$):** Vacuously satisfy the theorem (no non-terminal reaction exists).
  - **Verdict:** Sound.

- **Step 2 (`L20–50`, Markov-chain tree theorem via $\Phi / \Psi$ bijection):**
  - Aggregation of parallel reactions and distinct-reactant reactions sharing the same transition $u \to v$ into $Q(u, v) > 0$ on the simple loopless digraph $G_c = (\mathcal{C}_c, E_c)$ is exact for arbitrary $\kappa \in \mathbb{R}_{>0}^R$ (including irrational rates).
  - The $|\mathcal{C}_c| = 1$ branch sets $\pi(c) = 1$, making global balance $0 = 0$ (and in fact any enabled non-terminal reaction $r_0$ at $c$ guarantees $|\mathcal{C}_c| \ge 2$, since $x_0 = \mathrm{in}(r_0)$ lies in a non-terminal SCC $X$ and therefore has an outgoing reaction to some $y \neq x_0$).
  - Nonemptiness of $\mathcal{T}_s$ follows from strong connectivity of $G_c$ via backward BFS from $s$ (i.e., reversing a BFS tree rooted at $s$ in $G_c^{\mathrm{rev}}$; see wording nit `N2`).
  - The functional-graph bijection $\Phi : \mathcal{F}_s \to \mathcal{G}_s$ and its explicit two-sided inverse $\Psi : \mathcal{G}_s \to \mathcal{F}_s$ were verified line by line:
    - For $(T, e) \in \mathcal{F}_s$ with $e = (s, v)$, $e \notin T$ (out-degree of $s$ in $T$ is $0$), every vertex has out-degree $1$ in $H = T \cup \{e\}$, $P$ is the unique path in $T$ from $v \neq s$ to $s$, $C = P \cup \{e\}$ is the unique directed cycle in $H$ (handles 2-cycles $s \to v \to s$ cleanly), and its unique edge $f = (u, s)$ entering $s$ satisfies $u \neq s$, $f \in T$, $f \neq e$, $T' = H \setminus \{f\} \in \mathcal{T}_u$, and $\mathrm{wt}(T', f) = \prod_{g \in H} Q(g) = \mathrm{wt}(T, e)$.
    - Symmetrically, $\Psi$ reconstructs the exact same functional graph $H$ and unique cycle $C$, recovering $e$ as the unique outgoing edge of $s$ in $H$, so $\Psi \circ \Phi = \mathrm{id}_{\mathcal{F}_s}$ and $\Phi \circ \Psi = \mathrm{id}_{\mathcal{G}_s}$.
    - Sum identities $\sum_{\mathcal{F}_s} \mathrm{wt} = \pi(s) \sum_{v \neq s} Q(s, v)$ and $\sum_{\mathcal{G}_s} \mathrm{wt} = \sum_{u \neq s} \pi(u) Q(u, s)$ hold because $(u, s)$ uniquely determines $u$ in $\mathcal{G}_s$ and zero-weight non-edges contribute $0$.
  - **Verdict:** Completely rigorous and self-contained.

- **Step 3 (`L52–67`, global balance $\implies \mathcal{K}_{N, \kappa} w = 0$):**
  - Multiplying global balance at $s$ by $s \in \mathbb{N}^S$, summing over the finite set $\mathcal{C}_c$, relabeling $(s, v) \mapsto (u, s)$, and subtracting yields $0 = \sum_{u \in \mathcal{C}_c} \pi(u) \sum_{s \in \mathcal{C}_c \setminus \{u\}} Q(u, s)(s - u)$ in $\mathbb{R}^S$.
  - Expanding $Q(u, s)$: every enabled reaction $r \in R$ ($u \ge \mathrm{in}(r)$) lands in a unique $s_r = u + \mathrm{out}(r) - \mathrm{in}(r) \in \mathcal{C}_c$ (by Step 1); non-self-loop reactions partition across $s \in \mathcal{C}_c \setminus \{u\}$ with $s - u = \mathrm{out}(r) - \mathrm{in}(r)$, while self-loops ($\mathrm{out}(r) = \mathrm{in}(r)$) contribute $0$, so including them is exact.
  - Exchanging finite sums and partitioning $R = \bigsqcup_{x \in V} \{r \in R \mid \mathrm{in}(r) = x\}$ (using $\mathrm{in}(r) \in V$ for all $r \in R$, and empty inner sums matching zero columns for sink complexes $x \in V$) yields $\mathcal{K}_{N, \kappa} w = 0$ with $w(x) = \sum_{u \in \mathcal{C}_c,\; u \ge x} \pi(u) \ge 0$ (also valid when $0 \in V$, where $u \ge 0$ for all $u \in \mathcal{C}_c$).
  - **Verdict:** Exact algebraic identity; completely sound.

- **Step 4 (`L69–76`, checking all conclusions):**
  - $w \in \ker(\mathcal{K}_{N, \kappa}) \cap \mathbb{R}_{\ge 0}^V$ by Step 3 and $\pi > 0$.
  - $\operatorname{supp}(w) \cap L = \emptyset$ holds vacuously since $L = \emptyset$.
  - For $x_0 = \mathrm{in}(r_0) \in V$: if $x_0 \in V(X)$ for a terminal SCC $X$, then $\mathrm{out}(X) = \emptyset \implies \mathrm{out}(r_0) \in V(X)$, and since $X$ is an induced subgraph (`L104`), $r_0 \in E(X)$, contradicting non-terminality of $r_0$ (`L287`). Hence $x_0$ is non-terminal; since $c \in \mathcal{C}_c$ and $c \ge x_0$, $w(x_0) \ge \pi(c) > 0$, so $x_0 \in \operatorname{supp}(w)$.
  - **Verdict:** Sound (see nit `N3` on the parenthetical remark at `L75`).

---

## 3. Verifier & Clean-Room Computational Audit

1. **Author verifier (`verify.py`):**
   - Executed `.venv/bin/python -B -W error -u targets/brijder-1503.04005-anderson-l-empty/verify.py`: exit `0`, empty stderr, `PASS` across all 7 checks (`crn1_k112`, `crn1_k375`, `crn2_parallel_selfloop`, `crn3_with_terminal_cycle`, `crn4_mult2_k235`, `crn4_mult2_k147`, `ex_2out`).
   - AST inspection: `3,350` AST nodes, `0` imports, `0` floats, `0` `ast.Div`, `0` `ast.FloorDiv`, `0` `ast.Pow`, `0` `ast.Mod`, `33` `assert` statements, `trailing_nl=True`.
   - Algorithm review: iterative Kosaraju SCC, exact `L287` terminal/non-terminal classification, exact $\mathcal{C}_c$ BFS, exact spanning in-arborescence enumeration, exact $\Phi / \Psi$ bijection check, and exact integer verification of global balance and $\mathcal{K}_{N, \kappa} w = 0$.

2. **Independent clean-room verification (Tarjan SCC + exact `Fraction` rates + Kirchhoff Laplacian cofactor identity + full $\Phi / \Psi$ bijection):**
   - `crn3_full_bijection` (`|C_c| = 8`, `510` spanning in-arborescences): verified full $\Phi / \Psi$ bijection AND Kirchhoff minor equality $\det(L_{-s, -s}) = \pi(s)$ for all 8 states (`verify.py` skipped `check_bij` on `crn3`).
   - `two_state_2cycle_rational` (`2A -> A+B, B -> A`, `|C_c| = 2`, 2-cycle edge case with `Fraction` rates): **PASS**.
   - `non_unit_pinv_1231` (non-unit P-invariant `(1, 2, 3, 1)` with `Fraction` rates, `|C_c| = 3`): **PASS**.
   - `empty_complex_selfloop_cons` (`0 -> 0` empty complex in conservative CRN, `|C_c| = 2`): **PASS**.
   - `noncons_structb_empty_complex` (`2A -> A+B, B -> A, C -> 0`, non-conservative structurally-bounded CRN with $0 \in V$, `|C_c| = 2`): **PASS**.
   - `distinct_in_same_stoich` (distinct reactant complexes $C \neq C+E$ sharing identical net stoichiometry $A - C$ merging into the same $Q(u, v)$, `|C_c| = 4`, `11` trees): **PASS**.
   - `nonterm_scc_size2_with_loops` (size-2 non-terminal SCC $A+B \leftrightarrow C+D$ with non-terminal self-loop, bridge, and terminal self-loop, `|C_c| = 5`, `9` trees): **PASS**.
   - `25/25` randomized rational rate vectors on `nonterm_scc_size2_with_loops`: **PASS**.

---

## 4. Defects & Non-Blocking Nits

- **Blocking defects:** **None (`0`).**
- **Non-blocking nits (`4`):**
  - **`N1` (`PROOF.md:L3` parenthetical placement):** The combined Theorem statement at `PROOF.md:L3` (stated for arbitrary $L$) includes `(more generally, any structurally-bounded)`, whereas Theorem `\ref{thm:anderson}` (`crns_dom_defic.tex:L484`), invoked at `L5` for $L \neq \emptyset$, is only stated for **conservative** CRNs. Both `PROOF.md:L5` and `TARGET.md:L16` immediately clarify that the structurally-bounded generalization applies to the self-contained $L = \emptyset$ proof, and the conjecture at `L508` is strictly for conservative CRNs (which is completely proved). Moving `(more generally, any structurally-bounded)` into the $L = \emptyset$ statement would tighten the phrasing.
  - **`N2` (`PROOF.md:L30` compressed BFS phrasing):** *"every vertex can reach $s$ in $G_c$, so reversing a breadth-first search tree rooted at $s$ yields an element of $\mathcal{T}_s$"* omits *"in the reversed graph $G_c^{\mathrm{rev}}$"* (reversing a BFS tree of $G_c$ itself does not preserve edge orientation in $E_c$; backward BFS from $s$ in $G_c^{\mathrm{rev}}$ reversed does). Because the preceding clause states the exact reachability condition in $G_c^{\mathrm{rev}}$, this is an obvious compression rather than a logical gap.
  - **`N3` (`PROOF.md:L25, L75` minor phrasing slips):** `L25` states *"$(u, v) \in E_c$ iff $u \to^r v$ for some $r \in R$"* without repeating *"for distinct $u, v \in \mathcal{C}_c$"* (already enforced by $u \neq v$ in the definition of $E_c$). `L75` calls both $\pi(s)$ and $w(x)$ *"strictly positive integer polynomials in $\kappa$"*, whereas $w(x) \equiv 0$ whenever no $u \in \mathcal{C}_c$ satisfies $u \ge x$ (so $w(x)$ is a *nonnegative* integer polynomial in $\kappa$, strictly positive on $x_0$ and on all complexes dominated by $\mathcal{C}_c$; the conclusion $w \in \mathbb{Q}_{\ge 0}^V / \mathbb{Z}_{\ge 0}^V$ holds verbatim).
  - **`N4` (`verify.py:L202, L210, L424` minor code hygiene):** Unused local variable `prev` in `verify_phi_bijection` (`L202, L210`), and stale comment at `L424` (`# Let us check with check_bij=True!`) above `check_bij=(name != "crn3_with_terminal_cycle")` (`PROOF.md:L79` accurately reports this, and clean-room verification confirmed `check_bij=True` on all `510` trees of `crn3`).

---

## 5. Gate 3 / Downstream Caveats

- Primary source audited is `arXiv:1503.04005v2` (`2015-06-15`). The paper also has conference (*DNA 2015*, *LNCS* 9211:1–15) and journal (*Natural Computing* **16**:285–294, 2017, `doi:10.1007/s11047-017-9612-7`) versions that were paywalled in Gate 1, and `OpenAlex` citation lookup was rate-limited (`HTTP 429`) in Gate 1.
- Given the elegance and brevity of the unit-propensity CTMC / Kirchhoff stationary-distribution proof, Gate 3 should specifically verify whether the 2017 *Natural Computing* VoR or subsequent CRN extinction papers (e.g., Brijder 2019, Johnston–Anderson–Craciun–Brijder 2018, Anderson–Cappelletti 2019, or post-2017 citers) already removed $L \neq \emptyset$ from Theorem `\ref{thm:anderson}`.
