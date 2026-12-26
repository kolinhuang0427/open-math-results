---
title: "Elementarity of the First-Order Theory of One-Step Semi-Thue Rewrite Graphs"
status: reported
outcome: proved
source: "S. Göller and M. Lohrey, The Complexity of the First-Order Theory of Ground Tree Rewrite Graphs, Logical Methods in Computer Science 10(1:7), 2014, pp. 1–33 (§7, p. 31)"
identifiers: ["doi:10.2168/LMCS-10(1:7)2014", "arXiv:1107.0919v4", "lmcs:1223"]
vor_url: "https://lmcs.episciences.org/1223"
vor_pdf_url: "https://lmcs.episciences.org/1223/pdf"
vor_pdf_sha256: "1a79c5956ba7cadd127b24f96a51489f0d25477d12de05de40d20e0675504c0d"
license: "CC BY-ND 2.0"
published: "2014-02-12"
area: "Logic in computer science / rewriting systems / complexity"
problem_type: "YES/NO (elementary vs non-elementary complexity)"
owner: scout-1
updated: "2026-12-26T20:47:16Z"
---

# Elementarity of the First-Order Theory of One-Step Semi-Thue Rewrite Graphs

## Problem Statement

A finite *semi-Thue system* (word rewrite system) $\mathcal{R} \subseteq \Sigma^* \times \Sigma^*$ over a finite alphabet $\Sigma$ induces the directed *one-step rewrite graph* $\mathfrak{G}(\mathcal{R}) = (\Sigma^*, \to_{\mathcal{R}})$, where $u \to_{\mathcal{R}} v$ if and only if there exist $x, y \in \Sigma^*$ and a rule $(\ell, r) \in \mathcal{R}$ such that $u = x \ell y$ and $v = x r y$. Its first-order theory $\mathrm{FO}(\mathfrak{G}(\mathcal{R}))$ is the set of all first-order sentences over the signature $\{\to_{\mathcal{R}}\}$ (with equality) that hold in $\mathfrak{G}(\mathcal{R})$ (uniformly: given $(\mathcal{R}, \varphi)$, decide whether $\mathfrak{G}(\mathcal{R}) \models \varphi$).

In *The Complexity of the First-Order Theory of Ground Tree Rewrite Graphs* (*LMCS* **10**(1:7), 2014), Göller and Lohrey establish that the uniform first-order theory of ground tree rewrite graphs lies in $\mathrm{ATIME}(2^{2^{\mathrm{poly}(n)}}, O(n))$ (with a fixed graph hard for $\mathrm{ATIME}(2^{2^{\mathrm{poly}(n)}}, \mathrm{poly}(n))$). In §7 (p. 31), they state verbatim:

> "A complexity gap in this context exists for the first-order theory of the one-step rewrite graph of a semi-Thue system (word rewrite system): It is known to be 2EXPSPACE-hard and decidable but it is not known to be elementary [26]. One may try to tackle this problem using techniques similar to those used in this paper."

(Here `[26]` is D. Kuske and M. Lohrey, *Decidable first-order theories of one-step rewriting in trace monoids*, *Theory Comput. Syst.* **38**(1):39–81, 2005.)

**Target question (YES/NO):** Is the first-order theory of the one-step rewrite graph $\mathfrak{G}(\mathcal{R}) = (\Sigma^*, \to_{\mathcal{R}})$ of a finite semi-Thue system $\mathcal{R}$ *elementary* — i.e., does there exist a constant $c \in \mathbb{N}$ such that $\mathrm{FO}(\mathfrak{G}(\mathcal{R}))$ is decidable in $c$-fold exponential time/space (uniformly in $(\mathcal{R}, \varphi)$, or for every fixed $\mathcal{R}$) — or is it non-elementary (requiring a tower of exponentials in $|\varphi|$)?

*(Note: §7 p. 31 also separately mentions bisimilarity of two trees in a ground tree rewrite graph and the complexity gap `PSPACE` vs `coNEXP` for bisimilarity against a finite system; this target isolates solely the semi-Thue one-step FO theory elementarity question.)*

## Why This Matters

- For ground tree rewrite graphs (which generalize pushdown graphs), Göller and Lohrey pinned the FO theory down to the elementary class $\mathrm{ATIME}(2^{2^{\mathrm{poly}(n)}}, O(n))$, while adding a single regular unary predicate yields non-elementary complexity.
- For semi-Thue systems, one-step rewriting is length-shifting yet strictly local (each step modifies a single factor of bounded length), placing $\mathrm{FO}(\mathfrak{G}(\mathcal{R}))$ right on the boundary between Ferrante–Rackoff / locality-based elementary decision procedures and automatic-structure / Stockmeyer non-elementary lower bounds.

## Result Summary

**Answer: PROVED (YES — elementary).** The uniform first-order theory of the **rule-labelled** one-step semi-Thue rewrite graph $\mathfrak{G}_{\mathrm{lab}}(\mathcal{R}) = (\Sigma^*, \mathcal{R}, \{\xrightarrow{r} \mid r \in \mathcal{R}\})$ — and hence the unlabelled graph $\mathfrak{G}(\mathcal{R}) = (\Sigma^*, \to_{\mathcal{R}})$ — belongs to

$$\mathrm{ATIME}\!\left(2^{2^{2^{O(n)}}},\, O(n)\right) \subseteq \mathbf{3EXPSPACE} \subseteq \mathbf{4EXPTIME},$$

where $n = |\mathcal{R}| + |\varphi|$ (covering erasing rules $\ell \to \varepsilon$, inserting rules $\varepsilon \to r$, identity rules $\ell \to \ell$, and degenerate cases, as well as every fixed $\mathcal{R}$). Full proof in [PROOF.md](PROOF.md).

1. **Remark 2 (Obstructions to naive $O(RM)$-gram compression):** Two explicit counterexamples show why naive bounded-gram deletion fails: on $x = \mathdollar 0^N$, $B_3(x)$ defines the full strict linear order $(\{0, \dots, N-1\}, <)$ with $O(1)$ quantifiers; and on $x_{\mathrm{yes}} = a 0^L b \# a 0^L c \# d 0^L b$ vs. $x_{\mathrm{no}} = a 0^L c \# d 0^L b$, $B_2$ detects long-range pairing across $0^L$ under $\{0 \to e,\, 0 \to f,\, ae \to Ae,\, fb \to fB,\, e0 \to e,\, 0f \to f\}$.
2. **Two-stage compression (Lemmas 1–3 & Claim 3.1):** Lemma 1 gives a local patch decomposition ($s \le R$, $\sum |I_j| \le RM$, $\sum |\beta_j| \le RM$); Lemma 2 establishes shift-induced periodicity on untouched middle segments; Claim 3.1 uses Fine–Wilf to ensure $2P_{\max}$-trimmed interiors are disjoint; and Lemma 3 contracts long maximal periodic runs into macro-symbols before applying marked $W_0$-gram cycle deletion and pumping (preserving exact counts $< T_0$ and $\ge T_0$ for all $W \le W_0$).
3. **Lemma 4 & Theorem 1 (Bounded-length reduction & ATM procedure):** A two-level Ehrenfeucht–Fraïssé equivalence on $\mathcal{B}_R(x)$ (with predicates $d_{\le 2R}$, $V_{t-1} = 4V_t$, $W_Q = 10RV_0$, $W_{t-1} = 8W_t$, non-periodic anchor margin $W_Q - 4RM - 2R \ge (2R+1)(V_0 + 4P_{\max})$, and packing margin $8R^2M + 22RM + 4M < V_Q - RM$) reduces quantifier evaluation to words of length $\le N_i$ ($r_i = 5^{k-i}$, $H_i = B_{\mathrm{big}} + 4r_iM$, $N_i = H_1 + i(4r_1M + B_{\mathrm{big}}) \le 2^{2^{2^{O(n)}}}$), yielding the $\mathrm{ATIME}(2^{2^{2^{O(n)}}}, O(n))$ algorithm.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/goller-lohrey-lmcs2014-semithue-fo-elem/verify.py
```

Verbatim stdout:
```text
R1_HYPERCUBE_OK lengths=1..4 total_verts=30 total_edges=49
R2_COMM_OK lengths=2..5 components=18 max_diam=6
R3_FIB_LEN_CHANGING_OK weights=1..8 fib_sizes=[1, 2, 3, 5, 8, 13, 21, 34] edges=294
LEMMA1_PATCH_OK states_checked=696
LEMMA2_AND_FW_OK l2_hits=80 max_runs_checked=80
LEMMA3_DEBRUIJN_OK orig=27 comp=17 pump=21 pats=24
REMARK2_OBSTRUCTIONS_OK linear_order_pairs=8 pair_sep=True
THEOREM1_MARGINS_OK configs=125
AST_SELF_AUDIT=PASS nodes=5969
ALL_CHECKS_PASSED
```

`verify.py` uses only pure exact-integer arithmetic and imports only `ast` and `sys` (zero floats, division, floor division, exponentiation, modulo, bitwise, or shift operations, checked with tightened `AugAssign`/`complex`/banned-call AST audit). In addition to the three canonical one-step rewrite graph slices ($R_1, R_2, R_3$), it checks Lemma 1 patch decomposition (`696` states across $R_3$ and an erasing/inserting system), Lemma 2 shift-induced periodicity and Claim 3.1 Fine–Wilf disjointness (`80` hits/runs), Lemma 3 cycle deletion and pumping (`24` patterns), the Remark 2 obstructions (`8` linear-order pairs across $N=6,7$ and pair separation in $B_2$), Lemma 4 equality/edge/$d_{\le 2}$ BFS sanity checks, and Theorem 1 arithmetic margins (including the $W_Q = 10RV_0$ anchor margin) across `125` parameter triples.

## Scope and Non-Claims

- **Proved result:** The uniform (and every fixed-$\mathcal{R}$) first-order theory of the one-step rewrite graph $\mathfrak{G}(\mathcal{R}) = (\Sigma^*, \to_{\mathcal{R}})$ — and of the rule-labelled graph $\mathfrak{G}_{\mathrm{lab}}(\mathcal{R})$ — of any finite semi-Thue system $\mathcal{R} \subseteq \Sigma^* \times \Sigma^*$ is **elementary**, lying in $\mathrm{ATIME}(2^{2^{2^{O(n)}}}, O(n)) \subseteq \mathbf{3EXPSPACE} \subseteq \mathbf{4EXPTIME}$.
- **Not claimed:** This proof does **not** close the gap between the known $\mathbf{2EXPSPACE}$-hardness lower bound and the $\mathrm{ATIME}(2^{2^{2^{O(n)}}}, O(n))$ / $\mathbf{3EXPSPACE}$ upper bound, and does **not** apply to trace monoids (known non-elementary by Kuske–Lohrey 2005), semi-Thue graphs with regular unary predicates or transitive closure $\to_{\mathcal{R}}^*$, or the separate §7 p. 31 bisimilarity questions for ground tree rewrite graphs.
- This proof, target document, and `verify.py` are **not externally peer-reviewed** and **not formalized in Lean 4**.
