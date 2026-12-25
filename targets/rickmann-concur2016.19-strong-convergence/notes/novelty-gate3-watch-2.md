# Gate 3 Novelty Verification — `rickmann-concur2016.19-strong-convergence`

- **Reviewer:** `watch-2` (independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-3`, and blind Pro auditor `audit-5`)
- **Timestamp:** `2026-12-25T10:08:52Z`
- **Verdict:** **`PASS`** — no prior proof or resolution found for Rickmann, Wagner, Nestmann & Schmid's *CONCUR 2016* open conjecture (*"As we strongly conjecture strong convergence to hold in general, the primary goal is a convergence proof for the general case that works without any oracle at all."*, `doi:10.4230/LIPIcs.CONCUR.2016.19`, p. 19:14).
- **Target:** `targets/rickmann-concur2016.19-strong-convergence/TARGET.md` (`status: candidate`, `audit-5` blind Pro `PASS` `#2114`).

---

## 1. Citation Graph Closure (`OpenAlex`, `Semantic Scholar`, `OpenCitations v2`, `Crossref`)

This fresh Gate 3 check **closed G2's `Semantic Scholar` (`429`) and `DataCite` (timeout) residuals** and verified exact agreement across all citation APIs:

| Identifier | `OpenAlex` | `Semantic Scholar` | `OpenCitations v2` | `Crossref` |
|---|---|---|---|---|
| `10.4230/LIPIcs.CONCUR.2016.19` (`W2963118408`) | **`3/3`** (`HTTP 200`) | `HTTP 404` | **`0/0`** (`HTTP 200`) | `HTTP 404` |
| `arXiv:1604.04197` (`W2963118408`) | **`3/3`** (`HTTP 200`) | **`2/2`** (`HTTP 200`) | **`0/0`** (`HTTP 200`) | — |

### Complete Citing Set (3/3 `OA`, 2/2 `S2` — 100% scanned in G2)
1. **(2020)** Michael Feldmann, Christian Scheideler & Stefan Schmid, *Survey on Algorithms for Self-stabilizing Overlay Networks*, *ACM CSUR* **53**(4):74 (`10.1145/3397190`, `W3041718935`) — OA author preprint `49-csur20.pdf` (35 pp.) `PDFKit`-scanned clean in G2 (`[52]` bib entry only).
2. **(2019)** Dianne Foreback, Mikhail Nesterenko & Sébastien Tixeuil, *Churn Possibilities and Impossibilities*, *NETYS 2019* (`10.1007/978-3-030-05529-5_20`, `W2795054982`).
3. **(2018)** Preprint of (2) (`hal-01753397v1`, `W4300097338`, 20 pp.) — `PDFKit`-scanned clean in G2 (passing mention of `[32]` only).

Companion thesis `arXiv:1604.04197v1` (158 pp.) was checked in G1/G2 (Ch. 4 p. 136 explicitly confirms general strong convergence remained open). `arXiv:2109.14125v1` (Berns, 32 pp.) was `PDFKit`-scanned clean in G2 (`0` hits).

---

## 2. Mandatory Registries, Local Cross-Check, `arXiv API` & `GitHub`

- **`tools/novelty_grep.py` (677 files):** `"rickmann" "concur.2016.19" "1604.04197" "topological self-stabilization" "linall" "findlin" "nestmann" "christoph wagner" "graph linearization"` → **`0` lines across `0/677` files**.
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
  - `1604.04197`, `CONCUR.2016.19`, `Rickmann` → all `0`.
  - `LINall` → `counts.report=2` (unrelated `rh-lean-roadmap` Lemma 30.26).
  - `self-stabilizing linearization` → `counts.report=11` (top hits: Hegarty, Erdős #708, `PSL₃(16)` — unrelated token matches).
- **`lefttosolve.com/api/search`:** `1604.04197=0`, `LINall=0`, `Rickmann=434` (Riemann zeta fuzzy noise), `self-stabilizing linearization=205` (Selfridge/Seymour fuzzy noise).
- **`hexagonmath.org/api/v1/works`:** `Rickmann=0`, `1604.04197=0`, `self-stabilization=0`, `LINall=0`.
- **`Zenodo`:** `"1604.04197"=0`, `"CONCUR.2016.19"=0`, `"Topological Self-Stabilization"=0`.
- **`Figshare`:** `1604.04197=5` (unrelated), `CONCUR.2016.19=5` (unrelated), `Topological Self-Stabilization Rickmann=0`, `LINall self-stabilization=0`.
- **`DataCite` (CLOSED G2 timeout residual):**
  - `"1604.04197"` → `0`; `"CONCUR.2016.19"` → `0`.
  - `"Topological Self-Stabilization"` → **`3`**: `10.4230/lipics.concur.2016.19` (self), `10.48550/arxiv.1604.04197` (self), and `10.4230/lipics.opodis.2015.24` (Scheideler, Setzer & Strothmann, *Towards Establishing Monotonic Searchability in Self-Stabilizing Data Structures*, 2015/2016 — distinct topic, verified via `search_web`).
- **`HAL`:** `"Topological Self-Stabilization"=0`, `"1604.04197"=0`, `"CONCUR.2016.19"=0`, `Rickmann "linearization"=0`, `Nestmann "self-stabilization"=0`.
- **`arXiv API`:**
  - `all:"self-stabilizing" AND all:"linearization"` → `10` (all ML/SGD/photonics/robotics 2026 noise).
  - `all:"LINall"` → `2` (`2004.12063v2`, `2001.08829v1` — unrelated).
  - `all:"Topological Self-Stabilization"` → `2` (`1604.04197v1` self, `2109.14125v1` Berns scanned clean in G2).
  - `au:Nestmann AND all:"stabilization"` → `1` (`2405.18340v1` quantum transport, unrelated).
- **`GitHub` (`repos` and `issues`):**
  - `"1604.04197"`, `"CONCUR.2016.19"`, `Rickmann "LINall"` → all `0` repos, `0` issues.
  - `"Topological Self-Stabilization"` → `0` repos, `2` unrelated issues (`AlecKriebel/Math/pull/102`, `HeavenzFire/No-Error-Archetecture-/pull/2`).

---

## 3. Web Searches (`search_web`, 7 queries)

1. `"Topological Self-Stabilization with Name-Passing Process Calculi" OR ("Rickmann" "Nestmann" "Schmid" "strong convergence")` → confirms *CONCUR 2016* only proved strong convergence for special cases.
2. `("LINall" OR "self-stabilizing" "linearization" "overlay") ("Rickmann" OR "Scheideler" OR "Feldmann" OR "Berns" OR "Gotte") "strong convergence"` → no proof for Rickmann et al.'s asynchronous eL$\pi$ algorithm.
3. `"Christina Rickmann" ("dissertation" OR "thesis" OR "PhD" OR "TU Berlin") "self-stabilization"` → no separate post-2016 thesis solving the problem surfaced.
4. `"self-stabilizing" "linearization" ("asynchronous" OR "message-passing") ... ("Scheideler" OR "Jacob" OR "Gall" OR "Richerby")` → `TUM-I0835` (2008), `LATIN 2010`, `ToCS 2014` (different execution models / runtime analysis, pre-dating *CONCUR 2016*).
5. `"Christoph Wagner" "linearization" OR "Topological Self-Stabilization" "TU Berlin" OR "CONCUR"` → *CONCUR 2016* only.
6. `"A self-stabilizing algorithm for" "linearization" "keep-alive" OR "Build-List" OR "LINall"` → no post-2016 convergence proof surfaced.
7. `"Onus" "Richa" "Scheideler" "Linearization" ...`, `site:github.io "LINall" ...`, `"A Note on the Parallel Runtime of Self-Stabilizing Graph Linearization" ...`, `"Towards Establishing Monotonic Searchability in Self-Stabilizing"` → all distinct pre-2016 / monotonic-searchability papers; `0` resolutions of Rickmann et al.'s asynchronous eL$\pi$ `LINall` strong convergence conjecture.

---

## 4. Disclosed Residuals

- **Paywalled final typeset versions** of the 2 citing papers: *ACM CSUR* 2020 (`10.1145/3397190`) and *NETYS 2019* (`10.1007/978-3-030-05529-5_20`); both OA author preprints (`49-csur20.pdf` 35 pp. and `hal-01753397v1` 20 pp.) were scanned clean in G2 (minor bibliography numbering differences possible).
- **`S2 DOI:10.4230/LIPIcs.CONCUR.2016.19` & `Crossref`:** `HTTP 404` (`S2 ARXIV:1604.04197` succeeded with `2/2`).
- **`isitsolved.com` API display cap:** `self-stabilizing linearization` reported `counts.report=11` (only top items printed; unrelated token matches).
- **`DBLP` / `ECCC`:** skipped (Anubis PoW).
- **Pre-2016 overlay-network literature** (`ALENEX 2007`, `TUM-I0835`, `LATIN 2010`, `ToCS 2014`) analyzes graph linearization in shared-memory / synchronous / alternative message-passing models without keep-alive eL$\pi$ semantics; no proof of strong convergence for Rickmann et al.'s *CONCUR 2016* `Alg_all` calculus surfaced.
