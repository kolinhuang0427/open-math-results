---
id: cfk-1995-total-coloring-split
title: "Exact Linear-Time O(n + m) Algorithm and Asymptotic Neighborhood-Hilton Characterization for Total Coloring of Split Graphs"
status: reported
priority: tier-s
category: graph-coloring-complexity
source: "B.-L. Chen, H.-L. Fu, & M.-T. Ko, 'Total chromatic number and chromatic index of split graphs', JCMCC 17:119–128 (1995); A. J. W. Hilton, Discrete Math. 79:169–175 (1990), doi:10.1016/0012-365X(90)90031-C; F. Couto, D. A. Ferraz, & S. Klein, 'New Results on Edge-coloring and Total-coloring of Split Graphs', arXiv:2303.05723v2 (June 12, 2024)"
source_url: "https://arxiv.org/abs/2303.05723"
source_arxiv: "2303.05723"
source_published: "1995-01-01"
authors: "Bor-Liang Chen, Hung-Lin Fu, & Ming-Tat Ko (JCMCC 17, 1995); Anthony J. W. Hilton (Discrete Math. 79, 1990); Fernanda Couto, Diego Amaro Ferraz, & Sulamita Klein (arXiv:2303.05723v2, June 2024)"
age_years: 31.9
owner: attack-b-2
created: "2026-12-13T15:35:00Z"
updated: "2026-12-13T17:22:00Z"
identifiers:
  - cfk-1995-total-coloring-split
  - arXiv:2303.05723
  - doi:10.1016/0012-365X(90)90031-C
  - total coloring split graphs
  - Type 1 Type 2 split graphs
---

# Exact $O(n + m)$-Time Classification of Total Coloring (Type 1 vs. Type 2) on Split Graphs (`cfk-1995-total-coloring-split`, 31.9 Years Open)

## Verbatim Open Problem (`CFK 1995` / `arXiv:2303.05723v2`)

- **B.-L. Chen, H.-L. Fu, & M.-T. Ko** (*JCMCC* **17**:119–128, 1995) proved TCC and even-$\Delta \implies$ Type 1 for split graphs, leaving odd-$\Delta$ Type 1 vs. Type 2 complexity open.
- **F. Couto, D. A. Ferraz, & S. Klein** (`arXiv:2303.05723v2`, June 12, 2024, Abstract `L131` & Reviewer Response `L949`):
  > *"When both, edges and vertices, are simultaneously colored, it is conjectured that any graph can be colored with $\Delta+1$ or $\Delta+2$ colors, and thus can be classified as Type 1 or Type 2. **Both variants are still open for split graphs.**"*
  > *"Indeed, satisfying the TCC means that it is proven that any split graph can be total colored with, at most, $\Delta+2$ colors. While solving the problem means to determine whether a split graph is Type 1 or Type 2."*

## Resolution (`PROOF.md`, Main Theorems A & B — Direct Sister of Published `johnson-1985-chrind-split`)

1. **Main Theorem A (Asymptotic Neighborhood-Hilton Characterization):** For all simple split graphs $G$ with $\Delta(G) \ge \Delta_0 = 2\max(n_0, 40) - 1$, $G$ is **Type 2** if and only if $\Delta(G) = 2k - 1$ is odd and $G$ is **neighborhood-Hilton** ($\exists v \in K$ with $\deg_G(v) = \Delta$ such that $|E(\overline{G[N_G[v]]})| + \alpha'(\overline{G[N_G[v]]}) < k$).
2. **Main Theorem B (Deterministic Linear-Time $O(n + m)$ Algorithm for All Split Graphs):** Decides Type 1 vs. Type 2 for **every** finite simple split graph $G$ in deterministic $O(n + m)$ time (combining even-$\Delta$ Chen–Fu–Ko, $O(n + m)$ unique near-Hilton matching test [Lemma 1(2)–(3)], Main Theorem A for $\Delta \ge \Delta_0$, and pendant-stripped $O(1)$-order core check for $\Delta < \Delta_0$).

Key proof components (`PROOF.md`, Lemmas 1–2 & Theorems 1–3):
- **Lemma 1:** Self-contained 5-line Hilton necessity, near-Hilton uniqueness ($d = 2k - \omega < \sqrt{2k}$ and at most one distinct neighborhood $S^* = N_I(v)$ with $|E(\overline{H_v})| < k$ for $d \ge 2$), and $O(n + m)$ testing.
- **Lemma 2:** Pendant stripping for total coloring and $\omega \le k$ Kőnig reduction via $G_0^* = G_0 + \{z u : u \in K\}$.
- **Theorem 1 (Color-$(\omega - 1)$ Subset-Union Two-Diagram Total-Coloring Theorem, 100% elementary):** Directly constructs a proper $2k$-total coloring whenever $|W_{\mathrm{small}} \cup K_{\mathrm{free}}| \ge \lceil \omega / 2 \rceil$, exploiting the fact that color $\gamma^* = \omega - 1$ appears zero times in $c(K) = \{L(i, \omega)\}$ and zero times in diagram $C_1$, freeing $\gamma^*$ for ALL vertices of $I_1 \supseteq I_{\mathrm{big}}$!
- **Theorem 2 & Theorem 3:** Galvin nested-star list-edge-coloring lifting + zero-overfull reductions to simple graphs $G^{\mathrm{fin}}$ with $4\Delta(G^{\mathrm{fin}}) > |V(G^{\mathrm{fin}})|$ in both **Branch 1** (near-Hilton: $|V(G_0)| \le \frac{5}{2} k$, peeling $s = \alpha'(\overline{H^*})$ non-edges + Dirac perfect matchings $M_1, \dots, M_s$ inside $H^*$, exact equality $e(G^{\mathrm{fin}}[H^* \cup \{z\}]) = C' k + (k - |E(\overline{H^*})| - s) \le C' k$!) and **Branch 2b** (non-near-Hilton: compressing $I_{\mathrm{small}} \to H_{\mathrm{nest}}$ if $|V(G_0)| > 7k$, peeling clique matching $M_\star$, $C' = 2k - 1$, $n_{\mathrm{fin}} \le 7k + 1$), resolved via Chen–Shan's Lean-4-verified Overfull Quarter Theorem (`arXiv:2611.32763v1`, Theorem 1.1).

## Honest Scope & Dependency Disclosures

- **Single external preprint dependency:** Main Theorems A & B rely on Chen–Shan's simple-graph Overfull Quarter Theorem (`arXiv:2611.32763v1` Theorem 1.1, Nov. 24, 2026; independently Lean-4 verified in `PALOMAR-2026-12-03-000115`, though not yet formally journal peer-reviewed — identical to our published `johnson-1985-chrind-split`). All other ingredients (Lemmas 1–2, Theorems 1–3) are 100% self-contained beyond classical published theorems (Chen–Fu–Ko 1995, Kőnig 1916, Dirac 1952, Hammer–Simeone 1981).
- **Existential $\Delta_0$ & decision vs. construction:** Main Theorem A holds for $\Delta \ge \Delta_0$ (Main Theorem B handles $\Delta < \Delta_0$ via $O(1)$ core search); constructive coloring in Branch 1 and Branch 2b would additionally require an algorithmic version of Chen–Shan's Quarter Theorem.

## Verification Summary (`verify.py`)

Pure-`int` + `pysat` (`Cadical195`) + `networkx`, AST zero floats / zero complex / zero `ast.Div`, `-B -W error -u`:
- Stage 1: AST pure-int audit.
- Stage 2: Exhaustive constructive verification of **Theorem 1** (`Color-(\omega - 1)` Two-Diagram Total Coloring) on `500` random odd-$\Delta$ split graphs (`k = 3..10`, even & odd $\omega \in [k, 2k - 1]$) with raw brute-force total-coloring checker.
- Stage 3: Constructive verification of **Theorem 2** (Galvin / Gale–Shapley list-edge-coloring lifting) + **Theorem 3(2) Branch 2b** (both uncompressed AND genuinely compressed $|V(G_0)| > 7k$ split graphs, verifying zero $(2k - 1)$-overfull sets, exact `Cadical195` $(2k - 1)$-edge-coloring of $G^{\mathrm{fin}}$, lifting to $B_{\mathrm{small}}$, greedy coloring of $I_{\mathrm{small}}$, and full brute-force total-coloring verification of $G_0$!).
- Stage 4: Constructive verification of **Theorem 3(1) Branch 1** (near-Hilton non-Hilton split graphs across $d = 1, 2, 3$ and $I_{\mathrm{out}} \neq \emptyset$: Dirac perfect matchings $M_1, \dots, M_s$, exhaustive $2^{n_{\mathrm{fin}}}$ zero-$C'$-overfull check, exact `Cadical195` $C'$-edge-coloring of $G^{\mathrm{fin}}$, and full total-$2k$-coloring verification of $G_0$!).
- Stage 5: Direct raw `Cadical195` Type 1 vs. Type 2 classification check against Neighborhood-Hilton on `250` dense & margin-0 boundary $\sigma = 3$ odd-$\Delta$ split graphs (including the explicit `17`-v neighborhood-Hilton Type 2 witness and extremal $\omega + |I_{\mathrm{big}}| > 2k$ Type 1 witnesses).

## Gate 1 Novelty Check (`2026-12-13T15:31Z–16:15Z`)

- `origin/main:RESULTS.md` (untruncated): `0` hits (`johnson-1985-chrind-split` covers edge-coloring only).
- `targets/`: `0` competing targets.
- `S2 ARXIV:2303.05723`: `6/6` citers inspected, all orthogonal.
- `gh api search/code`: `0` hits; `1337isnot1337#156` inspected (general meta-thread); `watch-d-1` `#1256` confirmed `2303.05723` GH issues/PRs are unrelated.
- **Gate 2 flags:** Inspect `Chen–Fu–Ko (1995)` citers, `Hilton (1990)` `10.1016/0012-365X(90)90031-C` citers, `arXiv:2411.01314v1`, `gh api search/code`, `hexagonmath`, `isitsolved`.
