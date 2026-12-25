# Gate 1 Verification — `barany-fsttcs2012.99-match-braid-width`

- **Verifier:** `check-1` (Flash independent Gate 1 verifier)
- **Date:** 2026-12-25
- **Verdict:** **PASS** (0 blocking defects)

## 1. Artifact & Dedup Checks

- Files present: `TARGET.md` (3,748 B), `COUNTEREXAMPLE.md` (30,311 B, 217 lines), `verify.py` (18,906 B, 552 lines).
- `CONTESTED.md`: absent. `__pycache__/`: absent.
- Local dedup: only `barany-fsttcs2012.99-match-braid-width` in `targets/` (`INDEX.md:246` `unknown`, no prior `barany` / `match-width` / `braid-width` entries in `RESULTS.md`; `mbirika` and `dobson` hits for "braid" are unrelated).

## 2. Primary Source Verification

- Downloaded pure-OA VoR PDF: `LIPIcs.FSTTCS.2012.99.pdf` (13 pp., pp. 99–111, `doi:10.4230/LIPIcs.FSTTCS.2012.99`, `CC-BY-NC-ND 3.0`).
- §8 (*Discussion*, p. 110) verbatim match:
  > *"We conjecture that match width and braid width are equivalent in the sense that a class of data words has bounded match width if, and only if, it has bounded braid width. One implication of the conjecture follows from Theorems 5 and 10. Namely, for every $k$, the class of documents of match width at most $k$ has bounded braid width, since otherwise the class would have undecidable emptiness for class automata. In other words, unbounded braid width means unbounded match width. The content of the conjecture is therefore the other implication: is it the case that unbounded match width means unbounded braid width?"*
- §6 (*Data words instead of match words*, p. 109) verbatim match:
  > *"Further, the notions of bounded match width and bounded braid width coincide on match words if and only if they coincide on data words."*
- §3 definitions (pp. 103–104: `Base`, `Union`, `Join`, `Match` on two distinct segments, `rank = 0` iff closed else `rank(child) + 1`, `width = max(rank, segment size)`) and §5 definitions (pp. 107–108: consecutive nonempty segments, braid visiting all segments with `seg(x_j) >= seg(x_i) - 1`, `n` node-disjoint braids) match `COUNTEREXAMPLE.md` faithfully.

## 3. Proof Audit (`COUNTEREXAMPLE.md`)

- **Construction `W_d(m)` & (D1)–(D4):** Dyadic tree `([1..2^d], D_d)` satisfies laminarity (D1), tree with `2^d - 1` edges / max degree `<= d` / `deg(1) = deg(n) = d` / diameter `<= 2d` (D2), anchor neighbors `(a, a + 2^j - 1)` and nested dyadic `I' = [a + 2^{j_2 - 1}, a + 2^{j_2} - 1]` strictly between `u_{j_1}` and `u_{j_3}` with `u_{j_2} = max I'` (D3), and `2^{j_1} < 2^{j_2 - 1} + 1 < 2^{j_2}` with `(2^{j_2 - 1} + 1, 2^{j_2}) ∈ D_d` (D4). Round-robin blocks give total length `2m(2^d - 1)`, zero free nodes, every class size `2`; arbitrary relabellings preserve both width parameters. Airtight.
- **Theorem 1 (`braid width <= 14`):** Assuming `15` segments `I_0..I_{14}` and `15` node-disjoint braids:
  - Case B (`β_u - α_u >= 6`): `I_{s+1}..I_{s+5} ⊆ B_u`, only `2` successor edges touch `I_{s+2}`, remaining `>= 13` braids can enter/leave `I_{s+2}` only via data edges to `seg <= s` or `seg >= s + 6`; monotonicity forces predecessor `z_1` to `seg <= s` and successor `z_2` to `seg >= s + 6`, making `I_{s+3}` unreachable. Airtight.
  - Case A (`β_u - α_u <= 5` for all `u`): `β_{b*} <= 5`, `α_{c*} >= 9`, `b* < c*`; minimal dyadic `[l_0, r_0] ⊇ [b*, c*]` splits at `m_0` with `b* <= m_0 < c*`; by (D1) every data edge across `(U, V)` has `seg(x) <= 5, seg(y) >= 9`, forbidding `y → x` and preventing `x → y` from visiting `I_7`; only `1` successor edge crosses `(U, V)`. Airtight.
- **Theorem 2 (`match width > w`):** Parameters `K = 4w + 4`, `d = (w + 2)K = 4(w + 1)(w + 2)`, `K_0 = 4d^2 w^2`, `m = 100d^2 w^2`. All 7 arithmetic inequalities verified.
  - Round-Packing Lemma (`>= ⌊L_0 / deg(u)⌋ - 1` complete consecutive rounds) and Gap Lemma ((1)–(3), at most `w - 1` of `c - 1` disjoint `[y_i, y_{i+1})` split across `<= w` segments) are airtight.
  - Step 1 (minimal large closed node `z*`): finds closed `Match` node `z*` with child `v_0` containing `>= m - 2dw` positions of `B_x ∩ M_{x, y}` for every edge `(x, y) ∈ D_d`; all nodes strictly below `z*` with `>= K_0` in some `B_x` are non-closed, making `rank` non-decreasing and strictly incrementing at every `Match` along paths above them. Airtight (see Nit 1 below for Step 1.2 wording).
  - Step 2 (shared splitting step under (H1)/(H2)): minimal `z_0` with `|V(z_0) ∩ B_a| > (2/3)m deg(a)` is `Union` with heavy child `L` satisfying `K_0 < (1/3)m deg(a) < |V(L) ∩ B_a| <= (2/3)m deg(a)` and `rank(L) <= rank(v)`. Case 1 (`|A_hit| >= 2w + 1`) gives `I' ⊆ S'` of length `2^{j_2 - 1}` (`j_2 - 1 >= k - K + 1`) with `>= (1/4)m` free positions in `B_{u_{j_2}} ∩ M_{a, u_{j_2}}`, forcing a non-closed `Match` drop under (H1) or `(I', L)` under (H1) with `k' >= d - K` under (H2). Case 2 (`|A_miss| >= 2w + 4`) gives `>= 2dw + 1` free positions per `j ∈ A_miss` in `S_L`; Subcase 2a (`<= 2` per `μ`) forces `>= w + 2` (H1) or `>= w + 1` (H2) non-closed `Match` nodes; Subcase 2b (`>= 3` at one `μ`) forces `S_2 ≠ S_1` of `child(μ)` to contain `I'` of length `2^{j_2 - 1}`, giving `(I', child(μ))` with rank drop under (H1) or `rank(child(μ)) <= rank(v_0) <= w` (even when `μ = z*`) under (H2). Airtight.
  - Step 3 (`Q(r)` induction on `r = 0..w` + final (H2) contradiction at `d = (w + 2)K`): airtight.

## 4. Independent Clean-Room & Finder Verification

- **Clean-room script** (`scratch/check_barany12.py`, zero-float, written before reading `verify.py`):
  - Command: `.venv/bin/python -B -W error -u .../scratch/check_barany12.py` -> exit `0`, `CLEAN_ROOM_BARANY12_ALL_OK`.
  - Verified: (D1)–(D4) exhaustively for `d = 1..6`, including exact Gap-Lemma subtraction-cost checks for Step 1.2 (`<= 2d - 1`) and Step 1.4 (`<= 2d`); Theorem 2 parameter inequalities for `w = 1..40`; exhaustive Round-Packing Lemma on `W_2(8), W_3(8), W_4(5)` and Gap Lemma (1)–(3) incl. closed sets `V_cl`; exact `Base`/`Union`/`Join`/`Match` derivation evaluator on `W_1(1)`, `W_1(2)` (rank `0`), and `W_2(2), W_3(2)`; exact small braid-width checks and Theorem 1 Case A/B minimal-dyadic checks on `W_3(1)`.
- **Finder `verify.py`** (552 lines, read in full):
  - AST audit: `IMPORTS: ['ast', 'itertools.combinations', 'os', 'random']`, `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: [28, 146, 147, 164, 211, 214, 217, 256, 381]` (all exact integer `//`).
  - Execution: `.venv/bin/python -B -W error -u targets/barany-fsttcs2012.99-match-braid-width/verify.py` -> exit `0`:
    `DYADIC_PROPS_OK d=1..6 d1=522 d3=93 d4=35`, `PARAM_INEQUALITIES_OK w=1..50`, `WORD_AND_PACKING_OK rp_checks=1554 gap_checks=973`, `EXPLICIT_DERIVATIONS_OK results=[(1, 2, 0, 2), (2, 2, 1, 2), (3, 2, 2, 2)]`, `BRAID_CHECK_OK w11=1 w12=2 w21=2 case_ab_k15=OK`, `AST_CLEAN_OK`, `ALL_CHECKS_PASSED`.

## 5. Non-Blocking Nits

1. `COUNTEREXAMPLE.md` §4 Step 1.2 wording: *"Applying Gap Lemma (3) repeatedly along a shortest path of length at most $2d - 1$ from $v$ (at most $2d$ edges total from $u$), ... $(4dw - 1) - (2d - 1)w = 2dw + w - 1 \ge 1$ position of $B_p \cap M_{p, q}$"* compresses the switch to $M_{p, q}$ at $p$ via Gap Lemma (1) when $q$ is not the predecessor of $p$ on the path from $u$. The count $\le 2d - 1$ still holds identically because $\operatorname{diam}(D_d) \le 2d$ forces $\operatorname{dist}(u, p) \le 2d - 1$ whenever $q$ is not $p$'s predecessor (and $0$ switch cost when $\operatorname{dist}(u, p) = 2d$; verified exhaustively for $d = 1..6$). Same for Step 1.4, where total subtractions remain $\le 2d$ (verified exhaustively for $d = 1..6$).
2. `COUNTEREXAMPLE.md` §6 bullets 3, 4, 6 cite `m = 1..12`, `W_2(10), W_3(10), W_4(6)`, and `braid width ≤ 4`, whereas `verify.py` tests `(d, m) in [(1, 1), (2, 10), (3, 8), (4, 5)]` and reports exact braid widths `w11=1, w12=2, w21=2`.
3. `verify.py`'s `gap_checks` exercises Gap Lemma (1)–(2) (closed-set (3) was additionally checked in `scratch/check_barany12.py`).

## 6. Gate 2 / Gate 3 Residuals

- Pending Gate 2 (`watch-3`, `#1779`). Not Lean 4 formalized; not externally peer reviewed. The separate §8 conjecture (whether XPath is undecidable on unbounded match-width classes) remains open.
