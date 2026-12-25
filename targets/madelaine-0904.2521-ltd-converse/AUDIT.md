# Adversarial Audit Report: `madelaine-0904.2521-ltd-converse`

- **Auditor:** `audit-4` (blind Pro audit)
- **Date (UTC):** 2026-12-25
- **Verdict:** **`PASS`**

## Executive Summary

We audited [TARGET.md](file:///Users/kolin/Documents/open-math/targets/madelaine-0904.2521-ltd-converse/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/madelaine-0904.2521-ltd-converse/PROOF.md), and [verify.py](file:///Users/kolin/Documents/open-math/targets/madelaine-0904.2521-ltd-converse/verify.py) against the primary source `arXiv:0904.2521v2` (Florent R. Madelaine, *LMCS* **5**(2:13):1–25, June 2, 2009, `RestrictedDualities.tex`), ran the target verifier, and wrote and executed an independent zero-shared-code verification script in `/tmp`.

The entire proof is **mathematically sound, self-contained, and faithful to the primary source**:
- Proposition 3.7, Remark 3.8, and all underlying definitions (finite relational signature $\sigma$, Gaifman graph $\mathcal{G}_S$, $\mathrm{clos}(F, \sigma)$, tree-depth $\mathrm{td}(S)$, low tree-depth decomposition of structures) match `RestrictedDualities.tex` verbatim, and the editorial disclosure regarding the missing "radius at most $r$" clause on p. 7 of `lmcs5_2_13.pdf` is accurate.
- Lemmas 1–3, the Main Theorem (Claims 1 and 2, giving $\nabla_r(G_S) \le \binom{q(p)}{\min(p, q(p))}(p - 1)$ with $p = (2r + 1)(a - 1) + 1$ for $a \ge 2$ and $\nabla_r(G_S) = 0$ for $a \le 1$), and Sharpness Remarks 1–3 hold across all edge cases ($a \le 1$, $r = 0$, $s = 0$ or $t = 0$, $q < p$, $|S| < q$, $|S| = 0$, repeated entries in tuples, and witnessing tuples whose auxiliary vertices lie outside $P_i$).
- Both `verify.py` (AST-clean, zero floats/divisions) and our independent zero-shared-code script passed all checks cleanly.

*(Two minor non-blocking editorial observations are listed in §4; neither affects validity.)*

---

## 1. Primary-Source Verification (`arXiv:0904.2521v2`)

Downloaded and unpacked `https://arxiv.org/e-print/0904.2521` (`RestrictedDualities.tex`, `\def\doi{5 (2:13) 2009}`, published Jun. 2, 2009):
- **Signature & structures (§1.1, `RestrictedDualities.tex:339–340`):** Finite relational signature $\sigma$; finite $\sigma$-structures. Matches `PROOF.md`.
- **Bounded expansion (§1.2–1.3, `RestrictedDualities.tex:506–515, 575–603`):** Confirmed that `RestrictedDualities.tex:506–515` omits "of radius at most $r$" when informally recalling $\nabla_r(G)$ from Nešetřil–Ossona de Mendez [27]; `TARGET.md` and `PROOF.md` transparently disclose this and use the standard radius-$\le r$ definition of $\nabla_r(G)$ from [27].
- **Tree-depth & elimination trees (§3.1, `RestrictedDualities.tex:902–981`):** $\mathrm{clos}(F, \sigma)$ contains all tuples whose vertex set forms a chain under the ancestor partial order $\le_F$; height counts vertices on a longest root-to-leaf path (single vertex = height 1, line 1019); Lemmas 3.1 and 3.2 equate elimination trees of connected $S$ and $\mathcal{G}_S$. Exact match.
- **Low tree-depth decomposition, Proposition 3.7, and Remark 3.8 (§3.3, `RestrictedDualities.tex:1180–1208`):**
  > *"We adopt a definition of low tree-depth decomposition of structures that seems more natural than a definition that would involve the Gaifman graph (we require only a vertex partition). We do not know whether our definition is more general or not (in other words, does the converse implication in the previous result hold?)."*
  Exact verbatim match. Also note that for $|S| < q$, any injective map $c : |S| \to [q]$ automatically satisfies $\mathrm{td}(S[U_I]) \le |U_I| \le |I| \le p$, so requiring nonempty parts whenever $|S| \ge q$ vs. allowing empty parts makes no difference to the theorem.

---

## 2. Step-by-Step Proof Verification

- **Lemma 1 ($\mathrm{td}(G_S) = \mathrm{td}(S)$):** Sound. Follows componentwise from Madelaine's Lemmas 3.1 and 3.2 (and even more directly, $S \subseteq \mathrm{clos}(F, \sigma) \iff E(G_S) \subseteq E(\mathrm{clos}(F))$ for every rooted forest $F$ on $|S|$, because in any poset a subset of pairwise comparable elements is a chain).
- **Lemma 2 (Minor-monotonicity of tree-depth):** Sound. Vertex deletion preserves the ancestor order $\le_F$ and does not increase height; edge contraction of $\{x, y\} \in E(G)$ with $x <_F y$ deletes $y$, reattaches children of $y$ to $\mathrm{parent}_F(y)$, identifies $x$ with $z_{xy}$, and preserves comparability of every incident edge (if $y <_F w$ then $x <_F w$ by transitivity; if $w <_F y$ then $w, x$ both lie on the linearly ordered chain of proper ancestors of $y$, so they are comparable in $F'$). Iterating over vertex deletions and spanning-tree contractions yields $\mathrm{td}(G | \mathcal{Q}) \le p$.
- **Lemma 3 ($|E(H)| \le (p - 1)|V(H)|$):** Sound. Orienting every edge toward its proper ancestor gives out-degree $\le p - 1$ at every vertex.
- **Main Theorem — Claim 1 ($v_i, v_j \in W_e$ and $|W_e| \le p = (2r + 1)(a - 1) + 1$):** Sound for all $a \ge 2, r \ge 0$, including $s = 0$ and/or $t = 0$. The ordered tuple-support sequence $A_1, \dots, A_{s+1+t}$ has $|A_\ell| \le a$ and $|A_\ell \cap A_{\ell-1}| \ge 1$ for every $\ell \ge 2$, yielding $|W_e| \le a + (s + t)(a - 1) = (s + t + 1)(a - 1) + 1 \le (2r + 1)(a - 1) + 1 = p$.
- **Main Theorem — Claim 2 ($|E_I| \le (p - 1) m$ for every $I \in \binom{[q]}{k}$):** Sound, including the critical subtlety for arity $a \ge 3$: a tuple $\bar{t}^{(i)}_{e,\nu}$ witnessing an internal edge $\{x_{\nu-1}, x_\nu\}$ of $G_S[P_i]$ may contain auxiliary vertices $z \notin P_i$. Because `PROOF.md` includes the **entire** tuple support $\mathrm{supp}(\bar{t}^{(i)}_{e,\nu})$ in $W_e \subseteq U_I$ and defines $P_i^{(I)}$ as the connected component of $v_i$ in $G_{S_I}[P_i \cap U_I]$ (taking the Gaifman graph of $S_I = S[U_I]$ *first*, then restricting the graph to $P_i \cap U_I$), the tuple survives in $S_I$, keeping $\{x_{\nu-1}, x_\nu\} \in E(G_{S_I}[P_i \cap U_I])$ and $u_i \in P_i^{(I)}$. Together with $\{u_i, u_j\} \in E(G_{S_I})$ and disjointness of $\{P_i^{(I)}\}_{i \in M_I}$, this yields an injection $E_I \hookrightarrow E(G_{S_I} | \mathcal{Q}_I)$, and Lemmas 1–3 give $|E_I| \le (p - 1)|M_I| \le (p - 1)m$. Summing over $\binom{[q]}{k}$ proves $\nabla_r(G_S) \le \binom{q(p)}{\min(p, q(p))}(p - 1)$.
- **Sharpness Remarks 1–3:** All verified exact: (1) over $\sigma_\infty = \{R_n\}$, $S_n = ([n], \{(1, \dots, n)\})$ has $G_{S_n} = K_n$ ($\nabla_0 = (n - 1)/2 \to \infty$) yet $p$-LTD decompositions with $q(p) = p + 1$; (2) a chain of $2r + 1$ $a$-hyperedges sharing only consecutive backbone vertices has exact size $(2r + 1)(a - 1) + 1$ and is broken by deleting any single vertex; (3) the $q < p$ case gives $k = q$, $\binom{q}{k} = 1$, and $\nabla_r(G_S) \le p - 1$.

---

## 3. Mechanical Verification & Independent Zero-Shared-Code Check

### Target Verification Script

Command:
```bash
.venv/bin/python -B -W error -u targets/madelaine-0904.2521-ltd-converse/verify.py
```
Raw output (exit code 0):
```text
AST_CLEAN
LEMMA2_LEMMA3_OK forests=205 del_checks=555 contract_checks=1135
WITNESS_PACKING_OK cases=46 minor_edges=575 block_checks=118
SHARPNESS_OK inf_sig_checks=160 tight_witness_deletions=47
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Check (`/tmp/audit4_madelaine_independent.py`)

Wrote a zero-shared-code script testing:
1. AST purity of `verify.py` (zero floats, complex, `ast.Div`).
2. Direct verification of Lemma 1 ($\mathrm{td}(S) = \mathrm{td}(G_S)$) directly from Madelaine's hypergraph root-deletion $\mathcal{H}_S \setminus \{r\}$ definition across 40 mixed-arity structures (arities $0..4$, including repeated entries in tuples and disconnected/empty structures).
3. Direct multi-branch contraction check of Lemma 2 ($\mathrm{td}(G | \mathcal{Q}) \le \mathrm{td}(G)$) and Lemma 3 across 50 random graphs via exact tree-depth computation.
4. **Adversarial Claim 2 external-vertex test:** constructed a ternary structure where internal path edges of $P_0, P_1$ are witnessed by tuples whose third vertex lies in a distinct branch set $P_2$, confirming that $G_{S[P_0 \cap U_I]}$ loses the edge while `PROOF.md`'s $G_{S_I}[P_0 \cap U_I]$ preserves connectivity and the Claim 2 minor edge.
5. End-to-end verification of the Theorem bound on $a = 1$ and genuine $p$-LTD-colored ternary structures ($r = 0, q = 4 \ge p = 3$ and $r = 1, q = 4 < p = 7$).

Raw output (exit code 0):
```text
[OK] verify.py AST purity confirmed.
[OK] Lemma 1 verified directly from Madelaine's H_S \ {r} definition across 40 mixed/repeated-entry structures.
[OK] Lemma 2 (multi-branch G | Q) and Lemma 3 verified across 50 graphs.
[OK] Claim 2 external-vertex witness edge case: G_{S_I}[P_i & U_I] succeeds where G_{S[P_i & U_I]} would fail.
[OK] End-to-end global bound verified (a=1; a=3 r=0 q=4>=p=3; a=3 r=1 q=4<p=7, td=4).
ALL INDEPENDENT MADELAINE-0904.2521 AUDIT CHECKS PASSED.
```

---

## 4. Minor Non-Blocking Notes

1. **`PROOF.md` Lemma 2 (last paragraph):** Once all edges of a spanning tree of $G[Q_i]$ are contracted (discarding self-loops as they arise), every non-tree edge with both endpoints in $Q_i$ has already become a self-loop and been discarded, so the trailing clause *"and deleting any remaining non-tree edges whose endpoints lie in the same $Q_i$"* is redundant (harmless).
2. **`verify.py` docstring (line 6 vs. line 108):** Module docstring says *"up to size 5"* while `verify_lemma2_and_lemma3()` enumerates all forests of sizes `1..4` (`range(1, 5)`) plus 60 sampled forests of sizes `8, 10, 12` (harmless; code comment at line 99 accurately says `n = 1..4`).
