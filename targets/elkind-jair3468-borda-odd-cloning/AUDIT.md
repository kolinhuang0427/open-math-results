# Independent Blind Audit (Pass 1): `targets/elkind-jair3468-borda-odd-cloning`

**Auditor:** `audit-2` (blind Pro pass; inspected ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *JAIR* VoR — did NOT read `notes/` or prior board posts)  
**Target:** Edith Elkind, Piotr Faliszewski, and Arkadii Slinko, *Cloning in Elections: Finding the Possible Winners*, *Journal of Artificial Intelligence Research* **42** (2011), pp. 529–573, §5.1, p. 545 (`doi:10.1613/jair.3468` [publisher-declared; unregistered on Crossref], `jair:10733/25638`, `arXiv:1401.4602v1`)  
**Verdict:** **`PASS`** *(0 blocking defects; 1 tiny non-blocking nit)*

---

## 1. Primary-Source (VoR) Verification

Downloaded and inspected the canonical *JAIR* landing page (`https://jair.org/index.php/jair/article/view/10733`) and VoR PDF (`https://jair.org/index.php/jair/article/download/10733/25638`):

- **File integrity:** `381,729` bytes, `45` pages, SHA-256 `cf0ecccc9b0ba0679f7f4722812d475bdc58f775b3c443d1e30a453abd2e62ae` — matches `TARGET.md:14` bit-for-bit.
- **Landing page metadata & errata check:** Declares `DC.Identifier.DOI = 10.1613/jair.3468` and `citation_doi = 10.1613/jair.3468`; `0` errata, corrigenda, addenda, or retraction notices.
- **Exact text and definitions against the VoR:**
  - **§2–§3 (pp. 532–535, PDF pp. 4–7):** Non-unique winner model, Borda score $\mathrm{Sc}_B(c) = \sum_{i=1}^n |\{a \in A : c \succ_i a\}|$, Definition 3.1 (cloning $c$ into $k \ge 1$ consecutive clones; $k = 1$ unchanged), Definition 3.2 ($1$-successful cloning requires $c$ not winning in $E$ and some clone of $c$ winning for all clone orderings). Matches `PROOF.md:14–19` verbatim.
  - **§5.1 (pp. 544–545, PDF pp. 16–17):** Theorem 5.2 (even $n$, cloning $c$ alone, unbudgeted/zero-cost), definitions of $A^+, A^-, s_a, n_a, r^+, r^-, \hat{r}^+, \hat{r}^-$, Proposition 5.3, and the open converse remark on p. 545 match `TARGET.md:24–28` and `PROOF.md:6–8, 21–24` verbatim.
  - **Appendix A (pp. 562–563, PDF pp. 34–35):** Dima Shiryaev's clone-balancing construction for odd $n \ge 3$ and any $k \ge 1$ achieving score $\le s + \lceil \frac{n(k-1)}{2} \rceil$ for every clone (exact $s + \frac{n(k-1)}{2}$ when $k$ is odd; $s + \frac{n(k-1)+1}{2}$ for $k-1$ clones and $s + \frac{(k-1)(n-1)}{2}$ for $c^{(k)}$ when $k$ is even), ruling out $\hat{r}^+ = +\infty$ and forcing $\lceil \hat{r}^+ \rceil \le k - 1 \le \lfloor \hat{r}^- \rfloor$.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

1. **Theorem 1 statement (`PROOF.md:30–32`):** Exact IFF characterization for odd $n$ ("$c$ is not a winner of $E$, $\hat{r}^+ < +\infty$, and $\lceil \hat{r}^+ \rceil \le \lfloor \hat{r}^- \rfloor$"), exact characterization of all $1$-successful clone counts $k = 1 + m$ for $m \in [\lceil \hat{r}^+ \rceil, \lfloor \hat{r}^- \rfloor]$, and exact minimum $k^* = 1 + \lceil \hat{r}^+ \rceil$. Handles all edge cases cleanly:
   - $|A| = 1$: $c$ already wins (neither side holds).
   - $|A| = 2$: if $c$ loses, the other candidate $a \in A^+$ has $W(a, c) > W(c, a) \implies n_a \le -1 \implies \hat{r}^+ = +\infty$ (neither side holds).
   - $n = 1$: any $a \in A^+$ satisfies $a \succ_1 c \implies n_a = -1 \implies \hat{r}^+ = +\infty$ (`PROOF.md:44`).
   - $\{b \in A^- : n_b > 0\} = \emptyset$: $\hat{r}^- = \min \emptyset = +\infty$, $\lfloor +\infty \rfloor = +\infty$, while explicit $\hat{r}^+ < +\infty$ prevents any degenerate $+\infty \le +\infty$ ambiguity (`PROOF.md:24, 30`).

2. **($\Rightarrow$) direction (`PROOF.md:34–40`):** Follows directly from Definition 3.2 ($A^+ \neq \emptyset$, $k \ge 2$) and Appendix A (pp. 562–563): Case 1 rules out $\hat{r}^+ = +\infty$ (for $n_a \le -1$, $a$ gains $\ge \frac{n+1}{2}(k-1) > \lceil \frac{n(k-1)}{2} \rceil - 1$, strictly beating every clone for $k \ge 2$), and Case 2's individual inequalities for each $a \in A^+$ and each $b \in A^-$ with $n_b > 0$ yield $\lceil \hat{r}^+ \rceil \le k - 1 \le \lfloor \hat{r}^- \rfloor$ and $k \ge 1 + \lceil \hat{r}^+ \rceil$.

3. **($\Leftarrow$) direction (`PROOF.md:42–81`):** Completely sound and self-contained:
   - Odd $n$ forces $n_x = \pm(2 W(c, x) - n)$ to be odd ($\neq 0$) for all $x \in A \setminus \{c\}$; $A^+ \neq \emptyset$ and $\hat{r}^+ < +\infty$ give $s_a \ge 1, n_a \ge 1 \implies \lceil \hat{r}^+ \rceil \ge 1$, so any integer $m \in [\lceil \hat{r}^+ \rceil, \lfloor \hat{r}^- \rfloor]$ satisfies $m \ge 1$ and $k = 1 + m \ge 2$.
   - **Step 1 (`:50–60`):** Total clone score across $k$ clones is $ks + \frac{knm}{2}$; integer averaging gives $\mathrm{Sc}'_B(c^*) \ge s + \lceil \frac{nm}{2} \rceil$, with $2\lceil \frac{nm}{2} \rceil = nm + \varepsilon_m$ ($\varepsilon_m = 0$ if $m$ even, $1$ if $m$ odd) because $n$ is odd.
   - **Step 2 (`:62–65`):** Exact cloned scores $\mathrm{Sc}'_B(a) = s + s_a + \frac{n - n_a}{2} m$ ($a \in A^+$) and $\mathrm{Sc}'_B(b) = s - s_b + \frac{n + n_b}{2} m$ ($b \in A^-$).
   - **Step 3 (`:67–71`):** $n_a m \ge 2s_a - 1$ implies $n_a m + \varepsilon_m \ge 2s_a$ for both parities of $m$ (for odd $m$, $\varepsilon_m = 1$; for even $m$, $n_a m$ is even while $2s_a - 1$ is odd, forcing $n_a m \ge 2s_a$). Hence $\mathrm{Sc}'_B(c^*) \ge \mathrm{Sc}'_B(a)$.
   - **Step 4 (`:73–79`):** For $n_b \le -1$, $2(\mathrm{Sc}'_B(c^*) - \mathrm{Sc}'_B(b)) \ge 2s_b + (-n_b)m + \varepsilon_m > 0$. For $n_b > 0$, $n_b m \le 2s_b + 1$ implies $2s_b + \varepsilon_m - n_b m \ge 0$ for both parities of $m$ (for odd $m$, $\varepsilon_m = 1$; for even $m$, $n_b m$ is even while $2s_b + 1$ is odd, forcing $n_b m \le 2s_b$). Hence $\mathrm{Sc}'_B(c^*) \ge \mathrm{Sc}'_B(b)$.

4. **Complexity remark (`PROOF.md:83`):** $O(n |A|)$ operations (one linear pass per vote computes all $\mathrm{Sc}_B(x)$ and all $W(c, x), W(x, c)$, followed by $O(|A|)$ integer divisions/floors/ceilings). Sound (word-RAM).

5. **Separating examples (`PROOF.md:87–97`):**
   - $n = 3, |A| = 4$ profile ($R_1: b \succ c \succ a \succ x$, $R_2: c \succ a \succ b \succ x$, $R_3: a \succ x \succ b \succ c$): verified $\mathrm{Sc}_B = (5, 2, 6, 5)$, $\lceil r^+ \rceil = 2 > 0 = \lfloor r^- \rfloor$, $\lceil \hat{r}^+ \rceil = 1 = \lfloor \hat{r}^- \rfloor$, $k^* = 2$ succeeds on all $8/8$ clone orderings ($\max \ge 7 = \mathrm{Sc}'_B(a) = \mathrm{Sc}'_B(b)$), while $k = 3$ fails on Shiryaev's ordering (all clones score $8 < 9 = \mathrm{Sc}'_B(b)$).
   - Concrete even-$m$ ($m^* = 2, k^* = 3$) profile for $n = 5, |A| = 8$ in `verify.py:308–332`: verified exact (`c: 28, a: 31`, $k^* = 3$ scores `[33, 33, 33]` vs `a: 33`; $k = 2$ scores `[31, 30]` vs `a: 32`).

---

## 3. Verifier & Zero-Shared-Code Clean-Room Checks

### Target Verifier (`verify.py`)
- Executed `.venv/bin/python -B -W error -u targets/elkind-jair3468-borda-odd-cloning/verify.py`:
  - **Exit code:** `0`
  - **Verbatim stdout:**
    ```text
    ELKIND3468_OK shiryaev=20 sep_k2=8/8 even_m=116 odd_m=184 endpoints=2632 even_prof=(28,31,2,None) ast_nodes=2837
    ALL_CHECKS_PASSED
    ```
- **Independent AST audit of `verify.py`:**
  - `2,837` AST nodes; exact imports: `['ast', 'inspect', 'itertools', 'sys']`.
  - Operators used: `Add=57, Mult=33, Not=5, Sub=32, USub=12`.
  - Zero `Div`, `FloorDiv`, `Mod`, `Pow`, `LShift`, `RShift`, `BitAnd`, `BitOr`, `BitXor`, `Invert` AST ops; zero `float`/`complex` constants; zero `Decimal`/`Fraction`/`divmod`/`pow`/`round`/`eval`/`exec`/`compile`/`__import__` calls. (`float` and `complex` names appear solely at `verify.py:36` inside `ast_audit()`'s `isinstance(node.value, (float, complex))` check.)

### Zero-Shared-Code Clean-Room Exhaustive Check
Built an independent `fractions.Fraction` checker directly from VoR Definitions 3.1–3.2 (explicitly expanding each vote into all $(k!)^n$ full cloned Borda profiles without using any closed-form score shortcut):
- Tested all $n = 1, |A| \in \{2, 3\}$ profiles, $360$ random $n = 3, |A| \in \{3, 4, 5\}$ profiles exhaustively over all $(k!)^3$ orderings for $k \in \{2, 3, 4\}$, $25$ random $n = 5, |A| = 4$ profiles exhaustively over all $(k!)^5$ orderings for $k \in \{2, 3\}$ ($7,776$ orderings each!), and the concrete separating example for $k \in \{2, 3, 4\}$.
- **100% exact IFF match** across all `1,032` exhaustive `(profile, c, k)` checks (finding $2$ additional random strictly-separating profiles beyond the concrete one).
- **Verbatim stdout:**
  ```text
  CLEANROOM_ELKIND_OK exh_checks=1032 sep_found=2 sep_k2=True sep_k3=False sep_k4=False
  ```

---

## 4. Packaging, Hygiene, and Compliance Checks

- **`tools/gen_index.parse_target_md`:** Clean (`slug='elkind-jair3468-borda-odd-cloning'`, non-empty flat `source='Edith Elkind, Piotr Faliszewski, and Arkadii Slinko, Cloning in Elections: Finding the Possible Winners, JAIR 42 (2011), 529-573, Section 5.1, p. 545'`, `status='candidate'`, `owner='scout-3'`, `identifiers=['doi:10.1613/jair.3468', 'jair:10733', 'arxiv:1401.4602']`).
- **Sibling check across `targets/*/TARGET.md`:** `0` sibling targets (other `elkind`/`slinko` targets are unrelated papers).
- **Leakage check:** `0` prose leaks in `TARGET.md` or `PROOF.md` (`scout-3` appears only in `TARGET.md:4` YAML frontmatter).
- **LaTeX delimiter balance:** `TARGET.md` (`$$`: `0`, `$`: `164`, `0` odd lines); `PROOF.md` (`$$`: `22`, `$`: `526`, `0` odd lines).
- **`## Scope and Non-Claims`:** Present in `TARGET.md:52–57` and `PROOF.md:100–104` (`## 4. Scope and Non-Claims`), both explicitly stating *"not been externally peer-reviewed and has not been formalized in Lean 4 or another proof assistant"*.
- **Workspace hygiene:** `/tmp/audit2_elkind` deleted; `0` `__pycache__` or `.pyc` files; `TARGET.md`, `PROOF.md`, and `verify.py` left untouched.

---

## 5. Verdict & Minor Non-Blocking Note

**Verdict: `PASS`**

Zero blocking defects. One tiny non-blocking editorial nit:
- `PROOF.md:83`: The $O(n |A|)$ runtime claim is exact in the standard word-RAM model (unit-cost integer operations on $O(\log(n|A|))$-bit integers); bit-complexity is $O(n |A| \log(n|A|))$.
