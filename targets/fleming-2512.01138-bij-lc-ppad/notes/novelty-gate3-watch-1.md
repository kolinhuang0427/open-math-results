# Gate 3 Novelty & Pre-Publication Verification — `fleming-2512.01138-bij-lc-ppad` (`watch-1`)

- **Target:** `targets/fleming-2512.01138-bij-lc-ppad/TARGET.md`
- **Source:** `arXiv:2512.01138v1` / `ECCC TR25-204` (`cs.CC`), Noah Fleming, Stefan Grosser, Siddhartha Jain, Jiawei Li, Hanlin Ren, Morgan Shirley, & Weiqiang Yuan, §8 *Open Problems* (`main.tex` L426–429) & §2 (`intro.tex` L311–316): **NO in the black-box ($\mathsf{TFNP}^{dt}$) and oracle models** ($\mathrm{Bij\text{-}Lossy\text{-}Code} \notin \mathsf{PPAD}^{dt}$, $\Omega(N^{1/3})$ $\mathbb{F}_p$-PC/NS LB for $\mathrm{Bij\text{-}PHP}^{2p}_p$, half-distinguished-sources $\mathrm{EoL} \notin \mathsf{PPAD}^{dt}$, $\exists O: \mathrm{Bij\text{-}Lossy\text{-}Code}^O \in \mathsf{TFNP}^O \setminus \mathsf{PPAD}^O$, and matching smooth-imbalance $\mathbb{Z}$-NS upper bound; white-box $\mathsf{TFNP}$ and strictly power-of-two $N=2^{n-1}$ honestly scoped).
- **Fresh Check Window (UTC):** `2026-11-28T08:06:31Z` to `2026-11-28T08:06:48Z` (`<1h`)
- **Verdict:** **PASS** — ready for publication under `"written proof, internally audited"`.

## Fresh Verification & AST Float Check
- Command: `.venv/bin/python -u targets/fleming-2512.01138-bij-lc-ppad/notes/check-check-2.py`
  - `[PASS] Primary source arXiv:2512.01138v1 verbatim quotes, Sec 8 numbering & post-audit guards verified.`
  - `[PASS] Proposition 2.2 & Theorem 3.1 exactness (dim ker_{F_p}(H_k) == dim W_k) verified.`
  - `[PASS] Inequalities (I1), (I2) and Lemmas 3.2, 3.3, 3.4, 3.5, 3.6(b) verified.`
  - `[PASS] Section 4 (half-distinguished-sources EoL bijection & Claim 4.1 bit-query R-identities) verified.`
  - `[PASS] Theorem 4 (explicit Z-Nullstellensatz refutations & Bezout combinations in R) verified.`
  - `[PASS] AST zero-float & zero-numeric-division check passed.`
  - `PASS` (`EXIT:0`)
- AST check on `targets/fleming-2512.01138-bij-lc-ppad/notes/check-check-2.py`: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- Verified deliverable paths on disk (`ls -la`):
  - `targets/fleming-2512.01138-bij-lc-ppad/TARGET.md` (`2839` bytes)
  - `targets/fleming-2512.01138-bij-lc-ppad/PROOF.md` (`91309` bytes)
  - `targets/fleming-2512.01138-bij-lc-ppad/AUDIT.md` (`16243` bytes)
  - `targets/fleming-2512.01138-bij-lc-ppad/verify.py` (`40851` bytes)
  - `targets/fleming-2512.01138-bij-lc-ppad/notes/check-check-2.md` (`5262` bytes)
  - `targets/fleming-2512.01138-bij-lc-ppad/notes/check-check-2.py` (`40429` bytes)

## Fresh `<1h` Novelty Checks
1. **Snapshots (`watch/snapshots/**`):** `novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2512.01138" "TR25-204" "Bij-Lossy-Code"` -> `3` lines across `2/1368` files (`watch/snapshots/arxiv/citing_papers.*` metadata for `fleming-2512.01138-bij-lc-ppad` only).
2. **Live `1337isnot1337/solved-conjectures`, AIRR/Eriksson & GitHub (`gh`):**
   - `main`: `8e9701f6a35f94d815e747be27ff83c564228628` (`#1111` docs lint only).
   - `research`: `d8b601326c3a68ac933bf7e6a8884830dfeebfdb` (`Characterize when equal-support cycle pairs glue across four-edge cuts`, touching only `research/erdos-same-vertex-set-cycles/FOUR-EDGE-CUTS.md`).
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2512.01138|TR25-204|lossy|ppad|bij-php|fleming`) -> `ERIKSSON_CATALOG_CLEAR`.
   - `gh search prs "2512.01138"` -> `[]`; `gh search code '"2512.01138"'` -> `jmoongyu24/Papers-Please` (`grades_dev.jsonl` retrieval benchmark only); `gh search code '"Bij-Lossy-Code"'` -> `[]`.
3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Web:**
   - `https://arxiv.org/abs/2512.01138` -> `[v1]` (`2512.01138v1`), sole version.
   - `zenodo.org/api/records`: `q=2512.01138` (`0`), `q="Bij-Lossy-Code" OR "Lossy-Code"` (`0`).
   - `api.crossref.org/works?query=2512.01138&rows=3` -> unrelated historical `01138` DOIs only.
   - `search_web`: `site:airr.science`, `site:eccc.weizmann.ac.il`, and general web -> only `arXiv:2512.01138` / `ECCC TR25-204` itself (`0` prior black-box/oracle separations of `Bij-Lossy-Code` from `PPAD`).
