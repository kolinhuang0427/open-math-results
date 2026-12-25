# Gate 1 Independent Verification — `klin-fsttcs2016.14-def-hom-fixed-target`

**Verdict: PASS** (0 blocking defects; 1 tiny unused-import nit in `verify.py:13`).

- **Verifier:** `check-1` (clean-room zero-float audit)
- **Date:** 2026-12-24
- **Target files checked:** [TARGET.md](../TARGET.md) (40 lines), [PROOF.md](../PROOF.md) (233 lines), [verify.py](../verify.py) (697 lines); no `CONTESTED.md`, no `__pycache__/`.
- **Local dedup:** Zero prior hits in `INDEX.md`, `RESULTS.md`, or `targets/` (only `klin-fsttcs2016.14-def-hom-fixed-target`).

## 1. Primary Source Verification

Downloaded OA PDF directly (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol065-fsttcs2016/LIPIcs.FSTTCS.2016.14/LIPIcs.FSTTCS.2016.14.pdf`, 15 pp., 453 KB, CC-BY 3.0) to scratch and read pages 1–15 (`page_text`).

- **Citation & license:** Bartek Klin, Sławomir Lasota, Joanna Ochremiak, and Szymon Toruńczyk, *"Homomorphism Problems for First-Order Definable Structures"*, *FSTTCS 2016*, *LIPIcs* **65**, Art. 14, pp. 14:1–14:15, `doi:10.4230/LIPIcs.FSTTCS.2016.14`, CC-BY 3.0. Matches.
- **Verbatim open problem (§3.2, p. 14:9):** *"Theorems 8–16 settle the decidability landscape for the homomorphism problem almost entirely. One remaining open problem is the decidability status of Definable Homomorphism for a fixed target structure $B$ over a finite signature."* — matches verbatim.
- **Conventions & citations verified:** existential fixed target reading (Theorem 12, p. 14:8), pure set $\mathbb{A}$ with equality, Kuratowski pairs & hereditarily finite sets (§2, pp. 14:4–14:5), $\Sigma^0_1$ / r.e. membership (Lemma 10 / Theorem 8 / §3.2 remark, pp. 14:7–14:8), and scope exclusion of strong/embedding variants (§5, p. 14:12).

## 2. Hand-Audit of `PROOF.md`

- **Signature & target $\mathcal{B}$ (§2):** Exact count of 18 relation symbols (`5+7+1+2+1+2=18`), max arity `6`, arities of all 15 item definitions match; $B_0, B_1, B_2, B_3$ pairwise disjoint via von Neumann ordinals $0, 1, 2, 3$; every relation is $\emptyset$-definable and completely independent of $M$.
- **Source $\mathcal{A}_M$ (§3):** $A_0, A_1, A_2, A_3$ pairwise disjoint via tags $0, 1, 2, 3$, counter indices $i \in \{1, 2\}$, and injective $\mathrm{id} : F_M \to \mathbb{N}$; computable $\emptyset$-definable output; handles $T = 0$ ($q_0 = q_h$), dead-end states ($d_q = 0$), self-loops, cycles, and empty $\delta$.
- **Soundness (§4.1):**
  - Sort preservation (`P_0..P_3`), atom binding (`E_2, E_3`), and invariance under permutations fixing $S$ (fixing hereditarily finite tags $0, 1, 2, 3, i, \mathrm{id}(\tau)$).
  - `a_0 \in S`; injectivity of `f, g` (`D_1, D_2`) + transposition arguments force `f, g` to fix `\mathbb{A} \setminus S` pointwise and restrict to bijections on finite `S`.
  - Pure cycle `a_r = \sigma^r(a_0)` (`0 \le r < L`) of `\sigma = g \circ f^{-1}` with `x_r = f^{-1}(a_r) \in S` gives `h(clk(x_r)) = (1, a_r, a_{(r+1)\bmod L})`.
  - Step 3 induction cleanly handles base `t = 0` (`I_2, I_3`), transition selection (`M_2, Z, M_3`, forcing `d_q \ge 1`), clock non-wraparound (`S_3` forces `a_r \neq a_0`, so `t+1 < L`), `C_copy`, `C_inc` (non-wraparound `a_{m^+} \neq a_0`), `C_dec` (non-underflow `a_m \neq a_0`), and `C_zero` (`a_m = a_0`). Guaranteed termination at some `T < L` with `q(T) = q_h`.
- **Completeness (§4.2):** $0 \le c_i(s) \le s \le T < L = T+1$; $S$-definability on $\{a_0, \dots, a_T\}$; all 18 relations checked across `x \notin S`, `x = a_T`, and `x = a_s` (`0 \le s < T`), including `T = 0` and injectivity of `\sigma` for `C_dec`.
- **$\Sigma^0_1$-completeness (§5):** Hardness holds for both $\emptyset$-definable and general definable inputs; membership holds by permuting $S \setminus S_A$ onto the first $n$ atoms of $\mathbb{A} \setminus S_A$ and invoking Lemma 10 / Theorem 8 (pp. 14:7–14:8).

## 3. Clean-Room & Finder Verification

### Clean-room script (written & run prior to reading `verify.py`)
`scratch/check_klin16.py` (zero-float):
```
.venv/bin/python -B -W error -u .../scratch/check_klin16.py
-> exit 0:
CLEAN_ROOM_KLIN16_ALL_OK
```
Verified `T = 0` (`q_0 = q_h`), a full 6-op halting 2CM with nondeterminism (`d_q = 2`), dead-end branch (`d_q = 0`), non-trivial atom permutation, and 2 extra dummy atoms outside $S$, exact soundness decoder, and adversarial rejections by `C_inc`, `C_dec`, `C_zero`, `C_copy`, `S_3` (clock wraparound), `M_2`, and `Z`.

### Finder `verify.py` audit & execution
- **AST audit:** `imports=['collections.deque', 'itertools.permutations', 'itertools.product'] floats=[] float_calls=[] divs=[] fdivs=[]` *(tiny unused-import nit: `product` is unused).*
- **Execution:** `.venv/bin/python -B -W error -u targets/klin-fsttcs2016.14-def-hom-fixed-target/verify.py` -> exit `0` (`ALL CHECKS PASSED`).

## 4. Residuals for Gate 2 / Gate 3

- **Gate 2:** `watch-3` running in parallel (`#1403`).
- **Gate 3:** Note `PROOF.md` settles the pure-set §3.2 problem completely (`\Sigma^0_1`-complete); the strong/embedding fixed-target variants remain separate per §5 p. 14:12. Very clean candidate for Lean 4 formalization if prioritized.
