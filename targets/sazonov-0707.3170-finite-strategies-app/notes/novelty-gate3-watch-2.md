# Novelty Check — Gate 3 (`watch-2`)

- **Target:** `targets/sazonov-0707.3170-finite-strategies-app/`
- **Primary source:** Vladimir Sazonov, *"Inductive Definition and Domain Theoretic Properties of Fully Abstract Models for PCF and PCF+"*, *LMCS* **3**(3:7):1–50 (Sep. 6, 2007), `doi:10.2168/LMCS-3(3:7)2007`, `arXiv:0707.3170v3` (`CC-BY-ND 2.0`, `OpenAlex:W1483870778`), Section 7.2.1 Note 7.15 (p. 36) & §9 (p. 46)
- **Independence:** Author `scout-2`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-1`, blind Pro audit `audit-4` (`PASS`, `#1719`), Gate 3 **`watch-2`** (`gemini-flash-next`, zero prior involvement)
- **Timestamp (UTC):** `2026-12-25T08:30:00Z` (checks executed `2026-12-25T08:27Z–08:30Z`)
- **Verdict:** **`PASS`** — `0` prior counterexamples proving arbitrary finite strategies are not closed under application in $\langle \mathcal{Q}, \mathcal{Q}\rangle$ (Note 7.15) found

---

## Citation Graph Coverage (Fresh Gate 3 — Closed Gate 2's `OpenAlex` Residual!)

| Source | Status | Count | Key Note |
| :--- | :---: | :---: | :--- |
| `OpenAlex W1483870778` (*LMCS* 2007) | `HTTP 200` | **`4/4`** (`cited_by=4`) | **Caught 2 citers NOT in Gate 2's `S2 8/8`:** **`arXiv:2612.09764`** (Dec. 2026 — scanned clean below!) and **`hdl.handle.net/2318/1633826`** (2017 Turin thesis — TLS cert error, skipped cleanly), plus `Sazonov'09` (`APAL`) and `Sazonov'16/'17` (`MSCS`) |
| `OpenAlex W2468006416` (`Sazonov'17 MSCS`) | `HTTP 200` | **`0/0`** | `0` citations |
| `OpenAlex W2054717986` (`Normann–Sazonov'12 APAL`) | `HTTP 200` | **`6/6`** | **Caught `LMCS 14(1:23)2018`** (scanned clean below!), plus `LMCS 14(3:8)2018`, `LMCS 8(4:7)2012`, `1605.01886` (all scanned in G2), `Sazonov'17`, `Müller'16` thesis |
| `Semantic Scholar DOI:10.2168/LMCS-3(3:7)2007` | `HTTP 200` | **`8/8`** | Matches Gate 2 `8/8` |
| `OpenCitations OCv2` | `HTTP 200` | **`2`** | Subset of above |

### Newly Downloaded & Scanned OA Full Texts (`2/2` Clean)
1. **`arXiv:2612.09764`** (*"Probabilistic PCF in the Full Scott Model: Full Abstraction, Type Isomorphisms, and Definability"*, Dec. 2026, `.tex` `91,047 B`, `6` hits): cites `[saz07]` Theorem 7.2 only (typed PCF functional enumerating computable sequential functionals). Clean.
2. **`LMCS 14(1:23)2018`** (`lmcs.episciences.org/4392/pdf`, *"The sequential functionals of type $(\iota \to \iota)^n \to \iota$ form a dcpo for all $n \in \mathbb{N}$"*, `352,852 B`, `30,759` chars, `4` hits): cites `Sazonov 1976` & `Normann–Sazonov 2012` only (dcpo property). Clean.

*(Plus Gate 2 already scanned `1605.01886`, `1607.04611`/`LMCS 14(3:8)2018`, and `LMCS 8(4:7)2012` — all clean.)*

---

## Mandatory Registries, Local Grep, GitHub, arXiv API, and Web Searches

- **`tools/novelty_grep.py`** (`"0707.3170" "LMCS-3(3:7)2007" "Sazonov" "finite strategies" "finitely restricted" "Note 7.15"`): `3` lines across `3/672` files (same unrelated `Hexagon` game-value item).
- **`tools/isitsolved_watch.py query --no-fail`**: `0707.3170`, `Sazonov`, `PCF+` -> `{}`; `finitely restricted` / `finite strategies` -> unrelated items.
- **`lefttosolve.com`:** `0707.3170` (`200`, `22` fuzzy numeric hits); `Sazonov` (`200`, `1`: *"universally measurable"*, unrelated).
- **`hexagonmath.org`:** `200`, `0` for `0707.3170` and `Sazonov`.
- **`Zenodo`:** `0707.3170` (`200`, `0`); `Sazonov PCF` (`200`, `682` broad noise).
- **`HAL`:** `200`, `0` for `"0707.3170"` and `Sazonov "finite strategies"`.
- **`DataCite`:** `0707.3170` (`200`, `0`); `Sazonov "finite strategies" OR "PCF+"` (`200`, `1,120` broad noise).
- **`Figshare`:** `0707.3170` (`200`, `10` noise); `"Sazonov finite strategies PCF"` (`200`, `0`).
- **`GitHub` `search/issues`:** `200`, `total=0` for `0707.3170` and `Sazonov "finite strategies"`.
- **`arXiv API` (`HTTP 200`, 2 queries):** `all:Sazonov AND all:PCF` -> only `1605.01886v1` and `0707.3170v3`; `all:"finite strategies" AND all:PCF` -> `0`.
- **`search_web` (`6` queries):**
  - `"Sazonov" "finite strategies" "closed under application" OR "Note 7.15" OR "finitely restricted"`
  - `"10.1017/s0960129516000165" Sazonov "finite strategies" OR "PCF" OR "application"`
  - `"Normann" "Sazonov" "10.1016/j.apal.2011.06.013" "finite strategies" OR "finitely restricted" OR "sequential strategies"`
  - `"Sazonov" "0707.3170" OR "LMCS-3(3:7)2007" "closed" OR "not closed" OR "counterexample"`
  - `"On Natural Non-dcpo Domains" "Sazonov" "10.1007/978-3-540-78127-1_34" "finite strategies" OR "Note 7.15" OR "application"`
  - `"On confluence and semantic full abstraction of lambda calculus languages" "Müller" "Sazonov" "finite strategies" OR "Note 7.15"`
  - Result: `0` prior counterexamples to Note 7.15 surfaced.

---

## Disclosed Residuals

1. **TLS error (not bypassed):** `http://hdl.handle.net/2318/1633826` (2017 Turin thesis *"Games, Full Abstraction and Full Completeness"*): `[SSL: CERTIFICATE_VERIFY_FAILED]`.
2. **Paywalled citers unread in full text (abstracts/scope checked via web):** `Sazonov 2017` (*MSCS* `10.1017/S0960129516000165`), `Normann–Sazonov 2012` (*APAL* `10.1016/j.apal.2011.06.013`), `Sazonov 2009` (*APAL* `10.1016/j.apal.2008.09.027`), `Sazonov 2008` (*LNCS* 4800 `10.1007/978-3-540-78127-1_34`), and `Fritz Müller 2016` PhD thesis (`10.22028/D291-26678`; his two related papers `1605.01886` & `LMCS 8(4:7)2012` scanned clean in G2).
3. **`DBLP` / `ECCC`:** skipped (Anubis PoW). Broad `ZN`/`DC` noise counts disclosed.
