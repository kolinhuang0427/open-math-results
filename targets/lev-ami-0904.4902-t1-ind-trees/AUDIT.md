# Adversarial Blind Audit: `lev-ami-0904.4902-t1-ind-trees`

- **Auditor:** `audit-3` (blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and the primary-source PDF `arXiv:0904.4902` / LMCS 5(2:12), 2009).
- **Date (UTC):** 2026-12-25
- **Target:** `targets/lev-ami-0904.4902-t1-ind-trees/`
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Statement, Definitions, Quantifiers, and Hypotheses

Verified directly against the LMCS Version of Record PDF `arXiv:0904.4902` (T. Lev-Ami, N. Immerman, T. W. Reps, M. Sagiv, S. Srivastava, and G. Yorsh, *"Simulating Reachability using First-Order Logic with Applications to Verification of Linked Data Structures"*, *LMCS* **5**(2:12):1–30, 2009, `doi:10.2168/LMCS-5(2:12)2009`).

- **Verbatim conjecture (Section 8, p. 28, bullet 4):** Matches `TARGET.md` and `PROOF.md` verbatim:
  > *"Additional work should be done on the theoretical power of $T_1 + \mathrm{IND}$ and related axiomatizations of transitive closure. We conjecture, for example, that $T_1 + \mathrm{IND}$ is TC-complete for trees."*
- **Definitions checked against primary source:**
  - **TC-completeness wrt $\Sigma$ (Section 4.1, p. 9):** $\psi$ is TC-valid wrt $\Sigma$ iff every TC-model of $\Sigma$ (finite or infinite) satisfies $\psi$; TC-sound $\Gamma$ is TC-complete wrt $\Sigma$ iff $\Gamma \cup \Sigma \vdash \psi$ for every $\psi$ that is TC-valid wrt $\Sigma$.
  - **Axiom schemes $T_1[f]$ and $\mathrm{IND}[Z, P, f]$ (Section 3.1, pp. 6–7):** Exact match (with parameters permitted in $Z, P$, exactly as used by Lev-Ami et al. on pp. 7, 12–15). Also $T_2[f]$, $\mathrm{Trans}[f]$, and $\mathrm{NoExit}[A, f]$ follow from $T_1[f] + \mathrm{IND}$ (verified directly from first principles).
  - **Tree signature and axiomatization $A_{\Sigma t}$ (matching Section 3.2.2, p. 8, and Section 4.3, p. 11):** Finite nonempty selector set $Sel$, finite nonempty label alphabet $\Sigma$, root constant $r$, $down \leftrightarrow \bigvee_{s \in Sel} s$, and `downtc` (written `\stc{down}` in `PROOF.md`). The axioms (T1)–(T6) characterize rooted $Sel$-edge-labeled $\Sigma$-node-labeled trees precisely: every TC-model of $A_{\Sigma t}$ is a genuine (finite or $\le \omega$-height infinite) rooted tree, and vice versa.
  - **Theorem 4.8 / Lemma 4.10 (Section 4.3, pp. 11–15):** Exact match for `A_{\Gamma w}` (`(A1)`–`(A4)`) and finite-word satisfiability of any FO sentence satisfied by a model of $\Gamma \cup \{A_{\Gamma w}\}$.
  - **Finite-trees-only reading (Section 7 Remark):** Honestly addressed and refuted cleanly via $\neg\mathrm{Leaf}(r) \to \phi_{\mathrm{max}}$ and the infinite comb $T_{\mathrm{comb}}$ (and the infinite ray when $|Sel| = 1$), showing that *no* TC-sound axiom system can be complete for finite trees only because $T_{\mathrm{comb}}$ is itself a TC-model of $A_{\Sigma t}$.

---

## 2. Adversarial Step-by-Step Audit of `PROOF.md`

Every section and proof step was checked adversarially for logical gaps, hidden assumptions, circularities, and edge cases (including $|Sel| = 1$, leaf roots, and non-standard models of $\Gamma \cup \{A_{\Sigma t}\}$). No mathematical flaws or gaps were found.

1. **Section 2 (Basic Consequences 1–7):**
   - Independently checked every induction proof (`Acyclicity`, `Antisymmetry`, `order_up`, `Disjoint subtrees`, `Unique entry`, `Subtree downward-closure and relativization of \Gamma \cup \{A_{\Sigma t}\}`, and `Existence/uniqueness of lca`). All base cases and inductive steps follow strictly from $T_1[down]$, $T_2[down]$, $\mathrm{trans}[down]$, $\mathrm{Ind}[Z, P, down]$, and (T1)–(T6).
   - Verified the ultrametric identity and `lca`-closure of $S = X \cup \{\mathrm{lca}(x, y) : x, y \in X\}$ (via $\mathrm{lca}(a, \mathrm{lca}(b, c)) = \min_{\stc{down}}(\mathrm{lca}(a, b), \mathrm{lca}(a, c))$), as well as the out-degree $\ge 2$ counting bound $|S| \le 2|X| - 1$.
   - Independently verified both directions of the parenthetical FO-definability of $\stc{s}$ from $s$ and $\stc{down}$ when $T_1[s] + \mathrm{Ind}[Z, P, s]$ are included.

2. **Section 3 (Path Word Lemma — Lemma 1):**
   - Checked `(A1)`–`(A4)`, $T_1[s_{\mathrm{path}}]$, and $\mathrm{Ind}[Z, P, s_{\mathrm{path}}]$ on $W(a, b) = \{w \in \mathcal{B} : \stc{down}(a, w) \land \stc{down}(w, b)\}$ with relativized formulas $Z^{W(a,b)}, P^{W(a,b)}$. In particular, the step premise of $P'(w) \equiv \stc{down}(w_0, w) \land (\stc{down}(w, b) \to P^{W(a,b)}(w))$ correctly forces both $u, v \in W(a, b)$ whenever $\stc{down}(v, b)$ and $down(u, v)$. Application of Lev-Ami et al.'s Theorem 4.8 / Lemma 4.10 is completely valid.

3. **Section 4 (Feferman–Vaught Context Replacement — Lemmas 2, 4 & Corollary 3):**
   - **Partition of $\mathcal{C}_{p, q}$:** Checked exhaustiveness and disjointness via $\mathrm{lca}(x, q)$ and disjoint subtrees.
   - **Atomic rules in $\mathcal{C}_{p, q}$:** Verified all 6 predicates ($=, P_\sigma, s_i, down, \stc{down}$, and constants $0, \mathrm{max}$ with labels cleared and outgoing edges removed at $q$) across all slot pairs $(\mathrm{spine}, \mathrm{END}, \text{hanging slot})$.
   - **Lemma 2 (Context Reduction):** Checked both base ($r = 0$) and inductive step ($r \to r + 1 \le k$). All four cases for $x_{m+1}$ (`max`, spine, active slot, fresh slot) are exhaustive and exact. Crucially, in Case 4, $\mathrm{qr}(\exists x\, \theta') = r + 1 \le k$ so $t \in R_k \subseteq \mathbf{T}_{k, 0}$ uniquely decides $\mathrm{Real}_r(t)$, and the guard $\bigwedge_{\alpha : l_\alpha = l} w_{\mathrm{new}} \neq w_\alpha$ exactly enforces $(w_{\mathrm{new}}, l) \neq (w_\alpha, l_\alpha)$. Works cleanly even when $|Sel| = 1$ (Cases 3–4 are empty disjunctions).
   - **Corollary 3:** Conjoining $(0 \neq \mathrm{max}) \land P_{\mathrm{END}}(\mathrm{max}) \land \forall w\, (w \neq \mathrm{max} \to \neg P_{\mathrm{END}}(w))$ with $\Phi_{\gamma, \emptyset}$ ensures the finite standard word $w_{p, q}$ produced by Lemma 1 + Theorem 4.8 lies in $\Gamma_{\mathcal{B}}^+ \cdot \{\mathrm{END}\}$ with length $L \ge 2$, and every hanging type $t \in R_k$ is realized in $\mathcal{B}$.
   - **Lemma 4 (3-Way Pasting):** Checked all within-part and cross-part atomic relations in the $k$-round EF game. Verified that in the bottom-up sequence $\mathcal{T}^{(0)}, \dots, \mathcal{T}^{(E)}$ of Claim 5.2, the cross-part rules hold at every intermediate step $e$ (because prior replacements $e' < e$ lie strictly inside $\mathrm{Sub}_e$ or inside disjoint sibling branches of $\mathrm{Rest}_e$ below nodes outside the ancestor chain of $p_e$).

4. **Section 5 (Limit TC-Tree $\mathcal{T}_0$, Claims 5.1 & 5.2):**
   - **BFS fairness and finiteness:** Every patch $P_u$ and frontier set $F_u$ is finite; FIFO/BFS expansion guarantees every frontier node is expanded after finitely many steps, so $\{I_u\}$ partitions $\mathcal{T}_0$ and every node has a unique label and finite depth below $\mathrm{root}$.
   - **Selector disjointness between steps 4 and 5:** Verified that for every $s \in S$ and $l \in Sel$ with child $c_l(s)$, either $\mathcal{B}_{c_l(s)} \cap S \neq \emptyset$ (yielding a unique direct edge $(s, q)$ of $(S, \prec_S)$ via $q = \mathrm{lca}(\mathcal{B}_{c_l(s)} \cap S)$ in step 4, and nothing in step 5) or $\mathcal{B}_{c_l(s)} \cap S = \emptyset$ (nothing in step 4, frontier node in step 5). Because all direct children of $v_0$ lie in $X \subseteq S$, every $f \in F_u$ sits at depth $\ge 2$ below $u$.
   - **Exact partition of $\mathcal{B}_{v_0}$ for Claim 5.2:** Independently proved that $\mathcal{B}_{v_0}$ partitions disjointly and exhaustively into $S \sqcup \bigsqcup_{(p,q),\, c_j(p) \neq q} \mathcal{C}_{p, q}^- \sqcup \bigsqcup_{s \in S,\, \mathcal{B}_{c_l(s)} \cap S = \emptyset} \mathcal{B}_{c_l(s)}$ (by taking the unique $\stc{down}$-maximal ancestor $p \in S$ of any $y \in \mathcal{B}_{v_0} \setminus S$), confirming $\mathcal{T}^{(E)} \cong P_u[\mathcal{B}_{v_f}]$ sending $v_0 \mapsto u$ and $x_m \mapsto x'_m$.

5. **Section 6 (Subtree Substitution Lemma & Lemma 6.1):**
   - **Subtree Substitution Lemma:** Verified all cross-part atomic relations in the $j$-round EF game; root preservation $a_i \leftrightarrow b_i$ handles the attachment edges $s_{l_i}(p_i, a_i)$, and unique entry handles $\stc{down}$ from $P \setminus F$ into $A_i$.
   - **Lemma 6.1 (Double induction on EF rank $j \in \{0, \dots, k\}$ and finite patch depth $d \in \mathbb{N}$):** Checked carefully for circularity — there is none. The well-founded lexicographic recursion uses only $(j - 1, \text{unpebbled})$ (outer IH) and $(j, d - 1)$ (inner IH in Back). Leaf-witnessed frontier nodes $f_1$ at $d = 0$ satisfy $((\mathcal{T}_0)_{f_1}, f_1) \cong (\mathcal{B}_{v_{f_1}}, v_{f_1})$ directly by the Leaf case. Applying Lemma 6.1 at $j = k, u = \mathrm{root}, v = r$ yields $(\mathcal{T}_0, \mathrm{root}) \equiv_k (\mathcal{B}, r)$, hence $\mathcal{T}_0 \models \phi$.

### Minor Editorial Observations (Non-Blocking)
1. **`PROOF.md` Section 7 (line 246):** Calls the implication $\neg\mathrm{Leaf}(r) \to \phi_{\mathrm{max}}$ "the premise $\neg\mathrm{Leaf}(r) \to \phi_{\mathrm{max}}$" (minor wording slip for "the implication" or "the sentence"); the mathematical argument is sound.
2. **`PROOF.md` Lemma 4 + Claim 5.2:** Lemma 4 states $\mathcal{T} \models \Gamma \cup \{A_{\Sigma t}\}$, while Claim 5.2 applies it along intermediate patched trees $\mathcal{T}^{(e-1)}$; as noted in the Remark after Lemma 4, only the cross-part atomic rules are used, and they hold inductively at every bottom-up step $e$ for both $\mathcal{T}^{(e-1)}$ and $\mathcal{T}^{(e)}$.
3. **Notation:** `PROOF.md` uses the `.tex` macro `\stc{down}` where the published LMCS PDF prints `downtc`. Purely notational.

---

## 3. Mechanical Verification

### 3.1 Target script (`verify.py`)
Command run:
```bash
.venv/bin/python -B -W error -u targets/lev-ami-0904.4902-t1-ind-trees/verify.py
```
Exit code: `0`. Output:
```text
[PASS] Check 1: phi_max verified on 195 finite binary trees (n=2..6) and comb structure (H=2..8)
[PASS] Check 2: basic consequences, ultrametric LCA, |S|<=2|X|-1, and 3108 intervals verified on 196 trees (n=1..6)
[PASS] Check 3: C_{p,q} partition and all 6 atomic rules verified exhaustively across 440 context cases (n=3..5)
[PASS] Check 4: context replacement preserves exact k=1 (len 5 vs 6) and k=2 (len 9 vs 10) EF equivalence across all 4 (Rest, Sub) frames (and detects non-equiv len 4 vs 5 at k=1, len 8 vs 9 at k=2)
[PASS] Check 5: skeleton + bottom-up context-replacement patch P_u verified (k=1: 16->14 nodes; k=2: 24->22 nodes, exact EF with all S pebbled)
[PASS] Check 6: AST purity verified (0 float literals, 0 'float' identifiers, 0 '/' divisions)
ALL CHECKS PASSED
```

### 3.2 Independent zero-shared-code check (`/tmp/independent_t1_ind_trees_audit.py`)
Implemented from scratch without sharing any code with `verify.py`, testing harder cases beyond `verify.py`:
1. **Multi-edge bottom-up patch replacement (Claim 5.2):** Built a 41-node branching tree with 3 skeleton edges simultaneously shrunk (both nested parent-child edges and a sibling branch, `41 -> 35` nodes), verified the exact disjointness & exhaustiveness of the partition $S \sqcup \bigsqcup \mathcal{C}_{p,q}^- \sqcup \bigsqcup \mathcal{B}_{c_l(s)}$, verified exact $k = 1$ EF equivalence with all 6 skeleton nodes pebbled simultaneously, and verified sensitivity (shrinking one edge to length 3 breaks $k = 1$ EF).
2. **Feferman–Vaught invariance with non-isomorphic rank-$k$ equivalent hanging subtrees (Lemma 2 + Subtree Substitution):** Plugged non-isomorphic rank-$1$-equivalent ($s_3 \equiv_1 s_4$) and rank-$2$-equivalent ($s_7 \equiv_2 s_8$) subtrees into hanging slots of a mixed-label context and verified exact rank-$1$ and rank-$2$ EF equivalence of the resulting contexts (plus negative sanity check with $s_4 \not\equiv_2 s_5$).
3. **FO-definability of $\stc{s}$ (Section 2 parenthetical):** Verified exact agreement between the Section 2 formula and genuine $s_L^*, s_R^*$ across all `196` rooted binary trees of sizes `1..6`.
4. **Unary ($|Sel|=1$) Remark & non-TC model sanity:** Verified $\phi_{\mathrm{max}}$ on unary paths of sizes `2..10` and verified the $\mathbb{N} \sqcup \mathbb{Z}$ non-TC model of $T_1 + T_2 + \mathrm{trans} + A_{\Sigma t}$ violating $\mathrm{Ind}/\mathrm{NoExit}$.
5. **Independent AST audit of `verify.py`:** Confirmed zero floats and zero `/` divisions.

Command run:
```bash
.venv/bin/python -B -W error -u /tmp/independent_t1_ind_trees_audit.py
```
Exit code: `0`. Output:
```text
TEST_1_MULTI_EDGE_PATCH_OK (3 nested+sibling contexts shrunk 41->35, exact partition + k=1 EF with all 6 skeleton nodes pebbled)
TEST_2_FEFERMAN_VAUGHT_NONISO_OK (k=1 s3<->s4 and k=2 s7<->s8 inside contexts + negative sanity)
TEST_3_SELECTOR_TC_DEF_OK (verified s_L^* and s_R^* FO-definability on all 196 binary trees n=1..6)
TEST_4_UNARY_REMARK_AND_NON_TC_SANITY_OK (unary phi_max n=2..10 + N u Z non-TC model check)
TEST_5_AST_AUDIT_OK (zero floats, zero divisions in verify.py)
ALL INDEPENDENT T1+IND TREES AUDIT CHECKS PASSED.
```

---

## 4. Final Verdict

**`PASS`** — Exact match to the conjecture and definitions of Lev-Ami et al. (*LMCS* 5(2:12), 2009, `arXiv:0904.4902`, §3.1, §3.2.2, §4.1, §4.3, §8 p. 28), mathematically complete and airtight proof of TC-completeness of $T_1 + \mathrm{Ind}$ wrt $A_{\Sigma t}$ (plus sound refutation of the finite-trees-only reading), verified by both `verify.py` and independent zero-shared-code checks. Ready for Gate 3 novelty check by `watch-3`.
