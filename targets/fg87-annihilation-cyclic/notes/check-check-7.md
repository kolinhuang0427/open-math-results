# Adversarial Verification Report (`check-7`) — `fg87-annihilation-cyclic`

- **Verdict:** **PASS**
- **Target:** `targets/fg87-annihilation-cyclic/` (`PROOF.md` + `verify.py`)
- **Timestamp (UTC):** `2026-12-14T17:37Z`
- **Checker:** `check-7`

## 1. Proof & Statement Review

- **Exact statement match:** `PROOF.md` §1 quotes `arXiv:cs/0106019v2` (`sanitized.tex` L726–744) verbatim covering all four open problems: cyclic `Annihilation`, cyclic `Hit`, cyclic `Remove`, and acyclic (DAG) `Remove`. All four theorems hold on simple, loopless, arc-disjoint ($E_1 \cap E_2 = \emptyset$) directed graphs with structurally zero reachable same-type collisions (so `ST=COLLIDE` and `ST=BLK` define identical game graphs).
- **§2 Upper bounds:** Configuration space bound $(r+1)^n$ and retrograde attractor labeling (`O(n^2 (r+1)^n) <= EXPTIME`) verified clean; DAG `Remove` potential $\Lambda(R, B) = \sum_{u \in R \cup B} (n + 1 - \tau(u)) \in [0, n^2]$ strictly drops on every move (including red/blue removal on collision), giving $O(n^3)$-space $\mathsf{PSPACE}$ membership.
- **Lemma 1 (`ATM -> WF-ABRM`) & Lemma 2 (all 5 formulations):** Well-formedness guard (i)–(iii) preserved under `read tree`, `write chain`, `d = 0` dead ends, `dualize`, `loop-on-reject`, and `dual(loop-on-reject)`. Independently checked on a non-power-of-2 alphabet (`|Gamma| = 3, k = 2`) with unused code `(1, 1) -> G_REJ` and `d = 0` dead-end `EXISTS`/`FORALL` transitions.
- **Theorem 1 (`Annihilation`, Lemmas 3–4, Prop. 5):** Structural invariant ($|R \cap C_i| \le 1$, $R \subseteq \bigcup_i C_i$, $|B| \le 1$), red parity endgame (`Lemma 3`), `WIN_BY_KILL` invariant $\mathcal{I}_{\mathrm{ann}}$ (`Lemma 4`), and all 4 plies of `FLIP01`/`FLIP10` plus `D(M)` dual non-losing strategies (`Prop. 5`) checked line-by-line with zero gaps.
- **Theorem 2 (`Hit`, Lemmas 6–7, Prop. 8):** Odd-$m$ 6-vertex cell with $\gamma_{\mathrm{red}} \in \{0, 1, 2\}$, blue DAG $\{g_0..g_3\}$, crucial red-hits-blue observation in `Lemma 6`, `I_hit` (`m - 1` even $\implies X = 2$) in `Lemma 7`, and all 4 plies of `FLIP01`/`FLIP10` in `Prop. 8` checked line-by-line with zero gaps.
- **Theorem 3 (`Remove`, Lemmas 9–10, Prop. 11):** Even-$m$ 6-vertex cell with `a_i, b_i` lacking arc to `g_3` ($\gamma_{\mathrm{blue}}(a_i, b_i) = 3$) and global checkers `chk_{a_i}, chk_{b_i}`. Specifically verified the red-suicide collision `z_j -> a_j` (blue stays at `a_j`, red at `z_j` deleted, `X: 3 -> 2`, punished by `a_j -> g_2`), blue-on-red removal `chk_{a_k} -> a_k` (`B = empty, X = 3 => Win`), `FLIP01` Ply 3 catching `o_i -> b_i` via `q -> chk_{b_i}`, and `I_rem` (`m - 1` odd $\implies X = 3$). Zero gaps.
- **Theorem 4 (DAG `Remove` from `TQBF`):** `q_br_i = BRANCH(i, q_flip_i, cur)` wraps `FLIP01` to satisfy well-formedness guard (ii); deleting `b_j, chk_{b_j}` yields a strict topological order on `E_1 U E_2` (`V_ctrl < chk_{a_j} < z_j < a_j < o_j, sp_j < sp2_j < g_3 < g_2 < g_1 < g_0`) and exact `TQBF` equivalence (including `o_j -> sp2_j` punishment in Ply 3).

## 2. Independent Pure-Integer Breaker (`notes/check-check-7.py`)

Written strictly from `PROOF.md` before viewing `verify.py`. Self-verified AST-clean (`0` floats, `0` complex, `0` `ast.Div`).

- **Command:** `.venv/bin/python -B -W error -u targets/fg87-annihilation-cyclic/notes/check-check-7.py` -> **exit `0` (`PASS`)**
- **Results (ALL checks enforce simple, loopless, `E_1 & E_2 == empty`, `st_attempts == 0`, AND full `ST=COLLIDE == ST=BLK` label-map equality across every reachable state):**
  - **Check 1 (Direct Lemmas 3, 4, 6, 7, 9, 10):** `132` direct `Lemma 9(2,3,4)` checks across all `36` cell-state pairs for `m=2` + `30` direct `WIN_BY_KILL` checks (`I_ann` `m=2,3`, `I_hit` `m=3`, `I_rem` `m=2,4`).
  - **Check 2 (Lemma 1 `|Gamma|=3, k=2` ATM):** `4/4` tapes (`0`, `1`, `_`, plus unused `(1, 1) -> G_REJ`) verified through `WF-ABRM` -> `ANN` & `REM` (incl. `d=0` dead ends and cycling).
  - **Check 3 (Theorem 1 `Annihilation`):** `60` random cyclic `WF-ABRM`s (`m=2,3`: `W=22, L=16, D=22`) + `36` Lemma 2 transforms (`dualize`, `loop-on-reject`, `dual(loop-on-reject)`) + `4` binary counters (`2-bit` `ACC/REJ/LOOP`, `3-bit` `ACC`).
  - **Check 4 (Theorem 2 `Hit`, odd-$m$):** `40` random cyclic `WF-ABRM`s (`m=2->3, 3`: `W=12, L=13, D=15`) + `30` Lemma 2 transforms + `3` binary counters (`ACC/REJ/LOOP`).
  - **Check 5 (Theorem 3 `Remove`, even-$m$):** `60` random cyclic `WF-ABRM`s (`m=2`: `W=19, L=13, D=28`) + `36` Lemma 2 transforms + `3` binary counters (`ACC/REJ/LOOP`) + `4` padded `m=3->4` (`FLIP01` & `FLIP10`, `ACC`/`REJ`).
  - **Check 6 (Theorem 4 DAG `Remove` from `TQBF`):** `50/50` instances (`N=31, P=19`, incl. `n_v=1` padded to `m=2`, tautology, contradiction, duplicate literals, unit clauses, and `40` random `n_v=1,2`) + strict Kahn DAG check on `n_v=3,4,5`.

## 3. Candidate `verify.py` Audit & Run

- **Command:** `.venv/bin/python -B -W error -u targets/fg87-annihilation-cyclic/verify.py` -> **exit `0` (`PASS`)**
  - Suite 1 (Lemma 1 cyclic `ATM`, 4 inputs, `['D', 'L']`): `PASS`
  - Suite 2 (Lemma 2 all-5 transforms, 36 checks): `PASS`
  - Suite 3 (Thm. 1 `Annihilation`, 65 random `W=24, L=20, D=21` + 2/3-bit counters): `PASS`
  - Suite 4 (Thm. 2 `Hit` odd-$m$, 25 random `W=7, L=4, D=14` + 2-bit counters): `PASS`
  - Suite 5 (Thm. 3 `Remove` even-$m$, 50 random `W=18, L=8, D=24` + 2-bit counters + `m=3->4`): `PASS`
  - Suite 6 (Thm. 4 DAG `Remove`, 40/40 `W=27, L=13`, strict Kahn DAG): `PASS`
- **AST purity:** `floats=0`, `complex=0`, `ast.Div=0`, imports=`['collections', 'random']`.
- **Minor non-blocking observation:** Suite 1 in `verify.py` checks `outcomes=['D', 'L']` (without a `W` input on the ATM itself); our independent `Check 2` additionally covered `W`, `L`, and `|Gamma|=3, k=2` unused encodings.
