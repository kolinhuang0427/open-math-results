---
source: "Tomoyuki Yamakami, 'Oracle Pushdown Automata, Nondeterministic Reducibilities, and the CFL Hierarchy over the Family of Context-Free Languages', arXiv:1303.1717v2 [cs.FL] (May 23, 2015; extended abstract in Proc. SOFSEM 2014, LNCS 8327:514–525, doi:10.1007/978-3-319-04298-5_45), Section 7 ('Challenging Open Problems', Open Problem 2, WEB-posting-CFL-hierarchy-II-2015.tex line 1957)"
status: reported
owner: scout-2
updated: 2026-12-19T21:14:47Z
identifiers:
  - "arXiv:1303.1717v2"
  - "arXiv:1303.1717"
  - "doi:10.1007/978-3-319-04298-5_45"
  - "SOFSEM 2014 LNCS 8327:514-525"
  - "CFL hierarchy random oracle generic oracle"
---

# Target: Relativized CFL Hierarchy Under Random and Generic Oracles (`arXiv:1303.1717v2` §7, Open Problem 2)

## Exact Primary Statement

From Tomoyuki Yamakami, *"Oracle Pushdown Automata, Nondeterministic Reducibilities, and the CFL Hierarchy over the Family of Context-Free Languages"*, `arXiv:1303.1717v2` (`WEB-posting-CFL-hierarchy-II-2015.tex`, Section 7 "Challenging Open Problems", Item 2, lines 1956–1957; 13.7 years since v1 `2013-03-07`):

> "2. *Relativization.*
> In Section \ref{sec:BPCFL}, we have constructed oracles, which present us interesting relativized worlds. It is of great importance to develop a full theory of relativization founded on various types of $\mathrm{CFL}$-reducibility. Prove that the $\mathrm{CFL}$ hierarchy is an infinite hierarchy relative to random oracles and generic oracles."

Relativized CFL hierarchy definition (`WEB-posting-CFL-hierarchy-II-2015.tex`, Section 5.2, lines 1645–1646):

> "Relative to oracle $A$, a *relativized CFL hierarchy* $\{\Delta_k^{\mathrm{CFL}, A}, \Sigma_k^{\mathrm{CFL}, A}, \Pi_k^{\mathrm{CFL}, A} \mid k \in \mathbb{N}^+\}$ consists of the following language families:
> $\Delta_1^{\mathrm{CFL}, A} = \mathrm{DCFL}_T^A$, $\Sigma_1^{\mathrm{CFL}, A} = \mathrm{CFL}_T^A$, $\Pi_k^{\mathrm{CFL}, A} = \mathrm{co}\text{-}\Sigma_k^{\mathrm{CFL}, A}$, $\Delta_{k+1}^{\mathrm{CFL}, A} = \mathrm{DCFL}_T(\Sigma_k^{\mathrm{CFL}, A})$, and $\Sigma_{k+1}^{\mathrm{CFL}, A} = \mathrm{CFL}_T(\Pi_k^{\mathrm{CFL}, A})$ for all indices $k \ge 1$."

## Settlement Summary

**`PROVED` (unconditional, for all binary oracles $A \subseteq \{0, 1\}^*$):**

1. **General Relativized Collapse Transfer (self-contained):** For every oracle $A \subseteq \{0, 1\}^*$ and every $k \ge 1$,
   $$\Sigma_k^{\mathrm{CFL}, A} = \Sigma_{k+1}^{\mathrm{CFL}, A} \implies \Sigma_k^{\mathrm{P}, A} = \Sigma_{k+1}^{\mathrm{P}, A} \quad (\text{hence } \mathrm{PH}^A = \Sigma_k^{\mathrm{P}, A}).$$
   Equivalently, $\Sigma_k^{\mathrm{CFL}, A} \subsetneq \Sigma_{k+1}^{\mathrm{CFL}, A}$ for all $k \ge 1$ whenever $\mathrm{PH}^A$ is infinite.
2. **Random Oracles:** Combining (1) with Rossman–Servedio–Tan (`arXiv:1504.03398v1`, FOCS 2015, Theorem `thm:random-oracle`: with probability $1$, a random oracle $R \subseteq \{0, 1\}^*$ satisfies $\Sigma_d^{\mathrm{P}, R} \subsetneq \Sigma_{d+1}^{\mathrm{P}, R}$ for all $d \in \mathbb{N}$), **with probability $1$, a random oracle $R \subseteq \{0, 1\}^*$ satisfies $\Sigma_k^{\mathrm{CFL}, R} \subsetneq \Sigma_{k+1}^{\mathrm{CFL}, R}$ for all $k \ge 1$**.
3. **Generic Oracles:** Deduced directly from `RST15` `thm:random-oracle` via decidable dense sets $D_{d, i, r} \subseteq \{0, 1\}^*$ in Cohen forcing, every **weakly $1$-generic** oracle $G \subseteq \{0, 1\}^*$ (hence every $1$-generic, $n$-generic, Cohen-generic, and arithmetically generic / Blum–Impagliazzo generic oracle) satisfies $\Sigma_d^{\mathrm{P}, G} \subsetneq \Sigma_{d+1}^{\mathrm{P}, G}$ for all $d \ge 1$, and therefore by (1) satisfies **$\Sigma_k^{\mathrm{CFL}, G} \subsetneq \Sigma_{k+1}^{\mathrm{CFL}, G}$ for all $k \ge 1$**.

**Scope note:** Settles the exact infinitude question for binary random oracles and Cohen/1-generic/Blum–Impagliazzo generic oracles (matching `1303.1717v2` L1675's binary oracle convention). Does not claim `sp`-generic oracles (Fenner–Fortnow–Kurtz 1996, which use infinite sparse forcing conditions) or the open-ended program *"develop a full theory of relativization"*, nor does it claim $\Sigma_k^{\mathrm{CFL}, A} \neq \Pi_k^{\mathrm{CFL}, A}$.

## Gate 1 Novelty Receipt (`2026-12-19T21:00Z`)

- `targets/` & `RESULTS.md`: Only `yamakami-1303.1717-cfl-lowness` (Open Problem 6, `RESULTS.md:4499`) and `yamakami-1303.1717-bhcfl-separations` (Open Problem 5, `RESULTS.md:4531`) exist; `0` targets or reports on Open Problem 2 / random or generic oracle CFL hierarchy.
- `tools/isitsolved_watch.py query`: `CFL hierarchy random oracle` → `0` hits; `1303.1717` → only our two prior claims `IIS-C-2952` (OP 6) and `IIS-C-2988` (OP 5).
- `tools/arxiv_fetch.py query --no-cache`: `'"CFL hierarchy" AND ("random oracle" OR "generic oracle")'` → `0` hits.
- `POST api.figshare.com/v2/articles/search`: `CFL hierarchy random oracle` → `0`, `CFL hierarchy generic oracle` → `0`, `Yamakami CFL hierarchy` → `0`, `1303.1717` → `10` unrelated non-CS hits.
- `https://hexagonmath.org/api/v1/works?limit=15&q=...`: `CFL hierarchy` → `0`, `1303.1717` → `0`, `Yamakami oracle` → `0`, `context-free hierarchy` → `0`.
- GitHub Search API (`api.github.com/search/repositories`): `1303.1717` → `0`, `CFL hierarchy oracle` → `0`, `Yamakami CFL` → `0` (plus `lluiseriksson` 1,283-repo snapshot via `novelty_grep.py` → `0` relevant).
- Semantic Scholar `ARXIV:1303.1717/citations`: `15` citers returned, `0` mentioning random or generic oracles for the CFL hierarchy. Zenodo `"1303.1717"` → `0`.
- OpenAlex `OA_1303`: HTTP `429` (rate-limited; to be rechecked in Gate 2/3).
- Web searches (`"CFL hierarchy" "random oracle" OR "generic oracle" Yamakami`, `"Oracle pushdown automata" "random oracle" OR "generic oracle"`): `0` prior resolutions.
- External theorem verified directly in cached LaTeX source `tools/.arxiv_cache/eprint/1504.03398.src` (`ac0-v31.tex` L204–207, `Theorem \ref{thm:random-oracle}`).
