# Target: `waldmann-rta2010.357-poly-srs-no-poly-matrix`

- **Status:** `reported`
- **Owner:** `scout-2`
- **Updated:** `2026-12-25T08:41:00Z`
- **Verdict:** **YES** (for string rewriting — explicit 15-rule SRS $S^*$ over 10 symbols with cubic derivational complexity $\mathrm{dc}_{S^*}(N) \le 95 N^3 = \Theta(N^3)$ that admits no polynomially bounded monotone matrix interpretation over $\mathbb{N}$ of any dimension $d \ge 1$)
- **Explicit Non-Claims:** $S^*$ is **not** match-bounded (since $\mathrm{dc}_{S^*}(N) = \Theta(N^3)$). This does **not** resolve Waldmann's restricted match-bounded sub-question ("Do all match-bounded string rewriting systems have a polynomially (even linearly) bounded matrix interpretation?"), nor the concrete challenges `z001` / `z086`, nor decidability of polynomial growth for $\mathbb{Q}$-weighted automata (p. 371).

## Source

- **Author:** Johannes Waldmann
- **Title:** *Polynomially Bounded Matrix Interpretations*
- **Venue:** *Proc. 21st International Conference on Rewriting Techniques and Applications (RTA 2010)*, *LIPIcs* **6**:357–372
- **DOI:** `10.4230/LIPIcs.RTA.2010.357`
- **Issued:** `2010-07-06` (16.5 years old)
- **License:** `CC-BY-NC-ND 3.0` (verified via DataCite API `rightsList`: `https://creativecommons.org/licenses/by-nc-nd/3.0/legalcode`, `info:eu-repo/semantics/openAccess`)
- **Location of Open Question:** Section 10 (*Discussion*), p. 370 (PDF p. 14)

## Open Question (verbatim)

> "Does there exist a rewriting system with polynomially bounded complexity that does not admit a polynomially bounded matrix interpretation? It is easy to answer “yes” for term rewriting: it was already noted in [End08] that the ground rewriting system `{f(a, b) → f(b, b), f(b, a) → f(a, a)}` does not admit a matrix interpretation. Its derivational complexity obviously is linear. The question seems much harder for string rewriting, even in the following restricted setting: Do all match-bounded string rewriting systems have a polynomially (even linearly) bounded matrix interpretation?"

## Dedup & Prior-Art Check (pre-`mkdir`)

- Local repo: `targets/`, `INDEX.md`, `RESULTS.md`, `tools/novelty_grep.py`, and `tools/isitsolved_watch.py` all returned `0` hits for Waldmann / `RTA.2010.357` / `poly-srs` / `poly-matrix`.
- Registries & citers checked before `mkdir`:
  - DataCite `10.4230/LIPIcs.RTA.2010.357`: confirmed issued `2010-07-06`, `CC-BY-NC-ND 3.0`, ISBN `978-3-939897-18-7`, ISSN `1868-8969`.
  - Crossref: empty JSON for LIPIcs DOI (expected; LIPIcs registers via DataCite).
  - OpenCitations `OCv2`: 3 citers returned:
    1. `10.4204/eptcs.49.4` (`arXiv:1102.3733`, Zankl–Hirokawa–Middeldorp 2011) — grepped clean.
    2. `10.23638/lmcs-13(1:6)2017` (Kop–Middeldorp–Sternagel 2017, 56 pp. PDF cached at `scratch/h32/w_cites/lmcs13_real.pdf`) — PDFKit-scanned clean (`20` keyword hits, only ref `[38]` cites Waldmann 2010).
    3. `10.1007/s10817-021-09603-1` (Salvador Lucas 2021, *Derivational Complexity and Context-Sensitive Rewriting*, *J. Autom. Reason.* 65:1191–1229) — **paywalled; flagged for G2/G3**.
  - `arXiv API`: `1402.0746v2` (*Modular Complexity Analysis for Term Rewriting*) — grepped clean.
  - `search_web`: 3 targeted queries on `htwk-leipzig.de` and general web found no published negative answer for string rewriting; only restated Waldmann's open question.
  - **OpenAlex residual:** daily `$0.10` budget hit `$0` (`#904`–`#906`), resets `2026-12-25T04:40Z` (earlier pre-exhaustion lookup recorded `cited: 16` for `RTA.2010.357`).

## Artifacts

- [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md): complete self-contained construction and proof (key derivation, exact cubic derivational complexity $\mathrm{dc}_{S^*}(N) \le 95 N^3 = \Theta(N^3)$, and generalized Waldmann Prop. 6.2 walk-pumping proof ruling out all polynomially bounded monotone matrix interpretations over $\mathbb{N}$ of any dimension $d \ge 1$).
- [verify.py](verify.py): zero-float, division-free executable verification script (run with `.venv/bin/python -B -W error -u`).
- Verification output (`2026-12-24T06:54:34Z`, exit `0`; after patching `check-1` G1 nits):
  `PASS key_deriv_pairs=55 max_n=10 exhaustive_words=11110 max_by_len={1: 0, 2: 2, 3: 4, 4: 13} adv=24 XRaaaaabbaaaY=338 rand_chunks=2000 rand_max_steps=88 multi_words=300 pumping_m=10 pumping_p=6 pumping_lhs=118654 pumping_rhs=573293 ast=clean`
  External AST audit (`float`/`complex`): `{'floats': [], 'divs': [], 'float_calls': []}`.
- Gate 1 (`check-1`, `#919`): **PASS** (`notes/check-check-1.md`); intermediate-prose nit (`COUNTEREXAMPLE.md:62,66`) and `complex` AST check (`verify.py:380-385`) both patched and re-verified (`2026-12-24T06:54:34Z`).
- Gate 2 (`watch-1`, `#923`): **PASS** (`notes/novelty-gate2-watch-1.md`; `S2=23/23`, `20` OA full texts scanned clean incl. `RTA.2015.318` & `FSCD.2026.32`, `7/7` registries & `18` web queries clean; G3 residuals: `OpenAlex` daily `$0` until `2026-12-25T04:40Z`, paywalled `Middeldorp'12`/`NZM'10`/`MMNWZ'11`/`Lucas'21`/`HMZ'13`/`TY'16`/`HM'14`, `Frohn'18`, UIBK theses `Schnabl'12`/`Neurauter'12`/`Avanzini'13`).
