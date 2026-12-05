# Blind Adversarial Audit: `grandi-cs0308029-alcq-comp-union`

- **Auditor:** `audit-7` (strictly blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:cs/0308029v1` via `tools/.arxiv_cache/eprint/cs_0308029.src` / `LPAR02ext.tex`; did not read `notes/*` or board history)
- **Date (UTC):** `2026-12-05`
- **Verdict:** **`PASS`** (0 blocking defects; 5 minor non-blocking citation/exposition notes)

---

## 1. Primary-Source Fidelity (`cs/0308029v1` vs. `TARGET.md` & `PROOF.md`)

Verified directly against `LPAR02ext.tex` (`tools/.arxiv_cache/eprint/cs_0308029.src`, 2186 lines):

- **Exact open problem:** In §4 (*Conclusions*, ll. 1987–1990), Grandi states verbatim:
  > *In this scenario, since we recently proved that $\mathcal{ALCN}(\circ, \sqcup)$ (for which $\mathcal{ALC\bar N}(\circ, \sqcup)$ is a syntactic variant) is decidable [15], small gaps left open concern decidability of $\mathcal{ALCQ}(\circ, \sqcup)$ and of "pure" $\mathcal{ALCN}(\circ, ^-)$.*
  In the decidability lattice (`\label{fig:status}`, l. 1876), `\ALCQX{\comp,\Or}` is explicitly left uncolored (open), between the decidable ($\mathcal{ALC\bar N}(\circ, \sqcup)$, $\mathcal{ALCQ}(\circ)$) and undecidable ($\mathcal{ALCQ}(\circ, \sqcap)$, $\mathcal{ALCQ}(\circ, ^-)$) regions.
- **Syntax & semantics:** Concept satisfiability and subsumption with **empty TBox** (ll. 493–502), qualified number restrictions $(\ge n\, R. C), (\le n\, R. C)$ with $n \in \mathbb{N}_{\ge 0}$ (Fig. 1 ll. 354–397; ll. 1127–1151, 1207), and arbitrary-length compositions $\circ$ and unions $\sqcup$ (no role intersection $\sqcap$, inverse $^-$, or transitive closure $^+$). Since $\forall R. C \equiv (\le 0\, R. \neg C)$ and $\exists R. C \equiv (\ge 1\, R. C)$, $\mathcal{ALCQ}(\circ, \sqcup)$ and $\overline{\mathcal{ALCQ}}(\circ, \sqcup)$ are linear-time syntactic variants (cf. ll. 349–351), so proving Theorem 1–2 for $\overline{\mathcal{ALCQ}}(\circ, \sqcup)$ covers $\mathcal{ALCQ}(\circ, \sqcup)$ completely.
- **Complexity status:** Grandi notes exact complexity tightness of $\mathcal{ALCQ}(\circ)$ / $\mathcal{ALCN}(\circ)$ within $[\mathsf{PSpace}, \mathsf{NExpTime}]$ as a separate open question (§4 ll. 1996–1999); `PROOF.md` faithfully reports this and claims only $\mathsf{NExpTime}$ ($\mathsf{co\text{-}NExpTime}$ for subsumption) upper bound and $\mathsf{PSpace}$ lower bound.

---

## 2. Mathematical Verification Summary

Every step of `PROOF.md` was audited line-by-line and stress-tested against edge cases and adversarial constructions:

1. **NNF & closure (`PROOF.md` ll. 19–23):**
   - NNF equivalences ($\forall R. C \equiv (\le 0\, R. \neg C)$, $\exists R. C \equiv (\ge 1\, R. C)$, $\neg(\ge 0\, R. C) \equiv \bot$, $\neg(\ge n\, R. C) \equiv (\le n-1\, R. C)$ for $n \ge 1$, $\neg(\le n\, R. C) \equiv (\ge n+1\, R. C)$) are semantically exact, including on infinite models and for $n = 0$.
   - $\mathrm{cl}(C_0) = \mathrm{Sub}(\mathrm{NNF}(C_0)) \cup \{\dot{\neg} D \mid D \in \mathrm{Sub}(\mathrm{NNF}(C_0))\}$ is closed under all Rules 1–4 because $\dot{\neg}$ never negates fillers of number restrictions: every number restriction in $\mathrm{cl}(C_0)$ has its filler $C \in \mathrm{Sub}(\mathrm{NNF}(C_0))$, so both $C$ and $\dot{\neg} C$ belong to $\mathrm{cl}(C_0)$.
   - $N_{\max} = \max(\{1\} \cup \{n \mid (\ge n\, R. C) \in \mathrm{cl}(C_0)\})$ properly covers $n + 1$ for every $(\le n\, R. C)$ via $\dot{\neg}(\le n\, R. C) = (\ge n+1\, R. C) \in \mathrm{cl}(C_0)$, and stays $\ge 1$ when only $n=0$ or no restrictions occur.
2. **Glushkov NFA (`PROOF.md` ll. 36–42):**
   - Since $R ::= P \mid R \circ S \mid R \sqcup S$ has no Kleene star and no $\varepsilon$, $\mathcal{W}(R) \subseteq N_R^+$ is finite and nonempty, $\mathcal{G}_R$ is an $\varepsilon$-free DAG with $|Q_R| = |\mathrm{Pos}(R)| + 1 \le |R| + 1 \le |C_0|$, $q_R^{\mathrm{init}} \notin F_R$, no incoming edges to $q_R^{\mathrm{init}}$, and every state in $F_R$ is a sink. Every accepting path from $q_R^{\mathrm{init}}$ to $F_R$ has length in $[1, \mathrm{maxlen}(R)]$, and if $q_0 \xrightarrow{P_1 \cdots P_r} q_r$ and $w' \in L^+(R, q_r)$, then $P_1 \cdots P_r w' \in \mathcal{W}(R)$ so $r + |w'| \le \mathrm{maxlen}(R)$.
3. **Rule 3 suffix-reuse, self-loops, repeated nodes, and repeated roles (`PROOF.md` ll. 57–65):**
   - Works on arbitrary (possibly uncountable, cyclic) models $\mathcal{I}$.
   - $r \ge 1$ holds unconditionally because $W(u, R, q_0, C) \subseteq Y(u, R, C)$ implies $W \setminus Y = \emptyset$ and $|W| \le |Y| < n \le N_{\max}$.
   - For $1 \le r < m$, both stopping disjuncts imply $W(z_r, R, q_r, C) \setminus Y(u, R, C) \neq \emptyset$ (since $|W| \ge N_{\max} \ge n > |Y|$ forces $W \setminus Y \neq \emptyset$).
   - Crucially, even when the witnessing path $z_0 \to \dots \to z_r$ revisits vertices ($z_a = z_b$ for $0 \le a < b < r$, e.g., self-loops or cycles) or when $z_r \in \{z_0, \dots, z_{r-1}\}$ or $y \in \Delta'$ already, the DAG property of $\mathcal{G}_R$ forces $q_0, \dots, q_r$ to be pairwise distinct. Hence the keys $(z_j, R, q_j, C)$ ($0 \le j < r$) are pairwise distinct, every $|W(z_j, R, q_j, C)|$ strictly increments by $1$ without exceeding $N_{\max}$, and $y^*$ newly enters $Y(u, R, C)$.
4. **Invariants 1–2, termination, size bound, and soundness (`PROOF.md` ll. 68–88):**
   - **Invariant 1 (out-degree $\le M_0$):** Every atomic edge $(v, w) \in P^{\mathcal{I}'}$ is added solely in Rule 3 with $v = z_j$ ($0 \le j < r$), strictly incrementing a distinct counter $|W(v, R, q_j, C)| \le N_{\max}$. Total out-degree across all roles is $\le |\mathcal{P}(C_0)| \cdot N_{\max} \le 2|C_0|^2 N_{\max}$. (Sanity check: fails as expected for undecidable $\mathcal{ALCQ}(\circ, ^-)$, where adding $(z_{j-1}, z_j) \in (P^-)^{\mathcal{I}'}$ creates an uncharged forward edge $(z_j, z_{j-1}) \in P^{\mathcal{I}'}$, and for $\mathcal{ALCN}(\circ, \sqcap)$, where role intersections cannot decompose into single NFA paths.)
   - **Invariant 2 ($\mathrm{depth}(D) + \mathrm{dist}_{\mathcal{I}'}(x_0, u) \le L$):** Holds across all 4 rules including back-edges/cycles (adding edges only decreases or preserves $\mathrm{dist}_{\mathcal{I}'}$) and for intermediate Rule 3 nodes $z_j$ ($\mathrm{dist}_{\mathcal{I}'}(x_0, z_j) \le \mathrm{dist}_{\mathcal{I}'}(x_0, u) + \mathrm{maxlen}(R) \le L$).
   - **Termination & size bound:** At every finite stage, the BFS tree from $x_0$ of out-degree $\le M_0$ and depth $\le L$ gives $|\Delta'| \le \sum_{d=0}^L M_0^d \le (M_0 + 1)^{L+1} \le (2|C_0|^2 N_{\max} + 1)^{L+1} \le (2|C_0|^2 N_{\max} + 1)^{2L+1}$ (verified including $M_0 = 0, L = 0$). Only the finitely many atomic roles in $C_0$ ever receive edges, and every rule application strictly increases $\sum_u |\Phi(u)| + \sum_P |P^{\mathcal{I}'}|$, forcing finite termination.
   - **Soundness:** Induction on operator height of $D \in \mathrm{cl}(C_0)$ (literals at height $0$) gives $D \in \Phi(u) \implies u \in D^{\mathcal{I}'}$, handling $n = 0$ (both $\ge 0$ and $\le 0$) and monotonicity of $(\circ, \sqcup)$ cleanly.
5. **Decidability & complexity (`PROOF.md` ll. 94–102):**
   - For both unary ($N_{\max} \le |C_0|$) and binary ($N_{\max} \le 2^{|C_0|}$) encodings, with $L \le |C_0|$, $B = (2|C_0|^2 N_{\max} + 1)^{2L+1} = 2^{O(|C_0|^2)}$.
   - Guessing $1 \le m \le B$, $A^{\mathcal{I}'}$, $P^{\mathcal{I}'}$ over the signature of $C_0$, and $x_0 \in [m]$ takes $O(|C_0| B^2) = 2^{O(|C_0|^2)}$ bits; bottom-up Boolean matrix evaluation of sub-roles and counting evaluation of subconcepts runs in $\mathrm{poly}(B, |C_0|) = 2^{O(|C_0|^2)}$ time. Thus satisfiability $\in \mathsf{NExpTime}$ and subsumption $\in \mathsf{co\text{-}NExpTime}$, with $\mathsf{PSpace}$-hardness from $\mathcal{ALC} \subseteq \mathcal{ALCQ}(\circ, \sqcup)$.

---

## 3. Mechanical & Adversarial Verification

- **Author verifier:** Ran `.venv/bin/python -u targets/grandi-cs0308029-alcq-comp-union/verify.py`:
  - Output: `CHECK 1 PASS`, `CHECK 2 PASS`, `ALL CHECKS PASSED` (exit code `0`).
- **AST zero-float / exact-arithmetic check on `verify.py`:**
  - `float literals: []`, `float() calls: []`, `ast.Div: []`.
- **Independent adversarial torture tests** (written in scratch and run via `.venv/bin/python`):
  - Tested 800+ randomized cyclic/self-loop models (including randomized non-shortest, self-intersecting witnessing paths in $\mathcal{I}$, randomized rule ordering, $n = 0$, nested negations, repeated atomic roles, $z_r \in \{z_0, \dots, z_{r-1}\}$, $y \in \Delta'$ already, and forced suffix reuse) asserting the exact tighter out-degree bound $|\mathcal{P}(C_0)| \cdot N_{\max}$, the exact $W(v, R, q, C)$ reachability invariant via `positive_language_reach`, Invariant 2 at every step and on all $\Phi(v) = \emptyset$ intermediate nodes, and soundness on all $D \in \Phi(u)$ as well as $C_0$. All 800+ tests passed with zero failures.

---

## 4. Non-Blocking Defects (No Blocking Defects Found)

1. **Primary-source figure/section citation typos (`TARGET.md` ll. 3, 11, 13; `PROOF.md` l. 3):**
   - `Fig. 2 l. 1876` refers to **Figure 5** (`\label{fig:status}`, `LPAR02ext.tex` ll. 1809–1965; Fig. 2 is the grid diagram at l. 559).
   - `TARGET.md` l. 11 cites `§2 Fig. 1 ll. 488–502, §3.4 ll. 1765–1800`; in `LPAR02ext.tex`, Fig. 1 (ll. 354–397) and Preliminaries (ll. 466–556) are in **§1**, and ll. 1765–1800 are in **§3.1** (there is no §3.4).
   - `TARGET.md` l. 13 writes $\overline{\mathcal{ALCN}}(\circ, \sqcup)$ whereas Grandi's notation (`\ALCNNX`, l. 89) is $\mathcal{ALC\bar N}(\circ, \sqcup)$.
2. **Equality vs. inequality for $\mathrm{depth}(\dot{\neg} D)$ (`PROOF.md` ll. 30, 74):**
   - Line 30 asserts $\mathrm{depth}(\dot{\neg} D) = \mathrm{depth}(D)$ with only $D = (\ge 0\, R. C)$ noted parenthetically, and line 74 writes $\mathrm{depth}(\dot{\neg} C) = \mathrm{depth}(C)$. Equality also fails for Boolean combinations containing $(\ge 0\, R. C)$ (e.g., $D = (\ge 0\, (P \circ Q). A) \sqcap B$ has $\mathrm{depth}(D) = 2$ while $\mathrm{depth}(\dot{\neg} D) = \mathrm{depth}(\bot \sqcup \neg B) = 0$). The true universal statement is $\mathrm{depth}(\dot{\neg} D) \le \mathrm{depth}(D)$, which suffices for Invariant 2.
3. **Undefined $|C_0|$ and implicit step from `2|\mathrm{NNF}(C_0)|` to `2|C_0|^2` (`PROOF.md` ll. 22, 37, 42):**
   - $|C_0|$ is not explicitly defined (standard DL symbol-count or bit-length including role symbols, as in `cs/0308029v1` l. 1599, is needed for $|Q_R| \le |R| + 1 \le |C_0|$ and $|\mathrm{cl}(C_0)| \le 2|C_0|$). Line 22 only states $|\mathrm{cl}(C_0)| \le 2|\mathrm{NNF}(C_0)| = O(|C_0|)$ while line 42 uses $|\mathrm{cl}(C_0)| \le 2|C_0|$ directly. Under standard DL symbol-count/bit-length, both $|\mathrm{cl}(C_0)| \le 2|C_0|$ and $|\mathcal{P}(C_0)| \le |C_0|^2 \le 2|C_0|^2$ hold unconditionally.
4. **Implicit use of DAG-ness of $\mathcal{G}_R$ for self-intersecting paths (`PROOF.md` ll. 65, 68):**
   - When a witnessing path $z_0 \to \dots \to z_r$ revisits a vertex ($z_a = z_b$, $0 \le a < b < r$), the strict $+1$ increment of $|W(z_j, R, q_j, C)|$ for every $0 \le j < r$ and the Invariant 1 out-degree bound rely on $q_0, \dots, q_{r-1}$ being pairwise distinct. This holds unconditionally from $\mathcal{G}_R$ being a DAG (l. 38), though it is not spelled out at ll. 65–68.
5. **Minor exposition / test-comment notes (`PROOF.md` ll. 51, 78, 80–84; `verify.py` ll. 419, 487–494):**
   - `PROOF.md` l. 51 overloads $u$ for a word $u \in L^+(R, q)$ while using $u$ for a domain node $u \in \Delta'$ throughout.
   - `PROOF.md` l. 80 says "structural induction on $D \in \mathrm{cl}(C_0)$" while l. 84 applies the IH to $\dot{\neg} C$ (formally induction on operator height with literals at height $0$).
   - `PROOF.md` l. 78's termination paragraph could explicitly note that only atomic roles occurring in $C_0$ ever gain edges and that every rule application strictly increases $\sum_u |\Phi(u)| + \sum_P |P^{\mathcal{I}'}|$.
   - `verify.py` l. 487 claims to "Exhaustively verify no interpretation on <= 5 elements satisfies unsat_c", whereas ll. 490–494 test only one 4-element interpretation; and l. 419 checks the slightly looser bound `len(cl) * max(g.num_states) * n_max` instead of `|\mathcal{P}(C_0)| * n_max`.

---

## 5. Final Verdict

**`PASS`** — Both Theorem 1 (Bounded Finite Model Property for $\overline{\mathcal{ALCQ}}(\circ, \sqcup)$) and Theorem 2 (Decidability in $\mathsf{NExpTime}$ / $\mathsf{co\text{-}NExpTime}$ under both unary and binary encodings, and $\mathsf{PSpace}$-hardness) are mathematically sound and settle Grandi's open problem from `arXiv:cs/0308029v1` §4 ll. 1987–1990. `verify.py` passes cleanly with zero floats / zero `ast.Div`. Ready for Gate 3 novelty check.
