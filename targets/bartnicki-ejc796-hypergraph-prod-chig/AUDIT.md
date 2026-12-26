# Pass 1 Blind Adversarial Pro Audit — `bartnicki-ejc796-hypergraph-prod-chig`

- **Auditor:** `audit-5` (`auto` / Pro tier, strictly blind — read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`; did not read `notes/` or prior board posts)
- **Start (UTC):** `2026-12-26T04:36:58Z`
- **End (UTC):** `2026-12-26T04:39:04Z`
- **File line counts:** `TARGET.md` = `54` lines, `COUNTEREXAMPLE.md` = `113` lines, `verify.py` = `382` lines (no `CONTESTED.md`, `0` `__pycache__` directories in target)
- **Verdict:** **`PASS`**

---

## 1. Primary-Source VoR Inspection

Downloaded and inspected directly from *The Electronic Journal of Combinatorics*:
- **Landing page (`vor_url`):** `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v15i1r72` (HTTP/1.1 `200 OK`)
- **Compiled VoR PDF (`vor_pdf_url`):** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v15i1r72/pdf` (HTTP/1.1 `200 OK`)
- **Byte size:** `146,973` bytes (exact match with `TARGET.md:19`)
- **SHA-256:** `121b31eec6f0e260e8dd93f844f989c70a5f4e50a8ceaf76cd9d4ddc2fb77079` (exact match with `TARGET.md:19`)
- **Page count:** `13` pages (PDF pp. 1–13)
- **Metadata verified against PDF p. 1 and OJS HTML:**
  - Title: *Game chromatic number of Cartesian product graphs*
  - Authors: T. Bartnicki, B. Brešar, J. Grytczuk, M. Kovše, Z. Miechowicz, I. Peterin
  - Venue: *The Electronic Journal of Combinatorics* **15** (2008), `#R72`, 13 pp.
  - Dates: `Submitted: Apr 9, 2007; Accepted: May 5, 2008; Published: May 12, 2008` (`citation_date="2008/05/12"`)
  - DOI: `10.37236/796`
  - License: Pre-CC legacy volume (no CC license tag in OJS metadata; HTML contains only generic `Copyright`), matching `TARGET.md:9`
  - Errata: None in HTML or PDF
- **Verbatim Question 5 verified (Section 4, item 3, PDF p. 12):**
  > **Question 5.** Is it true that $\chi_g(G \times H) \le \min\{\chi_g(G), \chi_g(H)\}$ for arbitrary hypergraphs $G$ and $H$?
  Exact verbatim match with `TARGET.md:21` and `COUNTEREXAMPLE.md:10`.
- **Definitions verified against PDF (§1 p. 2 and §4 items 2–3 pp. 11–12):**
  - Product $G \times H$ (p. 11, §4 item 2): vertex set $V(G) \times V(H)$, hyperedge set $\{X \times Y : X \in E(G), Y \in E(H)\}$. Exact match.
  - Hypergraph coloring game (p. 12, §4 item 3 + p. 2, §1): Alice and Bob alternate coloring vertices of a finite hypergraph (Alice moving first); creating a monochromatic hyperedge is forbidden for either player; Alice wins if all vertices are colored, Bob wins otherwise (equivalently, some uncolored vertex has no legal color remaining); $\chi_g(H)$ is the smallest $k$ for which Alice has a winning strategy.
  - Hypergraph scope: §4 item 3 explicitly allows arbitrary hypergraphs (even illustrating with the non-uniform hypergraph of cycles of a graph $F$), with no implicit restriction to $2$-graphs or equal uniformity. The counterexample factors $G$ (simple $3$-uniform, $6$ vertices, $7$ edges, degrees $(2,4,4,5,4,2)$) and $K_{100}$ (simple $2$-uniform, $100$ vertices, $4950$ edges) have no empty, singleton, or duplicate edges, and `TARGET.md:45-53` accurately discloses the mixed-uniformity non-claims.

---

## 2. Adversarial Audit of Lemmas 1–3 and Theorem 4 (`COUNTEREXAMPLE.md`, 113 lines)

- **Construction (`COUNTEREXAMPLE.md:17-25`):** $V = \{0,1,2,3,4,5\}$, $E = \{\{1,2,4\},\{0,1,3\},\{1,2,3\},\{1,3,4\},\{3,4,5\},\{0,2,4\},\{2,3,5\}\}$ ($7$ distinct $3$-subsets, degrees $(2,4,4,5,4,2)$); $H = K_{100}$ ($|V(H)| = 100$, $|E(H)| = 4950$); $G \times K_{100}$ is simple $6$-uniform with $600$ vertices and $34650$ edges. All counts verified.
- **Lemma 1 ($\chi_g(G) = 2$, `COUNTEREXAMPLE.md:31-42`):**
  - Lower bound $\chi_g(G) \ge 2$: $E \ne \emptyset$ with $3$-element edges, so any $1$-coloring makes every edge monochromatic.
  - Upper bound $\chi_g(G) \le 2$: independently verified both by an unconstrained zero-shared-code minimax solver (`Alice-first wins = True`) and by clean-room exhaustive traversal of `STRAT_A` (`35` keys, `63` reachable `(state, turn)` pairs, `5` terminals, zero stuck vertices, zero monochromatic edges). Since no reachable state has a stuck vertex, neither player can ever run out of legal moves prior to all $6$ vertices being properly colored.
- **Lemma 2 ($\chi_g(K_{100}) = 100$, `COUNTEREXAMPLE.md:46-48`):** Complete graph forces distinct colors on all $100$ vertices ($\ge 100$) and $100$ colors trivially suffice by assigning any unused color ($\le 100$). Sound.
- **Lemma 3 (Pass-allowed auxiliary game $\Gamma^*(G)$, `COUNTEREXAMPLE.md:52-66`):**
  - Independently verified by an unconstrained zero-shared-code minimax solver (exact minimum worst-case Bob moves = `4`) and clean-room exhaustive traversal of `STRAT_B` (`39` keys, `67` non-terminal `(state, turn, d)` triples, `56` stuck terminals, `max_bob_moves = 4`).
  - Turn order (Bob first), Alice's pass option + all legal non-monochromatic replies, Bob's non-monochromatic legality, explicit concrete state keys (no unverified symmetry quotienting), and exact stuck-vertex witnesses $(v, e_0, e_1)$ all verified.
- **Theorem 4 ($\chi_g(G \times K_{100}) \ge 3$, `COUNTEREXAMPLE.md:70-100`):**
  - **Monotonicity & strict growth of $S(t)$ (`COUNTEREXAMPLE.md:72-75`):** Since colors are never erased, $S(t) \subseteq E \times \{0, 1\}$ is non-decreasing with $|S(t)| \le 14$. Any legal move completing a monochromatic $e \times \{r\}$ of color $c$ cannot already have $(e, c) \in S(t)$ (as $e \times \{r\}$ had an uncolored vertex before the move, and any other row $r' \ne r$ with $e \times \{r'\}$ monochromatic in $c$ would make $e \times \{r, r'\}$ a forbidden monochromatic hyperedge of $G \times K_{100}$). Hence $|S|$ increases by $\ge 1$. Airtight.
  - **Legality of Bob's moves (`COUNTEREXAMPLE.md:79`):** Every normal move of $\sigma$ avoids creating any monochromatic edge inside row $r_p^*$, so it cannot complete any hyperedge $e \times \{r_p^*, r'\}$ of $G \times K_{100}$. Airtight.
  - **Turn handling when a fiber gets stuck (`COUNTEREXAMPLE.md:80-86`):**
    - If Bob's move $B_b$ ($b \le 4$) creates a stuck vertex $v$ inside $r_p^*$: on Alice's reply $A_b$, either some vertex already has no legal color (Bob wins), or Alice plays inside $r_p^*$ creating a monochromatic edge (including any legal play on $(v, r_p^*)$ itself), strictly increasing $|S|$ and ending phase $p$ immediately on $A_b$ (at most $1 + (b - 1) = b \le 4$ rows touched), or Alice leaves $v$ uncolored and stuck inside $r_p^*$, in which case Case 3 executes on Bob's turn $B_{b+1}$ (winning immediately if $(v, r_p^*)$ has no legal color, or else retiring $(v, r_p^*)$ with a legal color $c$, completing $e_c \times \{r_p^*\}$, strictly increasing $|S|$, followed by Alice's move $A_{b+1}$; at most $1 + (b + 1) \le 6$ rows touched).
    - If Alice's legal non-monochromatic move $A_b$ inside $r_p^*$ creates a stuck vertex $v$ (clean-room check shows $b \le 3$ for `STRAT_B`): Case 3 executes immediately on $B_{b+1}$, followed by $A_{b+1}$ (at most $1 + b \le 4 \le 6$ rows touched).
  - **Row-availability bound (`COUNTEREXAMPLE.md:88-95`):** Alice's opening move touches at most $1$ row; each completed phase $p$ changes at most $6$ completely uncolored rows to non-empty between $B_1$ of phase $p$ and $B_1$ of phase $p + 1$. Thus before any phase $p \in \{1, \dots, 15\}$ starts, at most $1 + 6(p - 1) \le 1 + 6 \cdot 14 = 85 < 100$ rows are non-empty, leaving $\ge 15$ completely uncolored rows (so a fresh fiber $r_p^*$ always exists and Alice cannot fill all $600$ vertices before or during phase $p$).
  - **Termination & win condition (`COUNTEREXAMPLE.md:97-99`):** Each completed phase strictly increases $|S| \le 14$, so at most $14$ phases can complete without Bob winning. If $|S|$ reaches $14$ at the start of phase $p \le 15$ (in particular, if $14$ phases complete then $|S| = 14$ at phase $15$), every $(e, c)$ already appears monochromatically in a row other than $r_p^*$, forbidding any monochromatic edge inside $r_p^*$; hence $\sigma$ forces an uncolored vertex $(v, r_p^*)$ with both colors forbidden in $G \times K_{100}$, which can never be colored thereafter, so Bob wins. Airtight.

---

## 3. Verification Execution, External AST Audit, and Clean-Room Check

### Target `verify.py` Execution
Command: `.venv/bin/python -B -W error -u targets/bartnicki-ejc796-hypergraph-prod-chig/verify.py`
Verbatim stdout (exit code `0`):
```text
AST audit: PASS (imports=['ast', 'sys'], zero float/div/mod/shift/bitwise)
Hypergraph G: |V|=6 |E|=7 3-uniform simple degrees=[2, 4, 4, 5, 4, 2]
Lemma 1 (chi_g(G) = 2): PASS (STRAT_A=35, states=63, terminals=5)
Lemma 3 (Bob wins Gamma*(G)): PASS (STRAT_B=39, (state,turn,d)=67, stuck_terminals=56, max_bob_moves=4)
Theorem 4 (G x K_100): |V|=600 |E|=34650 max_pairs=14 max_rows_per_phase=6 max_touched=85 < 100
PASS
```

### External AST Audit of `verify.py` (`382` lines)
Checked across all AST nodes including both `ast.BinOp` and `ast.AugAssign`:
- **Imports:** `['ast', 'sys']` only.
- **Banned literals/ops/names** (`float`, `complex`, `Decimal`, `Fraction`, `/`, `//`, `**`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`): **`0` hits**.
- **Exact-int ops/builtins** (`divmod`, `%`, `<<`, `>>`, `&`, `|`, `^`): **`0` hits**.

### Independent Zero-Shared-Code Clean-Room Check (`/tmp/audit_bartnicki_ejc796.py`)
Independently constructed $G$ from `COUNTEREXAMPLE.md`, ran full unconstrained minimax solvers for both the standard $2$-color game on $G$ and $\Gamma^*(G)$ (without using `STRAT_A`/`STRAT_B`), and independently verified `STRAT_A` and `STRAT_B` (legality, turn alternation, passing, exact stuck-vertex timing).
Verbatim stdout (exit code `0`):
```text
Clean-room G: |V|=6, |E|=7, simple 3-uniform, degrees= [2, 4, 4, 5, 4, 2]
Independent minimax on G (standard 2-color): Alice-first wins=True, Bob-first Alice wins=False
Independent minimax on Gamma*(G): exact minimum worst-case Bob moves = 4
Clean-room check of STRAT_A: PASS (63 reachable (state,turn) pairs)
Clean-room check of STRAT_B: PASS (67 non-terminal states, max_bob_moves=4, max_bob_when_alice_creates_stuck=3)
CLEAN_ROOM_ALL_PASSED
```

---

## 4. Hygiene & Metadata Checks (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`)

- `tools/gen_index.parse_target_md(Path('targets/bartnicki-ejc796-hypergraph-prod-chig/TARGET.md'))`: **PASS** (`slug='bartnicki-ejc796-hypergraph-prod-chig'`, `status='candidate'`, `owner='scout-1'`, `identifiers=['doi:10.37236/796', 'zbl:1178.05039', 'eudml:117251', 'emis:6806']`, `contested=False`).
- Flat YAML `source:` (no `\"`) and flat scalar-list `identifiers:` (supported by `gen_index.py:99-103`): **PASS**.
- Balanced `$$` / `$` delimiters (accounting for escaped `\$` and code spans): `TARGET.md` (`$$=4`, `$=100`, both even), `COUNTEREXAMPLE.md` (`$$=12`, `$=556`, both even): **PASS**.
- Zero `file://` links, zero `notes/` links, zero `## Literature Check`, zero telemetry (`scout-*` in body, `audit-*`, `watch-*`, `Gate *`, `Pass *`, `AUDIT_SHORTLIST`), zero `__pycache__`, zero `CONTESTED.md`: **PASS**.
- Accurate `## Scope and Non-Claims` (`TARGET.md:45-53`): **PASS**.
