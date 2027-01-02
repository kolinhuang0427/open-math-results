# Gate 3 Independent Novelty and Pre-Promotion Check: `dell-ipec2015.294-thr-csp-tw-fptas`

- **Checked (UTC):** `2027-01-02T01:04:00Z`
- **Verdict:** **`G3_PASS`** (fresh independent Gate 3 check; closes all Gate 2 unread-PDF residuals, including Lampis's 2022 HDR thesis, *JAIR* 2023, *SWAT* 2022, *IPEC* 2017, and *IJCAI* 2026; zero competing resolutions, errata, or duplicates found)
- **Target:** `targets/dell-ipec2015.294-thr-csp-tw-fptas/`
- **Sources:**
  - Holger Dell, Eun Jung Kim, Michael Lampis, Valia Mitsou, and Tobias Mömke, *"Complexity and Approximability of Parameterized MAX-CSPs"*, *IPEC 2015*, *LIPIcs* Vol. **43**, pp. 294–306 (`doi:10.4230/LIPIcs.IPEC.2015.294`, SHA-256 `10960b1474cd5aa270528f91d48f3daee958e9d2fc82feed83d680d9556b2811`)
  - Journal / arXiv version: *Algorithmica* **79**(1):230–250, `2017` (`doi:10.1007/s00453-017-0310-8`, `arXiv:1511.05546v2`, `2017-01-23`)
- **OpenAlex credits:** `2` billed queries (`W2763725654` and `W2245328064`, plain `filter=cites:<W_id>&include_xpac=true&per-page=200`); `x-ratelimit-remaining: 686` (down from `688` after `0`-credit single-DOI lookups)

## 1. Artifact, VoR, License & Local Dedup

- **`verify.py` SHA-256:** `82a8a756106456bdf4061c87b1700a0b171492ba3d605c29d11929eb08a88a52` (prefix `82a8a756`, matches `TARGET.md` and Pass-1 blind audit).
- **Live *IPEC 2015* VoR PDF:** `527,100` B, `13` pp., `38,985` chars, SHA-256 `10960b1474cd5aa270528f91d48f3daee958e9d2fc82feed83d680d9556b2811` (exact match). Verified exact 5 authors (Dell, Kim, Lampis, Mitsou, Mömke), p. 294 footer `Creative Commons License CC-BY` (DataCite `cc by 3.0`), and verbatim §1.3 p. 296 open problem.
- **`arXiv:1511.05546v2` (`23` pp., `62,492` chars):** Open problem remains verbatim open on p. 4 (*"We leave it as an interesting open problem to examine if the approximation algorithm for feedback vertex set can be extended to treewidth."*).
- **Errata / retractions:** Dagstuhl landing page (`HTTP 200`) has `0` errata/corrigenda/retractions; Crossref `10.1007/s00453-017-0310-8` `update-to: None`; OpenAlex `is_retracted: False` on both works.
- **Local dedup:** `RESULTS.md` (`0`), `targets/*/TARGET.md` (`0`), `../open-conjectures` (`0`), `watch/snapshots/*.md` (`0`), `hexagonmath/works.json` (`0`), `eulersolve.org` (`0` hits in snapshot).

## 2. Citation Graph (Fresh Pull, `2015–2027`)

| Source | IPEC 2015 (`W2763725654`) | Algorithmica / arXiv (`W2245328064`) |
| --- | --- | --- |
| OpenAlex (`filter=cites:`) | `3/3` (`1` cr, `rem=687`, `0` delta) | `8/8` (`1` cr, `rem=686`, `0` delta) |
| DataCite / Crossref | DC `cit=0` | CR `is-ref=1`, `update-to=None` |
| OpenCitations v2 | `7/7` | `7/7` (same set, covered in OA) |
| Semantic Scholar | `404` (`ARXIV` `429`) | `11/11` (all matched to OA entries + duplicates) |
| HAL / Zenodo | HAL `1` (self `hal-01490587v1`) | Zenodo `1` (unrelated Hodge framework) |

## 3. Full-Text OA PDFs Extracted and Scanned (Swift PDFKit, `235` pp., `799,403` chars)

Closes every Gate 2 unread-PDF residual:

1. **Michael Lampis (`2022` HDR thesis, `hal.science/tel-03848575/document`, `1,170,233` B, `86` pp., `328,985` chars — no Anubis gate):** `max-csp` appears in §5.3 (*Almost Dense Max-CSPs*, p. 67) and bibliography only; `0` hits on `fpt-as`/`fptas`/`threshold`; `majority` hits are ordinary English only.
2. **Bannach, Skambath & Tantau (*JAIR* `2023`, `10.1613/jair.1.14748`, `35` pp., `105,852` chars):** Cites Dell et al. (2017) for structural parameters overview only; `p0-majority` and `para-TC` are parallel parameterized complexity, unrelated to treewidth `FPT-AS`.
3. **Bannach, Fleischmann & Skambath (*LIPIcs.SWAT.2022.12`, `20` pp., `64,475` chars):** Bibliography citation only.
4. **Lampis & Mitsou (*LIPIcs.IPEC.2017.26`, `12` pp., `44,266` chars):** Bibliography citation only.
5. **Fichte, Groven, Jönsson & Lagerkvist (*IJCAI `2026`*, `arXiv:2607.23785`, `19` pp., `47,170` chars):** Bibliography citation only (MaxSTP).
6. **Jansen & Pieterse (*LIPIcs.MFCS.2016.71`, `14` pp., `48,071` chars):** Bibliography citation only (CSP sparsification).
7. **Belmonte, Kim, Lampis & Mitsou (*LIPIcs.ESA.2020.14`, `19` pp., `68,619` chars):** Passing background note (*"Majority CSP is W[1]-hard parameterized by the tree-depth of the incidence graph"*); Grundy coloring.
8. **Stefan Mengel (`arXiv:1604.06715`, `2016`, `13` pp., `33,853` chars):** Bibliography citation only.
9. **Lampis & Mitsou (`arXiv:2109.10333`, *LMCS* `2024`, `17` pp., `58,112` chars):** Bibliography citation only (vertex integrity meta-theorems).

## 4. arXiv API & Web Searches (`2015–2027`)

- **arXiv API (`tools/arxiv_fetch.py query`, zero direct `arxiv.org` HTTP):**
  - `all:"majority-CSP" OR all:"threshold-CSP" OR all:"majority CSP" OR all:"threshold CSP"`: `2` (unrelated risk-aware A* / bandwidth).
  - `all:"threshold" AND all:"treewidth" AND all:"FPT-AS"`: `8/8` screened (unrelated path interception, f-Critical Set, model counting, fair matchings, leftmost separators, opinion spread, target set selection, happiness).
- **Web searches (6 queries):** Checked `MAX-THRESHOLD-CSP`, `MAX-MAJORITY-CSP`, `treewidth`, `FPT-AS`, Dell/Kim/Lampis/Mitsou/Mömke (`2017–2027`), *Algorithmica* `10.1007/s00453-017-0310-8`, and `"MAX-MAJORITY"` + `"treewidth"`. Zero prior treewidth `FPT-AS` or `W[1]`-hardness-of-approximation resolutions surfaced.

## 5. Honest Residuals

- **`arXiv:2610.28213` (Deligkas–Eiben–Ganian–Goldsmith, `2026`):** EF1 group resource allocation (abstract checked in Gate 2; PDF not extracted).
- **Paywalled / rate-limited items:** *Algorithmica* `2017` VoR (`10.1007/s00453-017-0310-8`, covered via `arXiv:1511.05546v2`), `S2_IPEC=404`, `S2_AX=429` (covered via `S2_ALG=200`, `11/11`), `CR_IPEC=404` (expected DataCite DOI), DBLP skipped (Anubis bot gate), and non-citing literature.
