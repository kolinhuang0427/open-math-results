---
id: cayrol-jair2965-decisive-change
title: "Exact complexity of minimal decisive change in abstract argumentation frameworks (grounded, stable, preferred)"
source: "Cayrol, Dupin de Saint-Cyr, and Lagasquie-Schiex, JAIR 38 (2010), 49-84, Section 5 item 3 (p. 75, PDF p. 27) and footnote 12 (doi:10.1613/jair.2965; jair:10649)"
origin_year: 2010
status: reported
owner: scout-3
updated: 2026-12-28T08:40:36Z
identifiers:
  - doi:10.1613/jair.2965
  - jair:10649
  - decisive change
  - unique non-empty extension
  - abstract argumentation
  - Sigma_2^p-complete
---

# `cayrol-jair2965-decisive-change` — Exact complexity of minimal decisive change in abstract argumentation frameworks

## Primary Source & Verbatim Problem Statement

- **Source:** C. Cayrol, F. Dupin de Saint-Cyr, and M.-C. Lagasquie-Schiex, *"Change in Argumentation Systems: Adding an Argument"*, *Journal of Artificial Intelligence Research* **38** (2010), 49–84 (`doi:10.1613/jair.2965`, `jair:10649`, VoR PDF `10649/25459` SHA-256 `37b38958abda5446bffb640d2d1367fb712a6f8e65382a320491584440072c97`; `0` errata/corrigenda on `jair.org`), Section 5 item 3 (p. 75, PDF p. 27) and footnote 12 (p. 75, PDF p. 27), using Definitions 1–4, 7, 8 (pp. 51–55).
- **Verbatim quote (p. 75, PDF p. 27, item 3 & fn. 12):**
  > "3. We think that the decisive property is a desirable property for a change operation. So, we intend to investigate the question 'How to make the minimal change¹² to a given argumentation framework so that it has a unique non-empty extension?'."
  > Footnote 12: "In terms of number of edges to add or to remove and/or in terms of number of arguments to add or to remove."
- **Definition 8 (p. 55, decisive change):**
  > "The change from $G$ to $G'$ is decisive iff $\mathcal{E} = \emptyset$, or $\mathcal{E} = \{\{\}\}$, or $\mathcal{E} = \{E_1, \dots, E_n\}, n \ge 2$, and $\mathcal{E}' = \{E'\}, E' \neq \{\}$."
- **Definitions 1 & 7 (pp. 51, 54):** Finite non-empty argument set $\mathcal{A}$ and attack relation $\mathcal{R} \subseteq \mathcal{A} \times \mathcal{A}$ (self-loops allowed in $\mathcal{R}$, $\oplus^i$, and $\ominus^i$; footnote 2 prohibits $(Z, Z) \in I_Z$ in $\oplus_i^a$, and $\ominus_i^a$ removes an argument and all incident attacks).

## Result Summary (`status: candidate`)

Complete 15-cell complexity classification across all three semantics in Cayrol et al. (2010) — **grounded (`gr`)**, **stable (`stb`)**, and **preferred (`prf`)** — and all five modification operations (`add R`: $|R' \setminus R| \le k$; `del R`: $|R \setminus R'| \le k$; `mod R`: $|R \mathbin{\triangle} R'| \le k$; `del A`: $|A \setminus A'| \le k$, $A' \neq \emptyset$; `add A`: unrestricted single/multi-argument addition $\oplus_i^a$ with $I_Z \neq \emptyset$, no self-loop on $Z$):

- **Grounded (`gr`):** All five operations are in **`P`** (`add R`: $0$ if $\mathrm{gr}(G) \neq \emptyset$ else impossible; `del R` and `mod R`: $\min_{v \in A} d^-(v)$; `del A`: $\min_{v \in A : (v,v) \notin R} |N^-(v)|$ or $\infty$; `add A`: $0$ or $1$).
- **Stable (`stb`):** `add R`, `del R`, `mod R`, and `del A` are all **`Σ_2^p`-complete**; unrestricted `add A` is in **`P`** under Definition 8 / for $k \ge 1$ (cost $1$; at $k = 0$ non-strict, checking $\mathrm{DEC}_{\mathrm{stb}}(G)$ is in `D^p`).
- **Preferred (`prf`):** `add R`, `del R`, `mod R`, and `del A` are all **`Σ_2^p`-complete**; unrestricted `add A` is in **`P`** under Definition 8 / for $k \ge 1$ (cost $1$; at $k = 0$ non-strict, checking $\mathrm{DEC}_{\mathrm{prf}}(G)$ is in `D^p`).

Every $\Sigma_2^p$-hardness reduction uses an unedited graph $G$ satisfying $\neg\mathrm{DEC}_\sigma(G)$ and edits of exact size $k = n$ (so completeness holds both for the general distance-$\le k$ decision problem and for Definition 8's strict requirement $\neg\mathrm{DEC}_\sigma(G) \land \mathrm{DEC}_\sigma(G')$). Membership in $\Sigma_2^p$ for `prf` uses the exact characterization $\mathrm{DEC}_{\mathrm{prf}}(G') \iff (\mathrm{cred}(G') \neq \emptyset) \land (\mathrm{cred}(G') \text{ is conflict-free})$ (avoiding a naive $\Sigma_3^p$ bound).

**Explicit scope & caveats:**
- Strictly follows Definition 1 & Definition 7 allowing self-loops in $\mathcal{R}$ (all 8 hardness constructions include self-loops in $G$, permitted by Def. 1 & 7; our `add A` solution adds no self-loop, and our `stb add R`, `prf add R`, `prf mod R` YES-witnesses add no self-loops; irreflexive-only variants of those 8 cells are not separately claimed).
- Unrestricted `add A` allows $Z$ to attack all existing arguments; **normal/weak/strong expansion** variants (restricting new attacks) and other semantics (complete, semi-stable, stage, ideal) are **not** claimed.
- Finite `verify.py` checks do not substitute for the general proofs in `PROOF.md`; not externally peer-reviewed; not Lean 4 formalized.

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-28T07:36:25Z` – `2026-12-28T07:38:00Z`
- **Local repo (`targets/`):** `ls targets/ | grep -iE 'cayrol|2965|decisive'` → 0 matches.
- **`tools/novelty_grep.py "decisive" "unique non-empty extension" "Cayrol" "2965"`:** 55 lines across 42/1064 snapshot files (unrelated `hexagonmath` lag triples, `lefttosolve` IDs, `cslib` commits; 0 matches on Cayrol decisive change).
- **`tools/isitsolved_watch.py query --no-fail "decisive" "argumentation" "Cayrol"`:** 0 matches on decisive change / unique non-empty extension.
- **Crossref (`doi:10.1613/jair.2965`):** `is-referenced-by-count = 89`, `update-to = None`.
- **OpenCitations v2 (`doi:10.1613/jair.2965`):** `91` citations (`29` in `2020–2025`); top `15` newest (`2022–2025`) title-checked — none address minimal decisive change / unique non-empty extension complexity (closest: Takahashi & Miwa 2023 `10.1007/978-3-031-40875-5_7` repairs stable existence for odd cycles; `10.1093/logcom/exae017` enforcement conditions).
- **Semantic Scholar (`DOI:10.1613/jair.2965`):** `186` citations; top `15` newest (`2023–2026`) title-checked — none address minimal decisive change complexity.
- **Live `tools/arxiv_fetch.py query --no-cache --max-results 10`:**
  - `all:"decisive" AND all:"Cayrol"` → `1107.0045v1` (*Graduality in Argumentation*, unrelated).
  - `all:"unique preferred extension" OR all:"unique stable extension"` → `0` results.
  - `all:"decisive" AND all:"argumentation" AND all:"extension"` → `task-4838` exit `1` (truncated after unrelated results; re-verify in Gate 2).
- **HAL (`api.archives-ouvertes.fr`):** `"unique non-empty extension" argumentation` → `0`; `"decisive change" argumentation` → `0`.
- **DataCite (`api.datacite.org`):** `"unique non-empty extension" argumentation` → `0`; `"decisive change" argumentation` → `0`.
- **Publisher landing page (`jair.org/index.php/jair/article/view/10649`):** `0` errata/corrigenda/retractions.
- **`search_web`:** 4 targeted queries (`"unique non-empty extension" argumentation complexity`, `"unique preferred extension" OR "unique stable extension" ... complexity`, `"decisive" "Cayrol" "2010" ...`, `"enforcement" "unique" ...`) — 0 papers classifying minimal decisive change across `(gr, stb, prf) × (add R, del R, mod R, del A, add A)`.
- **Residuals disclosed for Gate 2:** OpenAlex `429` daily budget; GitHub API `GH=None` (rate-limit/auth); Zenodo `ZN_1` timed out (15s) and `ZN_2=2190` unquoted-like broad hit; `task-4838` third arXiv query exited `1`.

## Files

- [`PROOF.md`](PROOF.md) — Complete self-contained proofs for all 15 cells.
- [`verify.py`](verify.py) — Zero-float pure-stdlib AST-audited verifier (`AST_SELF_AUDIT=PASS nodes=11050 | GR_TESTS=18 | STB_ADD=4 STB_MOD=4 STB_DEL_R=4 STB_DEL_A=4 | PRF_DEL_R=4 PRF_DEL_A=4 PRF_ADD=4 PRF_MOD=4 | N2_CHECKS=30 | ALL_CHECKS_PASSED`).
