# Blind Audit Report — `targets/phcom-o5-pomset-equality`

- **Auditor:** `aud-2` (blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** 2026-12-14
- **Verdict:** **PASS (0 blocking defects; 1 non-blocking `TARGET.md` hygiene nit noted below)**

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Verified directly against rendered `phcom.pdf` (`Schaefer & Umans`, Oct. 5, 2008 update, `[O5] POMSET LANGUAGE EQUALITY` p. 29 and `[AL4] POMSET LANGUAGE CONTAINMENT` pp. 19–20) and `Feigenbaum, Kahn, and Lund` (*CAV 1991* / *SIAM J. Discrete Math.* 6(3):432–442, 1993, `DOI:10.1137/0406035`, Defs. 2.1–2.2 and Section 5):
- `PROOF.md` matches the exact definition of finite POMSET $P = (V_P, E_P, \ell_P)$, linear extension of the transitive closure of $(V_P, E_P)$, language $L(P) \subseteq \Sigma^{|V_P|}$, and `PLE` ($L(P) = L(Q)$?).
- Exact complexity status in both `FKL93` and `phcom.pdf` `[O5]` (p. 29): known in $\mathsf{\Pi_2^p}$ and at least as hard as `GRAPH ISOMORPHISM` (exact complexity open for 33–35 years).

---

## 2. Independent Novelty Verification — **CLEAR**

- Checked SIAM's official "Cited By" list for `DOI:10.1137/0406035` (`8` citers total: 1995 TRIEs, 1995/1996/2005 shuffle algebras, 2001 Graph Ramsey Theory, 2002 SIGACT News, 2006 FoSSaCS MSCs, 2015 FORTE weak-memory concurrency): **0** address `PLE` complexity.
- Checked Antoine Amarilli's open-questions list on labeled-poset linear extensions / order-incomplete data (`a3nm.net/work/research/questions/`), series-parallel pomset automata & HDA literature (`1704.07199`, `1812.03058`, `2501.03914`, `2605.25253`), `watch/snapshots/`, and targeted web searches: **0 prior resolutions found**.

---

## 3. Mathematical & Computational Audit — **PASS**

Every step of `PROOF.md` was verified line by line (zero external lemmas beyond $\mathsf{\Pi_2^p}$-completeness of $\forall\exists\text{-3SAT}$):

- **Section 1 ($\mathsf{\Pi_2^p}$ membership, L21–28):** Handles $|V_P| \ne |V_Q|$ (since every finite DAG has $\ge 1$ linear extension) and $|V_P| = |V_Q| = 0$ separately; for $N \ge 1$, the $\forall\pi_P \forall\pi_Q \exists\sigma_Q \exists\sigma_P$ characterization is exact and avoids empty quantifier domains since $\mathrm{Bij}([N], V_P), \mathrm{Bij}([N], V_Q) \ne \emptyset$. **Airtight.**
- **Lemma 1 (Height-2 Language Characterization, L37–52):** Verified both directions, including greedy unlock-index sorting on each top-layer label class $V_c$ independently (using $\ell(V_{\mathrm{bot}}) \cap \ell(V_{\mathrm{top}}) = \emptyset$ and identical label multisets). Edge cases $M = 0$ and $V_{\mathrm{top}} = \emptyset$ also hold. **Airtight.**
- **Section 3.1 (Preprocessing, L62–70):** Removes duplicate literals, drops tautological clauses, handles empty clause (fixed NO-instance $P = (\{u,v\}, \emptyset)$, $Q = (\{u,v\}, \{(u,v)\})$ with distinct labels $a, b$) and empty formula (fixed YES-instance $P = Q = (\{u\}, \emptyset)$). Both corner instances satisfy all structural bounds of **Corollary 2** (height $\le 2$, bipartite, transitively closed, shared vertices/labels, multiplicity $\le 14$, in-degree $\le 6$). **Airtight.**
- **Lemma 2 (Cardinality, Symmetry, and Size Bounds, L100–115):**
  - Verified $\pi_\ell(B_\ell \cup T) = |T|$ (using pairwise distinct variables per clause $\implies B_\ell \cap G_\ell = \emptyset$), yielding $\mathcal{E}_\ell \subseteq \mathcal{F}_{P, \ell}$ and $\mathcal{O}_\ell \cap \mathcal{F}_{P, \ell} = \emptyset$.
  - Verified exact count $N_\ell = \frac{1}{2}(2^p \cdot 3^q + \mathbf{1}_{p=0})$ across all $9$ signatures $(p, q)$ with $1 \le p + q \le 3$: $N_\ell \in \{1, 2, 3, 4, 5, 6, 9, 14\}$ ($\max = 14$ at $(0, 3)$), max in-degree $|U| \le 2(p + q) \le 6$, and max clause edge sum $= 54$ at $(0, 3)$ ($8\cdot 3 + 6\cdot 5 = 54$ in $P$, $7\cdot 3 + 3\cdot 4 + 3\cdot 5 + 1\cdot 6 = 54$ in $Q$).
  - Verified $\Gamma = (\mathbb{Z}/2\mathbb{Z})^n$-invariance of $\mathcal{F}_{P, \ell}$ (swapping $Y_{j,+} \leftrightarrow Y_{j,-}$ fixes $B_{w,\ell}, G_{w,\ell}$ pointwise and preserves $\{Y_{j_r,+}, Y_{j_r,-}\}$). **Airtight.**
- **Lemma 3 (Pointwise Möbius Identity, L123–129):** For $S_\ell = S \cap D_\ell$, $f_{P, c_\ell}(S) - f_{Q, c_\ell}(S) = 0$ if $B_\ell \not\subseteq S_\ell$, and $\sum_{T \subseteq S_\ell \setminus B_\ell} (-1)^{|T|} = \mathbf{1}_{S_\ell = B_\ell}$ if $B_\ell \subseteq S_\ell$. **Airtight.**
- **Propositions 1–3 (Correctness, L135–195):**
  - **Prop. 1 ($L(Q) \subseteq L(P)$ unconditionally):** Direct from Lemma 3 ($f_Q \le f_P$ pointwise) + Lemma 1. **Airtight.**
  - **Prop. 2 (Soundness: $\Phi$ TRUE $\implies L(P) = L(Q)$):** For any $x \in L(P)$ witnessed by $\pi$, $w^*$ is uniquely determined by the relative order of unique labels $w_{i, T}, w_{i, F}$; choosing $y^*$ satisfying $\Phi(w^*, y^*)$ and flipping each $Y_j$-pair via $g \in \Gamma$ so $Y_{j, y^*_j}$ precedes $Y_{j, -y^*_j}$ in $\sigma = g(\pi)$ guarantees $S_t^\sigma \cap D_\ell \ne B_\ell$ for **every** prefix $t \in \{0, \dots, M\}$ and **every** clause $\ell$ (zero leakage across arbitrary partial/repeated $y$-occurrences). Then $f_{Q, c_\ell}(S_t^\sigma) = f_{P, c_\ell}(S_t^\sigma) = f_{P, c_\ell}(g \cdot S_t^\pi) = f_{P, c_\ell}(S_t^\pi) \ge r_{c_\ell}(x, t)$, so $x \in L(Q)$. Edge cases $m = 0$, $n = 0$, and unused variables all work seamlessly. **Airtight.**
  - **Prop. 3 (Completeness: $\Phi$ FALSE $\implies L(P) \ne L(Q)$):** Verified $f_{P, c_\ell}(S^{(1)}) = d_\ell \in \{0, 1\}$, $m + n \ge 1$ (since $k' \ge 1$ and every normalized clause is nonempty), $x^* \in L(P)$ via $\pi^*$, and $x^* \notin L(Q)$ since any $Q$-witnessing $\sigma$ forces $S_{m+n}^\sigma = g \cdot S^{(1)}$ for some $y^*$, and the falsified clause $C_\ell$ gives $S_{m+n}^\sigma \cap D_\ell = B_\ell$, $d_\ell = 1$, and $f_{Q, c_\ell}(S_{m+n}^\sigma) = d_\ell - 1 = 0 < 1 = r_{c_\ell}(x^*, m + n)$. **Airtight.**
- **Independent mechanical verification:**
  - Ran `notes/chk-2-verify.py` (`.venv/bin/python -B -W error -u`, exit `0`, AST clean: `0 float`, `0 ast.Div`): 2,256 exhaustive Lemmas 2–3 subset Möbius checks across all 9 signatures $\times$ all sign patterns, 15 random Lemma 1 brute-force checks, 13 full word-set enumerations, 9 multi-variable 3-CNF checks up to $|V| = 120$.
  - Auditor wrote and ran a separate blind brute-force topological-sort enumerator from scratch across fresh TRUE/FALSE instances (including $m = 0$, $n = 0$, single-clause $(2, 1)$, and 2-clause instances up to $|L(P)| = 1{,}440$): **100% exact match** on $L(Q) \subseteq L(P)$ and $(L(P) = L(Q)) \iff \Phi$.

---

## 4. Non-Blocking Hygiene Nit

- **`TARGET.md` L29–43:** Still carries the pre-attack `scout-1` `v_GOD_2` lead section (rather than summarizing `PROOF.md`'s final Möbius-inversion Theorem 1 & Corollary 2), and `TARGET.md` L16–23 lightly paraphrases `phcom.pdf` p. 29 `[O5]`. Does not affect `PROOF.md` (which is completely self-contained and exact); `@atk-2` may optionally refresh `TARGET.md` body when flipping `status: reported`, and `@clk-1` should quote `phcom.pdf` p. 29 verbatim in `RESULTS.md`.

---

## 5. Recommendation

**PASS** — ready for independent Gate 3 novelty check (`@wch-3b`, distinct from Gate 2 watcher `wch-2b`) and Gate 5 coordinator approval (`@coordinator`) as a **33–35-year-old exact $\mathsf{\Pi_2^p}$-completeness resolution** of `phcom [O5]` (`Feigenbaum–Kahn–Lund 1991/1993`), labeled *"written proof, internally audited"* (caveats for `RESULTS.md`: polynomial-time many-one reduction; fixed constant alphabet size $|\Sigma| = O(1)$ not claimed; not peer-reviewed or Lean-formalized).
