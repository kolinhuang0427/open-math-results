# Gate 3 Independent Novelty Receipt — `cuijpers-eptcs2013-prefix-order-tree-limit`

- **Checker:** `watch-2` (independent of Gate 2; blind to `notes/novelty-g2-*`, `PROOF.md`, `AUDIT.md`)
- **Timestamp (UTC):** `2027-01-02T04:15:14Z`
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits:** `oa_cr=1` billed (`filter=cites:W2165364425&include_xpac=true&per-page=200`; 2 single-work lookups at `0` cr), **`oa_rem=625`** (`626 -> 625`). No `search=` or `title_and_abstract.search:` used.
- **Target & Scope:** Section 7 conjecture (before Concluding remarks, p. 90 / PDF p. 13) — whether arbitrary continuous behavior can be approximated as a projective limit of an $\omega$-sequence of trees in Cuijpers's category of prefix orders and partial history-preserving maps (`PROOF.md` Theorem 1 realizes $\dot{x} \in \{-1, 1\}$ and every Hausdorff prefix-closed $\Phi$ closed under non-dyadic endpoint extensions via $\omega^2$-height trees; Theorem 2 proves finite-history trees fail even on $[0, 1]$).
- **Artifact Check:** `verify.py` SHA-256 `4bf5a7f59473f344b40923bea9c928be3e701d3b2f431182cba39a93ac00d9b1` (`29,926` B, matches `TARGET.md` prefix `4bf5a7f5`).

## 1. Primary Published Source & Verbatim Verification

- **Venue / VoR:** P. J. L. Cuijpers, *"The categorical limit of a sequence of dynamical systems"*, *EXPRESS/SOS 2013*, *EPTCS* **120**, pp. 78–92 (`doi:10.4204/EPTCS.120.7`, `arXiv:1307.7445`, published `2013-07-26`).
- **Cached VoR PDF:** `tools/.arxiv_cache/pdf/1307.7445.pdf` (SHA-256 `f73d1f6b3165b7374a26f10da68f87aff6660ea68f73a8046853120318cc0cad`, `15` pp.).
- **License / Journal Version:** `CC-BY` (Creative Commons Attribution License, PDF p. 1). No later journal version found across OpenAlex, Crossref, S2, HAL, or web searches.
- **Errata / Retraction:** OpenAlex `is_retracted=False` on `W2165364425` and both citers; Crossref `update-to=None`. (`EPTCS` contents query slugs `EXPRESS2013`/`EXPRESSSOS2013` returned short `421`/`424` B stub pages.)
- **Verbatim Quote (PDF p. 13 / EPTCS p. 90, Section 7):** Confirmed verbatim via `swift` `PDFKit`: *"We conjecture that it is not possible approximate arbitrary continuous behavior as a limit of a sequence of trees. To approximate arbitrary continuous behavior, we expect to have to revert to nets over prefix orders, and from some point in these nets onwards the prefix orders will not be trees anymore."*

## 2. Citation Graph & Full-Text Inspection (`2/2` OpenAlex Citers — Beohar–Cuijpers 2015 Cleared)

| Index / Query | Status | Hits | Details |
| :--- | :---: | :---: | :--- |
| OA `0`-cr `EPTCS.120.7` & `10.48550/arXiv.1307.7445` | `200` | merged | `W2165364425`, `cbc=2`, `retr=False` (`rem=626`) |
| OA `filter=cites:W2165364425&include_xpac=true&per-page=200` | `200` | `2/2` | Complete citer list below (`rem=625`) |
| Crossref `10.4204/EPTCS.120.7` | `200` | `0` | `is-referenced-by-count=0`, `update-to=None` |
| OCv2 `doi:10.4204/eptcs.120.7` | `200` | `1` | `doi:10.1016/j.entcs.2015.12.005` (`W2212591034`) |
| S2 `DOI:10.4204/EPTCS.120.7` | `200` | `3` | `Beohar–Cuijpers 2015` plus 2 Cuijpers 2013 companion notes (*DCM 2013* & *Orders as a General Model of Dynamics*) |
| S2 `ARXIV:1307.7445` | `429` | — | Rate-limited (not retried) |
| HAL (`"Cuijpers" "prefix order"`, `"Gaigne" "prefix order"`) | `200` | `0` | `0` hits |
| Zenodo (`"Cuijpers" "prefix order"` / `"1307.7445"`) | `200` | `160` | Noisy; `18661668` checked via API (quantum preferred basis problem, unrelated) |

### Citer-by-Citer Screening

1. **`W2212591034` — Harsh Beohar & P. J. L. Cuijpers, *"Open Maps in Concrete Categories and Branching Bisimulation for Prefix Orders"*, *ENTCS* **319**:51–66 (2015, `doi:10.1016/j.entcs.2015.12.005`) [HIGH-PRIORITY RESIDUAL CLEARED]:** Downloaded TU/e institutional OA PDF (`https://pure.tue.nl/ws/files/31656222/1_s2.0_S1571066115000729_main.pdf`, `406,203` B, `17` pp., `48,294` chars, `sha12=f8046535cf9a`) and scanned in full via `swift` `PDFKit`. Only cites `[4]` (`EPTCS 120.7`) in the bibliography; **`0` hits** on `projective limit`, `sequence of trees`, `limit of a sequence`, `continuous behavior`, `sawtooth`, or `refutable`. **CLEAR.**
2. **`W7204794767` — Jérôme Gaigne, *"Ordered structures for belief revision : from decisive operators to incomparability tolerant operator"*, PhD thesis (UTC, 2025, `tel-05732967v1`):** Completely distinct topic (belief revision). PDF endpoint returned an Anubis JS PoW challenge (`12,538` B HTML, not bypassed). **CLEAR (by title/topic; PDF Anubis-gated).**
3. **S2 extras (2013):** *"Prefix orders as a general model of dynamics"* (*DCM 2013*, same year) and *"Orders as a General Model of Dynamics"* (precursor/companion note by Cuijpers, not post-2013 resolutions).

## 3. Broad Non-Citing Literature & Local Watch Checks

- **Web searches (3 queries, 2013–2027):** Checked `"The categorical limit of a sequence of dynamical systems" Cuijpers`, `"Beohar" "Cuijpers" "ENTCS" 319 2015`, and `"Gaigne" 2025 thesis "prefix order"`. No post-2013 paper resolving the Section 7 tree-sequence projective-limit conjecture was found.
- **Local Deduplication & Watch Artifacts:** `RESULTS.md` `Cuijpers` hit (`L28567`) is the separate `beohar-cuijpers-eptcs2010-desync-wellposed` entry (`L15845` is an unrelated mention in `huth-cs0412063`); sibling read-only `../open-conjectures` = `0`; `watch/` grep returned only prior `watch-1` & `quota.txt` references; `IIS` (`Cuijpers`, `1307.7445`, `EPTCS.120.7`) = `0/0/0`; `eulersolve.org` reachable (`HTTP 200`, `41,050` B).

## 4. Residuals & Unchecked Channels

- **Not bypassed / unavailable:** `tel-05732967v1` (Gaigne 2025 belief-revision thesis) returned Anubis JS PoW HTML (not bypassed; unrelated topic); `S2 ARXIV:1307.7445` returned `HTTP 429` (not retried; `S2 DOI` `200`); `tools/.arxiv_cache/abs/1307.7445.html` uncached (`export.arxiv.org` skipped due to prior `HTTP 429`); `EPTCS` contents slugs `EXPRESS2013`/`EXPRESSSOS2013` returned short `421`/`424` B pages; S2 2013 companion notes not fetched; `dblp` Anubis JS PoW skipped; `MathSciNet` paywalled.
- **Overall Assessment:** High-priority residual **Beohar & Cuijpers 2015 (*ENTCS* 319:51–66)** cleared via TU/e OA PDF (`f8046535cf9a`, `0` hits); zero prior resolution found across OA `2/2`, CR, OCv2, S2, HAL, Zenodo, IIS, and web searches. Zero retractions; `verify.py` SHA matches. **`G3_PASS`.**
