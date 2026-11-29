# Gate 3 Novelty & Pre-Report Receipt — `cook-2004-cs0409015-dcr-bb0` (`watch-1`)

- **Checked (UTC):** `2026-11-29T19:06:39Z` – `2026-11-29T19:07:03Z` (`<1h` fresh pre-report check, following earlier `16:48Z`–`17:02Z` citation & web sweep)
- **Watcher:** `watch-1`
- **Target:** `targets/cook-2004-cs0409015-dcr-bb0/` (`status: candidate`, `owner: attack-5`)
- **Primary Source:** Stephen A. Cook and Neil Thapen, *"The strength of replacement in weak arithmetic"*, `arXiv:cs/0409015v1` (*LICS 2004*, DOI `10.1109/lics.2004.1319620`; *ACM TOCL* 7(4):749–764, Oct 2006, DOI `10.1145/1183278.1183283`), `neil.tex` Section 1, lines 561–584 (strong $\Delta^b_1$-comprehension vs. $C^0_2 = \Sigma^b_0\text{-LIND} + \mathrm{BB}(\Sigma^b_0)$).
- **Claimed Resolution (`PROOF.md`):**
  1. **Theorem 1:** Unconditional syntactic inclusion $C^0_2 \vdash \mathsf{str\text{-}\Delta^b_1\text{-CA}}$ and $C^0_2(\alpha) \vdash \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha)$ for all general $\Sigma^b_1$ formulas (with carry-free multiplication bit-packing for fixed-width $\Sigma^b_0$-CA).
  2. **Theorem 2:** Unconditional **relativized** separation $\mathrm{PV}(\alpha) + \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha) \not\vdash \mathrm{BB}(\alpha, \beta)$ for every unbounded nondecreasing $\mathrm{PV}$-definable length function $\beta(x) \le |x|$ via the Sample-Query Random-Variable Model $K(F_{\mathrm{samp}})$, yielding $T_{\mathrm{str}}(\alpha) \subsetneq C^0_2(\alpha)$ and $\mathrm{PV}(\alpha) + \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha) \subsetneq \mathrm{PV}(\alpha) + \mathrm{BB}(\Sigma^b_0(\alpha))$.
  3. **Theorem 3 (with explicit open unrelativized scope):** Exact-$k$-to-$1$ collapse & constant-multiplicity barrier (with KPT sorted-tuple query-factoring obstruction), Valiant–Vazirani simultaneous $\mathbb{F}_2$-affine-hash isolation equivalence over $\mathrm{PV} + \mathsf{str\text{-}\Delta^b_1\text{-CA}}$, and explicit statement (§4.3) that the *unrelativized* separation $T_{\mathrm{str}} \not\vdash C^0_2$ remains open.
- **Verdict:** **PASS (OPEN / NOVEL & VERIFIED)** — Fresh `<1h` verification (`verify.py` + `notes/indep_check_check-3.py` both `PASS`) and zero prior resolutions of Cook–Thapen §1 strong $\Delta^b_1$-comprehension vs. $C^0_2$ found across all checked local snapshots, trackers, GitHub, arXiv, ECCC, OpenCitations, Zenodo, and web search.

## Fresh Verification Re-Run (`2026-11-29T19:06:39Z`)
- `.venv/bin/python -u targets/cook-2004-cs0409015-dcr-bb0/verify.py` -> exited `0` (`Suites 1–5 PASS`, `PASS`).
- `.venv/bin/python -u targets/cook-2004-cs0409015-dcr-bb0/notes/indep_check_check-3.py` -> exited `0` (`Checks 1–3 PASS`, `PASS`).

## Sources Searched & Exact Queries (`16:48Z`–`19:07Z`)
1. **Local Watch Snapshots (re-run `19:06Z`):**
   - `.venv/bin/python tools/novelty_grep.py "0409015" "Cook-Thapen" "Sample-Query"` -> only `watch/snapshots/arxiv/citing_papers.{json,md}` (`2610.15018`, `10.1145/3801091`, `2602.19934`, `2506.20221`) and `state.json` for `cook-2004-cs0409015-dcr-bb0` itself (`0` matches in competing repos).
2. **Trackers (`isitsolved.com` & `lefttosolve.com`, re-run `19:06Z`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "0409015" "Cook-Thapen" "Thapen"` -> `counts={}` (`16:51Z` queries for `"weak arithmetic"` and `"bounded collection"` also returned only unrelated LP/algebra/combinatorics entries).
   - `https://lefttosolve.com/api/problems` (`200`) -> `False` for `0409015`, `cook-thapen`, `thapen`, `comprehension`, `johannsen`.
3. **GitHub Live Discovery (re-run `19:06Z` & `16:52Z`):**
   - `gh search repos '"0409015"'`, `'"Cook Thapen"'`, `'"weak arithmetic" "comprehension"'` -> `0` repositories.
   - `gh search code '"The strength of replacement in weak arithmetic"'` -> `3` BibTeX/metadata indices only (`bibtex/bibtex.github.io`, `CIRDC`, `slebok/bibsleigh`); `gh search code '"Sample-Query"' '"BB"'` -> `0` results.
4. **Live arXiv & ECCC (re-run `19:06Z`):**
   - `https://arxiv.org/abs/cs/0409015` -> `[v1]` only (`The strength of replacement in weak arithmetic`).
   - `https://arxiv.org/abs/{2602.19934, 2610.15018, 2505.14516}` -> `[v1]`, `[v1]`, `[v1..v5]` respectively (all unchanged and inspected in `notes/novelty-gate2-watch-5.md`).
   - `https://arxiv.org/search/` (`16:54Z`): `'"0409015"'` (`0`), `'"comprehension axiom scheme" "bounded arithmetic"'` (`0`), `'"The strength of replacement in weak arithmetic"'` (`1`: `cs/0409015v1` itself).
   - `https://eccc.weizmann.ac.il/search/?q=Cook+Thapen+comprehension` (`200`, `19:06Z`) -> `0` `TR` reports.
5. **Citing Works & Zenodo (`16:54Z`):**
   - OpenCitations `doi:10.1145/1183278.1183283` (`36` citations) and `doi:10.1109/lics.2004.1319620` (`5` citations) — match `notes/novelty-gate2-watch-5.md` (`Ježil–Tsintsilidas 2602.19934v1`, `Ježil 2505.14516v5`, `Heil–Müller 2610.15018v1`, `Garlík 2016`, `Nguyen–Cook 2006`, `Krajíček 2019`); none proves $C^0_2 \vdash \mathsf{str\text{-}\Delta^b_1\text{-CA}}$ or separates $T_{\mathrm{str}}(\alpha)$ from $C^0_2(\alpha)$.
   - Zenodo `'"0409015"'` (`0`), `'"The strength of replacement in weak arithmetic"'` (`0`).
6. **Web Search (`16:56Z`–`17:02Z`):**
   - Queries `'"The strength of replacement in weak arithmetic" OR "cs/0409015" ("comprehension" OR "BB(Sigma^b_0)" OR "C^0_2" OR "DCR")'` and `'("strong Delta^b_1 comprehension" OR "Delta^b_1 comprehension axiom scheme") ("BB(Sigma^b_0)" OR "C^0_2" OR "Cook" "Thapen")'` -> return only `cs/0409015` / Cook–Thapen itself, zero follow-up resolutions.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **Ježil & Tsintsilidas (`2602.19934v1`, Feb 2026) & Ježil (`2505.14516v5`, *LMCS* 2026):** Address $\mathrm{PV}_1$ vs $\mathrm{BB}(\Sigma^b_1)$ under $\mathrm{NP} \not\subseteq \mathrm{P}/\mathrm{poly}$ and prime factorization in models of $\mathrm{PV}_1 + \mathrm{BB}(\Sigma^b_0)$; neither touches strong $\Delta^b_1$-comprehension or separates $T_{\mathrm{str}}(\alpha)$ from $C^0_2(\alpha)$.
- **Heil & Müller (`2610.15018v1`, Oct 2026) & Garlík (`2016`):** Construct local witness / reduced-power models for proof complexity generators and $R^1_2(g)$, not for $\mathrm{PV}(\alpha) + \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha) + \neg\mathrm{BB}(\alpha, \beta)$.

## What Was Not Covered (Coverage Limits)
- Unrelativized separation $T_{\mathrm{str}} \not\vdash C^0_2$ remains explicitly open in `PROOF.md` §4.3.
- Unpublished manuscripts or private repositories after `2026-11-29T19:07:03Z` and paywalled ACM TOCL PDF (`10.1145/1183278.1183283`) were not downloaded directly (`cs/0409015v1` `neil.tex` is the primary text).
