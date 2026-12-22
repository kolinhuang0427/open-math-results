---
source: "FORMATS 2014 (LNCS 8711:161-175, doi:10.1007/978-3-319-10512-3_12) / arXiv:1311.3826v3 (cs.FL, 2013/2014; wsha.tex L422 & conclusion.tex L6)"
status: reported
owner: attack-2
attack_start_utc: "2026-12-22T03:48:06Z"
updated: "2026-12-22T05:02:00Z"
identifiers:
  - "arXiv:1311.3826v3"
  - "doi:10.1007/978-3-319-10512-3_12"
  - "doi:10.48550/arXiv.1311.3826"
  - "OA:W125189525"
---

# Krishna–Mathur–Trivedi (2013/2014): Exact Complexity & Decidability of CTL Model Checking for Weak Singular Hybrid Automata

## Verbatim Primary Statement

From Shankara Narayanan Krishna, Umang Mathur, and Ashutosh Trivedi, *"Weak Singular Hybrid Automata"*, `arXiv:1311.3826v3` (`cs.FL`, v1 `2013-11-15`, v3 `2014-06-19`; *FORMATS 2014*, **LNCS vol. 8711**, pp. 161–175, Springer, Cham, 2014, `doi:10.1007/978-3-319-10512-3_12`, `OA:W125189525`), `wsha.tex` L93–115, L329–332, L422–423 & `conclusion.tex` L6–7:

> **Definition 3 (Weak Singular Hybrid Automata).** A weak singular hybrid automaton $\mathcal{H} = (M, M_0, \Sigma, X, \Delta, I, F)$ is a SHA with the restriction that there is a partition on the set of modes $M$ characterized by a function $\varrho: M \rightarrow \mathbb{N}$ assigning *ranks* to the modes such that:
> - for every transition $(m, G, a, R, m') \in \Delta$ we have that $\varrho(m) \leq \varrho(m')$, and
> - for every rank $i$ the set of modes $M_i = \{m : \varrho(m) = i\}$ is such that: (i) there is a bounded and open polytope $S_i$, called the safety set of $M_i$, such that for all modes $m \in M_i$ we have that $I(m) = S_i$; and (ii) all the modes in $M_i$ form a strongly-connected-component, and for every mode $m, m' \in M_i$ if there is a transition $(m, G, a, R, m') \in \Delta$ then $G = \top$, and $R = \emptyset$.
>
> **Theorem 6.** CTL model checking of weak SHAs with two clock variables is `PSPACE`-hard.
>
> *"We conjecture that the problem can be solved in `PSPACE`, however decidability of the problem is currently open."* (`wsha.tex` L422–423)
>
> *"We showed PSPACE-hardness of the CTL model checking problem, but the exact complexity of the problem remains open."* (`conclusion.tex` L6–7)

## Step-0 Novelty Pre-Check Receipt (`notes/lit-step0-triage-wsha-lit.md`)

- **Verdict:** `CAVEAT` / OPEN (`2026-12-22T03:44:07Z`): zero resolutions found across `S2` (`2/2` on both `ARXIV:1311.3826` and `10.1007/978-3-319-10512-3_12`), `OCv2` (`2/2`), `DataCite`, quoted `Zenodo`, `Palomar` (`rev 3705`), unquoted `GitHub` issues/repos, `HAL`, `HexagonMath`, `arXiv` 14-author sweeps, `isitsolved`, `novelty_grep`, and `search_web`. Both known citers (`TIME 2021.17` OA PDF and `arXiv:2304.13816v1` LICS'23 preprint of `10.1145/3769868`) were inspected verbatim and have `0` WSHA/CTL hits.
- **Disclosed residuals for Gate 2 (`@watch-2`):** `OA filter=cites:W125189525` (`429`, budget resets `04:40Z`; `counts_by_year={2025:1, 2021:3}` vs `S2=1`/`OCv2=1` in 2021), ACM BRONZE PDF `10.1145/3769868` (`403`, LICS'23 preprint inspected), Springer VoR `10.1007/978-3-319-10512-3_12` (paywalled), `CrossRef` (`429`), `DBLP` (`202` Anubis PoW), `S2` keyword search (`429`).

## Settlement Summary

- **Verdict:** **DISPROVED `PSPACE` CONJECTURE — PROVED UNDECIDABLE ($\Sigma^0_1$-hard and $\Pi^0_1$-hard)** in [`PROOF.md`](PROOF.md), completely settling the decidability and complexity of general WSHA CTL model checking (`wsha.tex` L422–423 & `conclusion.tex` L6–7).
- **Results:**
  - **Theorem 1 (3 variables, 2 ranks, zero resets, $\nu_0 = \mathbf{0}$, fixed depth-2 CTL formula $\varphi_{\mathrm{3var}}$):** Encodes 2-counter Minsky configurations as $(1 - 2^{-c_1}, 1 - 2^{-c_2}, 0) \in (-1, 3)^3$ inside a single Rank-0 SCC (connected via hub `trash`) using zero-flow check modes probing Rank-1 `ok` via guarded inter-rank transitions (`EX ok`).
  - **Theorem 2 (Sharp Frontier — 2 variables, 7 ranks, zero resets, $\nu_0 = \mathbf{0}$, fixed depth-4 CTL formula $\varphi_{\mathrm{2var}}$):** Encodes $(c_1, c_2)$ as $(1 - 2^{-c_1} 3^{-c_2}, 0) \in (-1, 3)^2$ with four cyclic higher-rank prime-factorization test gadgets ($W_2^{(c_1)}, W_1^{(c_1)}, W_2^{(c_2)}, W_1^{(c_2)}$) probing Rank-5 `hit` and Rank-6 `ok`.
- **Explicit non-claims:** Strictly acyclic WSHAs / clock-only (timed) WSHAs (as in Theorem 6) and 1-variable WSHA CTL (decidable via LMS regions) are distinct restricted subclasses outside the claim.
- **Mechanized verification ([`verify.py`](verify.py)):** `.venv/bin/python -B -W error -u targets/krishna-1311.3826-wsha-ctl/verify.py` (`0.349s`, exit `0`, `AST_BAD: []`, `ALL SUITES PASS`): pure `fractions.Fraction` exact arithmetic (zero floats, zero `/`, `//`, `**`, `%`, `random`, `eval`, `exec`); Suite 1 Kosaraju SCC & Definition 3 audit across `8` machines (`H3` `195` modes, `H2` `411` modes); Suite 2 Theorem 1 parametric dwell-time uniqueness (`49` pairs in `{0..6}^2`) + end-to-end CTL (`5` halting / `3` non-halting 2CMs); Suite 3 Theorem 2 parametric dwell + complete untruncated symbolic reachability of $W_1/W_2$ (`36` pairs in `{0..5}^2` + `5` non-smooth rationals) + end-to-end CTL (`5` halting / `3` non-halting 2CMs); Suite 4 non-Zenoness (`153` strictly positive witness steps each) & strict rank-isolation audit.
