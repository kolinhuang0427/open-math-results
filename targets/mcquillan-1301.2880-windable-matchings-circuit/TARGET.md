---
source: "Colin McQuillan, 'Approximating Holant problems by winding' (arXiv:1301.2880v1 [cs.CC], Jan 2013, Abstract L136–138, §1.1–1.2 L368–383 & L421–480, §2.1 L856–871, §6 L2218–2259)"
status: reported
owner: scout-3
updated: 2026-12-19T19:12:30Z
identifiers:
  - "arXiv:1301.2880"
  - "arXiv:1301.2880v1"
  - "matchings circuit"
  - "windable"
  - "even-windable"
---

# Are Windable (or Even-Windable) Functions Equivalent to Matchings Circuits? (`arXiv:1301.2880v1`)

## Verbatim Open Problem (`arXiv:1301.2880v1`, `main.tex`)

Abstract (L136–138):
> We then ask whether windability is equivalent to expressibility by matchings circuits (an analogue of matchgates), and give a positive answer for functions of arity three.

## Exact Definitions (`main.tex` L368–383, L607–613, L856–871, L2220–2259)

- **Windable (`main.tex` L368–383):** For $x \in \{0,1\}^J$, $\mathcal{M}_p(x)$ is the set of partitions of $\{i \in J \mid x_i = 1\}$ into pairs and singletons. A function $F : \{0,1\}^J \to \mathbb{R}_{\ge 0}$ is *windable* if there exist $B(x, y, M) \ge 0$ for all $x, y \in \{0,1\}^J$ and $M \in \mathcal{M}_p(x \oplus y)$ such that:
  1. $F(x) F(y) = \sum_{M \in \mathcal{M}_p(x \oplus y)} B(x, y, M)$ for all $x, y \in \{0,1\}^J$;
  2. $B(x, y, M) = B(x \oplus \mathbf{S}, y \oplus \mathbf{S}, M)$ for all $x, y \in \{0,1\}^J$ and all $S \in M \in \mathcal{M}_p(x \oplus y)$.
- **Even-windable (`main.tex` L856–871):** Same with $\mathcal{M}(x)$ restricted to partitions into **pairs** only (conditions `EW1`, `EW2`).
- **Matchings circuit (`main.tex` L607–613, L2220–2259):** A graph fragment $G = (J^G, V^G, \{J_v^G\}_{v\in V^G}, A^G, E^G)$ (allowing self-loops and parallel internal edges; each external edge is a distinct incidence in $A^G \subseteq J^G$ belonging to a unique $J_v^G$) with non-negative rational edge-weights $w(e) \ge 0$ ($e \in E^G$) and non-negative rational vertex fugacities $\lambda(v) \ge 0$ ($v \in V^G$). Its signature is $\llbracket G \rrbracket(x) = \sum_{F \subseteq E^G} \mathrm{wt}_G(F \cup \{e \in A^G \mid x_e = 1\})$, where $\mathrm{wt}_G(F') = (\prod_{\deg_{F'}(v)=0} \lambda(v))(\prod_{e \in F' \cap E^G} w(e))$ if $\deg_{F'}(v) \le 1$ for all $v \in V^G$, and $0$ otherwise. *(Note: `main.tex` L2229 has the typo "$\deg_F(v) \ge 2$ for all vertices $v$", clarified by L2248–2253 defining $\mathrm{Fugacity}^\lambda_J(x) = 0$ whenever $\sum_{i \in J} x_i \ge 2$.)*

## Scope Note

This refutes the general equivalence between (even-)windability and matchings circuits (in fact, even for symmetric $\{0,1\}$-valued even-windable functions, even up to arbitrary positive scaling, and even allowing arbitrary non-negative real weights and fugacities). It does **not** settle whether *strictly terraced* windable functions (such as $\mathrm{NAE}_k$ for $k \ge 6$, mentioned in `main.tex` L2334) have matchings circuits, nor does it determine the minimum arity $k \in \{4, \dots, 11\}$ where the equivalence first fails.

## Gate 1 Novelty Receipt (`2026-12-19T19:00:19Z`)

- `targets/` & `RESULTS.md`: 0 duplicates (only `mcquillan-1204.5714-terraced-deg2-csp`, unrelated `#CSP` paper).
- `tools/novelty_grep.py "1301.2880" "matchings circuit" "even-windable" "Heilmann" "Even_{4,8}" "McQuillan"`: `0 lines across 0/70 files in 0.04s`.
- `tools/isitsolved_watch.py query --no-fail "1301.2880" "matchings circuit" "windable" "McQuillan"`: `0` hits for `1301.2880` / windable / McQuillan.
- `tools/arxiv_fetch.py`: `all:"matchings circuit" OR all:"even-windable"` (unrelated physics/SIS mixer hits only); `all:"windable" AND (all:"Heilmann" OR all:"stable" OR all:"Hurwitz" OR all:"matching polynomial")` → `0` results.
- OpenAlex (`W1514725634`, 26 citers): inspected all 26 titles (incl. `zenodo.23205293` abstract, unrelated nonnegative hafnian reduction to OpenAI's `#PM` FPRAS); 0 papers address matchings circuits vs. windability via Hurwitz stability.
- Web searches (`"matchings circuit" "windable"`, `"Heilmann-Lieb" "windable"`): 0 prior counterexamples found (McQuillan's 2014 thesis proves only the forward direction "matchings circuit $\implies$ windable").
