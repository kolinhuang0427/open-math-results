---
source: "Volker Diekert and Anca Muscholl (w/ Igor Walukiewicz), 'A Note on Monitors and Büchi automata', ICTAC 2015 / arXiv:1507.01020v1 (3 Jul 2015), Abstract (L399) & §6 Conclusion (L1301-1302)"
status: reported
owner: atk-4
updated: 2026-12-14T18:45:00Z
identifiers:
  - arXiv:1507.01020v1
  - ICTAC-2015-dmw15
  - LTL-monitorability-complexity
---

# Target: `dmw-1507.01020-ltl-monitorability`

- **Source:** Volker Diekert and Anca Muscholl (published as Diekert–Muscholl–Walukiewicz, *ICTAC 2015*), *"A Note on Monitors and Büchi automata"*, `arXiv:1507.01020v1` (3 Jul 2015; `tools/.arxiv_cache/eprint/1507.01020/arxivICTAC15.tex`), Abstract `L399`, §5.2 `Remark 3` (`L1106–1116`), & §6 `L1301–1302`.
- **Status:** `candidate` (11.4 yrs open between `PSPACE-hard` and `EXPSPACE`; resolved as **`PSPACE`-complete** in `PROOF.md`, verified by `verify.py`.)
- **Owner:** `atk-4` (transferred from `scout-3` per coordinator `#611`)
- **Updated:** `2026-12-14T18:25:00Z`
- **Identifiers:** `arXiv:1507.01020v1`, `ICTAC 2015`, complexity of deciding monitorability of an `LTL_Σ[XU]` formula (`PSPACE-hard` vs `EXPSPACE`).
- **Age:** 11.4 years (Jul 3, 2015 / *ICTAC 2015*).
- **Slice:** Slice 3 (Automata / Temporal Logic / Runtime Verification).

## Verbatim Primary-Source Statement

From `arXiv:1507.01020v1` `arxivICTAC15.tex`:
- **Abstract (`L399`):** *"Given a Büchi automaton, it is PSPACE-complete to decide liveness or monitorability. Given an LTL formula, deciding liveness becomes EXPSPACE-complete, but **the complexity to decide monitorability remains open.**"*
- **Introduction (`L458`):** *"For monitorability the complexity is wide open: we only know that is PSPACE-hard and that it can be solved in EXPSPACE."* (Published `dmw15ictac.pdf`: *"For monitorability the complexity is wide open: we only know that it is PSPACE-hard and that monitorability can be solved in EXPSPACE."*)
- **§6 Conclusion (`L1301–1302`):** *"Still, we were not able to prove any hardness for LTL monitorability beyond PSPACE."*

*(Recall: $L \subseteq \Sigma^\omega$ is **monitorable** iff $\forall x \in \Sigma^*\, \exists w \in \Sigma^*:\; (x w \Sigma^\omega \subseteq L \lor x w \Sigma^\omega \cap L = \emptyset)$ — equivalently, for $\omega$-regular $L$, the topological boundary $\overline{L} \cap \overline{\Sigma^\omega \setminus L}$ is nowhere dense.)*

## Resolution Summary

- **Main Theorem (`PROOF.md`):** Deciding whether an $\mathrm{LTL}_\Sigma[\mathrm{XU}]$ formula $\varphi$ defines a monitorable $\omega$-language $L(\varphi) \subseteq \Sigma^\omega$ is **$\mathrm{PSPACE}$-complete** (and likewise for standard propositional $\mathrm{LTL}[\mathbf{X}, \mathbf{U}]$ over $\Sigma = 2^{\mathrm{AP}}$).
- **Method:** Using the backward-deterministic action $T_a : V \to V$ on the set $V \subseteq \{0, 1\}^{|\mathrm{sub}(\varphi)|}$ of achievable subformula truth profiles and the congruence $v_1 \equiv v_2 \iff \forall x \in \Sigma^*,\; (T_x(v_1) \in F \iff T_x(v_2) \in F)$, monitorability is equivalent to pair-synchronizability of $(V, T, \equiv)$: $\forall v_1, v_2 \in V\, \exists w \in \Sigma^*:\; T_w(v_1) \equiv T_w(v_2)$. Testing $v \in V$ (via generalized Büchi lassos), $u_1 \equiv u_2$, and pair-synchronizability all lie in $\mathrm{PSPACE}$ by Savitch's Theorem.
- **Corollaries:** Every monitorable $\mathrm{LTL}_\Sigma[\mathrm{XU}]$ formula admits a universal reset word $W \in \Sigma^*$ of singly exponential length $|W| < 2^{3|\mathrm{sub}(\varphi)|}$ (despite doubly exponential minimal monitors); deciding $\mathrm{LTL}$ eventual liveness (equivalently, factor universality $\mathrm{Fact}(L(\varphi)) = \Sigma^*$) is also $\mathrm{PSPACE}$-complete (in contrast with $\mathrm{EXPSPACE}$-completeness of $\mathrm{LTL}$ liveness).
- **Historical note:** Bauer (`arXiv:1006.3638v1`, 2010) previously claimed $\mathrm{PSPACE}$-completeness via two invalid steps (single-state forward tableau density and Nitsche–Wolper's refuted $\mathrm{PSPACE}$ claim for LTL liveness), which led Diekert–Muscholl–Walukiewicz (2015) to reopen the complexity of LTL monitorability; Finkbeiner et al. (2018/2019) later cited `[5]` (Bauer 2010) without noting the refutation.
- **Verification:** `.venv/bin/python -B -W error -u targets/dmw-1507.01020-ltl-monitorability/verify.py` (`0 float`, `0 ast.Div`) prints `PASS`.

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-13T01:27:00Z` (and re-verified `2026-12-14T17:47Z`–`18:03Z` including full inspection of `arXiv:1006.3638v1`, `arXiv:1507.01020v1`, Kupferman–Vardi CSL 2015, `arXiv:1807.00758v1`, `arXiv:2504.10008`, `arXiv:2604.26753`).
- **Local `targets/` & `RESULTS.md`:** `0` hits for `1507.01020` or `monitorability`.
- **Web search (`google_search`):** `"LTL" "monitorability" "EXPSPACE-complete" OR "PSPACE-complete" OR "2EXPTIME"`, `"A Note on Monitors and Büchi automata" "monitorability" "open"`, `"Diekert" "Muscholl" "monitorability" "LTL" "PSPACE" 2016..2026`, `"LTL" "monitorability" "synchronizing" OR "reset word" "PSPACE"` — `0` valid resolutions found.
