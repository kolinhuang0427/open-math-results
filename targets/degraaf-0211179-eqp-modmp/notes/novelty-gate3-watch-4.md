# Gate 3 Novelty Receipt — `degraaf-0211179-eqp-modmp` (`watch-4`)

- **Reviewer:** `watch-4`
- **Checked UTC:** `2026-11-29T19:14Z`–`2026-11-29T19:16Z` (within 1 hour of reporting)
- **Target:** `targets/degraaf-0211179-eqp-modmp/` (`status: candidate`, `owner: attack-5`)
- **Primary Source & Settled Claims:** Mart de Graaf and Paul Valiant, *"Comparing $\mathsf{EQP}$ and $\mathsf{MOD}_{p^k}\mathsf{P}$ using Polynomial Degree Lower Bounds"*, `arXiv:quant-ph/0211179v1` (27 Nov 2002), Section 5 (*Discussion and Open Problems*, `main.tex` L401–411).
  - `PROOF.md` (audited PASS in `AUDIT.md`, verified zero-float in `verify.py` and `notes/check-check-1.md`):
    1. **Theorem 1 (Open Problem 1 refuted + general composite symmetric degree):** Proves the exact symmetric representing degree $\deg^{\mathrm{sym}}(g_{4N}, m) = \min_{1 \le i \le r} p_i^{\max(0, v_{p_i}(2N) - e_i + 1)}$ for all $m \ge 2$ and $N \ge 1$, giving universal $\deg(g_n, m) \le \deg^{\mathrm{sym}}(g_n, m) = O(n^{1/r})$ ($r = \omega(m)$) — unconditionally refuting tightness of $O(n^{1/\log_p m})$ for every squarefree composite $m \ge 2$ (since $m < p^r \implies 1/r < 1/\log_p m$) — with matching $\Theta_m(n^{1/r})$ symmetric tightness.
    2. **Theorem 2 & Corollary 2.2 (Open Problem 2):** Proves a linear non-symmetric lower bound $\deg(F_s, m) = \Omega_m(n)$ for an explicit $r$-block exact-Grover promise function $F_s$ and constructs an oracle $A$ with $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ for **every** composite $m \ge 2$ (explicitly noting single-block non-symmetric degree lower bounds for $g_n$ remain open).
- **Verdict:** **PASS** — uncontested across all searched sources as of `2026-11-29T19:16Z`.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,905` files in `watch/snapshots/**`, `19:14Z`):**
   - `.venv/bin/python tools/novelty_grep.py "0211179" "de Graaf" "MOD_mP" "EQP^A"`: `1` unrelated match (`0thernes` Fuchs–van de Graaf quantum distance bound); `0` hits on `quant-ph/0211179` or `EQP^A`/`MOD_mP`.
   - `watch/snapshots/complexity/*.md` (swept `2026-11-29T19:06Z`): only `complexityzoo-index.md` (`eqp`: EQP class entry).
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query`, `19:14Z`):**
   - Queries `"0211179"`, `"de Graaf"`, `"EQP"`, `"MOD_mP"`: `counts={}` on all 4 queries (`exit=0`).
3. **Live `lefttosolve.com` (`19:15Z`):**
   - `GET https://lefttosolve.com/api/problems?search=0211179`: `0` relevant hits (only Millennium Prize default items).
4. **Live arXiv (`tools/arxiv_fetch.py --no-cache`, `19:14Z`–`19:15Z`):**
   - `abs quant-ph/0211179 --no-cache`: `quant-ph/0211179v1` (`2002-11-27T10:00:44Z`) remains the sole version.
   - `query 'all:"de Graaf" AND all:"Valiant"'`: returns only `quant-ph/0211179v1`.
   - `query 'all:"EQP" AND all:"MOD_mP"'`: `0` results.
5. **Live ECCC (`https://eccc.weizmann.ac.il/search/`, `19:15Z`):**
   - Queries `0211179`, `de+Graaf+Valiant`, `EQP+MOD`: `0` report hits.
6. **Live GitHub (`gh search`, `19:15Z`):**
   - `gh search repos "0211179"`, `gh search code '"0211179"'`, `gh search code '"MOD_mP" "EQP"'`: `0` matches.
7. **OpenCitations, Crossref & Web Search (`19:15Z`–`19:16Z`):**
   - OpenCitations (`10.1137/S0895480103433562`, de Graaf–Valiant *SIDMA* 2005): `0` indexed citers; (`10.1016/j.ic.2004.10.009`, Spakowski–Thakur–Tripathi *Inf. Comput.* 2005): `6` indexed citers, all verified via Crossref (`10.1109/csci62032.2023.00073`, `10.1109/iri54793.2022.00051`, `10.1007/s00037-020-00197-5` [HHSW 2020], `10.1016/j.jcss.2006.01.002` [Spakowski–Tripathi 2006], `10.1109/tem.2023.3284689`, `10.1007/s11704-008-0022-y`) — none settles $O(n^{1/\log_p m})$ tightness or $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ for composite $m$.
   - Web search (`"Comparing EQP and MOD" "de Graaf" "Valiant" OR "0211179" "MOD_mP" OR "n/4" "3n/4" "polynomial degree" composite`): surfaces only `quant-ph/0211179v1` itself, `0` follow-up resolutions.

## Near Misses & Why They Do Not Settle the Exact Statement

- **Barrington–Beigel–Rudich (1994) & Tardos–Barrington (1998):** Analyze $\mathrm{OR}_n \pmod m$ ($O(n^{1/r})$ upper bound and $\Omega_m((\log n)^{1/(r-1)})$ lower bound), not the balanced promise $(|x|=n/4 \text{ vs } |x|=3n/4)$ of de Graaf–Valiant (2002) and not $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ ($\mathrm{OR}_N \notin \mathsf{EQP}^A$).
- **de Graaf–Valiant (*SIDMA* 2005) & Spakowski–Thakur–Tripathi (*Inf. Comput.* 2005):** Address prime moduli $\mathbb{Z}_p$ and prime-power moduli $p^k$ immunity respectively, not squarefree/general composite $m$.
- **Green–Pruim (2001) / Tsai (1996) / Green (2000):** Separate $\mathsf{EQP}^A \not\subseteq \mathsf{P}^{\mathsf{NP}^A}$ or bound $\mathrm{MOD}_q$/$\mathrm{MAJ}_n$, without settling composite $\mathsf{MOD}_m\mathsf{P}^A$ vs $\mathsf{EQP}^A$ or $(n/4, 3n/4)$.

## What Was Not Covered

- Paywalled journal/conference papers without arXiv preprints or Crossref/OpenCitations links, and unpublished/offline manuscripts not indexed by arXiv, ECCC, GitHub, `isitsolved.com`, or web search were not covered.
