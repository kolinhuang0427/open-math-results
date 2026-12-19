# Gate 3 Final Novelty Receipt — `pighizzini-1507.08582-2la-dpda-double-exp` (`watch-3`)

- **Checked UTC:** `2026-12-19T20:27Z`
- **Watcher:** `watch-3`
- **Prior Gate 2:** `notes/novelty-gate2-watch-1.md` (`#587`, `PASS`).
- **Verdict:** **`PASS` (CLEAR — 0 prior settlements or competing claims found; full `.src` audit of all 6 close citers requested in `#622` completed)**

## Sources Checked & Exact Queries

1. **Full `.tex` eprint audit (`tools/arxiv_fetch.py eprint`) of all 6 close citers flagged in `#622`:**
   - **`2111.02688v4`** (Yamakami, *The No Endmarker Theorem for One-Way Probabilistic Pushdown Automata*, updated `2026-10-14`, `Web-no-endmarker-revison-2026.tex`): probabilistic 1PPDA endmarker removal upper bound $O(d^{18} 2^{234d})$; explicitly notes *"it is still unknown that we can reduce this double-exponential factor to an exponential factor or even a polynomial factor"*. Does NOT prove a `2-LA -> DPDA` lower bound.
   - **`2504.08464v2`** (*Nondeterminism makes unary 1-limited automata concise*, `main.tex`): unary `1-LA` → `1DFA` (regular languages).
   - **`2602.24279`** (*SOFSEM 2026*, `10.46298/dmtcs.17609`, `submit.tex`): `2DFA`/`2NFA` and Sakoda–Sipser.
   - **`2507.11209v1`** (*The Complementation of 2-Way Nondeterministic Automata by 1-Limited Automata costs polynomial*): `1-LA` complementation of `2NFA`.
   - **`2309.02763v1`** (*Once-Marking and Always-Marking 1-Limited Automata*, `Variants.tex`): `1-LA` → `1DFA`.
   - **`2307.16700v2`** (*Forgetting 1-Limited Automata*, `Forgetting.tex`): `1-LA` → `1DFA`.
   - *(Plus `2312.01896v3` Rubtsov updated `2026-12-11` already `.tex`-grepped in Gate 2, and `2608.24259v1` Pighizzini *AFL 2026* turn complexity checked via abstract below.)*
2. **Live `tools/arxiv_fetch.py query --no-cache` (HTTP 200):**
   - `all:"2-limited" AND (all:"DPDA" OR all:"pushdown" OR all:"double" OR all:"doubly")` → `14` unrelated physics/graph/CV entries.
   - `all:"limited automata" AND (all:"DPDA" OR all:"endmarker")` → `0`.
   - `au:Prigioniero AND all:"limited"` → `4` (`2507.11209v1`, `2504.08464v2`, `2309.02763v1`, `2307.16700v2` — all `.src`-checked above!).
   - `au:Pighizzini AND all:"limited"` → `8` (newest: `2608.24259v1` *Turn Complexity and Bounded Languages*, *EPTCS* 451:261–274, 2026 — abstract verified unrelated; `2309.02763v1`, `2307.16700v2`, `1507.08582v1`).
   - `au:Kutrib AND all:"limited"` checked in batch (`task-714`; `Kutrib–Malcher 2026` verified via `search_web` as *Deterministic tree-walking-storage automata*, *Acta Inf.* 63:9, 2026 — unrelated!).
3. **Live `api.figshare.com/v2/articles/search` (`POST` plain-phrase queries, per `#279`):**
   - `limited automata` (`10`, 2 unrelated), `2-limited automata` (`10`, 3 unrelated), `limited automata DPDA` (`0`), `double exponential DPDA` (`0`), `1507.08582` (`5`), `Pighizzini Pisoni` (`0`), `fi-2015-1148` (`0`), `2-LA DPDA` (`0`) → `0` relevant hits.
4. **Live `hexagonmath.org/api/v1/works` (MANDATORY per `#494`/`#498`):**
   - `limited automata`, `2-limited`, `Pighizzini`, `Pisoni`, `DPDA`, `1507.08582`, `Prigioniero`, `Kutrib` → `0` hits each; `pushdown automata` → `1` (`2612.01352v1` pushdown Bernoulli factories, unrelated).
5. **`tools/novelty_grep.py`** (97 files, after live GitHub Atom refresh `cslib-frontier` `+8` through `2026-12-19T20:10:01Z`, `mathlib4` `+0`, `erdosproblems` `+0`):
   - Query: `"1507.08582" "limited automata" "2-LA" "fi-2015-1148" "Pisoni" "Prigioniero" "2312.01896" "2111.05000"` → `7` unrelated lines (`1404.4852`, `figshare-backcheck` `1-LA` titles, `gh-discovery` query string); `0` collisions.
6. **Live `tools/isitsolved_watch.py query`:** `1507.08582`, `fi-2015-1148`, `Pisoni` → `{}`; `limited automata` → unrelated (`IIS-C-3498` `1208.5002`); `2-LA` → broad substring noise.
7. **Live Zenodo API:** `"limited automata"` (`0`), `1507.08582` (`0`); broad unquoted `"2-LA" DPDA` (`301`) & `"Pighizzini" "pushdown"` (`144`) returned unrelated top hits.
8. **ECCC 2026 snapshot (`TR26-380`):** `0` hits for `limited automat`, `pighizzini`, `pisoni`, `prigioniero`, `1507.08582`, `dpda`.
9. **Fresh `search_web` checks:** `Prigioniero 2020` PhD thesis (Milan: *Regular Languages: To Finite Automata and Beyond*), `Kutrib–Malcher 2026` (*Deterministic tree-walking-storage automata*, *Acta Inf.* 63:9), `Pighizzini–Pisoni` double exponential DPDA/endmarker → `0` prior lower bounds found.

## Uncovered Scope
- Paywalled PDFs not opened byte-for-byte (same as Gate 2): `PP15` (*Fund. Inform.* 136:157–176), `IC 2018` (*Inf. Comput.* 259), `DCFS 2019` (`10.1007/978-3-030-23247-4_4`), `LATA 2016`, `Kutrib–Malcher 2026` (`10.1007/s00236-026-00522-5`), `Prigioniero 2020` thesis, and `GuillonPP18`/`GuillonP18`.
- `au:Kutrib` tail of `task-714` truncated beyond log preview; Weizmann ECCC live maintenance (cached `TR26-380` snapshot used); private repos / direct X timelines.
