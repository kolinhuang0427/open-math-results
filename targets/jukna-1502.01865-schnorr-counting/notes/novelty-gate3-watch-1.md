# Gate 3 Novelty & Pre-Report Receipt — `jukna-1502.01865-schnorr-counting` (`watch-1`)

- **Checked (UTC):** `2026-11-29T14:00:19Z` – `2026-11-29T14:05:13Z` (`<1h` fresh pre-report check)
- **Watcher:** `watch-1`
- **Target:** `targets/jukna-1502.01865-schnorr-counting/` (`status: candidate`, `owner: scout-1`)
- **Primary Source:** Stasys Jukna, *"Lower Bounds for Monotone Counting Circuits"*, `ECCC TR14-169` (Dec 2014) / `arXiv:1502.01865v1` (Feb 2015, PDF rev. Oct 2018) / *Discrete Applied Mathematics* 213:139–152 (Aug 2016, DOI `10.1016/j.dam.2016.04.024`), **Section 10, Problem 3** (*"Can Schnorr's argument for $\mathrm{C}(f)$ be extended to $\mathrm{C}_{0/1}(f)$?"*).
- **Claimed Resolution (`PROOF.md`):**
  1. **Theorem A:** Every $\{\cup, *\}$-circuit over $2^{[n]}$ (even with constant inputs $\emptyset, \{\emptyset\}$) producing $\mathcal{F} \subseteq 2^{[n]}$ has at least $\mathrm{sep}(\mathcal{F})$ union gates; hence $\mathrm{C}_{0/1}(f) \ge \mathrm{C}_{0/1}^+(f) \ge \mathrm{sep}(\mathrm{sup}(f))$ for every $f \in \mathbb{N}[x_1,\dots,x_n]$, giving $\mathrm{C}_{0/1}(f) \ge |\mathrm{mon}(f)| - 1$ for every multilinear separated polynomial (such as $\mathrm{Clique}_{n,r}$).
  2. **Theorem B:** For general non-multilinear separated polynomials in $\mathbb{N}[x_1,\dots,x_n]$, $\mathrm{C}_{0/1}(f) \ge |\mathrm{mon}(f)| - 1$ fails exponentially: lifting any $2$-cover-free family $\mathcal{A} \subseteq 2^{[n]}$ yields separated $f_{\mathcal{A}}$ with $\mathrm{C}(f_{\mathcal{A}}) \ge |\mathcal{A}| - 1$ and $\mathrm{C}_{0/1}(f_{\mathcal{A}}) \le n - 1 + \lfloor\log_2|\mathcal{A}|\rfloor + \mathrm{wt}(|\mathcal{A}|) - 1$ (explicit $S(2,3,13)$ gives homogeneous degree-$19$ $f$ with $|\mathrm{mon}(f)| = 26$ vs $\mathrm{C}_{0/1}(f) \le 18$, and random $p = 1/3$ deletion gives $2^{\Omega(n)}$ vs $O(n)$ for $n \ge 25$).
- **Verdict:** **PASS (OPEN / NOVEL & VERIFIED)** — Fresh `<1h` verification (`verify.py` + `notes/indep_check_check-2.py` both `PASS`) and zero prior resolutions of `1502.01865` Problem 3 found across all checked snapshots, trackers, GitHub, arXiv, ECCC, OpenCitations, Zenodo, and web search.

## Fresh Verification Re-Run (`2026-11-29T14:00:19Z`)
- `.venv/bin/python -u targets/jukna-1502.01865-schnorr-counting/verify.py` -> exited `0` (`Suite 1 PASS`, `Suite 2 PASS`, `Suite 3 PASS`, `PASS`).
- `.venv/bin/python -u targets/jukna-1502.01865-schnorr-counting/notes/indep_check_check-2.py` -> exited `0` (`PASS`).

## Sources Searched & Exact Queries (`2026-11-29T14:00Z`–`14:05Z`)
1. **Local Watch Snapshots:**
   - `.venv/bin/python tools/novelty_grep.py "1502.01865" "TR14-169" "monotone counting" "Schnorr" "C_{0/1}" "approximating circuits"` -> only `jukna-1502.01865-schnorr-counting` citations in `watch/snapshots/arxiv/` plus unrelated Schnorr signature/gate-elimination/VP-vs-VNP mentions (`facebookresearch__atlas-lean`, `BenoitSchillings__pnp`, `cslib-community`, `kongeskog__formal-math`).
   - `grep -rn -i -E "1502\.01865|TR14-169|monotone counting|C_\{0/1\}|Schnorr" watch/snapshots/eccc-2026-index.md watch/snapshots/1337-solved-conjectures/ watch/snapshots/formal/` -> truncated check on `eccc-2026-index.md`, `1337-solved-conjectures/`, `formal/` showed `0` complexity-counting matches (unrelated `Schnorr` crypto Lean files only in `discovered/`).
2. **Trackers (`isitsolved.com`, `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "1502.01865" "TR14-169" "Jukna" "Schnorr" "monotone counting"` -> `counts={}` for `1502.01865` and `TR14-169`; `Jukna` returns only `IIS-C-2143` (`arXiv:1203.5414v2`); `Schnorr` returns only lattice SVP/crypto (`IIS-O-0121`, `0113`, `0356`); `monotone counting` returns unrelated combinatorics/number-theory reports.
   - `https://lefttosolve.com/api/problems` (`30` items) -> `False` for `1502.01865`, `tr14-169`, `jukna`, `monotone counting`.
3. **GitHub Live Discovery (`gh search`):**
   - `gh search repos '"1502.01865"'`, `'"TR14-169"'`, `'"monotone counting" "circuits"'` -> `0` repositories.
   - `gh search code '"C_{0/1}" "Schnorr"'` -> `0`; `gh search code '"1502.01865"'` -> `1` metadata mirror (`HeinrichHartmann/arxiv_meta 2015-02-09.json`) only.
4. **Live arXiv & ECCC:**
   - `https://arxiv.org/abs/1502.01865` -> `[v1]` only (`Lower Bounds for Monotone Counting Circuits`).
   - `https://arxiv.org/abs/2207.08701` -> `[v1]`, `[v2]`, `[v3]` (`Notes on Boolean Read-k and Multilinear Circuits`, already audited in `AUDIT.md` & `novelty-gate2-watch-6.md`).
   - `https://eccc.weizmann.ac.il/search/?q=monotone+counting+Schnorr` (`200`) -> `0` `TR` reports.
5. **Citing Works (OpenCitations):**
   - OpenCitations `doi:10.1016/j.dam.2016.04.024` (`5` citers: `10.4086/toc.2017.v013a018`, `10.1007/978-3-030-62536-8_3`, `10.1016/j.jcss.2021.10.004`, `10.1016/j.dam.2024.09.023`, `10.1007/s00453-023-01108-0`) and `doi:10.1137/16M1064738` (*SIDMA* 2016 tropical circuits, `11` citers incl. Springer 2023 *Tropical Circuit Complexity* & `10.1145/3725229` 2025) — unchanged since Gate 2 receipt `notes/novelty-gate2-watch-6.md`; none addresses $\mathrm{C}_{0/1}(f)$ or $\{\cup, *\}$-circuits for Problem 3.
6. **Zenodo & Web Search:**
   - Zenodo `'"1502.01865"'` -> `0`; `'"monotone counting" "Schnorr"'` -> `131` unrelated entries.
   - Web search queries `'"Lower Bounds for Monotone Counting Circuits" OR "1502.01865" OR "TR14-169" ("Schnorr" OR "Problem 3" OR "C_{0/1}")'` and `'"Jukna" ("C_{0/1}" OR "monotone counting circuits" OR "approximating circuits") "Schnorr" -1502.01865'` -> describe `1502.01865` / *DAM* 2016 itself, zero follow-up resolutions of Problem 3.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Jukna (2016 *SIDMA*, `10.1137/16M1064738`) & Jukna (2023 Springer monograph *Tropical Circuit Complexity*):** Extend cover-free / Schnorr-type arguments to $(\cup, +)$ Minkowski sumset and $(\min, +)$ tropical DP circuits over $\mathbb{N}^n$, not $\{+, \times\}$ counting circuits $\mathrm{C}_{0/1}(f)$ over $\{0,1\}^n$ ($x^2 = x$) or $\{\cup, *\}$-circuits over $2^{[n]}$.
- **Jukna (2025 *DAM*, `arXiv:2207.08701v3`):** Studies read-$k$ and multilinear Boolean circuits, citing Schnorr only for standard monotone arithmetic $\mathrm{C}(f)$.

## What Was Not Covered (Coverage Limits)
- Live `https://arxiv.org/search/` HTML queries timed out on read during this window (mitigated via live `https://arxiv.org/abs/1502.01865` & `2207.08701`, OpenCitations, and `search_web`).
- Unpublished manuscripts after `2026-11-29T14:05:13Z` and paywalled Springer monograph PDFs (`Tropical Circuit Complexity`) are outside direct read scope.
