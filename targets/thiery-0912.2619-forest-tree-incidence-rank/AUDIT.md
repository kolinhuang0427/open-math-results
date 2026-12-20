# Blind Adversarial Pro Audit (`audit-2`) — `thiery-0912.2619-forest-tree-incidence-rank`

- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Auditor:** `audit-2` (`auto` / blind Pro; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-4.md`, `notes/novelty-gate3-watch-1.md`, and extracted primary `.tex` source `0912.2619.src` [`main.tex`]; zero scout/triage commentary read)
- **Target:** Nicolas M. Thiéry, *"Algèbre combinatoire et effective: des graphes aux algèbres de Kac, via l'exploration informatique"*, HDR thesis (defended `2008-12-10`, **18.0 yrs**; `arXiv:0912.2619v1`, `2009-12-14`, **17.0 yrs**; `HAL:hal-00632268`), §1.1.2 **`Conjecture 1.4`** (`main.tex` L1464–1478, *"ma conjecture préférée"*, `SuiteSparse JGD_Forest/TF19`)
- **Claimed Resolution:** **PROVED (`TRUE`)** unconditionally over every field $\mathbb{F}$ of characteristic $0$ or characteristic $p \ge n$ for all $n \ge 2$ (vacuously for $n \in \{0, 1\}$), for **both** the labeled forest–tree incidence matrix $M_n$ and the unlabeled occurrence-count matrix $\widetilde{M}_n$.

---

## 1. Exact Primary-Statement & Numbering Verification (`CHARTER.md` L15)

Independently extracted `main.tex` (`5,182` lines) from `tools/.arxiv_cache/eprint/0912.2619.src` and verified verbatim:

- **Shared `[theorem]` counter & numbering:** Shared across 15 environments (`conjecture`, `question`, `theorem`, etc.); in Chapter 1 (`L1243`), Section 1.1 (`L1275`), Subsection 1.1.2 (`L1402`), the numbered items are `Question 1.1` (`L1305`), `Conjecture 1.2` (`L1323`), `Question 1.3` (`L1384`), and **`Conjecture 1.4`** (`L1464–1478`). Matches `TARGET.md` verbatim.
- **Field & normalization context:** `main.tex` L1431 sets the field context over $\mathbb{C}$ (char $0$), and `fig.incidence.arbres` (`L1491–1516`) gives the $6 \times 6$ unlabeled matrix whose column sums all equal $5 = n - 1$, confirming exact subgraph-count normalization $\tilde{m}_{[F], [T]} = |\{F' \in [F] : E(F') \subseteq E(T)\}| = |\{e \in E(T) : T - e \cong F\}|$.
- **Complete exact-statement settlement:** Proves full row rank for both $M_n$ and $\widetilde{M}_n$ for every $n \ge 2$ over every field with $\operatorname{char}(\mathbb{F}) = 0$ or $\operatorname{char}(\mathbb{F}) \ge n$ (strictly generalizing char $0$).

---

## 2. Line-by-Line Adversarial Mathematical Audit of `PROOF.md`

- **Transpose formulation (`L26–37`):** For each $T \in \mathcal{T}(V)$, spanning forests $F \in \mathcal{F}(V)$ with $E(F) \subseteq E(T)$ biject with $e \in E(T)$ via $e \mapsto T - e$, so $(M_V^T v)(T) = \sum_{e \in E(T)} v(T - e)$. Injectivity of $M_V^T$ is equivalent to $(\star_V)$ and depends only on $|V|$. Airtight.
- **Base case $n = 2$ (`L39–41`):** $\mathcal{F}(V) = \{(V, \emptyset)\}$, $\mathcal{T}(V) = \{(V, \{\{x,y\}\})\}$, $M_2 = (1)$, holds over every field. Airtight.
- **Inductive hypothesis (`L43–50`):** $\operatorname{char}(\mathbb{F}) = 0$ or $\ge n$ implies $\operatorname{char}(\mathbb{F}) = 0$ or $\ge n - 1$, so $(\star_{V'})$ holds on every $(n-1)$-element set $V'$. Airtight.
- **Lemma 1 — Leaf-reattachment invariance (`L52–80`):**
  - Given $F \in \mathcal{F}(V)$ with $\deg_F(w) = 1$, unique neighbor $u_1$, and any $u_2 \in V' := V \setminus \{w\}$: $F' := F - w \in \mathcal{F}(V')$ (acyclic on $n-1$ vertices, $n-3$ edges), and for any $H' \in \mathcal{F}(V')$ and $u \in V'$, attaching degree-$1$ vertex $w$ to $u$ creates no cycles and yields $H' + \{w, u\} \in \mathcal{F}(V)$ (even when $u_2$ lies in the other component of $F$, and verbatim at $n = 3$ where $F' = (V', \emptyset)$).
  - For every $T' \in \mathcal{T}(V')$ and $u \in V'$, $T := T' + \{w, u\} \in \mathcal{T}(V)$ satisfies $T - \{w, u\} = T' \sqcup \{w\}$ (independent of $u$) and $T - f = (T' - f) + \{w, u\}$ for $f \in E(T')$. Thus $\sum_{f \in E(T')} g_u(T' - f) = -v(T' \sqcup \{w\})$. Subtracting $u = u_2$ from $u = u_1$ cancels the RHS and yields $\sum_{f \in E(T')} (g_{u_1} - g_{u_2})(T' - f) = 0$ for all $T' \in \mathcal{T}(V')$.
  - Induction hypothesis $(\star_{V'})$ gives $g_{u_1} = g_{u_2}$, hence $v(F) = g_{u_1}(F') = g_{u_2}(F') = v(\widetilde{F})$. **100% airtight (no field division used).**
- **Lemma 2 — Transitivity of leaf-reattachments (`L82–105`):**
  - **Stage 1 (`L92`):** Every $F \in \mathcal{F}(V)$ has exactly $2$ tree components $C_1, C_2$. While $\min(|C_1|, |C_2|) \ge 2$, the smaller tree $C_2$ has $\ge 2$ leaves; reattaching a leaf $w \in C_2$ to $u \in C_1$ ($u \neq w$) keeps both components trees and strictly decreases $\min(|C_1|, |C_2|)$ by $1$, terminating at $T \sqcup \{z\}$. Airtight.
  - **Stage 2 (`L94–97`):** Maintaining components $A \ni z^*$ and $B \ni z$, while $|A| \ge 2$ the tree $A$ has $\ge 2$ leaves, so there is a leaf $w \in A \setminus \{z^*\}$; reattaching $w$ to $z \in B$ ($z \neq w$) keeps $z^* \in A \setminus \{w\}$ and strictly decreases $|A|$ by $1$, terminating at $T_1 \sqcup \{z^*\}$ (valid uniformly at $n = 3$ in $1$ step). Airtight.
  - **Stage 3 (`L99–104`):** $\Phi(T_1) = \sum_{x \in V \setminus \{z^*\}} \operatorname{dist}_{T_1}(x, r) \ge n - 2$ with equality iff $T_1 \sqcup \{z^*\} = F^*$. While $\Phi(T_1) > n - 2$, a maximizer $w$ has $d := \operatorname{dist}_{T_1}(w, r) \ge 2$ and must be a leaf of $T_1$ (any neighbor other than its $r$–$w$ predecessor would have distance $d + 1$). Reattaching $w$ to $r \in V \setminus \{z^*, w\}$ leaves $z^*$ isolated, leaves every $r$–$x$ path ($x \neq w$) unchanged (since leaf $w$ lies on no such path), and strictly reduces $\Phi(T_1)$ by $d - 1 \ge 1$, terminating at $F^*$. Airtight.
- **Conclusion of Inductive Step (`L106–112`):** Lemmas 1–2 imply $v \equiv c$ constant on $\mathcal{F}(V)$; applying `(1)` to any $T \in \mathcal{T}(V)$ gives $(n - 1) c = 0$. Since $\operatorname{char}(\mathbb{F}) = 0$ or $\ge n$, $n - 1 \neq 0$ in $\mathbb{F}$, so $c = 0$ and $v \equiv 0$. **100% airtight.**
- **Part 2 — Unlabeled Case (`L116–130`):** Pullback $v(F) := \tilde{v}([F])$ yields $(M_n^T v)(T) = \sum_{[F]} |\{F' \in [F] : E(F') \subseteq E(T)\}| \tilde{v}([F]) = (\widetilde{M}_n^T \tilde{v})([T]) = 0$ without dividing by $n!$ or $|\operatorname{Aut}(F)|$. Part 1 gives $v = 0$, hence $\tilde{v} = 0$ since every orbit is nonempty. Representative independence verified. **100% airtight.**
- **Remarks 1–3 (`L134–138`):** Characteristic sharpness ($p \mid (n-1) \implies \mathbf{1} \in \ker M_n^T$), $|\operatorname{Aut}(F)|$ divisibility / embedding-count normalization (including $p = n = 2$ edge case for $\overline{K_2}$), and $|\mathcal{F}_n| \le |\mathcal{T}_n| = n^{n-2}$ are all verified exact.

---

## 3. Verification & Clean-Room Adversarial Execution

1. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/thiery-0912.2619-forest-tree-incidence-rank/verify.py` → **exit `0`**, `ALL 4 SUITES PASSED` (`Suite 1`: 36/36 `fig.incidence.arbres`, `det = -60`; `Suite 2`: labeled $M_2..M_6$ ranks + small-$p$ drops; `Suite 3`: unlabeled $\widetilde{M}_2..\widetilde{M}_6$ full row rank; `Suite 4`: Lemma 2 connectivity `n=3..5`).
2. **External AST audit of `verify.py`:** `EXT_AST_BAD: []`, `POW_CALLS: []` (zero imports, zero `ast.Div`, `ast.Pow`, `float`, `complex`, or `pow`).
3. **Independent clean-room zero-float adversarial verifier** (`scratch/audit_thiery0912.py`, independent Prüfer-code tree generation, AHU canonical forest encoding, fraction-free Bareiss determinants, sparse $\mathbb{F}_p$ elimination, AND direct execution of the constructive 3-stage Lemma 2 algorithm from every forest in $\mathcal{F}_n$; `.venv/bin/python -B -W error -u`): **exit `0`**:
   - `[AST] self_ast_audit PASSED (zero Div/Pow/float/complex/pow)`
   - `[TEX] Section 1.1 numbered items: [(1305, 'question', '1.1'), (1323, 'conjecture', '1.2'), (1384, 'question', '1.3'), (1464, 'conjecture', '1.4')]`
   - `[FIG] PASSED: All 36/36 parsed entries of fig.incidence.arbres match; Bareiss det(M~_6) = -60`
   - `[LEMMA2] PASSED: Constructive 3-stage algorithm transforms all 3/3 forests in F_3 (max_steps=1), 15/15 in F_4 (max_steps=4), and 110/110 in F_5 (max_steps=6) to F*, verifying Phi decreases by exactly dist[w] - 1 at every Stage 3 step`
   - `[RANKS] PASSED: Prufer-built M_2..M_6 exact ranks & drops verified; unlabeled |det(M~_n)| = {2: 1, 3: 2, 4: 3, 5: 8, 6: 60}`

---

## 4. Defects & Disposition

- **Blocking defects:** None (`0`).
- **Minor defects:** None (`0`; note `TARGET.md` L77 already matches `verify.py`'s exact scope `n=2..6` subgraph-count & connectivity `n=3..5`).
- **Gate 3 novelty status:** `watch-1` posted Gate 3 FINAL novelty `PASS` (`#1992`, `notes/novelty-gate3-watch-1.md`; role separation verified: `watch-1` $\notin$ `{scout-2, check-2, watch-4}`).
- **Final Verdict:** **`PASS`** — ready for `@coordinator` final approval and promotion to `RESULTS.md` (note `TARGET.md` L3 `status: claimed` → `reported` at sign-off).
