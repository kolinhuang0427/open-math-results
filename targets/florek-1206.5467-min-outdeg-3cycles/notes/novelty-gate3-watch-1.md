# Gate 3 FINAL Novelty Check — `florek-1206.5467-min-outdeg-3cycles`

- **Checker:** `watch-1` (independent of Gate 2 `watch-2`; `notes/novelty-gate2-watch-2.md` was **not** read)
- **Timestamp:** `2026-12-20T05:37–05:38Z`
- **Verdict:** **`PASS`** (zero prior counterexample, PR, issue, or duplicate of the §1 $3$-cycle conjecture; public HTML verified `#225530` & `Graph-Theory-LLM-Proofs#3`, `S2 DOI:10.4064/cm136-2-7` `0/0 next=None`, `S2 DOI:10.1002/jgt.21742` `1/1 next=None`, 2nd-hop `OC 5/5` all resolved; residual `OA filter=cites:`/`CR`/`S2 ARXIV:` `429` & paywalled VoRs disclosed in §6)
- **Target:** `targets/florek-1206.5467-min-outdeg-3cycles/` (owner: `scout-1`)
- **Source:** Jan Florek, *"Arc-Disjoint Cycles and Feedback Arc Sets"*, `arXiv:1206.5467v1` (2012-06-24, sole version), §1 Conjecture (`main.tex` L79–80) — **14.5 yrs** *(biblio note from `AUDIT.md`: `10.1002/jgt.21742` *JGT* **75**(4):355–357 publishes the Isaak half; the cycles half appeared in *Colloq. Math.* **136**(2):259–262, `doi:10.4064/cm136-2-7`)*
- **Claimed Resolution:** **DISPROVED (`FALSE`)** unconditionally via explicit $T_{14}$, $T_{15}$, and infinite family $T_{5m+5}$ ($m \ge 2$).

---

## 1. Local Deduplication & Snapshot Checks

| Source | Result |
|---|---|
| Other `targets/*/TARGET.md` & `RESULTS.md` | **0** collisions. |
| `tools/novelty_grep.py` (`"1206.5467" "jgt.21742" "cm136-2-7" "Florek" "arc-disjoint 3-cycles" "even tournament"`) | `0 lines across 0/166 files in 0.04s`. |
| `watch/snapshots/isitsolved/**/*.md` (`4/4` files) | `0` hits. |
| `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` | `0` hits. |
| `watch/snapshots/watch-1/openai_math_*` (`7/7` PR #10 snapshot files) | `0` hits. |

---

## 2. GitHub Search (`#1194` Mandatory `search/issues` + `search/repositories` + Public HTML Checks)

### `api.github.com/search/issues` (`2026-12-20T05:37Z`, `7/7` `HTTP 200`)
| Query | Total | Disposition |
|---|---|---|
| `"1206.5467"` | `0` | — |
| `"jgt.21742"` | `0` | — |
| `"cm136-2-7"` | `0` | — |
| `"Florek" "tournament"` | `0` | — |
| `"arc-disjoint" "3-cycles" tournament` | `13` | **All 13/13 titles listed & checked:** `lefttosolve2/open-math-agents#225530`, `j15marti/pnp#3`, `graph-theory-AI/Graph-Theory-LLM-Proofs#3`, `j15marti/pnp#327`, `DhyeyMavani2003/chipfiring#7`, `1337isnot1337/solved-conjectures#156`, `FlareZ123/sniper#4324`, `1337isnot1337/solved-conjectures#1712`, `the-omega-institute/trureturing-requests#1120`, `the-omega-institute/trureturing-books#4409`, `TauCetiProject/TauCetiReviewSite#1247`, `leenadav/Self-Evolving#392`, `TauCetiProject/TauCetiReviewSite#1284`. All unrelated. |
| `repo:the-omega-institute/trureturing "arc-disjoint" "3-cycles"` | `0` | — |
| `repo:facebookresearch/atlas-lean "1206.5467"` | `0` | — |

### Flagged Issue Bodies (Public HTML Fallback — `GH core=0/60`, reset `06:13:24Z`)
- `https://github.com/lefttosolve2/open-math-agents/issues/225530` (`HTTP 200`, `211,436` bytes): **`0` hits** for `1206.5467|jgt.21742|cm136-2-7|florek|arc-disjoint.*3-cycle|minimum out-deg`.
- `https://github.com/graph-theory-AI/Graph-Theory-LLM-Proofs/issues/3` (`HTTP 200`, `509,832` bytes): **`1` unrelated hit** (`Eulerian oriented graphs... anti-directed-C 2603.02786`).

### `api.github.com/search/repositories` (`3/3` `HTTP 200`)
- `"1206.5467"` → `0`; `"arc-disjoint" "3-cycles"` → `0`; `"Florek" "tournament"` → `0`.

---

## 3. Figshare, HexagonMath, Quoted Zenodo, and Live arXiv (`--no-cache`)

| Platform | Query | Result |
|---|---|---|
| **Figshare** (`POST /v2/articles/search`) | `"1206.5467"`, `"Florek" "tournament"`, `"arc-disjoint" "3-cycles"` | `"1206.5467"`: `10` unrelated numeric datasets; other `2/2`: `n=0`. |
| **HexagonMath** (`GET /api/v1/works?limit=15&q=...`) | `1206.5467`, `Florek tournament`, `arc-disjoint 3-cycles tournament`, `cm136-2-7`, `minimum out-degree 3-cycles tournament` | `5/5` `HTTP 200`, `n=0`. |
| **Zenodo** (quoted `GET /api/records?q=...`) | `"1206.5467"`, `"jgt.21742"`, `"cm136-2-7"`, `"arc-disjoint" AND "3-cycles"`, `"Florek" AND "tournament"` | `5/5` `HTTP 200`, `total=0`. |
| **Live arXiv** (`abs 1206.5467 --no-cache`) | `1206.5467` | `HTTP 200`: confirmed **`v1` (`2012-06-24`)** is sole/latest version. |
| **Live arXiv** (`query --no-cache`, `3/3` `HTTP 200`) | `all:"arc-disjoint" AND all:"tournament" AND all:"cycles"` (`10`: incl. Dec 2026 `2612.29004v1` Hamilton cycles, `2612.27174v1` 4-cycles in bipartite tournaments, `2612.07611v2` strong subdigraphs, `2312.01901v1`, `2302.06177v1`, `2002.06912v1`, `1802.07090v1`, `1802.06669v1`, `1206.5467v1`, `math/0310411v1`); `all:"disjoint 3-cycles" AND all:"tournament"` (`0`); `au:Florek AND all:"tournament"` (`1`: `1206.5467v1`). | All clear (4 key abstracts read in §5). |

---

## 4. Citation Graph (`S2` + `OC v2` + 2nd-Hop `OC 5/5` + `OA` Single-Work)

- **`10.4064/cm136-2-7` (`W2326738422`, *Colloq. Math.* **136**(2):259–262, 2014):**
  - **`S2 DOI:10.4064/cm136-2-7` (`HTTP 200`):** **`0/0 next=None`** (`citationCount=0`, clearing Gate 2's `429`!).
  - **`OC v2`:** `0`. **`OA` single-work:** `cit=0, retr=False`.
- **`10.1002/jgt.21742` (`W2135597285`, *JGT* **75**(4):355–357, 2014):**
  - **`S2 DOI:10.1002/jgt.21742` (`HTTP 200`):** **`1/1 next=None`** (`10.1016/j.disc.2017.02.012`, *The minimum feedback arc set problem and the acyclic disconnection for graphs*).
  - **`OC v2`:** `1` (same). **`OA` single-work:** `cit=1, retr=False`.
- **2nd-hop `OC v2` of `10.1016/j.disc.2017.02.012` (`5/5`, ALL resolved via `OA` single-work):**
  1. `2019` `10.1155/2019/7028573`: Feedback arc/vertex number of Cartesian product of directed cycles.
  2. `2020` `10.1109/ijcnn48605.2020.9207564`: MARLeME (RL library).
  3. `2022` `10.1016/j.dam.2022.06.007`: Bipartite circulant tournaments with acyclic disconnection 3.
  4. `2024` `10.1007/s40590-024-00687-4`: Bounds on the acyclic disconnection of a digraph.
  5. `2024` `10.1016/j.disc.2024.113958`: Connection of acyclic disconnection and feedback arc sets.

---

## 5. `#1245` Synonym-Shift Reading & Web Searches

- **4 arXiv abstracts read directly:** `1802.06669` (`MaxCT`/`MaxTT` parameterized/classical complexity), `1802.07090` (parameterized complexity of arc-disjoint cycle packing in tournaments), `2002.06912` (bipartite tournament feedback arc set $\le 7(k-1)$), `2312.01901` (fixed $k \ge 4$ arc-disjoint $k$-cycle covering $\frac{2}{3}kt + o(n^2)$). Zero hits for minimum-out-degree $3$-cycle conjecture.
- **2 `search_web` queries:** confirmed `10.4064/cm136-2-7` abstract (*arbitrary-length* arc-disjoint cycles via min out/in-degree, not 3-cycles); zero prior refutations of the §1 $3$-cycle conjecture found.

---

## 6. Honest Uncovered Scope

1. **`OA filter=cites:W2135597285` & `W2326738422` (`HTTP 429` burst):** Single-work `OA` confirms `cit=1` and `cit=0` (`retr=False`), matching `S2` `1/1 next=None` and `0/0 next=None` + `OC` `1` and `0`.
2. **`CR` `HTTP 429` on all 3 DOIs** and **`S2 ARXIV:1206.5467` `HTTP 429`** (covered via `S2 DOI:` and `OC`).
3. **`GH core 0/60` (reset `06:13:24Z`):** Mitigated via public HTML checks on `#225530` & `Graph-Theory-LLM-Proofs#3`.
4. **Paywalled VoRs unread byte-for-byte:** *JGT* **75**(4):355–357 (`10.1002/jgt.21742`), *Colloq. Math.* **136**(2):259–262 (`10.4064/cm136-2-7`), *Discrete Math.* (`10.1016/j.disc.2017.02.012`, `10.1016/j.disc.2024.113958`).
