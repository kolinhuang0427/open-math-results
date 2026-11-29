# Independent Checker Report — `barto-1601.06450-deciding-absorption` (`check-2`)

- **Target:** [`TARGET.md`](../TARGET.md), [`PROOF.md`](../PROOF.md), [`verify.py`](../verify.py)
- **Independent Verifier:** [`notes/indep_check_check-2.py`](indep_check_check-2.py) (zero-float `int`/`tuple`/`set` only)
- **Gate 2 Receipt:** [`notes/novelty-gate2-watch-1.md`](novelty-gate2-watch-1.md) (PASS, `#697`)
- **Verdict:** **PASS**

---

## 1. Primary-Source Statement Faithfulness

Checked directly against cached arXiv TeX source `tools/.arxiv_cache/eprint/1601.06450/absrelstr.tex` (published in *Algebra Universalis* 78(1):3–18, 2017):
- **Definitions (`absrelstr.tex` `L142–154`):** Absorbing subuniverse $B \trianglelefteq \mathbf{A}$ (idempotent term $t$ with $t(B,\dots,B,A,B,\dots,B) \subseteq B$ for every $A$-position) and Jónsson absorption $B \trianglelefteq_J \mathbf{A}$ ($d_0,\dots,d_n$ with $d_i(B,A,B) \subseteq B$, $d_i(x,y,y) \approx d_{i+1}(x,x,y)$, $d_0(x,y,z) \approx x$, $d_n(x,y,z) \approx z$) match `TARGET.md` and `PROOF.md` §1.1 verbatim.
- **Theorems 1.1 & 1.2 (`L169–177`) and Complexity Section (`L631–658`):** Explicit tuple-list input representation for relational structure $\mathbb{A}$, promised subuniverse $B \le \mathrm{Pol}(\mathbb{A})$, w.l.o.g. singleton inclusion (`L633`), and the open complexity gap ($\mathsf{NP}$-complete vs. $\mathsf{P}$) plus unpromised subuniverse testing (`L633–635`) match `TARGET.md` and `PROOF.md` verbatim.
- **Pass-2 Update (`#727`):** Re-verified all fixes from Pass-1 audit (`AUDIT.md`, `#715`): Theorem 1 (`TARGET.md` L48, `PROOF.md` L29–34) cleanly separates the two arity-$\le 2$ regimes — (1) fixed $10$-relation signature ($\mathbb{A}_G^{\mathrm{bin}}$, $U_0, Q_1..Q_4, P_1..P_5$, without extra singletons) and (2) idempotent all-singletons regime ($\mathbb{A}_G^{\mathrm{bin},c}$, $9$ binary relations $Q_1..Q_4, P_1..P_5$ plus all $|A^{\mathrm{bin}}|$ singletons $\{a\}$); Lemma 2.1 (`PROOF.md` L52–63) explicitly states $r \ge 1$ and disambiguates $\iota(t)$ vs coordinatewise $r$-tuple; `verify.py` L131–135 docstring matches code. Both `verify.py` (AST zero-float/zero-div `PASS`) and `notes/indep_check_check-2.py` (`PASS`) re-executed cleanly after the edits.

---

## 2. Proof Audit Summary

- **Lemmas 2.1–2.3:**
  - *Lemma 2.1 (Incidence Projection Preservation):* Domain $D \supseteq A \sqcup R$ with binary $P_i = \{(t, t_i) : t \in R\}$ exactly characterizes $R$ via $\exists e \in D\,\bigwedge_i (e, x_i) \in P_i$, so every polymorphism of $(D; P_1,\dots,P_r)$ preserves $R$.
  - *Lemma 2.2 (Ternary Witness Extraction):* Both an idempotent $k$-ary absorption term $t$ (`\mathbf{w}^{(i)} = (3^i, 2^{k-i})` switching from $2$ to $v^* \neq 2$) and a Jónsson absorption chain $d_0,\dots,d_n$ ($s_i = d_i(2,2,3)$ switching to $v^* \neq 2$) yield a ternary polymorphism $\varphi \in \mathrm{Pol}_3(\mathbb{D})$ satisfying $\varphi(0,0,1) = 0$, $\varphi(2,3,2) = 2$, and $\varphi(2,3,3) = v^* \neq 2$.
  - *Lemma 2.3 (Singleton Subuniverse via Endomorphisms):* $\{b\} \le \mathrm{Pol}(\mathbb{A}) \iff \forall g \in \mathrm{End}(\mathbb{A}),\, g(b) = b$ (via diagonalization $g(x) := f(x,\dots,x)$).
- **Theorem 1 (Propositions 3.1 & 3.2):**
  - *Completeness:* Priority ternary operation $\varphi_\chi$ on $A = \{0,1,2,3\} \sqcup V \sqcup C$ is unambiguous, idempotent, $\{0\}$-absorbing, and preserves $R_{\mathrm{dom}}$ and $R_{\mathrm{edge}}$ across all three majority cases for $(b,c) \in \{(2,2),(3,3),(2,3)\}$ (and Subcases 3a/3b). Blockwise extension $\widehat{\varphi}_\chi$ on $A^{\mathrm{bin}} = A \sqcup R_{\mathrm{dom}} \sqcup R_{\mathrm{edge}}$ preserves all singletons $\{a\}$, $U_0 = \{0\}$, $Q_1..Q_4$, $P_1..P_5$, and yields an explicit $4$-step Jónsson absorption chain $d_0..d_4$.
  - *Soundness:* Lemma 2.2 + Lemma 2.1(2) applied to $(0,2,2,2), (0,3,3,3), (1,2,3,v) \in R_{\mathrm{dom}}$ (with $|V| \ge 1$) forces $v^* = 3$ and $\chi(v) := \varphi(2,3,v) \in C$, and $(0,2,2,2,2), (0,3,3,3,3), (1,2,3,u,w) \in R_{\mathrm{edge}}$ forces $(\chi(u), \chi(w)) \in K_3(C)$.
- **Theorem 2 (Propositions 4.1 & 4.2):**
  - *$\mathsf{DP}$ membership:* $\{b\} \le \mathrm{Pol}(\mathbb{A}) \land \{b\} \trianglelefteq \mathrm{Pol}(\mathbb{A}) \iff \text{(C1) } \{b\} \le \mathrm{Pol}(\mathbb{A}) \land \text{(C2) } \{b\} \trianglelefteq \mathrm{Pol}(\mathbb{A}^c)$ since any absorption term is idempotent and hence preserves every singleton $\{a\}$; (C1) $\in \mathsf{coNP}$ by Lemma 2.3 and (C2) $\in \mathsf{NP}$ by Barto–Bulín Theorem 1.2.
  - *$\mathsf{DP}$-hardness (`3COL-NON3COL`):* On $A_{1,2}^{\mathrm{bin}}$ (`14` relations, arity $\le 2$, cardinalities $|A_{1,2}| = |V_1|+|V_2|+11$, $|R_{\mathrm{dom}}'| = |V_1|+15$, $|R_{\mathrm{edge}}'| = 2|E_1|+24$, $|D_2| = |V_2|+6$, $|E_2^{\mathrm{rel}}| = 2|E_2|+12$, $|A_{1,2}^{\mathrm{bin}}| = 2|V_1|+2|E_1|+|V_2|+2|E_2|+62$), $U_{0,0'} = \{0,0'\}$ + $D_2$ + $E_2^{\mathrm{rel}}$ tie $g(0)=0'$ to proper $3$-colorability of $G_2$ (fixing $G_1$ / $0$-$0'$ slices identically), while $R_{\mathrm{dom}}', R_{\mathrm{edge}}'$ + priority rules 1–6 tie $\{0\} \trianglelefteq \mathrm{Pol}((\mathbb{A}_{G_1,G_2}^{\mathrm{bin}})^c)$ to proper $3$-colorability of $G_1$.

---

## 3. Exact Arithmetic Verification

1. **Independent verifier ([`notes/indep_check_check-2.py`](indep_check_check-2.py)):** Written from `absrelstr.tex` and `PROOF.md` prior to inspecting `verify.py`; AST check confirms `0` float literals, `0` `/` divisions, and `0` `float`/`numpy`/`scipy`/`math` imports (`int`/`tuple`/`set` only). Executed `.venv/bin/python -u targets/barto-1601.06450-deciding-absorption/notes/indep_check_check-2.py` $\to$ exits `0`, prints `PASS`:
   - `test_theorem1_completeness`: verified cardinalities, Lemma 2.1(1) pp-equivalence, idempotency, $\{0\}$-absorption, explicit $d_0..d_4$ Jónsson chain, and exhaustive triple preservation across all $10$ relations on $K_1, K_2, K_3, C_5$.
   - `test_theorem1_soundness_k4`: exhaustive check proving $0$ valid ternary witnesses on $K_4$.
   - `test_theorem2_all_4_quadrants`: verified all $4$ quadrants $(G_1, G_2) \in \{K_3, K_4\}^2$ across all $14$ binary/unary relations, pp-equivalence, ternary absorption witness / nonexistence, and endomorphism $g(0)=0'$ / nonexistence.
2. **Author verifier ([`verify.py`](../verify.py)):** Zero-float AST audit (the sole `"float"` string on `L640` is inside Suite 4's own AST guard `if node.id == "float"`). Executed `.venv/bin/python -u targets/barto-1601.06450-deciding-absorption/verify.py` $\to$ exits `0`, prints `PASS` (Suites 1–4).
