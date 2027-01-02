# Gate 3 Independent Novelty Audit

- **Timestamp (UTC):** `2027-01-02T04:17:42Z`
- **Target:** `trcka-eptcs2009-mrc-branching-bisim` (Section 4, Definition 4.4, p. `64`: whether branching bisimulation implies weak bisimulation and a commuting lumping diagram for Markov reward chains)
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits used / remaining:** `oa_cr=1` / `oa_rem=623` (`x-ratelimit-remaining: 624` on 0-credit lookup of `W1973264834`; `1` credit on `filter=cites:W1973264834&include_xpac=true&per-page=200`; zero `search=` or `title_and_abstract.search:` queries)
- **Verifier SHA-256:** `f5f94bed6bfc6b9de7136dc561da910a34ed9a6b09f9ecbceec38350418c3a1b` (`verify.py` as read at audit start; concurrent revision noted outside G3 scope)
- **Direct HTTP note:** Zero direct HTTP requests to `arxiv.org` or `export.arxiv.org`; all arXiv fetches used `tools/arxiv_fetch.py`.

## 1. Primary Source, Versions, License, and Errata

- **VoR (*QFM 2009 / EPTCS 13*, pp. `55–65`, `doi:10.4204/EPTCS.13.5`, `arXiv:0912.1902v1`):** Nikola Trčka, *"Strong, Weak and Branching Bisimulation for Transition Systems and Markov Reward Chains: A Unifying Matrix Approach"* (`11` pp., SHA-256 `b35786b39baf40e762c93d184c69134660ede1c98210a92dfceb1479f408f4df`, extracted via Swift `PDFKit`: `32,925` chars).
- **License & Versions:** EPTCS Open Access (no CC badge printed on PDF p. `1`; OpenAlex tags `cc-by-nc-nd`). `arXiv:0912.1902v1` (`2009-12-10`) is the latest arXiv version; no extended journal version exists. Crossref returns `update-to: None`; *EPTCS 13* contents page (`21,039` B) has `0` errata/corrigenda/retractions.
- **Definition 4.4 (p. `64`, PDF p. `10`) verified:** Uses exact notation `(sigma, Q_s, Q_f, rho)`, `Q_f^{(V)}`, `Pi^{(V)}`, explicitly stating Trčka could not prove Definition 4.4 implies weak bisimulation nor whether a commuting lumping diagram exists.

## 2. Citation Graph (`W1973264834`) and Follow-Up Checks

| Source | Status | Count / Fetched | Notes |
| --- | --- | --- | --- |
| OpenAlex `cites:W1973264834` (1 cr) | 200 | `8/8` | Oliveira/Macedo–Oliveira ×5, Castiglioni–Tini *IPL 2020*, Lanotte–Tini *TCS 2021*, Pencheva 2013 |
| Crossref | 200 | `4` (`update-to: None`) | No errata/updates |
| OpenCitations v2 | 200 | `4` | Subset of OA citers (all 4 Oliveira papers) |
| Semantic Scholar | 200 | `12` | Adds 3 duplicate Oliveira preprints + Fergus–Smiles–de Haan 2021 (DFA learning) |
| HAL API | 200 | `533` (noisy) | Broad keyword hits; top 10 unrelated |
| Zenodo API | curl 7 | — | Connection refused (`000`); not retried (residual) |

- **Full-text scan:** `Macedo & Oliveira` (*SCP 2013*, `arXiv:1312.4818.src`) scanned completely (`scp11.tex`, `scp11.bbl`): single passing introduction citation to Trčka 2009 as a matrix-approach example; unrelated biproduct linear algebra.
- **Web searches (`4` queries):** Checked Trčka `2010–2027` (Markov chains with silent steps / lumping with Markovski–Sokolova–de Vink), Castiglioni–Tini (*IPL 2020*, abstract confirms equivalence proof for probabilistic branching bisimilarity on divergence-free PTS), Lanotte–Tini (*TCS 2021*, bisimulation metrics on continuous-space nondeterministic models), and Oliveira/Macedo. Zero resolutions of Trčka's MRC Definition 4.4 implication or commuting-diagram question found.
- **arXiv queries (`arxiv_fetch.py`):** Zero preprints found for Castiglioni–Tini (*"Raiders of the lost equivalence"*) or Lanotte–Tini (*bisimulation*).

## 3. Local Corpus and Snapshot Checks

- `RESULTS.md` (`glabbeek-luttik-trcka-0812.3068-div-logic` is a distinct branching-bisimilarity logic target), `INDEX.md` (only this target), `../open-conjectures/conjectures/`, and `watch/snapshots/` / `eulersolve` contain zero competing resolutions.

## 4. Residual Gaps (Disclosed)

- **Paywalled / unreachable citing papers (triaged by title/abstract):**
  - Castiglioni & Tini (*IPL 2020*, `10.1016/j.ipl.2020.105947`, no arXiv preprint; abstract confirms discrete PTS equivalence proof).
  - Lanotte & Tini (*TCS 2021*, `10.1016/j.tcs.2020.12.045`, no arXiv preprint; bisimulation metrics with nondeterminism and continuous state spaces).
  - Oliveira (*IJFCS 2013*, `10.1142/s0129054113400145`, `repositorio.inesctec.pt` connection refused / curl 7), *FAC 2012*, *CIAA 2012*, *FACS 2010* (weighted automata / biproduct linear algebra).
  - Pencheva (`2013`, multimedia instant messaging) and Fergus–Smiles–de Haan (`2021`, DFA learning with signed examples).
- **Zenodo API** connection refused (curl 7; not retried) and **HAL API** broad query noisy (`533` hits, top 10 unrelated).
