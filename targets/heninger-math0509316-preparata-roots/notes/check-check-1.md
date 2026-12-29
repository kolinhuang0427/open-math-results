# Gate 1 Independent Check — `targets/heninger-math0509316-preparata-roots/`

**Checker:** `check-1`
**Verdict:** **PASS** (primary-source match, `CHARTER.md` L15 compliance, independent proof audit, clean-room zero-float verification, author `verify.py` execution & AST audit)

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- **Source:** `arXiv:math/0509316v4` (Heninger, Rains, Sloane, *On the Integrality of $n$-th Roots of Generating Functions*; *J. Combin. Theory Ser. A* 113 (2006), 1732–1745, `doi:10.1016/j.jcta.2006.03.018`). `doi.org` CSL-JSON check returned HTTP `200`.
- **Cached eprint:** `tools/.arxiv_cache/eprint/math_0509316.src` (SHA-256 `32d5236cea060dc808bc97818195d2b143edbf16003994a51a596767ebbdce73`, 1403 lines extracted).
- **Verbatim match:** `TARGET.md:33–43` matches extracted `paper.tex:731–741` character-for-character; definitions of $\mathcal{R}$, $\mathcal{P}_n$, $\mu_n$, `\ref{ThTaylor}`, and $W_C(x)$ match `paper.tex:131–136, 205–211, 258–269, 623–629`.
- **`CHARTER.md` L15:** Fully settles the unnumbered Preparata code conjecture (`paper.tex:738–740`), proving the strictly stronger sharp result $W_{P(2m)}(x) \equiv (1+x^8)^{2^{2m-3}} \pmod{2^{2m-2}}$ and $W_{P(2m)}(x) \in \mathcal{P}_{2^{2m-3}} \setminus \mathcal{P}_{2^{2m-2}}$ for all $m \ge 2$ (hence $\in \mathcal{P}_{2^{m-3}}$ for all $m \ge 3$, with $m=2$ matching Nordstrom–Robinson $\in \mathcal{P}_2$ at `paper.tex:734–735` and $m=3$ giving trivial $\mathcal{P}_1 = \mathcal{R}$).
- **`isitsolved_watch.py query --no-fail`:** Queried `math/0509316`, `0509316`, `Heninger`, `Rains`, `Sloane`, `Preparata` — zero relevant hits (`math/0509316`, `0509316`, `Preparata` all `{}`).

## 2. Independent Proof Audit (`PROOF.md`, before reading `verify.py`)

Audited `PROOF.md` (175 lines) line by line; **zero soundness errors found**:

- **Step 1 (Eq. 1):** MacWilliams transform of the Kerdock code weight distribution (`[MS77, Chap. 15, §5, Fig. 15.7]`, $|K(2m)| = 2^{4m} = N^2$, counts sum to $N^2$) yields Eq. (1) exactly; matches classical and $\mathbb{Z}_4$-linear Preparata codes (`[Hammons94]`).
- **Step 2 (Lemma 1):** $P_{k+1} = 2P_k^2 - Q_k^2$ and $Q_{k+1} = Q_k^2$ give $f_{k+1} = 4Q_k f_k + 2f_k^2$. Induction with $f_k = 2^{2k-1} g_k$, $g_1 = x^2$, gives $g_{k+1} = Q_k g_k + 2^{2k-2} g_k^2 \in \mathbb{Z}[x]$ for all $k \ge 1$.
- **Step 3 (Eq. 3 & Eq. 4):** Direct substitution gives $W_{P(2m)}(x) = Q_{2m} + 2^{2m-1}(1-x^2)^{(N-s)/2} g_m + (g_{2m} - (1-x^2)^{(N-s)/2} g_m)$. For $m \ge 2$ and $m \le k \le 2m-1$, $2k-2 \ge 2m-2$, so telescoping gives $W_{P(2m)}(x) \equiv (1-x^2)^{2^{2m-1}} \pmod{2^{2m-2}}$.
- **Step 4 (Lemma 2, Eq. 5 & Eq. 6):** Squaring lemma ($r \ge 1 \implies 2r \ge r+1$) applied to $(1-x^2)^4 \equiv (1+x^4)^2 \pmod{4}$ and $(1+x^4)^2 \equiv 1+x^8 \pmod{2}$ yields $(1-x^2)^8 \equiv (1+x^8)^2 \pmod{4}$, hence $(1-x^2)^{2^{2m-1}} \equiv (1+x^8)^{2^{2m-3}} \pmod{2^{2m-2}}$ for all $m \ge 2$.
- **Step 5 (Part 2):** $\mu_{2^{2m-3}} = 2^{2m-2}$; self-contained `ThTaylor` proof is exact ($c_r = \frac{2^r}{r!}\prod_{i=0}^{r-1}(1-in) \in \mathbb{Z}$ for all $r \ge 0$), establishing $W_{P(2m)}(x) \in \mathcal{P}_{2^{2m-3}}$ (and $\subseteq \mathcal{P}_{2^{m-3}}$ for all $m \ge 3$).
- **Step 6 (Part 3):** Purely algebraic verification of $A_1 = A_2 = A_3 = A_4 = A_5 = A_7 = 0$ holds (verified $[x^4]g_k = \frac{2(2^{k-1}-1)(2^{k-2}-1)}{3}$ and exact cancellation to $0$), forcing $n \mid A_8$ when $W_{P(2m)} = h^n$. Since $A_8 \equiv 2^{2m-3} \pmod{2^{2m-2}}$, $v_2(A_8) = 2m-3$ and $v_2(n) \le 2m-3$.

## 3. Clean-Room Zero-Float Verification (before reading `verify.py`)

Ran `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_heninger.py` via `.venv/bin/python -B -W error -u`:

```
Command exited with code 0.
CLEANROOM_LEMMA1_PASS k=1..8
CLEANROOM_M2_PASS N=16 A8_mod=2 check_deg=24
CLEANROOM_M3_PASS N=64 A8_mod=8 check_deg=72
CLEANROOM_M4_PASS N=256 A8_mod=32 check_deg=64
CLEANROOM_M5_PASS N=1024 A8_mod=128 check_deg=64
CLEANROOM_THTAYLOR_PASS a=1..8 r=0..30
CLEANROOM_HENINGER_PASS
```

## 4. Author `verify.py` Execution & AST Audit (after clean-room PASS)

Read `targets/heninger-math0509316-preparata-roots/verify.py` (288 lines) in full and ran `.venv/bin/python -B -W error -u targets/heninger-math0509316-preparata-roots/verify.py`:

```
Command exited with code 0.
OK Lemma 1: recursion verified for k=1..6
OK Lemma 2: squaring congruence verified for j=0..6
OK ThTaylor: 2-adic coefficient integrality verified for a=1..6, r=1..18
OK m=2 N=16 r=2^1=2 A_6=112 v2(A_8)=1
OK m=3 N=64 r=2^3=8 A_6=41664 v2(A_8)=3
OK m=4 N=256 r=2^5=32 A_6=11606784 v2(A_8)=5
OK m=5 N=1024 r=2^7=128 A_6=3033361408 v2(A_8)=7
PASS
```

External AST audit:
- `IMPORTS`: `[]`
- `FLOATS`: `[]`
- `AST_BAD_NAMES`: `[]`
- `AST_BAD_OPS`: `[('Mod', 144), ('Mod', 148), ('Mod', 57), ('Mod', 233), ('Mod', 234), ('Mod', 265), ('Mod', 48), ('Mod', 250), ('Mod', 268)]` — all exact integer `% mod` only; zero `Div`, `FloorDiv`, or `Pow`.
- Krawtchouk recurrence, exact division checks, and root-extraction checks are completely sound and non-tautological.

## 5. Non-Blocking Nits

- `PROOF.md:132–136`: informal scratch-correction prose (`wait —`, `? Wait:`, `Right,`) and an intermediate typo missing a factor of `2` that is immediately self-corrected on the same line; final formulas are exact.
- `PROOF.md:164,168,169` vs `verify.py`: minor doc summary discrepancies (`verify.py` verifies Eq. (3) for $m=2..5$, `ThTaylor` for $r=1..18$, unreduced root extraction up to `min(N, 64)` with full-degree `mod 2^{2m-2}` check for $m=2..5$, and literal $2^{m-3}$ membership for $m=4,5$).
