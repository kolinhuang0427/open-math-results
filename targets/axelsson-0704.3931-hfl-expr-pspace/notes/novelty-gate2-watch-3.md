# Gate 2 Novelty Check — `axelsson-0704.3931-hfl-expr-pspace` (`watch-3`)

- **Checked at:** `2026-12-23T22:14Z`
- **Reviewer:** `watch-3` (independent Gate 2; `watch-3` will NOT Gate 3 this target)
- **Target:** `axelsson-0704.3931-hfl-expr-pspace` (`scout-1`, `harvest25`, `status: candidate`)
- **Claim checked:** `No` (unless `PSPACE = EXPTIME`): for all fixed $k,m \ge 1$ and fixed finite $\mathcal{T}$, $\mathrm{HFL}^{k,m}$ expression complexity is in $\mathrm{DSPACE}(O_{\mathcal{T},k,m}(|\varphi|\log|\varphi|)) \subseteq \mathrm{PSPACE}$ (and `PSPACE`-complete for all fixed $k \ge 2, m \ge 1$ even on the 1-state system $\mathcal{T}_0$; `k = 1` pinned to $[\mathrm{P}, \mathrm{PSPACE}]$).
- **Verdict:** **`PASS — PRIORITY G3 RESIDUALS`** (zero prior `PSPACE` upper bound or refutation of `EXPTIME`-hardness for fixed-$\mathcal{T}$ $\mathrm{HFL}^{k,m}$ expression complexity found across VoR, `OCv2` 27/27, `S2` 33/33, OA follow-up PDFs, mandatory registries, arXiv, GH, and web; several paywalled HFL papers by Axelsson/Lange/Bruse/Lozes remain unread full texts and are flagged below as priority G3 residuals).

## Published VoR Verification

- Downloaded & read `https://lmcs.episciences.org/754/pdf` (`HTTP 200`, `418,626 B`, 33 pp., `LMCS` Vol. **3**(2:7)2007, pp. 1–33; submitted Oct. 25, 2006, published Jun. 29, 2007; `doi:10.2168/LMCS-3(2:7)2007`).
- **pp. 1–2, 29–33 read.** Section 5 (`Conclusions`), p. 32 matches `TARGET.md` verbatim:
  > "The only question about the complexity of model checking HFL that is left unanswered but might be feasible is the gap in the expression complexity of $\mathrm{HFL}^{k,m}$ for any fixed $k,m \ge 1$. It remains to be seen whether there are fixed transition systems $\mathcal{T}_{k,m}$, s.t. for all $k,m$, the set of $\mathrm{HFL}^{k,m}$ formulas that are satisfied by $\mathcal{T}_{k,m}$ is $\mathrm{ExpTime}$-hard."
- **Fig. 6 (p. 31):** confirms both $\mathrm{HFL}^{1,m}$ and $\mathrm{HFL}^{k,m}$ ($k \ge 2$) list expression complexity `∈ ExpTime`, `hard P`.

## Citation & Follow-Up Checks

- **Crossref (`CR`):** `10.2168/LMCS-3(2:7)2007` → `2007`, `cites=16`.
- **OpenCitations (`OCv2`):** `200`, **`n=27`** (all 27 resolved across `CR` / `S2` / web).
- **Semantic Scholar (`S2`):** `200`, **`citationCount=33`** (all 33 inspected; covers all `OCv2` entries plus extra papers/theses).
- **OpenAlex (`OA`):** held off until `~2026-12-24T04:40Z` (`429 Retry-After=76440` at `07:25Z`).

### Key Citers Checked (Requested 5 + All Remaining Notable `OCv2`/`S2` Items)

1. **`10.1016/j.tcs.2014.08.020` (*TCS* 2014, `cites=12`) & `10.4204/eptcs.96.4` (*GandALF 2012*, `arXiv:1210.2451`, `cites=1`)** — Lange, Lozes, Vargas Guzmán, *Model-Checking Process Equivalences*. **Downloaded & read `1210.2451` PDF (pp. 1–3, 11–14).** Introduces $\mu\mathrm{HL}^\omega_\omega$ for process equivalences via fixed defining formulas (data complexity), explicitly noting trace equivalence is `PSPACE`-complete while $\mu\mathrm{HL}^1_2$ model checking is `EXPTIME`-hard; does not address fixed-$\mathcal{T}$ $\mathrm{HFL}^{k,m}$ expression complexity.
2. **`10.1007/978-3-662-58771-3_5` (*ICLA 2019*, `cites=0`)** — Martin Lange, *Specifying Program Properties Using Modal Fixpoint Logics: A Survey of Results*. Checked via `CR` + `search_web` (paywalled Springer chapter; priority G3 residual).
3. **`10.1007/978-3-319-89884-1_25` (*ESOP 2018*, `arXiv:1710.08614`, `cites=24`)** — Kobayashi, Tsukada, Watanabe, *Higher-Order Program Verification via HFL Model Checking*. Abstract read: program verification reductions to extended HFL; distinct.
4. **`10.4230/lipics.fscd.2020.19` / `10.46298/lmcs-17(4:15)2021` (`arXiv:2011.14303`, `CR 404` resolved via `OCv2`/`S2`)** — Mitani, Kobayashi, Tsukada, *A Probabilistic Higher-Order Fixpoint Logic*. Abstract read: probabilistic HFL undecidability; unrelated.
5. **Extra `S2` citers beyond `OCv2` (all 6+ differences accounted for):**
   - `Bruse, Lange, Lozes (2021)`, *The Complexity of Model-Checking Tail-Recursive HFL* (`10.3233/FI-2021-1996`, journal version of `RP 2017` `10.1007/978-3-319-67089-8_3`) — tail-recursive fragment drops order $k+1$ from $(k+1)$-`EXPTIME` to $k$-`EXPSPACE` (paywalled full text; priority G3 residual).
   - `Axelsson (2010)` PhD thesis, *Verification of non-regular program properties* (`phd/de/Axelsson2010`) — priority G3 residual.
   - `Bruse (2020)` PhD thesis, *Extremal fixpoints for higher-order modal logic* (`phd/dnb/Bruse20`) — priority G3 residual.
   - `Bruse, Lange, Lozes (2018)`, *Collapses of Fixpoint Alternation Hierarchies in Low Type-Levels of HFL* — alternation hierarchy collapse (`search_web` checked).
   - `Kreutzer & Lange (2008)`, *Non-regular fixed-point logics and games* (`conf/birthday/KreutzerL08`) — survey/games; `Lange (2007)` *BRICS* & *RAIRO* FLC notes; `2005` pre-2007; `FMICS 2020` duplicate; `1202.3355`, `0904.2893`, `0904.2894`, `10.1142/S0129054108005802` (word logics); `10.1007/978-3-642-23963-2_18` (probabilistic); `10.1016/j.knosys.2017.01.011` (service trust).
6. **Other notable `OCv2` PDFs downloaded & read (pp. 1–3, 15–17):**
   - `2009.10881` (`EPTCS 326.7`, also `10.1016/j.ic.2022.104963` *IC* 2022) — Bruse, Kreiker, Lange, Sälzer, *Local Higher-Order Fixpoint Iteration*: goal-driven evaluation algorithm; no `PSPACE` expression-complexity theorem.
   - `2209.10311` (`EPTCS 370.2`) — Bruse, Kronenberger, Lange, *Capturing Bisimulation-Invariant Exponential-Time Complexity Classes*: descriptive complexity ($\mathrm{PHFL}_k = k\text{-}\mathrm{EXPTIME}/{\sim}$, tail-recursive $\mathrm{PHFL}_1 = \mathrm{PSPACE}/{\sim}$).
   - Also checked abstracts/metadata for: `2109.04629` (*Overview of HFL Model Checking Project*), `1509.03020` (*Type-Directed Negation Elimination*), `10.1007/978-3-031-82700-6_2` (Bruse, *VMCAI 2025*, tail-recursive HORS), `10.1007/978-3-030-34175-6_8` (Hosoi–Kobayashi–Tsukada *APLAS'19*, type-based algorithm), `10.1007/978-3-662-44602-7_8` / `hal-01402031` (Lange–Lozes *TCS'14*, PDF download returned `HTTP 000`), `10.1007/978-3-540-75560-9_7` (Axelsson–Lange *LPAR'07*, first-order HFL — paywalled, note web AI summary conflated combined vs expression complexity), `10.1007/978-3-662-44522-8_10` (Bruse *MFCS'14*), `10.1016/j.ic.2021.104804` / `TIME 2020.6` & `10.1016/j.ic.2023.105084` / `TIME 2021.12` (Bruse–Lange, recursive CTL), `10.1007/s10009-022-00658-y` / `10.1007/978-3-030-58298-2_10` (mCRL2/OIL). (`2009.11210` from web AI summary turned out to be an astrophysics paper — ignored.)

## Mandatory Registries & Exact Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `HFL`, `higher-order fixpoint`, `Axelsson` → all `0` hits.
- **`lefttosolve.com`:** `200`, `276,824 B`, hits `[]` (`axelsson`, `0704.3931`, `higher-order-fixpoint`, `hfl`).
- **`hexagonmath.org`:** `200`, `194,623 B`, hits `[]`.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,289 B`, hits `[]`.
- **Figshare (`POST /v2/articles/search`):** `"0704.3931"` → `200`, `5` unrelated noise hits; `"higher-order fixpoint logic"` → `200`, `0` hits.
- **Zenodo (`GET /api/records`):** `"0704.3931"` → `200`, `total=0`; `"higher-order fixpoint logic"` → `200`, `total=1` (`14614021` *Dijkstra Monads and HFL*, unrelated).
- **DataCite (`GET /dois`):** `"0704.3931"` → `200`, `total=0`; `"higher-order fixpoint logic" "expression complexity"` → `200`, `total=1` (`10.48550/arxiv.0704.3931` self); `"HFL" "PSPACE"` → `200`, `total=0`.
- **HAL (`api.archives-ouvertes.fr`):** `"higher-order fixpoint logic" "expression complexity"` → `200`, `n=0`; `"higher-order fixpoint logic" PSPACE` → `200`, `n=1` (`hal-01402031`, Lange–Lozes 2014 PHFL descriptive complexity).
- **GitHub Issues (`api.github.com/search/issues`):** `"0704.3931"` → `0`; `"higher-order fixpoint logic"` → `8` (all checked: 5 `atlas-lean` PHFL/roadmap PRs, 1 `iris-lean`, 2 `plgroup` Dijkstra-monad/HO-PDR PRs — none on `HFL^{k,m}` expression complexity); `"expression complexity" HFL` → `2` unrelated; `"HFL" "PSPACE"` → `1` arXiv-daily issue.
- **arXiv API:** `all:"higher-order fixpoint logic" AND all:"expression complexity"` → `1` (`0704.3931v2` self); `... AND all:PSPACE` → `0`; `all:"0704.3931"` → `0`; title searches for Bruse'25, `BLL'17/'21`, `AL'07` → `0`.
- **Web searches (15 targeted queries):** expression complexity of HFL / `PSPACE` / `DSPACE`, `TCS'14`/`EPTCS 96.4`, `ICLA'19` survey, `ESOP'18`, `FSCD'20`, `BLL'17/'21` tail-recursive HFL, `Bruse 2020` thesis, `Axelsson 2010` thesis, `Axelsson–Lange 2007 LPAR`, `Bruse 2025 VMCAI`, `Kobayashi–Lozes–Bruse POPL'17`, `Collapses of Fixpoint Alternation Hierarchies`, `TIME 2020/2021` — zero prior refutations of `EXPTIME`-hardness for fixed-$\mathcal{T}$ $\mathrm{HFL}^{k,m}$ expression complexity surfaced.

## Disclosed Residuals for Gate 3 (Priority!)

1. **Paywalled / unavailable full texts by the same research group (highest priority for G3):**
   - `Axelsson & Lange (2007)`, *Model Checking the First-Order Fragment of HFL* (`LPAR'07`, `10.1007/978-3-540-75560-9_7`)
   - `Axelsson (2010)` PhD thesis, *Verification of non-regular program properties*
   - `Martin Lange (2019)`, *Specifying Program Properties Using Modal Fixpoint Logics: A Survey of Results* (`ICLA'19`, `10.1007/978-3-662-58771-3_5`)
   - `Bruse, Lange & Lozes (2017/2021)`, *Space-Efficient Fragments / Tail-Recursive HFL* (`RP'17` / *Fund. Inf.* `10.3233/FI-2021-1996`; slides `BLL-rp17-slides.pdf` returned `HTTP 000`)
   - `Bruse (2020)` PhD thesis, *Extremal fixpoints for higher-order modal logic*
   - `Lange & Lozes (2014)`, *Capturing Bisimulation-Invariant Complexity Classes* (`hal-01402031` PDF returned `HTTP 000`)
   - `Bruse, Lange & Lozes (2018)`, *Collapses of Fixpoint Alternation Hierarchies in Low Type-Levels of HFL*
   - `Kobayashi, Lozes & Bruse (2017)` (`POPL'17`), `Hosoi, Kobayashi & Tsukada (2019)` (`APLAS'19`), `Bruse (2014)` (`MFCS'14`), `Bruse (2025)` (`VMCAI'25`), `Bruse & Lange (2020/2021/2023)` (`TIME`/`IC`).
2. **OpenAlex (`OA`):** held off until `~2026-12-24T04:40Z` (note `S2` already returned `33/33` and `OCv2` `27/27`).
3. **Note for G1/G3 check (not a novelty issue):** `TARGET.md` states `PSPACE` upper bound via a call-by-value `Eval` with global binding stack for *arbitrary* fixed $k,m \ge 1$ — verify carefully that *higher-order closures / functions returned from $\lambda$ or $\mu$* are representable in constant space (yes, since $|\llbracket\tau\rrbracket^{\mathcal{T}}|$ is constant for fixed $k,m,\mathcal{T}$, a function table is constant size!). Also verify `k=1` scope note (`[P, PSPACE]` left open).
