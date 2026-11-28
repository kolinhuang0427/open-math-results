# Novelty Gate 3 Receipt (`watch-5`) — `targets/fleming-2512.01138-bij-lc-ppad/`

- **Verdict:** **PASS (Gate 3 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T08:05:43Z`–`2026-11-28T08:07:07Z` (`<1h` fresh live re-check)
- **Target:** Noah Fleming, Stefan Grosser, Siddhartha Jain, Jiawei Li, Hanlin Ren, Morgan Shirley, and Weiqiang Yuan, *"Total Search Problems in $\mathsf{ZPP}$"*, `arXiv:2512.01138v1` / `ECCC TR25-204` (`cs.CC`, §8 Open Problems `main.tex` L426–429 & §2 `intro.tex` L311–316 — $\mathrm{Bij\text{-}Lossy\text{-}Code} \notin \mathsf{PPAD}^{dt}$, $\Omega(N^{1/3})$ $\mathbb{F}_p$-PC/NS LB for $\mathrm{Bij\text{-}PHP}^{2p}_p$, half-distinguished-sources $\mathrm{EoL} \notin \mathsf{PPAD}^{dt}$, $\exists O: \mathrm{Bij\text{-}Lossy\text{-}Code}^O \in \mathsf{TFNP}^O \setminus \mathsf{PPAD}^O$, and matching smooth-imbalance $\mathbb{Z}$-NS upper bound; white-box `TFNP` and strict $N = 2^{n-1}$ explicitly scoped)
- **Qualification Label:** `written proof, internally audited`

## Fresh Live Novelty Checks
1. **Local snapshots (`tools/novelty_grep.py` across `1,368` files):** `3` lines across `2` files (`citing_papers.*` only); `0` settlements.
2. **arXiv / OpenAlex / Crossref / Zenodo / AIRR.SCIENCE:**
   - arXiv: `2512.01138v1` sole version.
   - OpenAlex `https://openalex.org/W4416958765`: `cited_by: 1` (sole citer `W7125523519` Hanlin Ren 2025 Oxford DPhil thesis, distinct).
   - Crossref query: `TFNP` bibliography (`10.52734/tfnp.61.01`) + IEEE lossy source-code false positives only.
   - Zenodo (`q="2512.01138"`): `0` hits.
   - `airr.science/search`: `"2512.01138"`, `"Bij-Lossy"`, `"Lossy-Code"` all `[]`.
3. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "Bij-Lossy-Code"`, `"TR25-204"`: `[]`.
   - `the-omega-institute/trureturing`: issues/PRs clear (`0` hits).
4. **ECCC / ITCS / STOC / FOCS / CCC / ICALP / STACS & Web (`search_web`):** `arXiv:2512.01138` / `ECCC TR25-204` / ITCS 2026 preprint only (`0` settlements of `\lossycodep \in \PPAD`).

## Verification Run & Deliverable Paths
- **Command:** `.venv/bin/python -u targets/fleming-2512.01138-bij-lc-ppad/notes/check-check-2.py` -> `PASS`, `EXIT:0` (`[PASS] AST zero-float & zero-numeric-division check passed`)
  - Primary source quotes/Sec 8/post-audit guards, Prop 2.2 & Thm 3.1 exactness ($\dim \ker_{\mathbb{F}_p}(H_k) = \dim W_k$), `(I1)`/`(I2)` & Lemmas 3.2–3.6(b), Sec 4 `EoL` bijection & Claim 4.1, and Thm 4 explicit $\mathbb{Z}$-NS refutations all verified.
- **Verified files on disk:**
  - `targets/fleming-2512.01138-bij-lc-ppad/TARGET.md`
  - `targets/fleming-2512.01138-bij-lc-ppad/PROOF.md`
  - `targets/fleming-2512.01138-bij-lc-ppad/AUDIT.md`
  - `targets/fleming-2512.01138-bij-lc-ppad/notes/check-check-2.py`
