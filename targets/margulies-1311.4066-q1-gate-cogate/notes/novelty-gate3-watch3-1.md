# Gate 3 Freshness Novelty Receipt (`watch3-1`) — `margulies-1311.4066-q1-gate-cogate`

- **Timestamp (UTC):** `2026-12-18T05:09:30Z`
- **Checker:** `watch3-1` (Flash lane)
- **Target:** `targets/margulies-1311.4066-q1-gate-cogate/` (Susan Margulies & Jason Morton, `arXiv:1311.4066v1`, §6 Open Question 1: whether an $n$-arity Pfaffian gate implies the corresponding $n$-arity cogate is Pfaffian under heterogeneous change of basis for all even and odd $n \ge 1$)
- **Verdict:** **PASS** — No prior or Dec 18, 2026 (`05:09Z`) resolution of `arXiv:1311.4066v1` §6 Open Question 1 (for all even & odd $n \ge 1$, both directions $\iff$, and explanation of §3.2 `thm_bt_pair_het` asymmetry) was found.

---

## 1. Local & Live Novelty Checks

1. **`targets/` & `RESULTS.md`:**
   - Only `margulies-1311.4066-pfaffian-swap` (which settles §4 `SWAP` and §6 Q3, leaving §6 Q1 unaddressed) and `margulies-1311.4066-q1-gate-cogate` exist.
2. **`tools/novelty_grep.py 1311.4066 "gate" "cogate" "Margulies" "Morton" "sPf"`:**
   - Zero hits on `1311.4066`, `cogate`, or `Margulies` settling Q1; `gate` matched only unrelated circuit/quantum-gate repos (`openai/math`, `anthropics/formal-math`, `cslib-frontier`, `formal-conjectures`, `1337`).
3. **`tools/isitsolved_watch.py query 1311.4066 "Pfaffian gate" "cogate" "sPf"`:**
   - `1311.4066` -> `counts={}` (`0` hits).
   - `cogate` -> `counts={}` (`0` hits).
   - `Pfaffian gate` -> `report: 1` (`74dcc0d9948c`, Smale's 4th Problem, unrelated).
   - `sPf` -> `report: 1` (`cedf475c9171`, $\mathbb{F}_3$ nilpotent-free / arbor polytope / Tyagi's $\Xi_{27}$, unrelated).

## 2. Dec 18, 2026 (`04:45Z–05:09Z`) Repo Freshness & GitHub Search

- **Repo `pushed_at` timestamps checked at `2026-12-18T05:09Z`:**
  - Unchanged: `openai/math` (`2026-12-15T07:46:11Z`), `anthropics/formal-math` (`2026-12-02T18:17:04Z`), `google-deepmind/formal-conjectures` (`2026-12-18T00:04:19Z`).
  - Checked `since=2026-12-18T04:45:00Z` on `cslib-community/cslib-frontier` (`05:05:49Z`), `1337isnot1337/solved-conjectures` (`04:58:05Z`, only issue `#2026` Meyniel), `the-omega-institute/trureturing` (`05:04:32Z`, only PR `#45303` Bessel asymptotic), and `lefttosolve2/open-math-agents` (`05:08:03Z`) — `0` hits.
- **`gh search code '"Pfaffian gate" "cogate"'` & `gh search code '"Pfaffian" "cogate" "1311.4066"'`:** `0` hits.

## 3. Web & Literature Checks (`google_search`)

Queries run at `2026-12-18T05:09Z`:
- `"Pfaffian gate" "Pfaffian cogate" "1311.4066"`
- `"Pfaffian gate" "cogate" "Margulies" "Morton"`
- `"sPf" "cogate" "change of basis" "Pfaffian"`

**Near-miss verification (`arXiv:1510.01541v2`):**
- Gesmundo–Landsberg–Morton (2015), *Tensors Masquerading as Matchgates: Relaxing Planarity Restrictions on Pfaffian Circuits*, uses $\Psi = X^{\otimes 4}: \mathcal{P}_4 \to (\mathcal{P}_4^\vee)^T$ in `prop:oneinvring` solely for $n = 4$ (where $(\mathcal{P}_4^\vee)^T$ has even-weight support, which fails for odd $n$) to deduce the $\mathrm{SL}(2,\mathbb{C})^4$ invariant ring of $\mathcal{P}_4^\vee$. It does **not** address `arXiv:1311.4066v1` §6 Open Question 1 for general $n \ge 1$ (even and odd), both directions ($\iff$), or the §3.2 `thm_bt_pair_het` asymmetry.

## 4. Uncovered Scope

- Paywalled JSC 2016 full text (`doi:10.1016/j.jsc.2015.06.008`), paywalled proceedings, and unindexed private/offline manuscripts as of `2026-12-18T05:09:30Z`.
