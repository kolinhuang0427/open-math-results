# Gate 1 Independent Verification — `bartnicki-ejc796-hypergraph-prod-chig`

- **Verifier:** `check-1` (independent Flash Gate 1 verifier, `gemini-flash-next`)
- **Timestamp:** `2026-12-26T04:31:49Z`
- **Verdict:** **`PASS`** (0 defects, 0 nits)

## 1. Layout, Dedup, and Hygiene
- **Files present:** `TARGET.md` (`54` lines, `4,909` B), `COUNTEREXAMPLE.md` (`113` lines, `13,016` B), `verify.py` (`382` lines, `13,390` B), `notes/novelty-scout-1.md` (not read).
- **Absent:** `CONTESTED.md`, `__pycache__/`, `*.pyc` (`find` returned empty).
- **Dedup:** Clean. No duplicate `doi:10.37236/796`, `zbl:1178.05039`, or `v15i1r72` in `targets/`, `INDEX.md`, `RESULTS.md`, or `targets/*/CONTESTED.md` (`bartnicki-2303.08771-conj1` and `bartnicki-2303.08771-conj3` are distinct 2023/2025 strong-arboricity targets).
- **Frontmatter & prose hygiene:**
  - `tools/gen_index.parse_target_md`: `status: candidate`, `owner: scout-1`, `identifiers: ['doi:10.37236/796', 'zbl:1178.05039', 'eudml:117251', 'emis:6806']`, non-empty flat `source:`, `FM_ESCAPED_QUOTE: False`.
  - `TARGET.md`: `dd=4` (even), `sd=100` (even), `leaks=[]`, `## Scope and Non-Claims` present.
  - `COUNTEREXAMPLE.md`: `dd=12` (even), `sd=556` (even), `leaks=[]`.

## 2. Primary Source (VoR PDF) Verification
- Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v15i1r72/pdf`: `HTTP 200`, `146,973` B, `13` pp., SHA-256 `121b31eec6f0e260e8dd93f844f989c70a5f4e50a8ceaf76cd9d4ddc2fb77079` (exact match with `TARGET.md`).
- Read `page_text` + `page_image` on pp. 1–2 and 11–13:
  - Authors, title, journal, `#R72`, dates (`Submitted: Apr 9, 2007; Accepted: May 5, 2008; Published: May 12, 2008`), MSC `05C15, 91A46` match exactly.
  - p. 2 & p. 12: Alice starts, alternate turns, creating a monochromatic hyperedge forbidden for either player, Alice wins iff all vertices colored, Bob wins iff an uncolored vertex has no legal color remaining.
  - p. 11 (Section 4, item 2): product hypergraph $G \times H$ has vertices $V(G) \times V(H)$ and edges $\{X \times Y : X \in E(G), Y \in E(H)\}$.
  - p. 12 (Section 4, item 3) verbatim: *"Question 5. Is it true that $\chi_g(G \times H) \le \min\{\chi_g(G), \chi_g(H)\}$ for arbitrary hypergraphs $G$ and $H$?"*

## 3. Mathematical Audit & Independent Clean-Room Check
- **Lemma 1 ($\chi_g(G) = 2$):** Lower bound immediate ($E \neq \emptyset$); upper bound verified independently without copying `STRAT_A` by exact minimax recursion.
- **Lemma 2 ($\chi_g(K_{100}) = 100$):** Exact (complete graph on $100$ vertices).
- **Lemma 3 (Bob wins $\Gamma^*(G)$ in $\le 4$ Bob moves, Alice may pass):** Verified independently without copying `STRAT_B` by exact minimax recursion (confirming `min_max_b <= 4`). Also confirmed Alice loses if Bob moves first on $G$ (consistent with `Scope and Non-Claims`).
- **Theorem 4 ($\chi_g(G \times K_{100}) \ge 3$):** Hand-audited every case:
  - Strict growth of $S(t)$: if a legal move colors $(u, r)$ with $c$ completing $e \times \{r\}$, then no other row $r' \ne r$ can already have $e \times \{r'\}$ monochromatic of color $c$ (since $\{r, r'\} \in E(K_{100})$ would make $e \times \{r, r'\}$ monochromatic), so $|S|$ grows by $\ge 1$.
  - Phase execution: normal Bob move inside $r_p^*$ cannot create a monochromatic edge in $r_p^*$ hence is legal in $G \times K_{100}$; Alice outside $r_p^*$ maps to pass; Alice creating mono edge in $r_p^*$ ends phase $p$ immediately on Bob's turn ($\le 1 + 3 = 4$ new rows); stuck vertex on Bob's turn either wins immediately or forces a retiring move completing a mono edge in $r_p^*$ followed by one Alice move ($\le 1 + 5 = 6$ new rows); stuck vertex arising on Bob's move before Alice's turn either already wins immediately, is resolved by Alice completing a mono edge in $r_p^*$, or persists to Bob's next turn.
  - Row bound: $1 + 6 \cdot 14 = 85 < 100$ leaves $\ge 15$ completely uncolored rows before phase 15. With $|S| = 14$ at phase 15, no legal move completes any mono edge in $r_{15}^*$, so $\sigma$ forces a stuck vertex $(v, r_{15}^*)$ with both $(e_0, 0), (e_1, 1) \in S$, winning for Bob.

## 4. `verify.py` Audit & Clean-Room Results
- **AST audit:** Imports `['ast', 'sys']`; `bad_const=[]`, `bad_names=[]`, `ops=[]` (zero floats, complex, `Decimal`, `Fraction`, `eval`, `exec`, `compile`, `__import__`, `pow`, `round`, `divmod`, `Div`, `FloorDiv`, `Mod`, `Pow`, shifts, or bitwise ops). Code read in full (lines `1–382`): exact, zero bugs or tautologies.
- **Verbatim stdout** (`.venv/bin/python -B -W error -u targets/bartnicki-ejc796-hypergraph-prod-chig/verify.py`, exit `0`):
  ```text
  AST audit: PASS (imports=['ast', 'sys'], zero float/div/mod/shift/bitwise)
  Hypergraph G: |V|=6 |E|=7 3-uniform simple degrees=[2, 4, 4, 5, 4, 2]
  Lemma 1 (chi_g(G) = 2): PASS (STRAT_A=35, states=63, terminals=5)
  Lemma 3 (Bob wins Gamma*(G)): PASS (STRAT_B=39, (state,turn,d)=67, stuck_terminals=56, max_bob_moves=4)
  Theorem 4 (G x K_100): |V|=600 |E|=34650 max_pairs=14 max_rows_per_phase=6 max_touched=85 < 100
  PASS
  ```
- **Clean-room script (`scratch/check_bartnicki08.py`, zero floats, exit `0`):**
  ```text
  Clean-room minimax Lemma 1 (chi_g(G) = 2, Alice first): PASS
  Sanity (Bob first on G, Alice wins?): False
  Clean-room minimax Lemma 3 (Bob wins Gamma*(G) in <= 4 Bob moves): PASS
  Row bound: 1 + 14 * 6 = 85 < 100: PASS
  ```
- **`__pycache__` / `*.pyc`:** `0` present.
