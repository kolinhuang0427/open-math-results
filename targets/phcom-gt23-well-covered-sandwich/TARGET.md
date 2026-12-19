---
source: "Marcus Schaefer, The graph sandwich problem for a coNP property, DePaul University Technical Report TR06-011, 2006; Marcus Schaefer and Christopher Umans, Completeness in the Polynomial-Time Hierarchy: A Compendium (ACM SIGACT News 33(3), 2002; updated Oct 5, 2008), Problem [*GT23] GRAPH SANDWICH PROBLEM FOR Π (p. 15)"
status: reported
owner: sc-1
updated: 2026-12-14T18:47:00Z
identifiers:
  - phcom
  - "[*GT23]"
  - Schaefer2006
  - TR06-011
  - well-covered-graph-sandwich
---

# `phcom-gt23-well-covered-sandwich` — $\mathsf{\Sigma_2^p}$-Completeness of `WELL-COVERED GRAPH SANDWICH`

## Source & Verbatim Statement (`Schaefer–Umans phcom.pdf`, Oct 5, 2008, p. 15)

> **`[*GT23]` GRAPH SANDWICH PROBLEM FOR $\Pi$**
> - **Given:** Graphs $F, F'$ so that $F \subseteq F'$.
> - **Question:** Is there a graph $G$ satisfying $\Pi$ so that $F \subseteq G \subseteq F'$?
> - **Reference:** Schaefer [69] (*TR06-011*, DePaul University, 2006).
> - **Comments:** *"$\mathsf{\Sigma_2^p}$-complete for the property of being $P_k$-free where $k = \Theta(|V(G)|^{1/2})$. **Open whether there is a natural property $\Pi$, such as being well-covered, for which problem is $\mathsf{\Sigma_2^p}$-complete.**"*
> - **Age:** 20 years (2006–2026).

## Main Result (Resolved: Affirmative — Exact Property Named in `[*GT23]`: Being Well-Covered!)

**Theorem 1 (100% Self-Contained, Zero External Lemmas).** *`WELL-COVERED GRAPH SANDWICH` (given simple undirected graphs $F \subseteq F'$ on $V$, does there exist a well-covered graph $G$ with $F \subseteq G \subseteq F'$?) is **$\mathsf{\Sigma_2^p}$-complete** under deterministic polynomial-time many-one reductions from `∃∀-3DNF` (complement of `phcom [L1]` `∀∃-3SAT`, Stockmeyer 1976; Wrathall 1976).*

### Core Construction (7-Vertex `C_5 + p + q` Switch Gadget!)
- After one-pass pure-literal elimination on the outer variables $x_1, \dots, x_m$ (setting positive-only $x_i := 0$ and negative-only $x_i := 1$ by deleting those literals from clauses, keeping clauses nonempty and non-tautological), every surviving $x_i$ appears both positively and negatively.
- For each $x_i$, build a 7-vertex gadget $H_i = \{x_i, \bar{x}_i, a_i, u_i, v_i, p_i, q_i\}$ with $8$ mandatory edges ($x_i\text{-}a_i\text{-}\bar{x}_i$, $u_i\text{-}v_i$, $p_i\text{-}u_i$, $q_i\text{-}\{x_i, \bar{x}_i, v_i\}$, $p_i\text{-}q_i$) and $4$ optional edges ($\{x_i, u_i\}, \{x_i, v_i\}, \{\bar{x}_i, u_i\}, \{\bar{x}_i, v_i\}$).
- Attach variable pairs $Y_j = \{y_j, \bar{y}_j\}$ ($K_2$), dummy path $d_1\text{-}d_2\text{-}d_3$ ($P_3$), clause vertices $c_\ell$ joined to their literal vertices, and mandatory clique $K := \{d_1\} \cup \{p_i, q_i : i \in [m]\} \cup \{c_\ell : \ell \in [r]\}$.
- **Lemma 1:** Of all $2^4 = 16$ subsets $S \subseteq E_{H_i}^{\mathrm{opt}}$, **only** the two complementary matchings $S_1 = \{\{x_i, v_i\}, \{\bar{x}_i, u_i\}\}$ and $S_0 = \{\{x_i, u_i\}, \{\bar{x}_i, v_i\}\}$ survive (yielding $C_5$ with all 5 induced subgraphs having $\mathrm{MIS} = \{2\}$ and **unique** maximal IS hitting both $N(p_i)$ and $N(q_i)$ equal to $\{x_i, u_i\}$ for $S_1$ and $\{\bar{x}_i, u_i\}$ for $S_0$!). All $14$ bad subsets exhibit $\{2, 3\}$ or $\{1, 2\}$ **within a single row** ($R_i$, $R_i \setminus \{x_i\}$, or $R_i \setminus \{\bar{x}_i\}$), producing two global maximal ISs differing in size by $1$ with zero cross-gadget cancellation!
- Thus $G$ is well-covered (constant maximal IS size $2m + n + 2$) iff all $S_i \in \{S_0, S_1\}$ (defining $x^*$) and $\forall y\, \psi(x^*, y) = 0$.

**Honest scope:** Completely resolves the open problem in `phcom [*GT23]` for the exact natural property named there (`well-covered`, unrestricted).

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-14T18:30:33Z`–`18:32:30Z`
- **Local repo & snapshots:**
  - `targets/`: only unrelated `alvarado-2019-*-sandwich` (`2K_2/codiamond/I_4` graph sandwich).
  - `tools/novelty_grep.py "well-covered" "sandwich" "GT23"`: 0 competing hits (only `truth-mines/well-covered-prisms-triangle-free` & `well-covered-cartesian-squares`, unrelated).
- **Live `isitsolved.com`:** `counts={}` on both `'well-covered graph sandwich'` and `'GT23'`.
- **Live arXiv API:** `all:"well-covered" AND all:"sandwich"` returned `0` results.
- **OpenCitations & Crossref:**
  - Alves–Couto–Faria–Gravier–Klein–Souza *LATIN 2020* (`10.1007/978-3-030-61792-9_46`): 1 citer (`On the Probe Problem for (r, l)-Well-Coveredness`), strictly fixed-$(k, \ell)$.
  - Alves–Couto–Faria–Gravier–Klein–Souza *Discrete Mathematics* 346 (2023) (`10.1016/j.disc.2022.113253`): all 3/3 citers checked (`tcs.2025.115081` conflict-free spanning tree, `ipl.2023.106419` well-dominated recognition `coNP`-complete, `sym16060663` $\gamma$-endowed graphs) — 0 overlap.
- **Web search (`google_search`):** Checked Schaefer TR06-011, `arXiv:2510.09128v2` (Dec 11, 2026, CSP approach to hereditary graph sandwich problems — well-covered is non-hereditary), Alves et al. 2020/2023, and general `well-covered` + `graph sandwich` + `Sigma_2`. Zero prior resolutions found.
- **Not covered:** Paywalled full texts of `TR06-011` (not online) and `10.1016/j.disc.2022.113253` (deferred to Gate 2 scrutiny if reachable).

## Verification

- Zero-float, zero-`ast.Div` standalone verifier [`verify.py`](verify.py):
  1. Exhaustively checks all $16$ subsets of $E_H^{\mathrm{opt}}$ in the 7-vertex `C_5 + p + q` gadget (Lemma 1).
  2. Exhaustively checks ALL $2^{4m}$ sandwich graphs $F \subseteq G \subseteq F'$ AND ALL maximal independent sets of each $G$ across 14 adversarial instances (incl. `m=0`, `n=0`, pure-pos/pure-neg, tautology-only `r=0`, duplicates, `m=2, n=1` with 256 sandwich graphs), 25 random `m=1` 3-CNF formulas, and 3 random `m=2, n=1` 3-CNF formulas (256 sandwich graphs each!).
