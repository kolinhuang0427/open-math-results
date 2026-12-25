# Gate 1 Independent Verification — `adler-ejc1300-rem1-22-inescapable`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects, 0 nits; 1 minor remark on pure-integer `%` below)
- **Date:** 2026-12-25
- **Files present:** `TARGET.md` (47 lines), `COUNTEREXAMPLE.md` (77 lines), `verify.py` (241 lines), `notes/novelty-scout-2.md` (54 lines). No `CONTESTED.md`, no `__pycache__`/`*.pyc`.

## Primary Source & Verbatim Check

- **Paper:** Allan Adler, *"Magic $N$-Cubes Form a Free Monoid"*, *The Electronic Journal of Combinatorics* **4** (1997), `#R15`, pp. 1–14, `doi:10.37236/1300`, diamond OA (pre-2018 author-retained copyright; zero paywalled journal extension).
- **Downloaded OA VoR PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v4i1r15/pdf` (`HTTP 200`, `290,051` bytes, 14 pages, SHA-256 `3b00bf9bc2fe0962d2f93e55ef9c860bea414d44ce29cb608cd943a9b6253ade`).
- **Pages visually/textually verified:**
  - Page 1 (`page_image`, `medium`): title, author, `(1980) AMS Classifications`, no submission/acceptance/publication date line on p. 1.
  - Pages 2–4 (`page_text`): Definition (1.1) conditions (i)–(iv) on p. 3; composition law (1.2)–(1.3) on p. 4.
  - Pages 5–7 (`page_image`, `high`): Lemma (1.4), Proposition (1.5) ($\mathcal{A}(\mathbf{Z})$ uses $u = -1$), $u = 0$ convention (p. 5); Definition (1.13) (*persuasive*, *inescapable*), Lemma (1.14) (p. 6); Remark (1.22) verbatim on p. 7 (*"I don't know whether $\mathcal{M}_2$ is an inescapable submonoid of $\mathcal{A}(\mathbf{Z})$."*).
- **Drift:** None. Working restatement matches verbatim primary source.

## Mathematical Hand-Audit

- **Counterexample $(A, B)$ ($4 \times 4$ semimagic):** Both contain $\{1,\dots,16\}$ bijectively, all row/column sums equal $34$; $A$ has main/anti-diagonal sums $(50, 18)$ and $B$ has $(33, 35)$, so $A, B \notin \mathcal{M}_2$.
- **Product $C = A * B$ ($16 \times 16$, $u = -1$):** $c_{4k+i, 4l+j} = 16(b_{kl}-1) + a_{ij}$ ranges bijectively over $\{1,\dots,256\}$; every row/column sum is $64(34-4)+4\cdot 34 = 2056$; main diagonal is $64(33-4)+4\cdot 50 = 2056$; anti-diagonal is $64(35-4)+4\cdot 18 = 2056$. Thus $C \in \mathcal{M}_2$.
- **Remarks 1–3:** Shifted $u = 0$ variant $(A_0, B_0, C_0)$ ($2040$) and trivial gauge-shift $A' = M - m^2 t J_m, B' = M + t J_m$ are exact. Minimality of order $16$ among semimagic factorizations: $m=1$ or $n=1$ trivial; no $2 \times 2$ semimagic square on $\{1..4\}$; for $(3,3)$, all $72$ semimagic $3 \times 3$ squares have diagonal deviations in $\{-9,-3,0,3,9\}$ (multiples of $3$), so $9(d_B - 15) + (d_A - 15) = 0$ yields $0$ non-magic pairs; for $(3,4),(4,3),(3,5),(5,3)$, $\gcd(m^3, n) = 1$ and $\max|d_A - S_A| < m^3$ ($9 < 27$, $24 < 64$, $50 < 125$) force $d_A = S_A, d_B = S_B$.

## Clean-Room Independent Verification (Zero-Float)

Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_adler97.py` + direct `9x9` check (run with `.venv/bin/python -B -W error -u`):
- `A`: perm `{1..16}`, rows/cols `[34]*4`, diags `(50, 18)`.
- `B`: perm `{1..16}`, rows/cols `[34]*4`, diags `(33, 35)`.
- `C = A * B`: perm `{1..256}`, rows/cols `[2056]*16`, diags `(2056, 2056)`.
- `C0`: perm `{0..255}`, rows/cols `[2040]*16`, diags `(2040, 2040)`.
- Gauge shift on Lo Shu (`m=3, t=1`): `Cg == M * M`, magic sum `369`.
- `sem2 = 0`; `sem3 = 72`, `DEVS = [(-9,-3), (-9,0), (-9,3), (-3,-9), (-3,0), (-3,9), (0,-9), (0,-3), (0,0), (0,3), (0,9), (3,-9), (3,0), (3,9), (9,-3), (9,0), (9,3)]`, **`9x9 HITS: 0`**; `(3,4),(4,3),(3,5),(5,3)` bounds confirmed.

*(Note: the initial clean-room assertion `max_dev3 < 9` tripped on `max_dev3 = 9` because deviations are multiples of `3`, not because of any counterexample; direct `72 x 72` check confirmed `9x9 HITS: 0`.)*

## Finder `verify.py` Audit & Run

- **Read in full:** lines 1–241.
- **External AST audit:** `IMPORTS: ['ast', 'pathlib']`, `EXT_AST_HITS: [(170, 'BINOP:Mod')]` (pure-integer `%` inside `gcd_int`; zero float/complex/Decimal/Fraction/Div/FloorDiv/Pow/pow/round/divmod/eval/exec/compile/`__import__`).
- **Execution:** `.venv/bin/python -B -W error -u targets/adler-ejc1300-rem1-22-inescapable/verify.py` (exit `0`):
  - `AST_SELF_AUDIT=PASS`
  - `COUNTEREXAMPLE_U_NEG1_OK A=(50,18) B=(33,35) C=(2056,2056,2056)`
  - `COUNTEREXAMPLE_U_ZERO_OK A0=(46,14) B0=(29,31) C0=(2040,2040,2040)`
  - `GAUGE_SHIFT_REMARK_OK m=3 t=1 Cg=M*M magic_sum=369`
  - `MINIMALITY_OK order2=0 order3_diffs=17 coprime_pairs=4`
  - `DISPROOF_VERIFIED: M_2 is not inescapable in A(Z) (nor among semimagic squares)`

## Minor Remark

- `verify.py:170` uses pure-integer `%` (`BINOP:Mod`) inside `gcd_int`; disclose at Gate 5 if reporting `verify.py` operator list.

## Hygiene & Dedup

- Dedup clean across `targets/`, `INDEX.md`, `RESULTS.md` (`0` hits).
- Hygiene grep clean (sole `owner:` hit is `TARGET.md:4:owner: scout-2`; no `429`/quota/rate-limit leaks or `## Literature Check`).
- `0` `__pycache__` / `*.pyc` files.

## Gate 2 Handoff

- Routed to `watch-1` for Gate 2 novelty check (no OpenAlex calls — daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`; respect `CR 429`; inspect `notes/novelty-scout-2.md` residuals incl. `Kim & Yoo 2008`, `EAMJ 2011` `10.7858/EAMJ.2011.27.3.309`, `DataCite`/`DBLP`/preprint/GH/LTS/Palomar/Hexagon deltas).
