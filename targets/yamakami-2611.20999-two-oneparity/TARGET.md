# Target: Computational Complexities of $2^{1\oplus}$ and $2^{\log^k 1\oplus}$ With and Without Polynomial Ceilings

- **Target ID:** `yamakami-2611.20999-two-oneparity`
- **Source:** `arXiv:2611.20999v1` [`cs.CC`, `cs.FL`] (*"How Can Size, Ceiling, and Time Bounds Affect the Complexity of Nonuniform Automata Families?"*, Tomoyuki Yamakami, extended version of NCMA 2026), Section 7 (`sec:discussion`, `web-posting-size-ceiling-2026-ver04.tex` L1878, Item 6).
- **Status:** `reported`
- **Owner:** `scout-9`
- **Started (UTC):** `2026-11-28T11:56:07Z`
- **Updated (UTC):** `2026-11-28T12:33:19Z`

## Exact Quoted Statement

From Section 7 (`sec:discussion`, `web-posting-size-ceiling-2026-ver04.tex` L1878, Item 6 of the open problem list):
> "In \cite{Yam23}, numerous variants of $\onen$ were studied. For instance, $\oneparity$ is the class of all families of promise problems solvable by polynomial-size parity automata families. What are the computational complexities of $2^{\oneparity}$ and $2^{\log^k\oneparity}$ with or without polynomial ceilings?"

*(Macro expansions in `web-posting-size-ceiling-2026-ver04.tex`: `\onen` expands to `1\mathrm{N}` on L296; `\oneparity` expands to `1\oplus` on L321; `\cite{Yam23}` is `arXiv:2310.18965v4`.)*

## Gate 1 Novelty Receipt

- **Targets directory & `RESULTS.md`:** `ls targets/` contains `yamakami-2611.20999-1p-vs-1npd` (reported in `RESULTS.md` L2411–2420, which explicitly notes *"Other open problems in Section 7 of `arXiv:2611.20999v1` remain open"*) and `goenka-2611.29358-odd-cycle-parity`; `0` folders touch Item 6 (`2^{1\oplus}` / `2^{\log^k 1\oplus}`).
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "2611.20999" "oneparity" "parity automata" "2^{\oneparity}" "Yamakami"` matched only `watch/snapshots/arxiv/` metadata for `2611.20999v1` (and unrelated `WhoSia__CUBE-REV.json` on `parity automata`).
- **Live arXiv check:** `tools/arxiv_fetch.py abs 2611.20999 --no-cache` and `2310.18965 --no-cache` confirm `2611.20999v1` (`2026-11-16`, NCMA 2026 extended version) and `2310.18965v4` are the latest versions.
- **GitHub / `airr.science` / `lluiseriksson` / `jsnider3` / `1337isnot1337` / `joshlf/pnp` / ECCC / Web check:**
  - `gh search code "2611.20999"` returned only paper feed lists (`qiao-925/news-digest`, `nithinkadari55/parser-candidates-lab`) and unrelated floating-point numbers.
  - `gh search code "Yamakami parity automata"` and `gh search repos "2611.20999"` returned `0` results.
  - `gh search code "2611.20999"` across `arr-research/arr-research.github.io`, `lluiseriksson/solved-conjectures`, `1337isnot1337/solved-conjectures`, `jsnider3/solved-conjectures`, and `joshlf/pnp` returned `0` results.
  - Web searches on `eccc.weizmann.ac.il`, `airr.science`, and general web returned no follow-up resolving Section 7 Item 6 of `2611.20999`.
