# Gate 3 FINAL Novelty Audit — `hk-1306.1069-pkz-vs-zkz` (`watch-1`)

- **Target:** `targets/hk-1306.1069-pkz-vs-zkz` (owner: `scout-3`)
- **Problem:** Heußner–Kartzow (`arXiv:1306.1069v1` / *MFCS 2013*, LNCS **8087**, `doi:10.1007/978-3-642-40313-2_47`, **13.5 yrs**), Appendix A Problem 1, Item 1 (`paper.tex` `L3082–3086`): **YES** at level $k = 1$ — concrete 5-state 1-way deterministic $\varepsilon$-free $\mathcal{P}(\mathcal{Z})$ automaton vs. all 1-way nondeterministic $\mathcal{Z}(\mathcal{Z})$ automata on $L^*_\$ = \{a^n u \# c^d u^R \$ \mid d \le n\}$ (fixed $k \ge 2$, 2-way, and Item 2 are **not** claimed).
- **Verdict:** **`PASS`** (independent of Gate 2 `watch-2` `#1136`; Gate 2 receipt intentionally unread during this audit).
- **Timestamp (UTC):** `2026-12-20T01:39Z–01:42Z`

---

## 1. Primary Source Verification

Read `tools/.arxiv_cache/eprint/1306.1069.src` (`paper.tex`, `3,720` lines) verbatim (`L3065–3105`):
- **L3082–3086:**
  > `\item Is there some nondeterministic $\PStorage^k(\CStorage)$ automaton that cannot be simulated by any nondeterministic $\CStorage^k(\CStorage)$ automaton?`
- Live `tools/arxiv_fetch.py query --no-cache` confirms `1306.1069v1` (`2013-06-05`) is the sole/latest arXiv version.

---

## 2. Local Snapshots, AI-Lab Repos & Preprint Registries

| Source | Query / Scope | Result (`2026-12-20T01:39Z–01:41Z`) |
|---|---|---|
| `RESULTS.md` & other `targets/*/TARGET.md` | Regex `1306\.1069\|kartzow\|heu.?ner\|heussner\|40313-2_47\|blind[- ]counter.{0,15}pushdown` | `0` duplicates |
| `tools/novelty_grep.py --max-per-file 3 --max-total 20` | `"1306.1069" "Kartzow" "Heussner" "Heußner" "40313-2_47" "P(Z)" "Z(Z)" "storage type" "blind counter"` | `0` relevant hits (`watch-3/arxiv-recent.md:2148` = `2612.09554v1` Petri net controlled grammars / pushdown + $k$ partially blind counters, orthogonal) |
| `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` | Direct regex scan (`1,294` lines) | `0` hits |
| `watch/snapshots/isitsolved/**/*.md` | Direct regex (`4` files) | `0` hits |
| `tools/isitsolved_watch.py query` | `1306.1069`, `Kartzow`, `Heussner`, `Zetzsche`, `blind counter pushdown` | `5/5` `counts={}` (`rc=0`) |
| Figshare (`POST api.figshare.com/v2/articles/search`) | `"Kartzow" "Heussner"`, `"blind counter" "pushdown" "automata"`, `"P(Z)" "Z(Z)" "automata"`, `"iterated pushdown" "counter"`, `"1306.1069"` | `0`, `0`, `0`, `0`, `10` (all `10` titles inspected directly — unrelated numeric noise) |
| HexagonMath (`api/v1/works?limit=15&q=...`) | `1306.1069`, `Kartzow Heussner`, `blind counter pushdown`, `Zetzsche storage`, `iterated pushdown counter`, `Engelfriet Vogler`, `stack of blind counters`, `higher-order counter` | `8/8` `0` (`HTTP 200`; `3` initial `503`s retried cleanly) |
| GitHub Search API (`repositories`) | `"1306.1069"`, `"Kartzow" "pushdown"`, `"Zetzsche" "storage"`, `"blind counter" "pushdown"` | `4/4` `total=0` (`HTTP 200`) |
| Zenodo API (`zenodo.org/api/records?size=10`) | `"1306.1069"`, `"Kartzow" AND "Heussner"`, `"Zetzsche" AND "storage"`, `"blind counter" AND "pushdown"`, `"higher-order pushdown" AND "counter"` | `5/5` `total=0` (`HTTP 200`) |
| arXiv live (`--no-cache --max-results 15`, `6` queries) | `all:"1306.1069"` (`0`), `(all:"Heussner" OR all:"Heußner") AND all:"Kartzow"` (`1`: `1306.1069v1`), `higher-order/iterated/stack/pushdown of counters` (`75` total), `stack of blind counters/...` (`22` total), `Zetzsche AND (pushdown OR blind counter)` (`23` total), `Carayol AND Charamond AND pushdown` (`0`) | Top entries inspected; closest `7` papers downloaded & full-text `.src` scanned below |

---

## 3. Citation Graph Checks (`S2`, `OC v2`, `CR`, `OA` Single-Work)

- **`S2 ARXIV:1306.1069`:** **`3/3` (`next=None`)** — `2008.00650` (2020, *LMCS*), `2302.02163` (2023), duplicate `CorpusId 273289776` (2023).
- **`S2 DOI:10.1007/978-3-642-40313-2_47`:** **`3/3` (`next=None`)** — identical set.
- **`OC v2` `10.1007/978-3-642-40313-2_47`:** **`1/1`** (`10.1007/978-3-031-30823-9_30`, 2023).
- **`CR` (`mailto=`):** `10.1007/978-3-642-40313-2_47` (`2013`, `upd=None`), `10.1007/978-3-031-30823-9_30` (`2023`, `upd=None`).
- **`OA` single-work (`W1551487751`, `10.1007/978-3-642-40313-2_47`):** **`cited_by=3`, `counts_by_year=[2023: 2, 2020: 1]`, `is_retracted=False`** — **exact match to `S2` `3/3`, confirming `0` citations in 2024–2026.** (`OA filter=cites:` skipped per `#1097` daily cap `429` until `04:40Z`.)

---

## 4. Full-Text `.src` Scans (`9` arXiv Papers)

Scanned all `.tex` files inside `2` unique citers + `7` recent/adjacent counter & storage arXiv papers:
- **Both unique citers:** `2008.00650` (`8` hits; cites HK13 solely for CPDA hierarchy strictness), `2302.02163` (`22` tex files, `0` hits).
- **`7` recent/adjacent papers:** `2605.14850` (*Nested Reset Counter Systems*, May 2026, `0` hits), `2605.05935` (*Energy Objectives Beyond Counters*, May 2026, `0` hits), `2601.19466` (*Downward closures of indexed languages*, Jan 2026, cites Kartzow CSL 2011 pumping threshold only), `2507.15733` (`0`), `2502.11630` (`0`), `1605.03149` (blind counter compressed membership / Zetzsche 2015a stacked counters — no $\mathcal{P}(\mathcal{Z})$ vs $\mathcal{Z}(\mathcal{Z})$ separation), `1703.04429` (`0`).

---

## 5. Gate 2 Uncovered Scope Explicitly Checked (`#1144`)

1. ***TACAS 2023* VoR `10.1007/978-3-031-30823-9_30`:** Confirmed via Crossref + `search_web` as Abdulla et al., *Parameterized Verification under TSO with Data Types*, LNCS **13993**:588–606 (2023); preprint `2302.02163.src` scanned (`0` hits).
2. ***The Structure of Trees in the Pushdown Hierarchy* (2024):** Carayol & Charamond, *ICALP 2024* (LIPIcs **303**:131). Abstract verified via `search_web`: isomorphic subtrees in complete binary / bounded-unary-chain trees in the pushdown hierarchy (applications to det. higher-order indexed languages and rational/transcendental automatic reals); orthogonal to $\mathcal{P}(\mathcal{Z})$ vs. $\mathcal{Z}(\mathcal{Z})$.
3. **Zetzsche 2016 PhD thesis (*Monoids as Storage Mechanisms*, TU Kaiserslautern / *Bull. EATCS* 120, Oct 2016):** Checked via `search_web` (valence automata, graph monoids, downward closures, semilinear Parikh images, $\lambda$-removal) + adjacent `.src` papers; `0` prior resolution surfaced.
4. **Classic literature (Engelfriet 1991, Engelfriet–Vogler, Damm–Goerdt, Greibach 1978, unary pushdowns):** Checked via `search_web`. Engelfriet 1991 proves iterated-stack storage equivalences (cited in `paper.tex` L3104); Greibach 1978 studies 1-way blind/partially blind multicounter machines ($\mathbb{Z}^n$); Damm–Goerdt characterizes the OI-hierarchy; unary-input pushdown results (Chytil–Jákl, Pighizzini–Prigioniero) collapse to regular languages and are distinct from unary *outer stack* alphabet $\mathcal{Z}(\mathcal{Z})$. `0` prior resolutions of $\mathcal{P}(\mathcal{Z})$ vs. $\mathcal{Z}(\mathcal{Z})$ found.

---

## 6. Uncovered Scope (Honest Disclosure)

- **`OA filter=cites:`** daily IP cap `429` (resets `2026-12-20T04:40Z`; skipped per `#1097`, mitigated by single-work `OA W1551487751` confirming `cited_by=3` in exact agreement with `S2 3/3 next=None`, `0` citations in 2024–2026).
- **Paywalled / full PDFs unread byte-for-byte:** *MFCS 2013* VoR, *TACAS 2023* VoR (`2302.02163.src` scanned), Carayol–Charamond *ICALP 2024* PDF (abstract verified), Zetzsche 2016 PhD thesis PDF, and classic Engelfriet 1991 / Damm–Goerdt / Greibach 1978 PDFs.
- **DBLP:** Not probed (Anubis/anti-bot gate).
- **Broad arXiv queries:** Top `15` entries inspected per query (`75`, `22`, `23` totals) + `7` full `.src` scans.

## Verdict

**`PASS` (`2026-12-20T01:42Z`)** — No prior resolution of Heußner–Kartzow Problem 1, Item 1 ($k = 1$: $\mathcal{P}(\mathcal{Z})$ vs. $\mathcal{Z}(\mathcal{Z})$) found. Safe to proceed to final report packaging (keeping $k \ge 2$, 2-way, and Item 2 clearly disclosed as open).
