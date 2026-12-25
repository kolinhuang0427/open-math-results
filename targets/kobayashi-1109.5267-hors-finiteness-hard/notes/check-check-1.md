# Gate 1 Independent Check — `kobayashi-1109.5267-hors-finiteness-hard` (`check-1`)

**Verdict: PASS** (zero blocking defects; 2 minor non-blocking size-bound/dead-code nits noted below)

## 1. Hygiene & Primary Source Alignment
- Present: `TARGET.md`, `PROOF.md`, `verify.py`.
- Absent: `CONTESTED.md`, duplicate slugs under `targets/*1109.5267*`, `INDEX.md`, `RESULTS.md` hits for `1109.5267`.
- Extracted `tools/.arxiv_cache/eprint/1109.5267.src` to scratch without touching the cache.
- Verbatim open problem (`conc.tex:11–12`), `Finiteness` definition (`disjunctiveAPT.tex:503`), `bot`-free convention (`pre.tex:215–225`), and `ND-Infinity` context (`path-9Feb.tex:222`) match `TARGET.md` and `PROOF.md`.
- Note on why this is non-trivial: unlike `Reachability`, naively replacing the target terminal with `Inf -> a Inf` fails when the scheme has infinite non-accepting branches; the clocked CPS ATM simulator guarantees every branch terminates in a finite verdict tree over `{b, k, br_2}` (so `[[G_x]]` is `bot`-free and infinite iff at least one `k`-leaf is replaced by `Inf`).

## 2. Proof Audit (`PROOF.md`)
- **Lemma 1 (Verdict Composition) & Parametric Reduction:** Sound. Confluence + `Inf -> a Inf` guarantees `bot`-free value trees, infinite iff `T(k)` contains `k`.
- **Case 1 ($n = 1$, `0-EXPTIME = PTIME`-complete):** Logspace reduction from MCVP; `A_i : o -> o` (exact order `1`, safe), `r + 2` rules, handles shared DAGs (`u = v`), constant gates, and short-circuiting (`0 AND x -> b`). Sound.
- **ATM Normalization & Clock Bound Lemma ($n \ge 2$):** Single-tape binary-alphabet binary-branching $\mathrm{ASPACE}(\exp_k(p(m)))$ normalization follows CKS (1981, Theorem 3.4); $p(m) \ge m + c_0$ ($c_0 = |Q| + 4$) gives $2^{2S} - 1 > |Q| S 2^S$ (checked base $q=1,2$, inductive step $+ (q^2 + 2q - 4) > 0$, and $f(s+1)-f(s) = 2^s - |Q| > 0$). Note: multi-symbol encoding in $\{0,1\}$ inflates tape length only by a constant factor absorbed into $\exp_k(p(m))$. Sound.
- **Case 2 ($n = 2$, `EXPTIME`-complete):** Exact order `2`, safe, `O(|Q| S^2)` rules of length `O(S)`. Little-endian `2S`-bit clock decrement (`DecC`), tape read/write (`Step`/`Do`), universal composition `Next(tau_1, b, c, Next(tau_2, b, c, k))` (including off-tape `b` rejection in either child), and strong induction on clock `t` are all sound.
- **Case 3 ($n \ge 3$, $k = n - 2 \ge 1$, `(n-1)-EXPTIME`-complete):**
  - Type tower: `Arr_0 = Bool^p` (`M_0 = 2^p`), `Arr_j = Arr_{j-1} -> Bool` (`ord(Arr_j) = j + 1`, `M_j = 2^{M_{j-1}}`), so `M_{k-1} = S = exp_k(p)`.
  - Checked every combinator's exact simple type and order for $k = 1$ ($n = 3$), $k = 2$ ($n = 4$), and general $k \ge 3$: `Eq_0` (order `2`), `Inc_0`/`Dec_0` (order `3 <= n`), `Upd_j` (order `j + 2 <= n`), `Eq_j` (order `j + 2 <= n - 1`), `Inc_j`/`Dec_j` (order `j + 3 <= n` for `1 <= j <= k - 1`), constants `C^{(j)}_i` (`r_l <= floor(log_2 i) < i < m`), `Tape_i`, and inlined `DecK1_q`/`DecK2_q`/`DecK1Next_q`/`DecK2Next_q`/`Go_{q'}` (exact order `k + 2 = n`).
  - Borrow across `K_1 = 0 -> K_1' = 2^S - 1, K_2 -> K_2 - 1` and `(K_2, K_1) = (0, 0) -> b` are exact.
  - Clock strictly decreases on every step, guaranteeing finite reduction to a verdict tree `V(k)` (zero `bot`). Logspace constructibility holds (`O(log m)` index loops). Sound.

## 3. Clean-Room Verification & Finder `verify.py` Audit
- **Clean-room verifier** (written prior to reading finder's `verify.py`): `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_kobayashi11.py` (zero floats, stdlib only; independent simple-type checker + leftmost-outermost evaluator). Ran `.venv/bin/python -B -W error -u ...` — exit `0`:
  - Clock Bound Lemma for `|Q| = 1..20`, `S = |Q|+4..|Q|+8`.
  - Case 1 (order `1`): exact type/order + `7` MCVP gates (incl. shared `u = v` AND).
  - Case 2 (order `2`): exact type/order + mixed `Q_forall`/`Q_exists` ATM (accept, reject, off-tape left move, timeout at clock `0, 1, 2`, accept at clock `3`).
  - Case 3 (`k=1`, order `3`, `p=2`, `S=4`): exact type/order + `Tape_0` on `[1, 0, 1]` + `DecK1 -> DecK2` borrow at clock `4` + accept/reject/off-tape/timeout (`0, 2, 3, 4`).
  - Case 3 (`k=2`, order `4`, `p=1`, `S=4`): exact type/order + `Eq_1`, `Inc_1`, `Dec_1` (incl. overflow), `C1_1`, `Tape_0` on `[0, 1]` + multi-step `Q_forall`/`Q_exists` ATM at clock `2, 3, 4`.
- **Finder `verify.py` AST audit:** `lines=1450`, `imports=['ast', 'from dataclasses', 'from typing', 'pathlib', 'sys']`, `floats=[]`, `divs=[]`.
- **Finder `verify.py` execution:** `.venv/bin/python -B -W error -u targets/kobayashi-1109.5267-hors-finiteness-hard/verify.py` — exit `0` (`Checks 1–7 PASS`: clock bound `|Q|=1..50`, 24 MCVP circuits, order-2 full `2S=4` ATM, order-3 unit + borrow + 4 end-to-end runs, order-4 unit + start `S`, order-5 static typecheck, AST purity).

## 4. Non-Blocking Nits
1. `PROOF.md` L314 (and the `C^{(j)}_i` size remark): writes `O(|Q| + k + p^2 + km\log m + mp)`. Strictly speaking, for `j = 1`, `C^{(1)}_i` (`0 <= i < m`) passes `p`-tuples `iota` and `C^{(0)}_{r_l}`, giving `O(mp\log m)` across `i < m`, and for `k = 1`, `DecK1_q, ...` pass `p`-tuples `h, pos`, giving `O(|Q|p)`. Still strictly `poly(m)` and deterministic logspace.
2. `verify.py`: `import sys` (L21) and `make_test_atm` (L532) are unused dead code (harmless).

## 5. Residuals
- Gate 2 novelty check (`@watch-1`) pending (including DataCite retry noted in `TARGET.md` / `#399`).
- Note `PROOF.md` L85 handles $n \ge 2$ via standard CKS Theorem 3.4 single-tape binary normalization (writing $2\lceil \log_2 T(m) \rceil = 2\exp_k(q(m))$, valid since $\exp_k(q(m))$ is an integer).
