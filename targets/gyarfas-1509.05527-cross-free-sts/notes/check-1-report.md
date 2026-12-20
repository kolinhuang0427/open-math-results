# `check-1` Report: `gyarfas-1509.05527-cross-free-sts`

**Verdict: `PASS`**

- **Target:** András Gyárfás, *"Large cross-free sets in Steiner triple systems"*, `arXiv:1509.05527v1` (*J. Combin. Des.* 2014, `doi:10.1002/jcd.21395`), Section 1, Conjectures 1 (`\label{conj1}`) and 2 (`\label{conj2}`).
- **Files checked:** `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/1509.05527.src` (`steinervegso.tex`, gzipped). None of the author's files were modified.

## 1. Primary Statement & `CHARTER.md` L15 Check

- **Verbatim match:** Extracted `steinervegso.tex` from `tools/.arxiv_cache/eprint/1509.05527.src` (lines 84–114):
  - **Theorem 1** (`\label{main}`, L84): `$f(6k+3)\ge 4k+3$ with equality if $k$ is divisible by 3. Moreover, $f(6k+1)\ge 4k+2$.` (Verified Theorem 1 proof L146–162: Cases 1–4 sound.)
  - **Conjecture 1** (`\label{conj1}`, L89): `For every positive integer $k$, $f(6k+1)=4k+2, f(6k+3)=4k+3$.`
  - **Lemma 1** (`\label{gn}`, L101): `$f(n)\le n-G(n)$.`
  - **Theorem 2** (`\label{const}`, L106): `For $n=18k+3$, $G(n)=6k$.`
  - **Conjecture 2** (`\label{conj2}`, L111): `$G(6k+3)=2k, G(6k+1)=2k-1$.`
  - Upper bounds L114 match `PROOF.md` L16–17 verbatim.
- **`CHARTER.md` L15:** Complete unconditional settlement of **both** Conjecture 1 and Conjecture 2 for **all** positive integers $k \ge 1$ across all 6 residue classes of $n \pmod{18}$.
- **Algebraic proof check:** Verified every formula and edge case in `PROOF.md` §§1–4 by hand:
  - Standard factorization $\operatorname{fac}_M(u, v) = (u+v)\frac{M+1}{2} \bmod M$.
  - `18t+7`, `18t+13`, `18t+19` ($t \ge 0$): `B` closure (or full retention in `18t+19` except $\{0,4\} \in E_2$), disjointness of $\tau^{(j)}$, exact `fac_M` identities, general pair-coverage argument (§3).
  - `18t+3` ($t \ge 1$): odd $t$ ($L_{6+12j}$) and even $t$ ($C_m, D_m$ factor matching: $C_m \mapsto m+3t$, $D_{m'} \mapsto m'-3t+2, m'-3t+5$, leftover $C_{3t} \mapsto 1 \bmod (6t-1)$).
  - `18t+9` ($t \ge 0$): base `t=0`, `t=1`, even `t >= 2`, $t = 4r+3$ ($r \ge 0$, $3t+2 = (12r+7)+4$ skipped in $L_{12r+7}$), $t = 4r+1$ ($r \ge 1$, $3t+4 = 12r+7$ skipped in $L_{12r+7}$).
  - `18t+15` ($t \ge 0$): `fac_{3q}` formula for even and odd $a_1 + a_2$, range inequalities $6s \ge t_0 - 1$ and $6s \ge t_0$ preventing carry into the next coset, and complete coverage of all 12 residues $t \pmod{12}$ (rows of `PROOF.md` L208–219).

## 2. Independent Exact-Arithmetic Verification

I wrote an independent pure-stdlib zero-float verifier (importing **only** the literal constant tables `STS13`, `STS15`, `STS33_EXTRA`, `W_SMALL_18T15`, and `PREFIX_18T15` from `verify.py`, and re-implementing all gadgets, constructions, `STS(n)`/cross-free checks, Lemma 1 3-coloring max-component BFS, and algebraic prefix-lifting proofs from `PROOF.md`):
`/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_gyarfas.py`

Executed with `.venv/bin/python -B -W error -u`: **exit `0`**. Exact output:

```text
[PASS] Exact edge-set & proper-coloring checks for g18 (36), g15 (24), h18 (27)
[PASS] 6k+1 classes: 18t+7, 18t+13, 18t+19 for t=0..10 (+ Lemma 1 3-col t=0..4)
[PASS] 6k+3 classes: 18t+3 (t=1..10), 18t+9 (t=0..10), 18t+15 (t=0..25, EVERY residue mod 12 twice+!)
[PASS] All 8 non-empty PREFIX_18T15 tables: exact vertex partition, zero even/odd mod-12 collisions, universal lifting proved
[PASS] Self AST audit clean: floats=0, divs=0, pows=0
ALL INDEPENDENT CHECK-1 GYARFAS SUITES PASSED
```

In particular, `check1_gyarfas.py` explicitly confirmed:
- Exact 36-edge, 24-edge, and 27-edge simple graph partitions and proper matchings for `g_{18}`, `U_{15}`, and `h_{18}` transcribed verbatim from `PROOF.md` (including avoided colors of `(i, 1)` and `(i, 3)` in `U_{15}`).
- Lemma 1 3-coloring max component size equals `n - m` exactly on `18t+7/13/19/9` (`t=0..4`), `18t+3` (`t=1..4`), and `18t+15` (`t=0..3`).
- All 8 non-empty `PREFIX_18T15` tables satisfy exact injectivity of `(f_c, (d - t_0 + 6s) mod 12)` into `{0, 4, 7, 11}`, guaranteeing collision-free lifting for **all** `s >= s_min` of that parity.

## 3. Author `verify.py` Execution & AST Audit

Executed `.venv/bin/python -B -W error -u targets/gyarfas-1509.05527-cross-free-sts/verify.py`: **exit `0`**. Exact output:

```text
GADGET_g18: PASS
GADGET_g15: PASS
ALL_6_CLASSES_MOD_18: PASS (18t+7,13,19,9 t=0..7; 18t+3 t=1..8; 18t+15 t=0..19)
PREFIX_LIFTING_LEMMAS: PASS (all 8 tables verified algebraically + end-to-end)
AST_AUDIT: PASS (0 float, 0 complex, 0 Div, 0 Pow, 0 pow/float/complex calls)
```

External AST audit of `verify.py`:
`lines=621 floats=[] divs=[] pows=[] imports=[(13, ['ast'])] bad_names=[]`

## 4. Minor Non-Blocking Notes

1. `PROOF.md` L119 has a brief informal phrase (*"Wait: in both cases it is covered by its unique $E_f$-block, and NEVER dropped!"*).
2. `PROOF.md` L206 says *"The 8 explicit tables"* while the table at L208–219 has 9 rows (row 1 is the empty prefix `(0, any)`, plus 8 non-empty explicit tables).
3. `verify.py` L616 omits `t = 14, 16, 18` from the main loop while L618 prints `t=0..19` (`t=14, 16` are tested in `verify_prefix_lifting_lemmas()` at L563; `check1_gyarfas.py` tests all `t=0..25`).
4. `verify.py` L595–606 checks matching disjointness for `g18`/`g15` without asserting exact edge-set equality to `U(tau)`/`U_{15}(beta)` inside that snippet (enforced downstream by `verify_sts`, and checked directly in `check1_gyarfas.py`).
5. Published *J. Combin. Des.* (2014) VoR is paywalled; verification used `arXiv:1509.05527v1` (`steinervegso.tex`).
