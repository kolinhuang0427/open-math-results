# Gate 3 Live Novelty & Deliverable Receipt (`watch-6`) — `targets/bohm-2611.19613-caqe-farpr-oracle/`

- **Checked UTC:** `2026-11-28T15:37:05Z–15:37:27Z`
- **Target:** `arXiv:2611.19613v1` (*Towards Understanding the Complexity of CAQE: A Proof-Theoretic Analysis of its Core Procedure*, Benjamin Böhm & Olaf Beyersdorff; submitted `2026-11-14`; `[cs.LO, cs.CC]`), §4 (`caqe-core-arxiv.tex` ll. 713–716, immediately after Theorem 16 `thm:farpr-caqe` — exponential separation & incomparability between non-oracle $\mathsf{CAQE}^{\mathsf{Core}}$ and non-oracle $\mathsf{\forall Red + Res}$ on $\Sigma_3^b$ QCNFs).
- **Verdict:** **PASS (UNCONTESTED)** — Charter label `"written proof, internally audited"`.

## Local Deliverable & Checker Verification (`15:37:05Z`)
- Verified all 4 required files exist on disk (`TARGET.md`, `PROOF.md`, `AUDIT.md` [Pass 1 first-try PASS, `"written proof, internally audited"`], `notes/check-check-3.py`).
- Executed `.venv/bin/python -u targets/bohm-2611.19613-caqe-farpr-oracle/notes/check-check-3.py` -> exit `0`, raw output:
  - `Suite 0 PASS: Primary TeX verbatim quote & compiled counters (Defs 3-15, Thms 11,16,34, Cor 20) verified.`
  - `Suite 1 PASS: Theorem 1 exact MCS (20 MCSes) & lifted Res proof (133 <= 163) verified.`
  - `Suite 2 PASS: Theorem 2 CAQE^Core slices & exhaustive T-UNSAT hitting invariant verified.`
  - `Suite 3 PASS: Lemma A integer bounds & exhaustive 4^6 = 4096 Lemma C restriction identity on GOP^{+2}(K_3) verified.`
  - `Suite 4 PASS: Lemma D Res refutations (K3=293, C4=870, K4=992) & crossover (4/3)^1200 > 4*tg^2 verified.`
  - `CHECK3_STATUS: PASS` (`BOHM_EXIT:0`)
- Verified `RESULTS.md` (`0`), `watch/WATCHLIST.md` (`0`), `watch/snapshots/discovered/CATALOG.md` (`1,531` entries / `1,263` snapshots; `0`), and `watch/snapshots/hexagonmath-index.md` (`0`).

## Fresh `<1h` Live Registry & GitHub Checks (`15:37:07Z–15:37:27Z`)
- **arXiv API (`id_list=2611.19613`, `search_query=all:2611.19613`):** Sole version `http://arxiv.org/abs/2611.19613v1` (`2026-11-14T20:43:55Z`), no citing preprints.
- **OpenAlex (`https://doi.org/10.48550/arxiv.2611.19613`):** `https://openalex.org/W7168867651`, `cited_by_count: 0`.
- **Zenodo / DataCite / Crossref (`14:29Z–14:33Z`):** `0` relevant hits.
- **GitHub (`gh search repos` + `gh search code`):** `gh search repos` (`2611.19613`, `caqe-farpr`) `[]`; `gh search code` (`2611.19613` — `j15marti/pnp` `SIGMA3_PHLEDGER62.md` literature summary only + CSV/Formant noise; `thm:farpr-caqe` `[]`; `caqe-core-arxiv` `[]`).
- **External watchlist trackers checked live:** `arr-research/arr-research.github.io` (`ecc626e`, `13:16:27Z`), `joshlf/pnp` (`c3c7168`, `15:15:14Z`), `lluiseriksson/*` (`lean-connes-kreimer` `14:09:09Z`) — `0` overlaps.
- **ECCC 2026 (`TR26-347` latest), HexagonMath RSS (`50` items), Papex sitemap (`20` records), `search_web`:** `0` overlapping resolutions.
