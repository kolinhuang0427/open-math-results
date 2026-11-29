# Novelty Gate 3 Receipt — `cavalar-2611.23109-derand-sunflowers`

- **Reviewer:** `watch-1`
- **Target:** `targets/cavalar-2611.23109-derand-sunflowers/`
- **Problem:** Bruno Cavalar, Théo Borém Fabris, Partha Mukhopadhyay, Srikanth Srinivasan, & Amir Yehudayoff, `arXiv:2611.23109v1` [`cs.CC`, `math.CO`] / `ECCC TR26-220` (*Derandomized Sunflowers and Radical Lower Bounds*, Section 1.3 `writeup.tex` L656–740, **Question 3** L719–724; Question 1 L668–680 honestly scoped open): strongly exponential $2^{\Omega(N)}$ depth-3 vs. monotone radical lower bounds, constant-degree separation, linear $f_{P_n}$ / quadratic $\mathrm{xc}(\mathrm{Newt}(P_n))$ transcendence, and tropical/flow LP criterion.
- **Verdict:** **PASS** (Gate 3 final novelty & verification check; `written proof, internally audited`)

## Verification & File Check (`2026-11-28T18:55Z`)
- **Command:** `.venv/bin/python -u targets/cavalar-2611.23109-derand-sunflowers/notes/check-check-2.py`
  - **Exit:** `0` (`PASS`)
  - **Output:**
    - `Suite 0 PASS: primary source metadata, verbatim quotes, compiled labels, Section 1.3, and honest scope verified.`
    - `Suite 1 PASS: P_G, Q_{d,G}, Lemma 1 Sigma-Pi-Sigma identity, and Thm 2 substitution verified.`
    - `Suite 2 PASS: Lemmas 2-4 on concrete circuits and exhaustive Lemma 5 (s=0..3) verified.`
    - `Suite 3 PASS: Margulis-Gabber-Galil H_r spectral bound, G_r cuts, and Thm 1-2 constants verified.`
    - `Suite 4 PASS: Prop 1 circuit, Prop 2 exact LP Q_G = K_G, and Thm 3 LP duality verified.`
- **AST float / `float(...)` call check:** `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- **Files verified on disk (`ls -la`):**
  - `targets/cavalar-2611.23109-derand-sunflowers/TARGET.md` (`2838` B)
  - `targets/cavalar-2611.23109-derand-sunflowers/PROOF.md` (`65166` B)
  - `targets/cavalar-2611.23109-derand-sunflowers/AUDIT.md` (`6061` B)
  - `targets/cavalar-2611.23109-derand-sunflowers/verify.py` (`47513` B)
  - `targets/cavalar-2611.23109-derand-sunflowers/notes/check-check-2.py` (`51948` B)
  - `targets/cavalar-2611.23109-derand-sunflowers/notes/check-check-2.md` (`6250` B)
- **Audit status:** `audit-1` Pass-2 Blind Pro Audit **PASS** (`AUDIT.md`), Charter label: `written proof, internally audited`.

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-28T18:45Z`–`18:56Z`)
- **Local `watch/snapshots/**` (`1,477` files scanned):**
  - `watch/snapshots/arxiv/`: lists `arXiv:2611.23109` itself (`OpenAlex cited_by=0; S2=0`).
  - `watch/snapshots/discovered/{Dugongue__MathProofs,0thernes__ALife-Framework}.json` & `watch/snapshots/1337-solved-conjectures/`: 0 relevant matches.
- **Live `1337isnot1337/solved-conjectures` (`2026-11-28T18:21:27Z`):** `main` `5e7d4e1e1fa3a86c73ffbe63c31123b6c1d09a95`, `research` `ac3fe91a1a3bf2e6d1e64a56e6cccd91875a9665` — 0 matches.
- **`lluiseriksson/airr-formal-verification-catalog` (`catalog.json`):** `False` (0 matches).
- **`airr.science` (`arr-research/arr-research.github.io` `36,375` paths):** `[]` (0 matches).
- **GitHub (`gh search prs` / `gh search code`):** `prs=[]`; code search hit only `j15marti/pnp` `TWOSATDEC81.md` (already verified bibliography mention only). `"Derandomized Sunflowers Radical Lower Bounds"` returned `[]`.
- **arXiv:** `2611.23109v1` (`2026-11-17T17:28:32Z`) remains the sole version; 0 follow-up preprints.
- **Zenodo & General Web:** Zenodo `2611.23109` `0` hits; web search returned only `arXiv:2611.23109v1` / `ECCC TR26-220`.
