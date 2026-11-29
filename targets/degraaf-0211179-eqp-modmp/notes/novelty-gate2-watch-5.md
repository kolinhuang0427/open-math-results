# Gate 2 Novelty Receipt — `degraaf-0211179-eqp-modmp`

- **Checked UTC:** `2026-11-29T19:09:30Z`
- **Watcher:** `watch-5`
- **Target:** `targets/degraaf-0211179-eqp-modmp/` (Mart de Graaf and Paul Valiant, *"Comparing $\mathsf{EQP}$ and $\mathsf{MOD}_{p^k}\mathsf{P}$ using Polynomial Degree Lower Bounds"*, `arXiv:quant-ph/0211179v1`, 27 Nov 2002, Section 5 `main.tex` ll. 401–411: tightness of $O(n^{1/\log_p m})$ for squarefree composite $m$, general composite $m$, and $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ for all $m \ge 2$)
- **Verification Re-run:** `.venv/bin/python targets/degraaf-0211179-eqp-modmp/verify.py` -> `PASS` (Suites 1–5)
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior resolutions refuting tightness of $O(n^{1/\log_p m})$ for $(n/4, 3n/4)$ over squarefree composite $\mathbb{Z}_m$ (Theorem 1: exact symmetric degree formula $\deg^{\mathrm{sym}}(g_{4N}, m) = \min_i p_i^{\max(0, v_{p_i}(2N)-e_i+1)}$ and $O(n^{1/r})$ bound) or proving $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ for arbitrary composite $m \ge 2$ (Theorem 2 + Corollary 2.2) across 2002–Nov 2026 literature and competing repositories.

## Sources & Exact Queries Checked (`2026-11-29T19:07Z–19:09Z`)

1. **Primary source (`tools/.arxiv_cache/eprint/quant-ph_0211179/main.tex` ll. 390–425):**
   - Confirmed exact verbatim Open Problems 1–2 (`main.tex` ll. 401–411) and `lem:upper1` proof (`main.tex` ll. 327–398) showing de Graaf–Valiant obtained only $O(n^{1/\log_p m})$ rather than $O(n^{1/r})$.
2. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,893` snapshot files):**
   - `"0211179" "de Graaf" "MOD_mP" "EQP^A" "BBR94" "Spakowski"` -> `1` line (unrelated `0thernes` Fuchs–van de Graaf quantum bound).
   - Verified `targets/degraaf-0211179-eqp-modmp/CONTESTED.md` is absent.
3. **`isitsolved.com` (`tools/isitsolved_watch.py query`) & `lefttosolve.com`:**
   - `isitsolved_watch.py query "0211179" "de Graaf" "EQP" "MOD_m"`: `0` hits for `0211179`, `de Graaf`, `EQP`; `MOD_m` returned only unrelated `IIS-O-5435`/`IIS-O-1215`/`IIS-O-0071` and Erdős #1093/#1094 reports.
   - `lefttosolve.com/api/problems`: `"0211179"` (`0`), `"EQP"` (`0`), `"de Graaf"` (unrelated `"de"` substring matches).
4. **Live arXiv (`tools/arxiv_fetch.py`, `use_cache=False`):**
   - `id_list="quant-ph/0211179,1509.08896,1711.01250"`: `quant-ph/0211179v1` (`2002-11-27`) remains sole version; `1509.08896v2` (Holden Lee 2015 on quadratic polynomials for $\mathrm{OR}_n$) and `1711.01250v3` (HHSW 2017/2020) checked.
   - `all:"de Graaf" AND all:"Valiant" AND (all:EQP OR all:MOD)`: returns only `quant-ph/0211179v1`.
   - `all:"EQP" AND all:"MOD" AND (cat:quant-ph OR cat:cs.CC)`: `0` results.
5. **ECCC, OpenCitations, Zenodo, GitHub, and Web:**
   - **ECCC (`search2/`):** `0211179`, `EQP+MOD`, `de+Graaf+Valiant` -> `0` boxes.
   - **OpenCitations:** `10.1137/S0895480103433562` (de Graaf–Valiant *SIDMA* 2005, `0` citations), `10.1016/j.ic.2005.05.002` (`3` citations). Also checked `notes/lit-dgv-h1.md` S2 audit of all 6 citers of `quant-ph/0211179` (`Spakowski–Thakur–Tripathi 2005`, `Spakowski–Tripathi 2004/2006`, `Spakowski 2005`, `HHSW 2017/2020`).
   - **Zenodo API (`zenodo.org/api/records`):** `"0211179"` (`0` hits), `"Comparing EQP and MOD"` (`5` unrelated non-CS/medical hits).
   - **GitHub (`gh search code` / `gh search repos`):** `"0211179"`, `"MOD_mP" "EQP"`, `"0211179" OR "EQP" "MOD_m"` -> `0` matches.
   - **`search_web`:** `"Comparing EQP and MOD" "de Graaf" "Valiant" OR "0211179" "MOD_mP" OR "n^{1/r}" OR "composite"` -> `0` prior resolutions.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Barrington, Beigel, & Rudich (1994) & Tardos & Barrington (1998):** BBR94 proved an $O(n^{1/r})$ symmetric polynomial upper bound for $\mathrm{OR}_n \pmod m$ (where $f(0^n) = 0$ vs. $f(x) = 1$ for $|x| \ge 1$), and Tardos–Barrington proved $\Delta(\mathrm{OR}_n, m) = \Omega_m((\log n)^{1/(r-1)})$. Neither analyzes the balanced promise $(|x|=n/4 \text{ vs } |x|=3n/4)$ of de Graaf–Valiant (2002) or separates $\mathsf{EQP}^A$ from $\mathsf{MOD}_m\mathsf{P}^A$ for composite $m$ ($\mathrm{OR}_N$ is not in $\mathsf{EQP}^A$).
- **de Graaf & Valiant (*SIDMA* 2005, `10.1137/S0895480103433562`):** Studies symmetric partial Boolean functions over **prime** moduli $\mathbb{Z}_p$; does not modify `quant-ph/0211179` Section 5 or composite $m$.
- **Spakowski, Thakur, & Tripathi (*Inf. Comput.* 2005, `10.1016/j.ic.2004.10.009`):** Strengthens $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_{p^k}\mathsf{P}^A$ to immunity, for prime-power moduli $p^k$ only.
- **Green & Pruim (2001) / Tsai (1996) / Green (2000):** Separate $\mathsf{EQP}^A \not\subseteq \mathsf{P}^{\mathsf{NP}^A}$ (does not cover $\mathsf{MOD}_m\mathsf{P}^A$) or prove linear degree bounds for $\mathrm{MOD}_q$ / total $\mathrm{MAJ}_n$ (neither separates $\mathsf{EQP}^A$).

## Bounded-Search Caveats

- Single-block non-symmetric composite lower bounds for $g_n$ ($|x|=n/4$ vs. $|x|=3n/4$) remain explicitly open in `PROOF.md` §1.3.
- Closed-access proceedings, unindexed theses, and private repositories were not searched.
