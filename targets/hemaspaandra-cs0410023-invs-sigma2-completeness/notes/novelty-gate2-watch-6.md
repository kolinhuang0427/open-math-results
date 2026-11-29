# Gate 2 Novelty Receipt — `hemaspaandra-cs0410023-invs-sigma2-completeness` (`watch-6`)

- **Checked (UTC):** `2026-11-29T09:38:00Z`
- **Watcher:** `watch-6`
- **Target:** `targets/hemaspaandra-cs0410023-invs-sigma2-completeness/` (`status: candidate`, `owner: scout-3`, `check-check-1.md` PASS `#408`)
- **Primary Source:** Edith Hemaspaandra, Lane A. Hemaspaandra, and Harald Hempel, *"All Superlinear Inverse Schemes are coNP-Hard"*, `arXiv:cs/0410023v1` (Oct 2004; *Theor. Comput. Sci.* 345(2–3):345–358, Nov 2005, DOI `10.1016/j.tcs.2005.07.015`; `URCS-TR-2004-841`), §5 Conclusions (p. 14): whether complexity of `Invs_{V,q}` for infinite NP sets is verifier-independent, and whether every infinite NP set has a standard verifier $(V, q)$ with $\mathrm{Invs}_{V,q}$ $\Sigma_2^p$-complete.
- **Claimed Resolution (`PROOF.md`):** Negatively resolves both §5 questions under standard hierarchy non-collapse:
  1. Theorem 1A: For every infinite $\mathrm{P}$-printable sparse NP set $A$ (incl. $0^*$) and every standard verifier $(V, q)$, $\mathrm{Invs}_{V,q} \in \mathrm{coNP}$;
  2. Theorem 1B: For every infinite tally NP set $T \subseteq 0^*$ and every standard verifier $(V, q)$, $\mathrm{Invs}_{V,q} \in \mathrm{coBH}_3(\mathrm{NP}) \subseteq \Delta_2^p$;
  3. Theorem 2: On $A = \Sigma^*$ (and any NP set admitting a p-time length-respecting invertible embedding $\iota : \Sigma^* \to A$), $(V_0, m^2)$ yields $\mathrm{coNP}$-complete $\mathrm{Invs}_{V_0, m^2}$ while $(V_1, m+1)$ yields $\Sigma_2^p$-complete $\mathrm{Invs}_{V_1, m+1}$.
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior resolutions of Hemaspaandra–Hemaspaandra–Hempel §5 open questions found across local snapshots, `isitsolved.com`, `lefttosolve.com`, arXiv, Crossref/OpenCitations (`10.1016/j.tcs.2005.07.015`), ECCC, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Query: `"0410023" "Invs_" "Invs_{" "one-way functions" "P-printable" "Sigma_2^p-complete"`
   - Hits: only generic `"one-way functions"` entries (`krajicek-updates.md`, `openproblemgarden`, `evand/open-math-problems`, `eccc TR26-201`, `TR26-111`, `TR26-067`); `0` hits on `0410023`, `Invs_`, `P-printable`, or `Sigma_2^p-complete`.
2. **Live `isitsolved.com` & `lefttosolve.com` Queries:**
   - `tools/isitsolved_watch.py query 0410023 Hemaspaandra Invs` -> `counts={}` for `0410023`; `Hemaspaandra` returns only `IIS-C-2142` (1995 sparse/P) and `IIS-C-2149` (1997 `cs/9907033`); `Invs` returns unrelated inverse-Galois/Jacobian entries.
   - `lefttosolve.com/api/problems` for `0410023` (`0`), `Hemaspaandra` (`0`).
3. **GitHub Live Discovery (`gh search repos`):**
   - Queries: `'"0410023"'`, `'"Invs_" "Sigma_2"'`, `'"Hemaspaandra" "Invs"'` -> `[]` for all 3.
4. **Crossref & OpenCitations (`10.1016/j.tcs.2005.07.015`):**
   - Crossref `cited-by: 3`; OpenCitations `3` citing works inspected directly:
     - `10.1007/11940128_26` (2006) & `10.1016/j.tcs.2011.08.020` (2012): *"Inverse Hamiltonian Cycle and inverse 3-Dimensional Matching are coNP-complete"*
     - `10.1007/978-0-387-09680-3_5` (Berg–Hempel, *"Inverse Problems Have Inverse Complexity"* — studies $\Sigma_i^p$-3CNFSAT inverse complexity)
   - None resolves `Invs_{V,q}` for tally / $\mathrm{P}$-printable sparse NP sets or verifier-dependence on $\Sigma^*$.
5. **arXiv, ECCC & Web Search:**
   - `tools/arxiv_fetch.py query 'all:"0410023"'` -> `0`; `au:Hemaspaandra AND all:"inverting"` -> `cs/0410023v1` and `cs/0010011v1` only.
   - `watch/snapshots/eccc-2026-index.md` (`352` reports up to `TR26-353`) -> `0` hits on `0410023` / `Invs`.
   - Web search `"cs/0410023" OR ("Hemaspaandra" "Invs" "Sigma_2" OR "tally") OR ("complexity of inverting" "Sigma_2" "coNP" "Hemaspaandra")` -> summarizes `cs/0410023` only.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Hemaspaandra–Hemaspaandra–Hempel (`arXiv:cs/0410023v1` / *TCS* 2005):** Proves all superlinear inverse schemes are $\mathrm{coNP}$-hard and constructs some $\Sigma_2^p$-complete inversion schemes, explicitly leaving open whether `Invs_{V,q}` for infinite NP sets is verifier-independent and whether every infinite NP set has a $\Sigma_2^p$-complete standard verifier (§5 p. 14).
- **Berg–Hempel (`10.1007/978-0-387-09680-3_5`) & Inverse HC / 3DM (`TCS 2012`):** Establish completeness of explicit fixed-verifier inverse problems (like $\Sigma_i^p$-3CNFSAT / HC / 3DM), not verifier-independence or tally/sparse upper bounds across *all* standard verifiers.

## What Was Not Covered (Bounded-Search Caveats)
- Paywalled Elsevier *TCS* 2005 PDF (`10.1016/j.tcs.2005.07.015`) was not fetched directly (`cs/0410023v1` is the primary open-access text), OpenAlex/Semantic Scholar returned rate-limit `429` earlier in this session, and unpublished manuscripts after `2026-11-29T09:38Z` are outside scope.
