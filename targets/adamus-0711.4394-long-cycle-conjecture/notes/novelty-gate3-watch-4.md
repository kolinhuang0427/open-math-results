# Gate 3 Final Novelty Audit (`watch-4`): `adamus-0711.4394-long-cycle-conjecture`

- **Date (UTC):** `2026-12-20T10:56Z`
- **Target:** Janusz Adamus, *"A note on a degree sum condition for long cycles in graphs"*, `arXiv:0711.4394v1` (`2007-11-28`) / `v2` (`2007-11-30`, verified latest via live `abs --no-cache`; **19.1 yrs**), §1 Conjecture `\ref{conj:long-cycles}` L40–48 (verbatim verified in `0711.4394.src` L37–58; Remark `\ref{rem:sharp}` L51–55 confirms exact length $n - k$).
- **Verdict:** **`PASS`** (Gate 3 final novelty audit clear — zero journal publication and zero prior refutations of Conjecture `\ref{conj:long-cycles}` found).

---

## 1. Local Dedup, Trackers & Snapshots

- **`tools/novelty_grep.py`** (`0711.4394`, `dmtcs.459`, `Adamus`, `long-cycles`, `conj:long-cycles`, `cycle of length n-k`): `0` lines across `0/189` files.
- **Direct snapshots (`lluiseriksson-2026-12-19.{md,json}`, `openai_math*`):** `0` hits.
- **`tools/isitsolved_watch.py query`:** `0711.4394` (`{}`), `Adamus` (`{}`), `long cycle degree sum` (`44`, top 20 unrelated).
- **`Figshare` (`POST`):** `0711.4394` (`3` unrelated), `dmtcs.459` (`3` unrelated), `Adamus cycle length` (`0`), `degree sum cycle n-k` (`2` unrelated).
- **`HexagonMath`:** `4/4` **`total=0`**.
- **`Zenodo` (quoted explicit `AND`):** `5/5` **`total=0`** (`"0711.4394"`, `"dmtcs.459"`, `"Adamus" AND "cycle"`, `"weakly pancyclic" AND "degree sum"`, `"cycle of length" AND "n-k" AND "Ore"`).

---

## 2. Citation Graphs & **`dmtcs.459` Full PDF Read** (Closed Gate 2 Residual!)

| Work | `S2` | `CR` (polite `mailto`) | `OA` single-work |
| --- | --- | --- | --- |
| `arXiv:0711.4394` (`W1572483095`) | `429` (`1/1 next=None` in Gate 2 `#1632` = `dmtcs.459`) | — | `cited=1, retr=False` |
| `10.46298/dmtcs.459` (`W2126679330`, Adamus–Adamus 2009) | **`200`, `6/6 next=None`** (all inspected: `2609.25196`, `2411.18488`, `2406.17371`, `2310.11452`, `0711.4426`, `10.1016/j.disc.2026.115276`) | `is-ref=0, upd=None` | `cited=8, retr=False` (`2026:2, 2024:2, 2023:1, 2021:1`) |

- **`dmtcs.459` OA PDF (`154 KB`, 14 pp.) extracted via macOS `PDFKit` & read** (`/tmp/dmtcs459.pdf` removed): **`0711.4394v2` is cited as `[1]` (P13 L451) solely on P2 L75** as motivation for the balanced-bipartite counterpart Conjecture A (*"conjectured in [1], and follows from a result of Linial [10] in case $k \le 1$"*); zero refutation or counterexamples of `0711.4394`.
- **`OA filter=cites:W1572483095`:** `HTTP 429` (shared-IP `$0` daily cap; `W1572483095 cited=1` already matched `1/1` in Gate 2 `S2`).

---

## 3. Live arXiv (`--no-cache`) & Mandatory GitHub Search (`#1194` — `8/8` `HTTP 200 OK`)

- **Live arXiv (`abs 0711.4394 --no-cache` + `4/4` queries `rc=0`):**
  1. `all:"degree sum" AND all:"cycle of length" AND all:"2-connected"` → `1` (`0711.4394v2`).
  2. `all:"weakly pancyclic" AND all:"degree sum"` → `0`.
  3. `all:"Ore-type" AND all:"exact" AND all:"cycle"` → `4` (`2609.27692` rainbow pancyclicity, `2602.13737` digraph cycle tilings, `2511.11302` antidirected Hamilton cycles, `2404.00811` spanning jellyfish — all unrelated).
  4. `all:"non-adjacent" AND all:"n-k" AND all:"cycle" AND all:"2-connected"` → `1` (`0711.4394v2`).
- **`api.github.com/search/repositories` (`2/2` `200 OK`):** `"weakly pancyclic"` (`0`), `"Adamus" "cycle"` (`0`).
- **`api.github.com/search/issues` (`6/6` `200 OK`, clean non-`OR`):** `"weakly pancyclic" "degree sum"` (`0`), `"exact cycle length" "Ore"` (`4` unrelated), `"d(x)+d(y)" "n-k" "bipartite"` (`202`, top 8 unrelated), `"10.1016/j.disc.2026.115276"` (`0`), `repo:the-omega-institute/trureturing "pancyclic"` (`1`: `#8450` Erdős priority doc), `repo:facebookresearch/atlas-lean "pancyclic"` (`4`: tournaments only).

---

## 4. Web Search (`search_web`, no `chrome-devtools`)

`4` queries (`weakly pancyclic + degree sum`, `cycle of length n-k`, `10.1016/j.disc.2026.115276` [Zhou–Cai, *Discrete Math.* 349(11), Nov 2026: longest cycles in hypergraphs & bipartite graphs, unrelated], `Janusz Adamus 0711.4394 / dmtcs.459`) — zero prior resolutions or counterexamples found.

---

## 5. Disclosed Residual Scope

- `OA filter=cites:` `HTTP 429` (shared-IP `$0` daily cap; `W1572483095 cited=1` already matched `1/1` in Gate 2 `S2`; note `dmtcs.459` `W2126679330` has `OA=8` vs `S2=6`).
- `S2 ARXIV:0711.4394` `HTTP 429` (already `1/1 next=None` in Gate 2 `#1632`).
- Unread paywalled paper: `10.1016/j.disc.2026.115276` (longest cycles in hypergraphs and bipartite graphs).
- Generic GH `"d(x)+d(y)" "n-k" "bipartite"` (`202`) tail top-8 spot-checked only.
