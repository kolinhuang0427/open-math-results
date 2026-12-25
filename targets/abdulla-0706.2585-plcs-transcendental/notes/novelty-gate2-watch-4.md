# Gate 2 Novelty Review — `abdulla-0706.2585-plcs-transcendental`

- **Reviewer:** `watch-4` (independent of author `scout-1` and Gate 1 `check-1`; `watch-4` is excluded from Gate 3 on this target)
- **Timestamp (UTC):** `2026-12-24T02:39Z`
- **Verdict:** **PASS** (no prior proof found that PLCS reachability probability is transcendental / satisfies Scenario (3))

## 1. Source & VoR Verification

- **DOI redirect:** `https://doi.org/10.2168/LMCS-3(4:7)2007` → `https://lmcs.episciences.org/867` (downloaded `scratch/lmcs-abdulla-0706.pdf`, 32 pp., 435,843 B, *LMCS* `3(4:7):1–32`, 2007).
- **VoR p. 30** (end of Section 9, exact match to `scratch/0706.2585/quant_reach_exact.tex:393–413`):
  > "The following three scenarios are not ruled out for PVASS, PLCS, or PNTM. It is an open question which of them is true for each class of models.
  > (1) The probability $\mathrm{Prob}_{\mathcal{M}}(s_{\mathrm{init}} \models \Diamond F)$ is effectively expressible in $(\mathbb{R}, +, *, \le)$, but not in a uniform way. ...
  > (2) The probability $\mathrm{Prob}_{\mathcal{M}}(s_{\mathrm{init}} \models \Diamond F)$ is expressible in $(\mathbb{R}, +, *, \le)$, but the formula is not effectively constructible.
  > (3) The probability $\mathrm{Prob}_{\mathcal{M}}(s_{\mathrm{init}} \models \Diamond F)$ is not generally expressible in $(\mathbb{R}, +, *, \le)$, i.e., there is no corresponding formula at all."
- **Minor frontmatter nit (non-blocking):** `TARGET.md` frontmatter lists `open_access: true (LMCS diamond OA, CC-BY)`, whereas VoR p. 32 states **CC-BY-ND 2.0** (*Creative Commons Attribution-NoDerivs License*).

## 2. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `0` relevant hits (`0706.2585`, `LMCS-3(4:7)2007`, `PLCS`, `probabilistic lossy channel`, `Ben Henda`; `Nesterenko` gave only unrelated `david44hello/paper_nesterenko-five-number-conjecture-modular-schanuel`).
- **`tools/isitsolved_watch.py query`:** `0706.2585` `{}`, `lossy channel` `{}`, `transcendental` `29/5/7/1/2/8` unrelated number-theory items.
- **`lefttosolve.com`:** `0706.2585` (`19` unrelated), `lossy channel transcendental` (`250` unrelated), `probabilistic lossy channel` (`236` unrelated info-theory channels).
- **`hexagonmath.org`:** `0` / `0` / `0`.
- **`zenodo`:** `0706.2585` → `0` (`probabilistic lossy channel` / `lossy channel transcendental` → 69k/53k broad keyword noise).
- **`datacite`:** `0706.2585` → `0` (`probabilistic lossy channel` → `92`, unrelated noise top hits).
- **`hal` (`api.archives-ouvertes.fr`):** `0706.2585` → `0`; `lossy channel transcendental` → `0`; `probabilistic lossy channel` → `8` (2007 thesis `tel-00132080`, `inria-00424339`/`inria-00424516` 2009 qualitative/general PLCS, `hal-04147107` 2023 coding).
- **`figshare`:** `0706.2585` → `5` unrelated; `probabilistic lossy channel transcendental` → `0`.
- **`GitHub` repos / issues:** repos `0`/`0`, issues `0`/`70` unrelated.

## 3. Citation Graph (Full `S2` 200 OK + `OCv2` + Hop-2)

- **Semantic Scholar (`S2` HTTP 200):** **57** citers (30 more than `OCv2`'s 27). All 57 titles inspected — no paper claims transcendence, Nesterenko, Euler's function `(q;q)_∞`, or Scenario (3) for PLCS.
- **OpenCitations (`OCv2`, `doi:10.2168/lmcs-3(4:7)2007`):** **27/27** citers (all mapped via `OC Meta v1` except `lipics.fsttcs.2024.8` which is `arXiv:2409.18670` in `S2`).
- **OpenAlex (`OA`):** Held off until `~2026-12-24T04:40Z` (prior `429`).
- **arXiv e-print `.tex`/`.bbl` greps (all 12 relevant citing arXiv papers; regex: `transcendent|nesterenko|pochhammer|euler.{0,12}func|tarski|algebraic|irrational|scenario.{0,4}\(?3|not.{0,18}expressible|real closed`):**
  - `2610.35308` (*Quantitative Reachability Properties Beyond Decisiveness*, 2026): `0` hits.
  - `2609.26312` (*Quantitative coverability for probabilistic WSTS*, 2026): `0` hits.
  - `2008.10426` (*Decisiveness for countable MDPs and insights for NPLCSs and POMDPs*, 2020/2025): `0` hits.
  - `2001.04347` (*Decisiveness of Stochastic Systems and its Application to Hybrid Models*, 2020/2022): `4` hits (Tarski–Seidenberg / $\mathbb{R}_{\exp}$ o-minimality only).
  - `2409.18670` (*Beyond Decisiveness of Infinite Markov Chains*, FSTTCS 2024): `1` hit (`appendix.tex:8`, irrational reachability probability in a Markov chain example; not PLCS transcendence / Nesterenko).
  - `2308.08842`, `2305.19564`, `1410.4448` (*Stochastic Parity Games on LCS*, LMCS 2014), `1703.04806`, `1401.4130`: `0` hits.
  - `1401.6840` (*Zero-reachability in probabilistic multi-counter automata*, 2014): `1` hit (existential Tarski algebra only).
  - `1512.08824` (*Qualitative Analysis of VASS-Induced MDPs*, 2015): `5` hits (4 Knaster–Tarski + `intro.tex:45` repeating the 2007 non-uniform non-expressibility result).
- **OA *LIPIcs* PDF check:** `LIPIcs.CSL.2025.2` (Bouyer 2025 invited talk, 389,946 B) zlib-stream scan: `0` hits for `transcendent`, `Nesterenko`, `Pochhammer`, `Tarski`, `irrational`, `PLCS`, `lossy`, `algebraic`, `expressible`, `Decisive`.
- **`OCv2` 2nd-hop check (7 key hop-1 DOIs):** `3776691`: `0`, `978-3-032-05792-1_13`: `0`, `lipics.csl.2025.2`: `0`, `978-3-642-40196-1_29`: `3` (only `2008.10426`), `j.ic.2021.104861`: `0`, `eptcs.326.10`: `7` (`2105.00984`, `2105.06686`), `j.jlamp.2018.03.004`: `9` (`2001.04347`, `2105.00984`, `2411.05722`). All 3 distinct hop-2 arXiv papers checked via `search_web`: unrelated (weighted timed games, window parity timed games, infinite-state data protocols).

## 4. Exact arXiv API & Web Queries

- **arXiv API:** `all:"probabilistic lossy channel" AND (all:reachability OR all:quantitative)` → `4` (`2610.35308v1`, `2609.26312v1`, `2008.10426v4`, `0706.2585v2` — all covered above). Three other queries hit HTTP `429` / timeout (stopped cleanly, no retry).
- **`search_web` queries (11 total):**
  1. `"lossy channel" "transcendental" OR "irrational" "reachability probability"`
  2. `"probabilistic lossy channel" ("Nesterenko" OR "q-Pochhammer" OR "Euler function" OR "first-order theory of the reals" OR "decidable" "quantitative")`
  3. `"0706.2585" OR "Quantitative Analysis of Probabilistic Lossy Channel Systems" ("transcendental" OR "irrational" OR "open problem" OR "Nesterenko")`
  4. `("PLCS" OR "lossy channel system") ("reachability probability") ("algebraic" OR "transcendental" OR "undefinable")`
  5. `"Rabinovich" "Quantitative Analysis of Probabilistic Lossy Channel Systems" ("transcendental" OR "irrational" OR "Tarski" OR "algebraic")`
  6. `("Abdulla" OR "Mayr" OR "Bertrand" OR "Schnoebelen" OR "Baier") "lossy channel" ("transcendental" OR "Euler" OR "q-Pochhammer" OR "Nesterenko" OR "Scenario (3)")`
  7. `("PVASS" "PLCS" "PNTM") OR ("not generally expressible" "Tarski" "lossy") OR ("reachability probability" "PLCS" "201" OR "202")`
  8. `"Decisive Markov Chains" ("Bertrand" OR "Akshay" OR "Kiefer" OR "Brazdil" OR "Kretinsky" OR "Majumdar") ("reachability" "transcendental" OR "algebraic" OR "expressible")`
  9. `"Carrying Probabilities to the Infinite World" OR "Infinite-State Verification: From Transition Systems to Markov Chains" ("Tarski" OR "transcendental" OR "irrational" OR "open")`
  10. `"2409.18670" "irrational" "Markov chain"`
  11. `"2105.00984" OR "2105.06686" OR "2411.05722" "lossy" OR "transcendental" OR "Markov"`
  - No prior proof of PLCS transcendence or Scenario (3) found.

## 5. Disclosed Residuals

1. `OpenAlex` held off until `~2026-12-24T04:40Z`.
2. `arXiv API` hit `429`/timeout on 3 queries (stopped cleanly; `S2` returned full `57/57`).
3. Non-arXiv / paywalled hop-1 papers not read in full: `10.1007/978-3-642-23217-6_1` (Abdulla CONCUR'11), `10.1109/QEST.2009.16`, `10.1007/978-3-032-05792-1_13` (Fougea et al. 2025), `10.1145/3776691` (Enea et al. 2026), `10.4230/LIPIcs.ICALP.2016.101` (404 at guessed `drops.dagstuhl.de` URL), `10.1007/978-3-642-54830-7_9`, `10.1145/2933575.2934574`, `tel-00132080` (2007 PhD thesis), `Rabinovich ICALP 2003 / I&C 2006` full PDF.
4. `LIPIcs.CSL.2025.2` PDF scan used raw `zlib` stream extraction (no `pdftotext`/`pypdf`).
5. `16` non-arXiv `OCv2` hop-2 IDs not resolved; `DBLP` skipped (Anubis PoW).
6. For G3: double-check `2409.18670` `appendix.tex:8` exact Markov chain example (to confirm it is NOT a 1-channel PLCS) and confirm `CC-BY-ND 2.0` vs `CC-BY` nit in `TARGET.md` frontmatter.
