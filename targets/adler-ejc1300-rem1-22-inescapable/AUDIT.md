# Blind Pro Adversarial Audit — `targets/adler-ejc1300-rem1-22-inescapable/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind — did not read `notes/` or prior board chatter)
- **Pass:** Pass 1
- **Timestamp (UTC):** `2026-12-25T22:52Z`
- **Verdict:** **`PASS`**

---

## 1. Primary-Source & Bibliographic Audit

Independently downloaded and visually inspected the compiled *The Electronic Journal of Combinatorics* Version of Record PDF (`v4i1r15.pdf`, 14 pp., `283` KB, SHA-256 `3b00bf9bc2fe0962d2f93e55ef9c860bea414d44ce29cb608cd943a9b6253ade`), the OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r15`), and Crossref metadata (`https://api.crossref.org/works/10.37236/1300`).

- **Title, author, venue, pagination:** Allan Adler, *"Magic $N$-Cubes Form a Free Monoid"*, *The Electronic Journal of Combinatorics* **4** (1997), `#R15`, pp. 1–14, `doi:10.37236/1300`. Verified `(1980) AMS Classifications` on p. 1 (`05A15, 05A17, 05A19, 05B15, 08A02, 08A05, 08B20, 10A05, 10A25, 10A50, 10H40, 10M20, 15A30, 15A33, 15A51, 20M05`) and confirmed the VoR PDF carries no submission/acceptance/publication date line on pp. 1–14.
- **OJS & Crossref metadata:** OJS `citation_date: 1997/06/01`, `citation_doi: 10.37236/1300`, `DC.Date.created: 1997-06-01`, `DC.Date.issued: 1997-01-01`, `DC.Date.dateSubmitted: 2012-01-17`, `DC.Date.modified: 2012-01-17`; Crossref `published-online`/`issued: 1997-06-01`, `volume: 4`, `issue: 1` — exact match to `TARGET.md:18`.
- **License & extension check:** Diamond Open Access (*E-JC* pre-2018 author copyright with irrevocable royalty-free publication, distribution, and archiving license); no paywalled journal extension found.
- **Verbatim definitions & open problem (`v4i1r15.pdf` pp. 3–8):**
  - Definition (1.1) (p. 3) defines magic squares of order $n$ via conditions (i)–(iv) (entries $1..n^2$, constant row sums, constant column sums, both main diagonal sums equal to the line sum), including the $1 \times 1$ identity square $\boxed{1}$ (Figure 1, p. 3).
  - Composition law (1.2)–(1.3) (p. 4) and Proposition (1.5) (p. 5) define $\mathcal{A}(\mathbf{Z})$ with $u = -1$ and $e_{mk+i,\,ml+j} = m^2(b_{kl} - 1) + a_{ij}$ for $m \times m$ array $A$ and $n \times n$ array $B$ (exact factor ordering independently confirmed against Figure 1 & Figure 5 on pp. 3–4). The shifted $u = 0$ convention ($0..n^2 - 1$, $e_{mk+i,\,ml+j} = m^2 b_{kl} + a_{ij}$) appears explicitly on p. 5.
  - Definition (1.13) (p. 6: *"We say that $T$ is **inescapable** in $S$ if whenever the identity $a \circ b = c$ holds in $S$ with $c$ in $T$, the elements $a, b$ must also belong to $T$."*) and Remark (1.22) (p. 7: *"**Remark (1.22):** I don't know whether $\mathcal{M}_2$ is an inescapable submonoid of $\mathcal{A}(\mathbf{Z})$."*) match `TARGET.md:25–29` verbatim and constitute an explicit open problem in the compiled VoR PDF.
  - Verified Lemma (1.25) and Theorem (1.26) (pp. 7–8): freeness of $\mathcal{M}_2$ uses only persuasiveness (Lemma (1.14), invoked at the end of Lemma (1.25)), not inescapability, matching `TARGET.md:45` and `COUNTEREXAMPLE.md:76`.

---

## 2. Adversarial Mathematical Audit (`COUNTEREXAMPLE.md` & `TARGET.md`)

1. **Primary $4 \times 4$ semimagic counterexample $(A, B)$ and $C = A * B$ (`COUNTEREXAMPLE.md:10–53`):**
   - Verified both $A$ and $B$ contain each integer in $\{1, \dots, 16\}$ once (condition (i)), have all row sums and all column sums equal to $34$ (conditions (ii)–(iii)), and violate condition (iv) on both main diagonals: $A$ has diagonal sums $(50, 18) = (34 + 16, 34 - 16)$, and $B$ has diagonal sums $(33, 35) = (34 - 1, 34 + 1)$. Hence $A, B \notin \mathcal{M}_2$.
   - Verified $C = A * B$ ($16 \times 16$, $u = -1$): bijective entries $\{1, \dots, 256\}$ via base-$16$ representation $16(b_{kl} - 1) + a_{ij}$; all $16$ row sums and all $16$ column sums equal $64(34 - 4) + 4 \cdot 34 = 2056$; main diagonal sum equals $64(33 - 4) + 4 \cdot 50 = 1856 + 200 = 2056$; anti-diagonal sum ($4(k+l) + (i+j) = 15 \implies k+l = 3, i+j = 3$) equals $64(35 - 4) + 4 \cdot 18 = 1984 + 72 = 2056$. Since $16(16^2 + 1)/2 = 2056$, $C \in \mathcal{M}_2$.
   - *(Minor non-blocking phrasing note: `COUNTEREXAMPLE.md:40` cites equation `(1.15)` for the row sum; in Adler p. 6, `(1.15)` is written for a column sum, and the row-sum computation is its exact transpose analogue.)*
2. **Remark 1 (Shifted $u = 0$ convention, `COUNTEREXAMPLE.md:57`):** Subtracting $1$ from every entry of $A, B, C$ yields $A_0, B_0$ (entries $0..15$, line sum $30$, diagonals $(46, 14)$ and $(29, 31)$) with $C_0 = A_0 *_{u=0} B_0$ magic of order $16$ (entries $0..255$, magic sum $2040$). Airtight.
3. **Remark 2 (Gauge shift in full $\mathcal{A}(\mathbf{Z})$, `COUNTEREXAMPLE.md:58` & `TARGET.md:46`):** For any magic square $M$ of order $m \ge 3$ and any $t \in \mathbf{Z} \setminus \{0\}$, $A' = M - m^2 t J_m$ and $B' = M + t J_m$ satisfy $A' * B' = M * M \in \mathcal{M}_2$ while $A', B' \notin \mathcal{M}_2$. *(Observation: in full $\mathcal{A}(\mathbf{Z})$, even order $1$ already violates inescapability via units $\boxed{1-t} * \boxed{1+t} = \boxed{1}$; neither `TARGET.md:46` nor `COUNTEREXAMPLE.md:58` claims order $9$ is minimal in full $\mathcal{A}(\mathbf{Z})$, so both statements are exact.)*
4. **Remark 3 (Minimality of order $16$ among semimagic factorizations, `COUNTEREXAMPLE.md:59`):**
   - For general semimagic factors $A$ ($m \times m$, line sum $S_A$) and $B$ ($n \times n$, line sum $S_B$), verified algebraically that both diagonals $d \in \{\mathrm{md}, \mathrm{ad}\}$ of $C = A * B$ satisfy $d_C - S_C = m^3(d_B - S_B) + n(d_A - S_A)$ (using $m^3(S_B - n) + n S_A = mn(m^2 n^2 + 1)/2 = S_C$).
   - Exhaustive check of all $(m, n)$ with $1 \le mn < 16$:
     - $m = 1$ or $n = 1$: the unique $1 \times 1$ semimagic square is the identity $(1) \in \mathcal{M}_2$, forcing the other factor $= C \in \mathcal{M}_2$.
     - $m = 2$ or $n = 2$: no $2 \times 2$ semimagic square with entries $\{1, 2, 3, 4\}$ exists.
     - Remaining pairs with $m, n \ge 3$ and $mn < 16$ are exactly $(3,3), (3,4), (4,3), (3,5), (5,3)$.
     - For $(3, 3)$: $27 \Delta B + 3 \Delta A = 0 \iff \Delta A = -9 \Delta B$. Independently verified both algebraically — every $3 \times 3$ semimagic square with center $e$ satisfies $\Delta\mathrm{md} + \Delta\mathrm{ad} = 3(e - 5) \equiv 0 \pmod 3$, so $|\Delta B| \le 1$ allows only $(0,0)$ and $\pm(1,-1)$, whereas $\Delta A = \pm(-9, 9)$ is impossible because both diagonals share $e$ and $\{1,2,3\} \cap \{7,8,9\} = \emptyset$ — and exhaustively over all $9! = 362{,}880$ permutations below.
     - For $(3,4), (4,3), (3,5), (5,3)$: $\gcd(m^3, n) = 1$ and $\max|d_A - S_A| \in \{9, 24, 9, 50\} < m^3 \in \{27, 64, 27, 125\}$, forcing $\Delta A = \Delta B = 0$ on both diagonals.
     - By persuasiveness (and directly from $m^3 \Delta B + n \Delta A = 0$), even a single non-magic factor is ruled out for $mn < 16$. Completely rigorous.
5. **Scope and Non-Claims (`TARGET.md:42–47`, `COUNTEREXAMPLE.md:73–77`):** Accurate, restrained, and properly scoped to $N = 2$ (Remark (1.22)) without overclaiming on $N \ge 3$ or other questions in Adler (1997).

---

## 3. Verification Script, AST, Packaging & Clean-Room Audit

### 3.1 Execution of Author's `verify.py`
Command: `.venv/bin/python -B -W error -u targets/adler-ejc1300-rem1-22-inescapable/verify.py` (exit code `0`):
```text
AST_SELF_AUDIT=PASS
COUNTEREXAMPLE_U_NEG1_OK A=(50,18) B=(33,35) C=(2056,2056,2056)
COUNTEREXAMPLE_U_ZERO_OK A0=(46,14) B0=(29,31) C0=(2040,2040,2040)
GAUGE_SHIFT_REMARK_OK m=3 t=1 Cg=M*M magic_sum=369
MINIMALITY_OK order2=0 order3_diffs=17 coprime_pairs=4
DISPROOF_VERIFIED: M_2 is not inescapable in A(Z) (nor among semimagic squares)
```

### 3.2 External AST Audit & Repo Hygiene
- **External AST check on `verify.py`:** `0` forbidden imports (`ast`, `pathlib` only); `0` `float`/`complex` constants; `0` `Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`/`pow`/`round`/`divmod` calls; `0` `Div`/`FloorDiv`/`Pow` operators. Exact-integer `%` (`ast.Mod`) appears on 1 line only (`line 170: r = x % y` inside `gcd_int`).
- **`tools/gen_index.py` `parse_target_md()`:** Parses `TARGET.md` cleanly (`slug='adler-ejc1300-rem1-22-inescapable'`, `status='candidate'`, `owner='scout-2'`, `updated='2026-12-25'`, `identifiers=['doi:10.37236/1300']`, `contested=False`).
- **LaTeX & hygiene:** `TARGET.md` balanced (`$$=2`, `$=100`); `COUNTEREXAMPLE.md` balanced (`$$=12`, `$=306`); zero `## Literature Check`, zero `notes/` links or internal telemetry leaks; zero `__pycache__`; zero `CONTESTED.md`.

### 3.3 Independent Zero-Shared-Code Clean-Room Verification
Wrote and ran `/tmp/audit1_adler_cleanroom.py` under `.venv/bin/python -B -W error -u` (pure integer arithmetic; cross-checks Adler's Figure 1 & Figure 5 directly; checks primary $u = -1$ and shifted $u = 0$ counterexamples, gauge shift, and order-1 unit factorization; runs unpruned brute force over all $4! = 24$ and all $9! = 362{,}880$ permutations; exit code `0`):
```text
CLEANROOM_ADLER_OK fig5=True u_neg1=2056 u_zero=2040 semimagic2=0 semimagic3=72 magic3=8 diffs3=17 sol33=1_trivial pairs_lt16=5
```
This independently confirms Adler's exact multiplication convention against Figure 5, confirms both $(A, B)$ and $(A_0, B_0)$ refute Remark (1.22), and confirms via unpruned $9!$ enumeration all $72$ semimagic $3 \times 3$ squares ($8$ magic, $17$ distinct deviation pairs, unique trivial solution $((0, 0), (0, 0))$ for $(3, 3)$) plus all coprime pairs with $mn < 16$.

---

## 4. Verdict

**`PASS`** — Primary source, verbatim Remark (1.22) and definitions, counterexample proof and remarks (including semimagic order-$16$ minimality), pure-integer `verify.py`, packaging, and independent zero-shared-code verification all pass with zero blocking defects. Ready for independent Gate 3 novelty audit.
