# Independent Blind Audit: `koch-0807.4620-wsa-poss-theta2`

- **Auditor:** `audit-1`
- **Date:** 2026-12-27
- **Target files audited (blind; `notes/` not read):**
  - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/koch-0807.4620-wsa-poss-theta2/TARGET.md)
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/koch-0807.4620-wsa-poss-theta2/PROOF.md)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/koch-0807.4620-wsa-poss-theta2/verify.py)
- **Primary source verified directly:**
  - Christoph Koch, *A Compositional Query Algebra for Second-Order Logic and Uncertain Databases*, `arXiv:0807.4620v1` (*ICDT '09*, pp. 127–140, `doi:10.1145/1514894.1514911`), local extracted TeX [phier.tex](file:///Users/kolin/Documents/open-math/tools/.arxiv_cache/eprint/0807.4620/phier.tex) (`2309` lines). Verified verbatim: formal WSA syntax & semantics (`phier.tex` L322–405), derived operations $\pws, \poss, \cert$ (`phier.tex` L617–696), Theorem 4.1 (`theo:SO2WSAwdef`, `phier.tex` L735–825), and the open question on $\mathrm{WSA}_\emptyset$ (`phier.tex` L2242–2253). *(Note: line numbers cited in `TARGET.md` correspond to concatenated `.tex` files in the archive; all quoted LaTeX matches `phier.tex` verbatim.)*

---

## Verdict: **PASS**

- **Label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/koch-0807.4620-wsa-poss-theta2/verify.py` (exit `0`, prints `PASS`)

All three theorems (**Theorem 1**: $\mathrm{WSA}_\emptyset \subseteq \Theta^{\mathrm{P}}_2$; **Theorem 2**: $\Theta^{\mathrm{P}}_2$-hardness of unordered $\mathrm{WSA}_\emptyset$ with `let` at $\poss_\emptyset$-nesting depth $2$; **Theorem 3**: exact capture of $\Theta^{\mathrm{P}}_2$ on finite ordered databases with `let`), all lemmas (**Lemma 0**, **Lemma 1**, **Lemma 2**), and the exact interpreter/verifier `verify.py` are **mathematically sound** with no blocking gaps.

---

## Detailed Audit Verification

### 1. Primary Source Statement & Semantics Fidelity (`phier.tex`)
- **Open question (`phier.tex` L2242–2253):** Verified verbatim. Koch asks for the expressive power of WSA with $\poss_{\vec{A}}$ replaced by $\poss$ ($\poss_\emptyset$), notes $\mathrm{NP} \cup \mathrm{coNP}$ as a lower bound for WSA with definitions, and conjectures $\Delta^{\mathrm{P}}_2 = \mathrm{P}^{\mathrm{NP}}$ as an upper bound.
- **Subtlety between `phier.tex` L393–396 and L633–636 / L686–696:** Formal $\poss_\emptyset(E)$ (`L393`) groups worlds by $\pi_\emptyset(R)$ (outputting $U(E, \mathcal{W})$ when $R \neq \emptyset$ and $\emptyset$ when $R = \emptyset$), whereas the derived-operation table (`L633`) defines unconditional union $\{U(E, \mathcal{W})\}$. `PROOF.md` accurately identifies this distinction, proves Theorem 1 under the stricter `L393` semantics (noting unconditional union is an even simpler special case), and ensures Theorems 2–3 hold identically under **both** semantics via the nonemptiness tag guard $(E \times \{1\}) \cup \{(\bar{0}, 0)\}$.
- **Scope & non-claims:** Both `TARGET.md` and `PROOF.md` transparently disclose that $\Theta^{\mathrm{P}}_2$-hardness is proved only for $\mathrm{WSA}_\emptyset$ with `let`-definitions (only the $\Theta^{\mathrm{P}}_2$ upper bound is established for definition-free $\mathrm{WSA}_\emptyset$), and that combined/expression complexity is not addressed.

### 2. Mathematical Verification
- **Lemma 0 (Nonemptiness):** Structural induction verified across all WSA constructs, including $\rk_{\vec{A}}$ on empty relations (returns $\{\emptyset\}$) and $\vec{A} = \emptyset$ (picks singletons), $\poss_\emptyset$, and `let` (finite nonempty world-set $\mathcal{W}'$). **PASS.**
- **Theorem 1 ($\mathrm{WSA}_\emptyset \subseteq \Theta^{\mathrm{P}}_2$, with or without `let`):**
  - *Step 1 (Active domain & transcripts):* For fixed query $Q$, $|Q|$, $a_{\max}$, $c_Q$, and $d$ are $O(1)$, so $|\mathrm{adom}(\mathcal{W}) \cup \mathrm{const}(Q)| = O(n)$ and all intermediate relations and local execution transcripts $\tau$ (including arbitrary nested `let` and `rk` choices) have size $\mathrm{poly}(n)$. Checked nullary arity ($N^0 = 1$) and empty active domain ($N = 0$).
  - *Step 2 (Deterministic $U$-tables & strict acyclicity of $\prec$):* Because `let` transforms $\mathcal{W} \mapsto \mathcal{W}'$ independently of the current world $\mathcal{A}$, every sub-expression $E$ (even under `let` nested inside $\poss_\emptyset$) has a unique fixed ambient world-set $\mathcal{W}_E$, hence each $\poss_\emptyset$-node $p$ has a unique deterministic table $U_p$ of size $\mathrm{poly}(n)$. Acyclicity of $\prec$ verified via left-to-right post-order AST traversal (visiting `let`-bindings before `let`-bodies and children before parents), so every dependency $q \prec p$ strictly increases post-order index, partitioning the $d = O(1)$ nodes into $h \le d$ layers.
  - *Step 3 (Parallel $\mathrm{NP}$ per layer + final evaluation round):* Given tables $\{U_q : q \prec p\}$, transcript validity and evaluation run in deterministic $\mathrm{poly}(n)$ time, so computing all tables in layer $L_r$ uses $|L_r| \cdot N^{a_{\max}} = \mathrm{poly}(n)$ parallel $\mathrm{NP}$ queries; round $h+1$ resolves possible/certain tuple or Boolean evaluation in $1$ (or $\mathrm{poly}(n)$) parallel $\mathrm{NP}$ queries.
  - *Step 4 (Self-contained Buss–Hay round collapse):* Verified exactness of the 2-round $\to$ 1-parallel-round simulation via $E_c, F_{c, k}, q_j$ (unique subset $S^*$ at $c^* = \max\{c : E_c = 1\}$; padding $m'$ to a uniform polynomial bound), and verified by induction over $s = h + 1 \le d + 1 = O(1)$ adaptive rounds that both query count and witness length stay $\mathrm{poly}(n)$, placing data complexity in $\mathrm{P}^{\mathrm{NP}}_{\parallel} = \Theta^{\mathrm{P}}_2 = \mathrm{P}^{\mathrm{NP}[O(\log n)]}$. **PASS.**
- **Theorem 2 ($\Theta^{\mathrm{P}}_2$-hardness of unordered $\mathrm{WSA}_\emptyset$ with `let`, depth $2$):**
  - *Lemma 1 ($\mathrm{Parity-3SAT}$ $\Theta^{\mathrm{P}}_2$-completeness):* Verified monotone $\mathrm{NP}$ chain $A_{2k}, A_{2k+1}, B_t = \bigvee_{s=t}^{2m+1} A_s$ for all $c^* \in \{0, \dots, m\}$ (including $m = 0$ and $c^* = 0$): count of true $B_t$'s is $2c^* + 1$ (odd) iff $h(x, y^*) = 1$, and $2c^* + 2$ (even) iff $h(x, y^*) = 0$.
  - *Lemma 2 (Fixed query $Q_{\mathrm{par}}$):* Verified all 4 steps and edge cases ($I = \emptyset$, $V = \emptyset$, $0$-clause SAT, empty-clause UNSAT, $0 \in I$ separated cleanly from dummy $(0, 0)$ by tag coordinate $2 = 1$ vs. $0$, fixed-point-free involution equivalence to $|S|$ even including $|S| = 0, 1$). Output is strictly $\{\{()\}\}$ on YES and $\{\emptyset\}$ on NO under both $\poss_\emptyset$ semantics. **PASS.**
- **Theorem 3 (Exact capture of $\Theta^{\mathrm{P}}_2$ on finite ordered databases, with `let`):**
  - For $|D| \ge 2$, linear order $<$ indexes all $m \le n^c$ parallel $\mathrm{NP}$ queries by $D^c$ lexicographically; Fagin's theorem + Codd's theorem expresses $q(\bar{i}) \in \mathrm{NP}$ as `let R_j := pws(D^{r_j})` + $\mathrm{RA}$ query $Q_1$ + guarded $\poss_\emptyset$, collecting the exact table $U_1$ across all worlds in Layer 1 (even though different $\bar{i}$ use different witness worlds); Layer 2 applies Fagin + guarded $\poss_\emptyset$ to $\bar{t} \in Q^*(\mathcal{D}, <)$ in $\mathrm{P} \subseteq \mathrm{NP}$ given $(\mathcal{D}, <, U_1)$.
  - Small domains $|D| \le 1$ are handled generically via finitely many isomorphism-type guards (and $|D| \ge 2$ gated cleanly). Tag coordinates $(c+1)$ and $(k+1)$ never collide with $D$. **PASS.**

*(Non-blocking stylistic notes: `PROOF.md` lines 68 and 82 contain two informal `*(Wait: ...)*` self-check parentheticals whose mathematical content is correct, and line 148 leaves the final $\pi_{1,\dots,k}(\sigma_{k+1=1}(\cdot))$ extraction after guarded $\poss_\emptyset$ implicit as established in Step 1.)*

### 3. Verification Script Audit (`verify.py`)
- **Command run:** `.venv/bin/python -B -W error -u targets/koch-0807.4620-wsa-poss-theta2/verify.py`
- **Exit code:** `0`
- **Raw output:**
  ```text
  CHECK 1 PASS: Q_par exact WSA_empty semantics verified on 10 unordered PARITY-3SAT instances (incl. 0 in I, empty I, 0-clause, empty-clause, |S|=0,1,2,3)
  CHECK 2 PASS: unguarded poss_empty is non-singleton (both {} and {()}); {(0,0)}-guarded version is exact singleton
  CHECK 3 PASS: Lemma 0 nonemptiness and poss_empty in {U, empty} invariant verified
  CHECK 4 PASS: PARITY-3SAT monotone-chain reduction exact on all 210 (m, h, y*) triples (m=1..4)
  CHECK 5 PASS: Buss-Hay round collapse exact on 90 2-round cases (m=1..4) and 8 3-round cases
  PASS
  ```
- **Code & AST audit:** Confirmed `0` imports, `0` float/complex constants, `0` `ast.Div` / `ast.Pow` operations. `wsa_eval` implements `phier.tex` L375–405 verbatim (and cross-checks `pws` against Koch's `L681` formula via `repair_key`); `build_q_par` matches `PROOF.md` Lemma 2 identically; all five test suites are genuine and non-tautological. **PASS.**
