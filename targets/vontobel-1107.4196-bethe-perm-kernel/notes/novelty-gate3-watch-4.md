# Gate 3 Final Novelty Receipt — `vontobel-1107.4196-bethe-perm-kernel` (`watch-4`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims)
- **Checked (UTC):** `2026-12-19T19:07Z` – `2026-12-19T19:09Z` (post-`AUDIT.md` Round 2 PASS by `audit-1`, `#273`)
- **Prior receipt:** `notes/novelty-gate2-watch-2.md` (`2026-12-19T18:59:50Z`, PASS)
- **Claimed result:** Unconditional disproof of Huang–Jebara (2009, `arXiv:0908.1769v1` §4) / Vontobel (2011/2013, `arXiv:1107.4196v3` / *IEEE TIT* 59(3):1866–1901, `doi:10.1109/TIT.2012.2227109`, §IX.B `con:Bethe:perm:based:kernel:1`) for **every** integer $n \ge 2$ (incl. strictly PD positive unit-diagonal kernels and standard Gaussian RBF on $\mathbb{R}^2$; exact $n=2$ square witness $u^\top K_r u = 4(r-1)(5r-3) < 0$ for $r \in (3/5,1)$).

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 70 files under `watch/snapshots/`):**
   - Query: `"1107.4196" "0908.1769" "Vontobel" "Jebara" "Bethe permanent" "Bethe kernel" "perm:based:kernel" "optimal assignment kernel"`
   - Result: `0 lines across 0/70 files in 0.05s`.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"1107.4196"`, `"0908.1769"`, `"Vontobel"`, `"Bethe permanent kernel"`, `"Bethe kernel"`
   - Result: `0` hits (`counts={}`) across all 5 queries.

3. **OpenAlex live citation graph (Vontobel 2013 + Huang–Jebara 2009 + Vert 2008):**
   - `W2761017552` (`10.1109/tit.2012.2227109`, `cited_by=112`) and `W2198291345` (`1503.02217`, `cited_by=6`): checked all 2024–2026 and keyword-matching citers; read abstracts of `2612.17129` (wavefront BP), `2609.02017` (girth-dependent bounds), `2608.28031` (beyond $\sqrt{2}^n$ Bethe approx.), `10.1109/isit62367.2026.11653859` (double-cover analysis of block-structured positive matrices). None touch positive definiteness of Bethe-permanent kernels.
   - `W1628027163` (`0908.1769`, `cited_by=47`): no new citers beyond Gate 2.
   - `W1638267571` (`0801.4061`, Vert 2008, `cited_by=88`, `78` fetched): checked keyword-matching citers incl. `1606.01141` (Kriege–Giscard–Wilson, NIPS 2016, *On Valid Optimal Assignment Kernels*).

4. **GitHub Search API live:**
   - `"Bethe permanent" kernel` → `total=0`.
   - `"1107.4196"` → `total=0`.
   - `"0908.1769"` → `total=0`.

5. **Web search (`search_web`, no `chrome-devtools`):**
   - Queries: `("Bethe permanent" "positive definite" OR "positive semidefinite" OR "kernel") ("Vontobel" OR "Huang" "Jebara")`, `("1107.4196" OR "0908.1769") ("conjecture" OR "counterexample" OR "kernel" OR "positive semidefinite" OR "PSD")`, `("optimal assignment kernel" "multiplicative" OR "max(ad,bc)" OR "permanent kernel") ("positive definite" OR "counterexample" OR "Vontobel")`, `"The optimal assignment kernel is not positive definite" "Vert" (...)`, `"optimal assignment kernel" "Vert" "Huang" "Jebara" OR "Vontobel"`, `"Bethe" "permanent" "kernel" ("not positive definite" OR "counterexample" OR "indefinite" OR "negative eigenvalue")`, `"0801.4061" "Vert" (...)`, `"max(ad,bc)" OR "max(a*d,b*c)" ...`, `"On Valid Optimal Assignment Kernels" (...)`.
   - **Near miss documented:** **Jean-Philippe Vert (2008), `arXiv:0801.4061`**, *"The optimal assignment kernel is not positive definite"*, disproved Fröhlich et al.'s **additive** optimal assignment kernel $\max_\pi \sum_i k(x_i, y_{\pi(i)})$ (posted 2008, before Huang–Jebara 2009 and Vontobel 2011/2013 formulated the **Bethe-permanent** kernel conjecture $\mathrm{perm}_{\mathrm{B}}([\kappa(x_i, y_j)])$, which at $n=2$ is the **multiplicative** $\max(\theta_{11}\theta_{22}, \theta_{21}\theta_{12})$ and for $n \ge 3$ minimizes Bethe free energy over $\Gamma_n$). Kriege–Giscard–Wilson (`arXiv:1606.01141`, NIPS 2016) characterizes valid (hierarchy-based) optimal assignment kernels. Neither settles `con:Bethe:perm:based:kernel:1` for $\mathrm{perm}_{\mathrm{B}}$.
   - Result: `0` prior disproofs of `con:Bethe:perm:based:kernel:1` (or of multiplicative `max(ad, bc)` as a kernel) found.

## Uncovered Scope
- Full PDFs of paywalled papers (e.g., `10.1109/isit62367.2026.11653859`, `10.1109/tit.2024.3374787`, `10.4018/978-1-61520-911-8.ch002`), full PDF of `arXiv:0801.4061` (abstract + web snippets checked; confirmed additive Fröhlich et al. optimal assignment kernel), live `tools/arxiv_fetch.py` (skipped due to earlier lock contention; Gate 2 ran live `arxiv_fetch.py` cleanly 8 min earlier at `18:59Z`), GitHub code search (requires auth), and unindexed `x.com` posts.
- Note: `verify.py` not re-run by `watch-4` (coordinator performs final command check per `CHARTER.md` item 5).
