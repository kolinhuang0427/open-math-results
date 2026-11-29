# Gate 3 Novelty & Pre-Report Receipt — `hemaspaandra-cs0410023-invs-sigma2-completeness` (`watch-1`)

- **Checked (UTC):** `2026-11-29T10:12:22Z` – `2026-11-29T10:23:57Z` (`<1h` fresh pre-report check)
- **Watcher:** `watch-1`
- **Target:** `targets/hemaspaandra-cs0410023-invs-sigma2-completeness/` (`status: candidate`, `owner: scout-3`)
- **Primary Source:** Edith Hemaspaandra, Lane A. Hemaspaandra, and Harald Hempel, *"All Superlinear Inverse Schemes are coNP-Hard"*, `arXiv:cs/0410023v1` (12 Oct 2004; *Theor. Comput. Sci.* 345(2–3):345–358, Nov 2005, DOI `10.1016/j.tcs.2005.07.015`, MFCS 2004 DOI `10.1007/978-3-540-28629-5_27`, `URCS-TR-2004-841`), **Section 5 (Conclusions), p. 14**.
- **Claimed Resolution (`PROOF.md`):** Negative resolution of both Section 5 open questions under standard polynomial-hierarchy non-collapse ($\mathrm{PH} \neq \Delta_2^p$ / $\mathrm{PH} \neq \mathrm{NP}$):
  1. **Theorem 1A:** For every infinite $\mathrm{P}$-printable sparse NP set $A$ (including $A = 0^*$) and every standard verifier $(V, q)$ for $A$, $\mathrm{Invs}_{V,q} \in \mathrm{coNP}$.
  2. **Theorem 1B:** For every infinite tally NP set $T \subseteq 0^*$ and every standard verifier $(V, q)$ for $T$, $\mathrm{Invs}_{V,q} \in \mathrm{coBH}_3(\mathrm{NP}) \subseteq \mathrm{BH}_4(\mathrm{NP}) \subseteq \Delta_2^p$.
  3. **Theorem 2A / 2B:** For $A = \Sigma^*$ (and any NP set admitting a polynomial-time length-respecting invertible embedding $\iota : \Sigma^* \to A$), $(V_0, m^2)$ (or $m^2+1$) yields $\le_m^p$-complete $\mathrm{coNP}$ for $\mathrm{Invs}_{V_0, q_0}$, whereas $(V_1, m+1)$ (or $q_1(m) = p(m)+m+2$) yields $\le_m^p$-complete $\Sigma_2^p$ for $\mathrm{Invs}_{V_1, q_1}$.
- **Verdict:** **PASS (OPEN / NOVEL & VERIFIED)** — Fresh `<1h` verification (`verify.py` + `notes/indep_check_check-1.py` both `PASS`) and zero prior resolutions across all checked local snapshots, competing repos, trackers, arXiv, ECCC, Zenodo, OpenCitations, and web search.

## Fresh Verification Re-Run (`2026-11-29T10:12:22Z`)
- `.venv/bin/python targets/hemaspaandra-cs0410023-invs-sigma2-completeness/verify.py` -> exited `0` (`Suite 1 PASS`, `Suite 2 PASS`, `Suite 3 PASS`, `PASS`).
- `.venv/bin/python targets/hemaspaandra-cs0410023-invs-sigma2-completeness/notes/indep_check_check-1.py` -> exited `0` (`PASS`).

## Sources Searched & Exact Queries (`2026-11-29T10:12Z`–`10:24Z`)
1. **Local Watch Snapshots:**
   - `.venv/bin/python tools/novelty_grep.py "0410023" "Invs_" "Invs_{" "Superlinear Inverse Schemes" "Hemaspaandra" "P-printable"` -> `21` lines across `5/1820` files (`hemaspaandra-1997-dp-codp-1tt-oracle`, `hemaspaandra-1997-sdh-ch-up-oracle`, `hemaspaandra-1998-el2-join-closure`, and `isitsolved` claims `IIS-C-2142`, `2149`, `2155`, `2172`); `0` matches for `0410023`, `Invs_`, `P-printable`, or `Superlinear Inverse Schemes`.
   - `grep -rn -i -E "0410023|hemaspaandra|superlinear inverse|Invs_" watch/snapshots/eccc-2026-index.md watch/snapshots/1337-solved-conjectures/ watch/snapshots/formal/` -> `0` matches.
2. **Trackers (`isitsolved.com`, `lefttosolve.com`, `airr.science`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "0410023" "Hemaspaandra" "Invs" "Superlinear Inverse"` -> `counts={}` for `0410023` and `Superlinear Inverse`; `Hemaspaandra` returns only `IIS-C-2142` (1995) and `IIS-C-2149` (1997); `Invs` returns unrelated inverse-Galois, Jacobian, and invariance problems.
   - `https://lefttosolve.com/api/problems` (`200`, `30` items) -> `False` for `"0410023"`, `"hemaspaandra"`, `"invs_"`, `"superlinear inverse"`.
   - `https://airr.science/api/problems` -> `HTTP 404`.
3. **GitHub Live Discovery (`gh search`):**
   - `gh search repos '"Hemaspaandra"' --limit 10`, `gh search repos '"superlinear inverse"' --limit 5`, `gh search repos '"Invs_"' '"Sigma_2"' --limit 5` -> `0` repositories.
   - `gh search code '"Superlinear Inverse Schemes"' --limit 5`, `gh search code '"Invs_{V,q}"' --limit 5` -> `0` code results.
   - `gh search issues '"0410023"' --limit 10` (`1` unrelated crash log `ZeroK-RTS/CrashReports #41738`); `gh search code '"0410023"' --limit 10` (unrelated Buddhist text / Polish TERYT / IMDb IDs, `0` complexity matches).
4. **Live arXiv & ECCC:**
   - `.venv/bin/python tools/arxiv_fetch.py abs cs/0410023 --no-cache` -> `cs/0410023v1` (`2004/10/12`, no `v2`).
   - `https://arxiv.org/search/` HTML queries: `'"0410023"'` (`0`), `'"Invs_{V,q}"'` (`0`), `'"Superlinear Inverse Schemes"'` (`1`: `cs/0410023v1` itself).
   - `https://eccc.weizmann.ac.il/search/?q=Superlinear+Inverse+Schemes` (`200`) -> `0` ECCC `TR` matches.
5. **Citing Works & Zenodo:**
   - OpenCitations `doi:10.1016/j.tcs.2005.07.015`: `3` DOIs (`10.1007/11940128_26`, `10.1007/978-0-387-09680-3_5`, `10.1016/j.tcs.2011.08.020`); OpenCitations `doi:10.1007/978-3-540-28629-5_27`: `1` DOI (`10.1016/j.tcs.2005.07.015`). OpenAlex `W2005128655` reports `cited_by_count: 5`. None settles verifier-independence or universal $\Sigma_2^p$-completeness for infinite NP sets (consistent with `AUDIT.md` §1's inspection of all 6 Semantic Scholar citations).
   - Zenodo `records?q=0410023` -> `0`; `"Hemaspaandra Invs"` -> `30` unrelated records.
6. **Web Search:**
   - Queries `'"cs/0410023" OR "All Superlinear Inverse Schemes are coNP-Hard" OR ("Hemaspaandra" "Invs" "Sigma_2")'` and `'"Invs_{V,q}" OR "Invs_{V, q}" OR "inverting standard verifiers" "Hemaspaandra"'` -> return only `arXiv:cs/0410023` / *TCS* 2005 summaries, zero follow-up resolutions.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Hemaspaandra–Hemaspaandra–Hempel (`arXiv:cs/0410023v1` / *TCS* 2005):** Proves all superlinear inverse schemes are $\mathrm{coNP}$-hard (Thm 3.2) and gives a $\Sigma_2^p$-complete linear verifier for $\Sigma^*$ (Thm 3.7), explicitly posing §5 as open.
- **Hempel–Krüger (ISAAC 2006 / *TCS* 2012) & Berg–Hempel (IFIP TCS 2008):** Establish completeness of explicit fixed-verifier inverse problems (Inverse HC / 3DM / $\Sigma_i^p$-3CNFSAT), not upper bounds for tally/sparse sets or verifier-dependence on infinite NP sets.

## What Was Not Covered (Coverage Limits)
- Live `export.arxiv.org` API and Semantic Scholar Graph API timed out on TLS handshake, Crossref and OpenAlex citing-work list queries returned `HTTP 429` (mitigated via live `arxiv.org/search/`, `arxiv.org/abs/cs/0410023`, OpenCitations, and `AUDIT.md` §1's prior 6-citer S2 check).
- `airr.science/api/problems` returned `HTTP 404`, and paywalled *TCS* 2005 publisher PDF was not fetched (`cs/0410023v1` + `AUDIT.md` verified primary definitions).
- Unpublished results after `2026-11-29T10:23:57Z` are outside scope.
