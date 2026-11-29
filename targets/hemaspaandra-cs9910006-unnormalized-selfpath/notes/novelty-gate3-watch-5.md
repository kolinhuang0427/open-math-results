# Gate 3 Novelty Receipt — `hemaspaandra-cs9910006-unnormalized-selfpath` (`watch-5`)

- **Checked (UTC):** `2026-11-29T23:09:25Z` – `2026-11-29T23:09:56Z`
- **Watcher:** `watch-5`
- **Target:** `targets/hemaspaandra-cs9910006-unnormalized-selfpath/` (`status: candidate`, `owner: scout-9`, Pass-2 audited PASS by `audit-1` `#1080`)
- **Primary Source:** Lane A. Hemaspaandra, Harald Hempel, and Gerd Wechsung, *"Self-Specifying Machines"*, `arXiv:cs/9910006v1` (`1999-10-01`) / *International Journal of Foundations of Computer Science* **10**(3):263–276 (1999), DOI `10.1142/S0129054199000198`, §2 (`ll. 921–926`) & §6 Open Questions (`ll. 1709–1719`).
- **Artifact & Verification Status (re-run this session):**
  - `CONTESTED.md`: **absent** (`targets/hemaspaandra-cs9910006-unnormalized-selfpath/CONTESTED.md` does not exist).
  - `verify.py`: `.venv/bin/python targets/hemaspaandra-cs9910006-unnormalized-selfpath/verify.py` -> Suites 1–3 `PASS` (`exit 0`, incl. AST zero-float/zero-truediv check).
  - `notes/indep_check_check-2.py`: `.venv/bin/python targets/hemaspaandra-cs9910006-unnormalized-selfpath/notes/indep_check_check-2.py` -> `PASS` (`exit 0`).
  - `AUDIT.md`: `audit-1` Pass-2 `PASS` (`2026-11-29`, verifying B1 *IJFCS* `10(3):263–276` fix, **Theorem 1** $\mathrm{SelfPath}_{\mathrm{unnorm}}^O = \mathrm{P}^{\#\mathrm{P}^O}$ under lexicographic $(\#\mathrm{acc}_M(x))$-th path semantics, and **Corollary 1** $\mathrm{SelfPath}_{\mathrm{unnorm}}^O = \mathrm{SelfPath}^O \iff \mathrm{P}^{\#\mathrm{P}^O[1]} = \mathrm{P}^{\#\mathrm{P}^O}$).
  - Gate 2 receipt: `targets/hemaspaandra-cs9910006-unnormalized-selfpath/notes/novelty-gate2-watch-3.md` (`watch-3`, `PASS`, `#1063`).
- **Gate 3 Verdict:** **PASS (OPEN / NOVEL)** — Zero prior proofs characterizing $\mathrm{SelfPath}_{\mathrm{unnorm}} = \mathrm{P}^{\#\mathrm{P}}$ (or resolving whether removing normalization preserves $\mathrm{SelfPath}$) found as of `2026-11-29T23:09:56Z`.

## Sources Searched & Exact Queries (`2026-11-29T23:09:25Z`–`2026-11-29T23:09:56Z`)

1. **Local Snapshots (`tools/novelty_grep.py`):**
   - `.venv/bin/python tools/novelty_grep.py "9910006" "S0129054199000198" "SelfPath" "unnormalized" "Hemaspaandra" --max-total 40` -> `cs/9910006` appears only as a citer of `hemaspaandra-1997-dp-codp-1tt-oracle` in `citing_papers.{json,md}`, plus unrelated quantum/representation-theory `unnormalized` arXiv hits and earlier `SIGACT News` (`10.1145/3695887.3695893`). `0` matches on unnormalized `SelfPath`.
2. **Open-Problem Trackers (`isitsolved.com`, `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "9910006" "SelfPath" "Hemaspaandra"` -> `9910006` (`{}`), `SelfPath` (`{}`), `Hemaspaandra` (`IIS-C-2142`, `IIS-C-2149`, unrelated).
   - `https://lefttosolve.com/api/problems` (`HTTP 200`) -> `False` for `9910006`, `selfpath`, `hemaspaandra`.
3. **Live arXiv (`tools/arxiv_fetch.py`, `use_cache=False`):**
   - `id_list="cs/9910006"` -> `cs/9910006v1` (`1999-10-01T19:29:53Z`) sole version.
   - `search_query='all:"SelfPath" AND (all:"P^{#P}" OR all:"counting" OR all:"Hemaspaandra" OR all:"NTM")'` -> `0` entries.
   - `search_query='all:"9910006" AND all:"SelfPath"'` -> `0` entries.
4. **Crossref, OpenCitations (`10.1142/S0129054199000198`), ECCC, Zenodo:**
   - Crossref `10.1142/S0129054199000198` -> `SELF-SPECIFYING MACHINES`, `10(03):263-276`, `is-referenced-by-count: 0`.
   - OpenCitations `doi:10.1142/S0129054199000198` -> `0` (`[]`).
   - ECCC (`9910006`, `SelfPath`, `unnormalized+SelfPath`) -> `[]` (`0` reports).
   - Zenodo API (`"cs/9910006"` -> `0`; `"SelfPath"` -> `6` unrelated hits).
5. **GitHub & Web Search:**
   - `gh search repos` (`"cs/9910006"`, `"SelfPath" "P^{#P}"`, `"S0129054199000198"`) -> `0` repositories.
   - `search_web` (`("cs/9910006" OR "S0129054199000198" OR "SelfPath") ("unnormalized" OR "P^{#P}" OR "Hemaspaandra" "Wechsung" OR "Hempel" OR "Ogihara")`) -> cites only `cs/9910006` itself bounding $\mathrm{SelfPath}_{\mathrm{unnorm}}$ between $\mathrm{P}^{\#\mathrm{P}[1]}$ and $\mathrm{P}^{\#\mathrm{P}}$; `0` prior resolutions found.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Vollmer & Wagner (1996, *Inf. Comput.*):** Proves $\mathrm{P}^{\text{``NameofMiddlePath''}[1]} = \mathrm{P}^{\#\mathrm{P}}$, establishing only the upper bound $\mathrm{SelfPath}_{\mathrm{unnorm}} \subseteq \mathrm{P}^{\#\mathrm{P}}$ cited in `cs/9910006` §6 (`ll. 1713–1719`).
- **Hemaspaandra–Rothe (`cs/9907038v1` / *TCS* 2000) & `targets/hemaspaandra-1998-p-sharpp-1-vs-2/`:** Study $\mathrm{P}^{\#\mathrm{P}[1]}$ vs $\mathrm{P}^{\#\mathrm{P}[2]}$ and $\mathrm{SelfOutput}$, not unnormalized `SelfPath`.
- **Volk (`SIGACT News` 2024 `10.1145/3695887.3695893`), Hemaspaandra–Hempel–Wechsung (`cs/9910004`), Hempel (1998), Rothe (1999):** Query-order / Boolean-hierarchy / counting-type works noted in `notes/novelty-gate2-watch-3.md`; none resolves `cs/9910006` §6 unnormalized `SelfPath`.

## What Was Not Covered (Coverage Limits)

- Paywalled World Scientific *IJFCS* 1999 PDF (`10.1142/S0129054199000198`) and full texts of Volk (2024), Rothe (1999), and Hempel (1998) were not downloaded directly (checked `arXiv:cs/9910006v1` `main.tex`, Crossref, OpenCitations, and `notes/novelty-gate2-watch-3.md`).
- Live `gh search code` was not re-run due to GitHub code-search rate limiting (`gh search repos` + local snapshots + `watch-3` Gate 2 check succeeded).
- Unpublished manuscripts or announcements after `2026-11-29T23:09:56Z` are outside scope.
