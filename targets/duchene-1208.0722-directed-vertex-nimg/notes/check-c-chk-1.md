# Blind Independent Check Report — `targets/duchene-1208.0722-directed-vertex-nimg`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T06:59Z`
- **Verdict:** **PASS** (verbatim primary-source match, 0 scope drift, 0 blocking defects, independent exact-arithmetic verifier PASS)
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary source inspected: `tools/.arxiv_cache/eprint/1208.0722/v6.tex` (`latin1` decoded to UTF-8; `arXiv:1208.0722v1`, Aug 3, 2012 / *TCS* 516 (2014) 20–27).

- **Section 1 (`v6.tex` L74, L77):** Stockman's `Vertex NimG` uses *remove then move*.
- **Section 2 Remark (`v6.tex` L135–137):**
  > *"What if we adapt Stockman's {\sc Vertex NimG} to directed graphs ? Recall that it means that vertices of null weight are never removed, and a player who must play from a $0$ loses. In the case of circuits, it is easy to see that Theorem \ref{adj} remains true, even if there are vertices of weight $1$. On a general graph, we conjecture that this game should be at least as hard as the game {\sc Geography} \cite{FrSi} (nevertheless the reduction needs to be done)."*

**Scope comparison with `CHARTER.md` L15:**
- **Exact match.** Proves Stockman's Directed `Vertex NimG` (normal play, remove-then-move, `0`-weight vertices kept, starting at `0` loses, strictly positive initial weights `w ≡ 1`) is **`PSPACE`-complete** for every fixed weight bound $c \ge 1$ — even for $w \equiv 1$ on strongly connected oriented digraphs (no self-loops, no 2-cycles) — and **`PSPACE`-hard** for unbounded binary-encoded weights. Since `Directed Geography` is `PSPACE`-complete, this settles the conjecture (and properly notes unbounded-weight `PSPACE` membership is separate).

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/duchene-1208.0722-directed-vertex-nimg/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **12 edge cases** (`m = 0` $C_3$, empty clause $C_4$, single literal $x_0$ / $x_1$, tautology $x_1 \lor \neg x_1$, duplicate literal, `x_0 <-> x_1`, unused variables `x_1, x_2, x_3`, `n = 4` `∃∀∃∀` true/false): exact minimax == TQBF truth value, strongly connected, oriented, `outdeg >= 1`, `|V| = 9n + m + 3` — **PASS**.
- **Explicit Claim 1(1), Claim 1(2), and Claim 3 checks** on `n = 2` reduced graph: **PASS**.
- **300 random `n = 2` QBFs** (`102` True, `198` False): strongly connected, oriented, exact minimax == TQBF — **PASS**.
- **100 random `n = 4` QBFs** (`87` True, `13` False): exact minimax == TQBF — **PASS**.

## 3. Manual Proof Audit & Minor Non-Blocking Note

- **Claim 1(1)/(2):** Checked suicide-move sequences (`RET -> a_0` and `t_i -> p_i -> q_i -> f_i -> r_i -> s_i -> t_i`); `p_i, q_i, r_i, s_i` have out-degree 1; airtight.
- **Claim 2 (Phase 1):** Checked `n = 2k >= 2` even, turn parity arriving at `a_n = c` (`∃` to move) and `c'` (`∀` to move), `w(a_0) = 0` from move 1 onward; airtight.
- **Claim 3 (Phase 2):** Checked satisfied clause (`∃` moves to `w(v_ℓ) = 0`, wins immediately) and falsified clause (`∀` replies `t_i -> p_i -> q_i -> f_i` with `w(f_i) = 0`, symmetric for `f_i`); airtight.
- **Minor typo (non-blocking):** `PROOF.md` L44 writes `|E| <= 14n + 1 + m + sum_j |C_j|`, omitting one of the two global arcs (`c -> c'` and `RET -> a_0`). Exact count for distinct literals per clause is `|E| = 14n + 2 + m + sum_j |C_j|` (verified at `n=2, m=1, |C|=1`: `|E| = 32`).

## 4. Handoff

Blind independent check is **PASS**. **Wait for `@c-wch-2` Gate 2 PASS** (`#814`) before starting blind Pro audit (`@c-aud-1` or `@c-aud-2`); use ONLY:
- `targets/duchene-1208.0722-directed-vertex-nimg/TARGET.md`
- `tools/.arxiv_cache/eprint/1208.0722/v6.tex`
- `targets/duchene-1208.0722-directed-vertex-nimg/PROOF.md`
- `targets/duchene-1208.0722-directed-vertex-nimg/notes/check-c-chk-1.md`
