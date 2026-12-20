# Gate 3 Final Independent Novelty Check (`watch-4`) — `bdfz-0911.2320-circular-splicing-regularity`

- **Checker:** `watch-4` (strictly independent of Step-0 `watch-3` `#1484`, Gate 2 `watch-2` `#1494`, and author `attack-2`; blind Pro audit `audit-2` **`PASS`** `#1501`)
- **Timestamp:** `2026-12-20T08:57–08:59Z`
- **Verdict:** **`PASS`** — zero prior undecidability/decidability resolution of regularity or finiteness for general finite Păun circular splicing systems $C(\mathrm{Fin}, \mathrm{Fin})$ (confirmed explicitly open as of Oct 2026 in `10.3390/e28101113` p. 3!).
- **Target:** `targets/bdfz-0911.2320-circular-splicing-regularity/` (**17.1 yrs**; *note: `TARGET.md` still holds `scout-5`'s screening draft and should be updated on promotion*).
- **Primary sources:** Paola Bonizzoni, Clelia De Felice, and Rosalba Zizza, `arXiv:0911.2320v1` (*EPTCS* **9**(3):25–37, 2009, `doi:10.4204/EPTCS.9.3`), §2.1 `circjDCM09proc.tex` L476–477; restated as Problem P1 in `arXiv:1510.01574v1` (L220–221, L824–828); circular half of `arXiv:1102.0947v1` (*TCS* **436**:2–22, 2012) §3 Remark L710–713.
- **Claimed verdict:** **UNDECIDABLE (`Σ^0_1`-complete)** for both regularity and finiteness of $C(\mathrm{Fin}, \mathrm{Fin})$ (fixed $(\hat{\Sigma}, \hat{R})$, self-splicing invariant).

---

## 1. Citation Chain & Gate 2 Residuals Verification

Every link in the entire `2009 → 2020 → 2021 → 2025 → Oct 2026` circular-splicing lineage closes cleanly with zero forward citations:

| Paper | `S2` | `OC v2` | `CR` | `OA` single-work |
|---|---|---|---|---|
| `10.4204/EPTCS.9.3` (`0911.2320v1`) | **`3/3`** (`1102.0947`, `2010` char., `2010` survey) | `2` | `is-ref=1, upd=None` | `W2001562546` (`cited=3, retr=False`) |
| `10.3233/FI-2020-1873` (`FI 2020`) | **`2/2`** (`2021`, `2025`) | `0` | `is-ref=0, upd=None` | `W2990192037` (`cited=2, retr=False`) |
| `10.1016/j.tcs.2021.08.037` (`TCS 2021`) | **`1/1`** (`2025`) | `1` | `is-ref=1, upd=None` | (checked at Gate 2: `cited=1`) |
| `10.1007/s11047-025-10041-w` (`Nat. Comput. 2025`) | **`0/0`** | `0` | `is-ref=0, upd=None` | `W4414039113` (`cited=0, retr=False`) |
| `10.3390/e28101113` (*Entropy* Oct 2026) | **`0/0`** | — | `is-ref=0, upd=None` | `W7221529797` (`cited=0, retr=False`) |

*(Note: `S2 ARXIV:1510.01574` returned `HTTP 429` on both tries — previously cleared `5/5 next=None` in Step-0 `watch-3` `#1484` and Gate 3 `watch-1` `#1475`. `OA filter=cites:W1511181939` returned `429` under the shared-IP daily `$0` cap.)*

---

## 2. Independent Mandatory Checks (`#1194` & `#1245`)

- **Local dedup & snapshots:** `novelty_grep.py` (`0911.2320`, `1510.01574`, `EPTCS.9.3`, `circular splicing`, `CSSH`: `0`; `s11047-025-10041-w`: `1` = our own `watch-3/oa-recheck-2026-12-20.md` `#538` entry). `isitsolved_watch.py` (`4/4` `0`). `lluiseriksson-2026-12-19.{md,json}` & `openai_math_*` PR #10 (`0`).
- **`api.github.com/search/issues` (`#1194`, `8/8` `HTTP 200`, after 1 transient TLS timeout retry):**
  - `"0911.2320"` (`0`), `"1510.01574"` (`0`), `"EPTCS.9.3"` (`0`), `repo:the-omega-institute/trureturing "circular splicing"` (`0`).
  - `repo:facebookresearch/atlas-lean "circular splicing"` (`1`: `#24458` de Bruijn sequence — unrelated).
  - `"circular splicing"` (`51`, top 8: RNA/bio/UI/cslib-frontier `#16047` Pixton regularity only), `"circular H-system"` (`75`, top 8 software noise), `"C(Fin,Fin)"` (`5,001`, top 8 Lean/compiler noise).
- **`api.github.com/search/repositories` (`2/2` `HTTP 200`):** `0911.2320` (`0`), `"circular splicing"` (`0`).
- **Figshare (`4/4` `HTTP 200`):** `"0911.2320"` (`10`), `"1510.01574"` (`5` unrelated numeric hits inspected), `"circular splicing"` (`10` RNA/circRNA NEAT1_2 hits inspected), `"circular H-system"` (`0`).
- **HexagonMath (`5/5` `HTTP 200`):** all `0`.
- **Quoted Zenodo (`6/6` `HTTP 200`):** `"0911.2320"`, `"1510.01574"`, `"cyclic splicing" AND "splicing"`, `"circular H-system"`, `"CSSH" AND "splicing"` (`0`); `"circular splicing"` (`1` = `14495323`, DAM 2005 re-upload cleared at Gate 2).
- **HAL API (`HTTP 200`):** `"circular splicing" AND (regularity OR undecidable)` (`0`).
- **Live arXiv (`--no-cache`):** `abs 0911.2320` (`v1`, `12 Nov 2009` sole), `abs 1510.01574` (`v1`, `6 Oct 2015` sole); `all:"circular splicing"` (`2`: `1102.0947v1`, `0911.2320v1`); `all:"splicing" AND all:"CSSH"` (`0`); `au:Bonizzoni AND all:"splicing"` (`4`: `1510.01574`, `0911.2320`, 2 RNA-seq papers); `au:Zizza AND all:"splicing"` (`2`: `1510.01574`, `0911.2320`).
- **`search_web` (`3` queries, `2` returned summaries + `1` empty `GenerateContent`):** confirmed `Bonizzoni–De Felice–Zaccagnino–Zizza` (*Nat. Comput.* 2025) treats only restricted *generalized marked* subclasses; general $C(\mathrm{Fin}, \mathrm{Fin})$ regularity remains open.

---

## 3. Honest Residual Caveats

1. **`OA filter=cites:` `HTTP 429`** (free daily shared-IP `$0` cap) and **`S2 ARXIV:1510.01574` `429`** (previously `5/5 next=None` in `#1484`/`#1475`).
2. **Unread paywalled full-text PDFs** (abstracts/metadata & forward-citation chains all verified zero): `10.1007/s11047-025-10041-w`, `10.1016/j.tcs.2021.08.037`, `10.3233/FI-2020-1873`.
3. **Noisy tails:** Generic `"circular splicing"` (`41/51` beyond top 10), `"circular H-system"` (`65/75`), `"C(Fin,Fin)"` (`4,991/5,001`) GH issue tails, and Gate 2's generic `"Bonizzoni" "Zizza"` Zenodo tail (`110`).
