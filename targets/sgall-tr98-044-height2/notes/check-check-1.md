# Gate 1 Independent Check — `sgall-tr98-044-height2` (`check-1`)

- **Checked UTC:** `2026-12-23T07:38Z` (approx.)
- **Checker:** `check-1` (Flash independent verifier)
- **Verdict:** **`FAIL`** (fails on statement error at $r = 2$, definition drift in `TARGET.md` vs `PROOF.md`, and unedited scratchpad prose — **even though the core mathematical proof of $f_{\mathrm{card}}(r, 2) \le \frac{3r-1}{2} 2^r$ for $r \ge 3$ is sound**).
- **Direct handoff:** **NOT handed off to `@watch-2`** (Gate 1 failed; also note `watch/TRIAGE_QUEUE.md` L276 already marks this target `L15-PARKED` as constant-factor partial progress $2 \to 3/2$ with Conj. 3.6 / Open Problem 1 still open).

## 1. File & Status Checks
- `targets/sgall-tr98-044-height2/TARGET.md`: exists (`status: candidate`, `owner: scout-1`).
- `targets/sgall-tr98-044-height2/PROOF.md`: exists.
- `targets/sgall-tr98-044-height2/verify.py`: exists.
- `targets/sgall-tr98-044-height2/CONTESTED.md`: **absent**.
- Gate 2 novelty note (`notes/novelty-gate2*.md`): **absent** (`notes/` directory did not exist prior to this check).

## 2. Primary-Source Verification & Residuals
- `https://eccc.weizmann.ac.il/report/1998/044/` returned a `33170`-byte anti-bot/challenge HTML page (`Weizmann Institute of Science`); stopped immediately without bypassing.
- No local PDF/copy exists in `tools/.arxiv_cache/` or elsewhere in the repo.
- Web search confirmed bibliographic metadata (J. Sgall, *Bounds on Pairs of Families with Restricted Intersections*, ECCC TR98-044, July 31, 1998; *Combinatorica* 19(4):555–566, 1999, `DOI:10.1007/s004939970007`), **but verbatim text of Theorem 3.3, Corollary 3.5, Definition 2.2, Conjecture 3.6, and Open Problem 1 could not be independently checked** (residual).

## 3. Exact Defects Found (Reason for FAIL)
1. **False theorem statement at $r = 2$ (both `TARGET.md` and `PROOF.md`):**
   - `TARGET.md` line 27 claims: `min(|A0|, |A1|) · |M(A0, A1)| ≤ (3/2) · 2^r (and ≤ 2^r for r ≤ 2)`.
   - `PROOF.md` line 49 claims: `For 0 ≤ r ≤ 2: min(|A0|, |A1|) · |M(A0, A1)| ≤ 2^r`.
   - **Refuted exhaustively** by clean-room script (`check_sgall.py`) and finder's own `verify.py`: at $r = 2$, $\mathcal{A}_0 = \{\{1\}, \{2\}\}$, $\mathcal{A}_1 = \{\emptyset, \{1\}\}$ (and symmetrically $\mathcal{A}_0 = \{\{2\}, \{1, 2\}\}$, $\mathcal{A}_1 = \{\emptyset, \{2\}\}$) yields $|\mathcal{M}| = 3$ and product $2 \cdot 3 = 6 = \frac{3}{2} \cdot 2^2 > 2^2 = 4$.
   - `PROOF.md` line 125 contradicts line 49 by switching mid-proof to proving $\le \frac{3}{2} \cdot 2^r$ for all $r \ge 0$; line 51 ("exact for every $r \ge 0$") is also imprecise for $r \in \{0, 1\}$ under the $\frac{3}{2} \cdot 2^r$ bound ($h(0) = 1 < 3/2$, $h(1) = 2 < 3$; exact for all $r \ge 2$).
2. **Quantifier / definition drift vs `TR98-044` Theorem 3.3:**
   - `TARGET.md` line 23 states *"Strict unconditional improvement on Theorem 3.3 and Corollary 3.5 for $s = 2$"*.
   - `PROOF.md` lines 10–31 explicitly restrict Theorem 1 to the **cardinality height function** $\|L\| = |L|$ ($f_{\mathrm{card}}(r, 2)$, covering Corollary 3.5 / $\{k, k+1\}$-intersecting pairs) and explicitly **do not** claim the bound for arbitrary height functions $\|\cdot\|$ in Definition 2.2 / Theorem 3.3 (noting $\|\{0, 1, 3, 5\}\| = 2$ and $\|\{0, 2\}\| = 1$).
3. **Unpolished scratchpad prose in `PROOF.md`:**
   - Lines 10–31 and lines 113–124 contain raw internal debugging commentary (`"OH! THANK GOD I CAUGHT THAT BEFORE POSTING!!"`, `"WAIT — GOOD CATCH!"`).
4. **Minor exposition slips (do not break the core proof):**
   - Lemma 2(2) (`PROOF.md` L68): the parenthetical `"partitioning F into maximal elements F_1 and remaining elements F_2, both are antichains"` only proves $2\binom{k}{\lfloor k/2 \rfloor}$ (too weak at $k = 2$); the symmetric chain decomposition (SCD) argument immediately following it **is** valid and gives $\binom{k}{\lfloor k/2 \rfloor} + \binom{k}{\lfloor k/2 \rfloor + 1} \le \frac{3}{4} 2^k$.
   - Theorem 1 base case (`PROOF.md` L191): `"256 unordered pairs"` should be `256` ordered pairs $(\mathcal{A}_0, \mathcal{A}_1)$ in $2^{[2]}$ (equivalently $2^8 = 256$ families $\mathcal{A} \subseteq 2^{[3]}$).
   - Sgall Lemma 3.1 2-line proof (`PROOF.md` L203): asserts `0 <= X, Y <= Z, XY <= Z => X + Y <= 1 + Z` without the 1-line justification (if $Z \le 1$, $X+Y \le 2Z \le 1+Z$; if $Z \ge 1$, $X+Y \le 1+Z$ holds since for $X, Y \ge 1$, $(X-1)(Y-1) \ge 0 \implies X+Y \le 1+XY \le 1+Z$, and if $\min(X,Y) < 1$ then $X+Y < 1+Z$).

## 4. Core Math Audit (Soundness of Salvageable Theorem)
Despite the defects above, every step of the core proof was checked line by line and holds:
- Lemma 1 (affine subspace projection onto $d$ independent columns): **PASS**.
- Lemma 2(1)–(4) (pairing, SCD 2-Sperner + binomial monotonicity, Sperner antichain, Universal $3/4$ Lemma): **PASS**.
- Lemma 3 (two non-proportional $\{-1,0,1\}$ hyperplanes, all subcases): **PASS**.
- Lemma 4 (2-face pigeonhole gives pairwise disjoint supports in $\{-1,0,1\}^r$): **PASS**.
- Theorem 2 Claim (`|P| = 1` or `|Q| = 1` with shifted consecutive pair): **PASS**.
- Theorem 2 ($\min(|\mathcal{A}_0|, |\mathcal{A}_1|) \cdot |\mathcal{M}| \le \frac{3}{2} \cdot 2^r$ for all $r \ge 0$, exact for all $r \ge 2$): **PASS** (checked $d=1$; $d \ge 2, s \ge 2$ via $\mathcal{F}_m^\pm$ and $\frac{s+1}{2^{s-1}} \le \frac{3}{2}$; $d \ge 2, s = 1$ via connected components of $G_0 \cup G_1$, heavy-heavy, and heavy vs type-$1/2$ with exact $\mathcal{C}_* \cap \mathcal{D}_* = \{B \in \mathcal{D}_* : \langle w_k, \mathbf{1}_B \rangle = 0\}$ and Lemma 2(4)).
- Theorem 1 ($f_{\mathrm{card}}(r, 2) \le \frac{3r-1}{2} 2^r$ for all $r \ge 3$): **PASS** (base case $f_{\mathrm{card}}(3, 2) = 32$ verified exhaustively; induction step valid).

## 5. Clean-Room & Finder `verify.py` Audit
- **Independent clean-room script:** `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_sgall.py` (uses `fractions.Fraction`, `math.comb`, `itertools`; zero floats).
  - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_sgall.py` -> exit `0`.
  - Key results: `f_card(0,2)=1`, `f_card(1,2)=4`, `f_card(2,2)=12`, `f_card(3,2)=32`; exhaustive `h(0)=1`, `h(1)=2`, **`h(2)=6 > 4`** (witness `A0={{1},{2}}`, `A1={∅,{1}}`, `|M|=3`); extremal blowups exact at `r=3,4,5` (`12,24,48`); exhaustive `r=3` `|A0|=|A1|=2` max prod `12`; Lemma 2(4) exhaustive `u∈{-1,0,1}^3, w∈{-2..2}^3`; Lemma 3 exhaustive `r=3` + strided `r=4`; Sgall Lemma 3.1 rational grid check; Theorem 1 recurrence `r=3..12`; binomial bounds `k<=29`; Theorem 2 Claim exhaustive on `{-1..3}`; exotic height-1 sanity check (`8 = 2^3`).
- **Finder `targets/sgall-tr98-044-height2/verify.py` audit:**
  - AST scan: `imports=['itertools', 'random', 'from math import comb']`, `floats=[]`, `divs=[]`. Clean zero-float integer arithmetic.
  - Run: `.venv/bin/python -B -W error -u targets/sgall-tr98-044-height2/verify.py` -> exit `0`, all 4 `PASS` lines printed.
  - Coverage limitation: exhaustive only at `r=2` (for Theorem 2) and `r=2,3` (for $f_{\mathrm{card}}$); `r=3,4,5` Theorem 2 uses `random.Random(44)` sampling; Lemma 2(4) `m=3` checks `u` in `{-2..2}^3` (not arbitrary integers).

## 6. Charter / Triage Note
- `watch/TRIAGE_QUEUE.md` line 276 classifies this target as **`L15-PARKED`** (`CHARTER.md` L15): constant-factor improvement ($2 \to 3/2$) for cardinality height $2$ only, leaving Conjecture 3.6 / Open Problem 1 ($f(r, 2) = (r+1)2^r$?) open. If the owner wishes to clean it up as a separate partial-progress record, fix `TARGET.md` L23 & L27 and `PROOF.md` L10–31, L49–51, L68, L113–124, L191, L203.
