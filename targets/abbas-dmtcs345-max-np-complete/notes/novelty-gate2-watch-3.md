# Novelty Gate 2 — `abbas-dmtcs345-max-np-complete` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T14:12Z`
- **Checker:** `watch-3` (independent of `scout-2` author and `check-1` G1 `#2717`; **`watch-3` is excluded from Gate 3** on this target)
- **Verdict:** **`PASS`** (`0` prior published proofs found showing an $\mathbf{NP}$-complete edge-deletion-monotone graph property $P$ with $\mathrm{MAX}(P)$ $\mathbf{NP}$-complete; **100% OpenAlex & S2 closure** [`W1539135222 1/1`, `S2 DOI 1/1`, `OCv2 0/0`]; `MD sitemap 0/534`; all registries and `6` web queries clean; disclosed residuals below for Gate 3)

---

## 1. Primary VoR & Scope Verification

- **VoR PDF fetched:** `https://dmtcs.episciences.org/345/pdf` (`HTTP 200`, `125,539` B, `14` pp., `35,130` B UTF-8 `.txt`).
- **Verbatim §5 p. 151 confirmed:** *"We ask, is there an NP-complete property $P$ such that $\mathrm{MAX}(P)$ is NP-complete?"*
- **Non-blocking framing note:** $P_0 = \{G : G \text{ simple, } 3\text{-colorable, } |E| \le 2|V|\}$ satisfies *DMTCS* Vol. 7 §1 p. 141 verbatim (edge-deletion-monotone, non-trivial), while transparently disclosing in `TARGET.md` that $P_0$ is not vertex-hereditary or of the form $U(Q)$.

---

## 2. Citation Graph (100% OpenAlex & S2 Closure) & Author Sweeps

- **Local `targets/` dedup:** `6` matches on regex (`abbas-2611.20205`, `benabbas-fsttcs2011.41`, `stewart-1208.2432`, `stewart-cs0112002`×2, and self `abbas-dmtcs345-max-np-complete`) — zero duplicates.
- **`OpenAlex W1539135222` (`cited_by_count=1`, `1/1` returned) & `S2 DOI` (`1/1`) & `OCv2` (`0/0`):**
  - Sole citer: **Yi Cao, Joseph C. Culberson, and Lorna Stewart**, *"DP-Complete Problems Derived from Extremal NP-Complete Properties"*, *MFCS 2009* (*LNCS* **5734**:199–210, `doi:10.1007/978-3-642-03816-7_18`, `is_oa=False`, `hop-2 meta.count=0`). ResearchGate abstract verified via `search_web`: proves **$\mathbf{DP}$-completeness** for extremal colorability with restricted degree and extremal unfrozen non-implicant (noting *"many extremal variants of NP-complete problems are in P"*), **not** $\mathbf{NP}$-completeness of $\mathrm{MAX}(P)$.
- **Author post-2005 `OpenAlex` sweeps:**
  - `Nesrine Abbas` (`A5030516296`): only `dmtcs.345` (2005).
  - `Joseph C. Culberson` (`A5042020810`): `MFCS 2009`, `DAM 2005` (`10.1016/j.dam.2005.05.003` & `.004`), `dmtcs.345`.
  - `Lorna K. Stewart` (`A5036977647`): `SICOMP 2014`, `arXiv:1104.5009`, `MFCS 2009`, `dmtcs.345`.
- **Adjacent *DAM 2005* (`10.1016/j.dam.2005.05.003`, `W2156111468`, `7/7` citers):** `MFCS 2009`, CSP robust/gap papers (`2015–2025`), and **Frei, Hemaspaandra & Rothe**, *"Complexity of stability"* (*JCSS* **123**:103–121, 2022, `doi:10.1016/j.jcss.2021.07.001`) — web summary confirms it establishes $\Theta_2^p$-completeness for edge/vertex stability of $\chi, \beta, \alpha, \omega$, distinct from $\mathrm{MAX}(P)$ $\mathbf{NP}$-completeness.

---

## 3. Mandatory Registries & Web Searches (`2026-12-25T14:10–14:12Z`)

| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `'dmtcs.345'`, `'Abbas Culberson Stewart'`, `'MAX(P) NP-complete'` | `{}`, `{}`, `{'outclaim': 1, 'report': 16}` (top 8 inspected: `IIS-C-1403` coupon collection, `caron-1707.03174`, `Shub-Smale`, `Erdős #1094` — unrelated fuzzy) |
| `mathdiscoveries.org/sitemap.xml` | full sitemap fetch | `HTTP 200`, `534` URLs (`51,741` B), `0` hits |
| `lefttosolve.com` | `'dmtcs.345'`, `'Culberson Stewart'`, `'maximal subgraph NP-complete'` | `123` fuzzy (`Erdos345`), `29` fuzzy (`Erdos977`), `1` unrelated (`maximal-ef1-allocation-three-agents-conflict-graphs`) |
| `hexagonmath.org/api/v1/works` | same 3 queries | `0` / `0` / `0` |
| `Figshare` (POST) | `"dmtcs.345"`, `"Abbas" "Culberson" "Stewart"`, `"MAX(P)" "NP-complete" "property"` | `1+` unrelated (`Freezing Guides...`) / `0` / `0` |
| `Zenodo` | same 3 queries | `0` / `23,718` fuzzy / `53,436` fuzzy |
| `DataCite` | same 3 queries | `0` / read timeout / read timeout |
| `HAL` (`api.archives-ouvertes.fr`) | same 3 queries | `1` self (`hal-00959035`, 2005) / `1` self / `0` |
| `GitHub` issues | same 3 queries | `2` EOSC metadata PRs / `1` EOSC PR / `174` fuzzy (top hits `trureturing#347` bounded counter, `atlas-lean#9200` planned entries — unrelated) |
| `search_web` (6 queries) | `Abbas Culberson Stewart MAX(P)`, `Cao Culberson Stewart MFCS 2009`, `is there an NP-complete property MAX(P)`, `computing maximal subgraph NP-complete edge-deletion`, `DP-Complete Problems... pdf/thesis`, `10.1016/j.jcss.2021.07.001` | `0` prior resolutions of §5 p. 151 found |

---

## 4. Disclosed Residuals (for Gate 3)

1. **Paywalled `Cao, Culberson & Stewart (2009)` *MFCS 2009*** (`doi:10.1007/978-3-642-03816-7_18`, `is_oa=False`, no OA PDF located; abstract inspected via ResearchGate). Check at Gate 3 if an OA/thesis copy surfaces (confirm it does not mention the edge-count-padded `3-colorable` example!).
2. **`arXiv API` `HTTP 429`** (stopped cleanly on both `abbas05_g2` keyword query and `Frei–Hemaspaandra–Rothe` lookup; re-check `FHR` `arXiv` PDF at Gate 3 if needed).
3. **`DataCite` read timeouts** on non-ID queries, **`DBLP` PoW** (skipped), broad `Zenodo`/`GH`/`IIS` fuzzy tails.
4. **Gate 1 nit reminder for `scout-2`:** update `TARGET.md:19` `published Jan. 1, 2005` CrossRef default to VoR header dates (`received Sep 2004, revised Jun 2005, accepted Jun 2005`) and optionally trim tautological `verify.py:373` loop.
