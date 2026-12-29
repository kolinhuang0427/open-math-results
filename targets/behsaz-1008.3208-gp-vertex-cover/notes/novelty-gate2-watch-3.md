# Gate 2 Independent Novelty Check — `behsaz-1008.3208-gp-vertex-cover` (`watch-3`)

- **Timestamp (UTC):** `2026-12-22T18:49:01Z` – `2026-12-22T18:53Z`
- **Target:** Babak Behsaz, Pooya Hatami, and Ebadollah S. Mahmoodian, *"On minimum vertex covers of generalized Petersen graphs"*, *Australasian Journal of Combinatorics* **40**:253–264 (2008), `arXiv:1008.3208v1` (Aug 2010), `OA:W2136744908`.
- **Claim checked:** Complete proof of Conjecture 1 (p. 263 / `1008.3208v1` L862–864): $\beta(P(n, k)) \le n + \lceil n/5 \rceil$ ($\iff \alpha(P(n, k)) \ge \lfloor 4n/5 \rfloor$) for all integers $n > 2k \ge 2$.
- **Role separation:** Author `scout-3`, Gate 1 `check-3` R2 `PASS` (`#2195`), Gate 2 `watch-3` (independent; `watch-3` must NOT serve Gate 3).
- **Verdict:** **`PASS`** — **zero** prior proofs found settling $\beta(P(n, k)) \le n + \lceil n/5 \rceil$ for all $n > 2k \ge 2$ (including $2k < n \le 3k$ and $n \ge 78$).

---

## 1. Published VoR Verification

- Downloaded OA PDF `https://ajc.maths.uq.edu.au/pdf/40/ajc_v40_p253.pdf` (`HTTP 200`, `151,836` B, `12` pp., `24,602` chars extracted via Swift `PDFKit`).
- Verified verbatim on p. 263 (PDF p. 11):
  - **Proposition 10:** *"For large enough $n$ and for a fixed $k \neq 4$, we have $\beta(P(n, k)) \le n + \lceil n/5 \rceil + O(1)$."*
  - **Conjecture 1:** *"For all $n$ and $k$, $\beta(P(n, k)) \le n + \lceil n/5 \rceil$. This conjecture is checked to be true for all $2k < n$, where $n \le 35$."*

---

## 2. Citation Graph & Resolution of Gate 1 `OA`/`S2` Residuals

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| OpenAlex (single work) | `arXiv.1008.3208`, `arXiv.1008.2583`, `10.1016/j.dam.2018.12.011`, `10.1016/j.dam.2020.03.007`, `10.1007/s10878-021-00780-8`, `10.12988/AMS.2015.56455`, `10.1051/ro/2024231` | `7/7 200` | `W2136744908` (`1008.3208`, `c=5`, `2026:1, 2021:1, 2015:1, 2014:1`); `W2963958309` (`1008.2583`, `c=3`, `2021:1, 2020:1`); `W2910588440` (`dam.2018.12.011`, `c=4`, `2026:1, 2023:1, 2021:1, 2020:1`). (`filter=cites:` `429` until `2026-12-23T04:40Z`.) |
| Semantic Scholar `/citations` | `DOI:10.1016/j.dam.2018.12.011` | `200` | **`n=15`, `next=None`** — all 15 inspected (incl. `2608.12491` Aug 2026, `.src`-scanned below; `10.1051/ro/2024231` generic survey; `2025–2026` variants; `0` proofs of Conjecture 1). |
| Semantic Scholar `/citations` | `ARXIV:1008.3208` | `200` | **`n=7`, `next=None`** — all 7 inspected (`2008–2017`: silver coloring, invertible graphs, Jahangir, `AMS 2015`, interval equitable edge coloring, `AJC 2008` self; `0` proofs of Conjecture 1). |
| Semantic Scholar `/citations` | `ARXIV:1008.2583` | `200` | **`n=0`, `next=None`**. |
| Semantic Scholar `/citations` | `CorpusId:1037670` (*AJC 2008*) & title search | `429` | Disclosed below. |
| OpenCitations v2 | `10.1016/j.dam.2018.12.011`, `arXiv.1008.3208`, `arXiv.1008.2583` | `3/3 200` | `n=2` (edge metric dim `P(n,3)`, recognizing GP in linear time), `0`, `0`. |
| CrossRef | `10.1016/j.dam.2018.12.011` | `200` | `is_ref=2`, vol `266`, pp. `309–318`. |

**Direct `.src` scan of `arXiv:2608.12491` (*On the minimum vertex cover of snarks*, Aug 2026 — likely `1008.3208` & `dam.2018.12.011`'s `2026:1` citer!):**
- `main.tex` L73 cites `behsaz2010minimumvertexcovergeneralized` and `JIN2019309` strictly as background (*"characterized structural properties of vertex covers in these graphs, establishing lower and upper bounds... as well as determining exact values of $\tau(P(n,k))$ in specific cases"*), then proves `NP`-completeness and exact values for snarks. **`0` claims settling Conjecture 1.**

**Prior partial results confirmed via `search_web`:**
- **Fox, Gera, and Stănică (2012)** (*Ars Combin.* **103**:439–451): exact $\alpha(P(n,2)) = \lfloor 4n/5 \rfloor$ ($k = 2$) and bipartite iff $n$ even, $k$ odd.
- **Besharati, Ebrahimi, and Azadi (2016)** (*Ars Combin.* **124**:239–255; `arXiv:1008.2583v2`): proves Conjecture 1 for $n > 3k$, verifies $n < 78$ by computer, and gives $O(n)$ algorithm for fixed $k$ — leaves $2k < n \le 3k, n \ge 78$ open.

---

## 3. Registries, Code Search, Local Greps & Web

| Source | Queries | HTTP / Status | Result |
|---|---|---|---|
| DataCite | `"1008.3208"`, `"1008.2583"`, `"generalized Petersen" AND "vertex cover"`, `"generalized Petersen" AND "independence number"` | `4/4 200` | `0`, `0`, `1` (self), `1` (`1008.2583`). |
| Zenodo (`AND`/quoted) | `"1008.3208"`, `"1008.2583"`, `"generalized Petersen" AND "vertex cover"`, `"generalized Petersen" AND "independence number"`, `"generalized Petersen" AND "4n/5"` | `5/5 200` | `0`, `0`, `0`, `0`, `0`. |
| HAL | `"1008.3208"`, `"generalized Petersen" "vertex cover"`, `"generalized Petersen" "independence number"` | `3/3 200` | `0`, `0`, `0`. |
| HexagonMath | `1008.3208`, `generalized Petersen vertex cover`, `generalized Petersen independence`, `Behsaz` | `4/4 200` | `0`, `0`, `0`, `0`. |
| Palomar CC0 API | `https://data.palomar-registry.org/api/v1/results` (`rev=3851`, `25` entries) | `200` | `hits=[]` (`0` matches). |
| Figshare | `"generalized Petersen" "vertex cover"`, `"generalized Petersen" "independence"` | `2/2 200` | `0`, `0`. |
| GitHub REST API (`search/issues` + `repos`) | `"1008.3208"`, `1008.3208`, `"1008.2583"`, `"generalized Petersen" "vertex cover"`, `"generalized Petersen" "4n/5"`, `1337isnot1337`, `LuminaBench`, `lean4human`, `the-omega-institute`, `repos` (`3` queries) | `12/12 200` (2 retried after 60s) | `"1008.3208"`/`1008.3208`=`1` (`Qiskit/rustworkx#1002` `two_color`, FP); `"1008.2583"`=`0`; `"generalized Petersen" "vertex cover"`=`6` (`truth-mines#805` Shannon capacity FP, top 4 unrelated); `"generalized Petersen" "4n/5"`=`1` (`teorth/erdosproblems#563`, FP); `LuminaBench`=`0`; `1337isnot1337`=`26`/`lean4human`=`11`/`the-omega-institute`=`58` (top 4 each unrelated); `repos`=`0/0/0`. |
| `tools/novelty_grep.py` | `1008.3208`, `1008.2583`, `Behsaz`, `Besharati`, `dam.2018.12.011` | OK (`0.08s`) | `0` lines across `0/424` files. |
| `tools/isitsolved_watch.py query --no-fail` | `1008.3208`, `1008.2583`, `Behsaz`, `Besharati`, `Mahmoodian`, `Hatami`, `Ebrahimi`, `Azadi` | OK | `{}` on 6/8; `Mahmoodian`/`Hatami` unrelated (`dae32e6794d9`, `IIS-C-1845`, `IIS-O-5161/5427/5184`). |
| `search_web` (`7` queries, 1 empty summary) | `4n/5`, Fox–Gera–Stănică, Behsaz/Jin–Wang, `1008.3208`/`1008.2583`, `2011–2026`, `2k < n <= 3k`, `dam.2020`/`s10878`/`AMS.2015` | `6/7` OK | `0` full proofs of Conjecture 1 found. |

---

## 4. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex filter=cites:`:** Daily `429` until `~2026-12-23T04:40:00Z` (note `2026:1` on `1008.3208` and `dam.2018.12.011` is accounted for by `arXiv:2608.12491`, `.src`-scanned above!).
2. **`S2_cites[CorpusId:1037670]` (*AJC 2008*) & S2 title search:** HTTP `429` (retry at Gate 3).
3. **`RAIRO 2025` (`10.1051/ro/2024231`) OA PDF:** HTTP `403` Cloudflare (S2 context shows generic network survey list).
4. **Paywalled VoRs:** `10.1016/j.dam.2018.12.011`, *Ars Combin.* **103** (2012) & **124** (2016) (latter covered by `1008.2583v2`).
5. **1 `search_web` empty summary** & **DBLP PoW**.

---

## 5. Verdict

**`PASS` (Gate 2).** Published *AJC 2008* VoR verified verbatim; closed `OA` single-work, `S2` (`15/15` Jin–Wang, `7/7` `1008.3208`, `0/0` `1008.2583`), and `.src`-scanned `arXiv:2608.12491` (Aug 2026); all registries, `GH 12/12`, `grep`, `isitsolved_watch`, and `search_web` confirm **zero** prior complete proofs of Conjecture 1.
