# Blind Adversarial Audit — `borchert-rampersad-1509.05396-tribonacci-pp`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Verdict:** **`PASS`**
- **Blindness:** Strict. Read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-4.md`, and the primary source `tools/.arxiv_cache/eprint/1509.05396.src` (`main.tex`, 922 lines). No author scratch/attack/triage/lit notes were read.

---

## 1. Exact Statement Match (`CHARTER.md` L15)

- **Primary source checked:** `main.tex` (`arXiv:1509.05396v1`, *EJC* **22**(4), `#P4.23`, 2015, `doi:10.37236/5583`; Adam Borchert & Narad Rampersad, *Words with many palindrome pair factors*), lines 1–110 and 800–900 plus full-file grep for `Tribonacci`/`property`/`PP`/`conjecture`.
- **Definitions verified (`main.tex` L49–72, L801–804):**
  - Palindromic length = least $\ell$ with $x = p_1 \cdots p_\ell$ ($p_i$ palindromes, $\varepsilon$ is a palindrome).
  - Palindrome pair = word of palindromic length $\le 2$.
  - Property **PP** = for infinitely many $n$, every length-$n$ factor of $\mathbf{w}$ is a palindrome pair.
- **Verbatim conjecture (`main.tex` L841–843 vs `TARGET.md` L20–22):**
  > The Tribonacci word does not have property **PP**.
  Matches verbatim. Standard Tribonacci word $\mathbf{tr} = \tau^\omega(0)$ ($\tau: 0 \mapsto 01, 1 \mapsto 02, 2 \mapsto 0$) is universal and property **PP** is invariant under alphabet relabeling.
- **Exact settlement:** Proves unconditionally that for every $n \in \{3\} \cup \{5, 6, 7, \dots\}$, $\mathbf{tr}$ contains a factor of length $n$ that is not a palindrome pair (in fact, a *2-gap-free* factor for every $n \ge 14$), immediately refuting property **PP** and settling the exact conjecture.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### Definitions and Basic Facts (L15–31)
- **2-gap-free (L15):** No $w = p z q$ with palindromes $p, q$ (possibly $\varepsilon$) and $|z| \le 2$; taking $z = \varepsilon$ implies not a palindrome pair. Exact.
- **Facts 1–3 (L18–24):** Local structure (`1` and `2` occur only as second letters of `01`, `02`, surrounded by `0`, so `11`, `12`, `21`, `22` never occur in $\mathbf{tr}$), left-to-right injectivity of $\tau$, and palindrome reflection $(\tau(z)0)^R = \tau(z^R)0$ (checked base $z = \varepsilon$ and $0\tau(a)^R = \tau(a)0$ for $a \in \{0, 1, 2\}$) yielding $\tau(z)0$ palindrome $\iff z$ palindrome. Sound.
- **Fact 4 & `22`-freeness bounds (L26–31):** `0` occurs in $\tau(w)0$ strictly at block starts $\{i_0, \dots, i_m\}$, characterizing all nonempty prefixes ending in `0` and suffixes starting in `0`. For `22`-free $z'$: $|\tau(z')| \le 3 \implies |z'| \le 2$ (since $|z'| \ge 3$ forces $z' = 222$ or $|\tau(z')| \ge 4$), and $|\tau(z'')| \le 2 \implies |z''| \le 1$ (since $|z''| \ge 2$ forces $z'' = 22$). Sound.

### Lemma 1 — Morphism Preservation of 2-Gap-Freeness (L35–68)
Checked every case and boundary index ($|w| = m \ge 2$, $w \in \mathrm{Fac}(\mathbf{tr})$ 2-gap-free):
- **(1) $\tau(w)0$:** Factor containment via right-extension $wx \in \mathrm{Fac}(\mathbf{tr})$ and $\tau(x)$ starting with `0`. In $\tau(w)0 = PzQ$ ($|z| \le 2 < 3 \le |\tau(w)0|$), at least one of $P, Q$ is nonempty; all three cases ($P=\varepsilon$, $Q=\varepsilon$ incl. $r=m$, both nonempty with $i_r + 1 \le i_s \implies r < s$ and $|\tau(w[r:s])| = |z|+1 \le 3$) reduce cleanly to a 2-gap decomposition of $w$. Sound.
- **(2) $1\tau(w)0$ (when $0w \in \mathrm{Fac}(\mathbf{tr})$):** Factor containment via $\tau(0wx) = 01\tau(w)\tau(x)$. In $1\tau(w)0 = PzQ$ ($|z| \le 2 < 4 \le |1\tau(w)0|$):
  - $P = 1$ cancels to (1).
  - $P = \varepsilon$: $Q$ ends in `0`, hence starts in `0`, so $Q$ cannot start at the leading `1` and must be a nonempty suffix of $\tau(w)0$ starting at some $i_s$; then $z = 1\tau(w[0:s])$ gives $|w[0:s]| \le 1$.
  - $|P| \ge 2$: $P = 1P'1$ with $P'$ nonempty (since $\tau(w)0$ starts with `0`), ending at $i_r$ before the `1` of $\tau(w[r]) = 01$ ($0 \le r \le m-1$, incl. $r = 0$ and $r = m-1$), leaving $zQ = \tau(w[r+1:m])0$. Both $Q = \varepsilon$ and $Q \ne \varepsilon$ ($r+1 \le s \le m$, incl. $s = r+1$ and $s = m$) yield $z' = 0 \cdot w[r+1:\cdot] = w[r:\cdot]$ with $|z'| \le 2$ by `22`-freeness. Sound.
- **(3) $2\tau(w)0$ (when $1w \in \mathrm{Fac}(\mathbf{tr})$):** Completely symmetric to (2) replacing `1` by `2` and $\tau(0)=01$ by $\tau(1)=02$. Sound.

### Lemma 2 — Contiguous Interval Generation (L71–96)
- Recurrences $A_{k+1} = A_k + B_k$, $B_{k+1} = A_k + C_k$, $C_{k+1} = A_k$ with $A_0 = B_0 = C_0 = 1$ yield $A_k \ge B_k \ge C_k \ge 1$ for all $k \ge 0$.
- $y_0 = \varepsilon$, $y_{k+1} = \tau(y_k)0 \implies y_{k+1} = p_k y_k$ and $|y_{k+1}| = |y_k| + A_k$.
- Induction on $k \ge 0$ for $w_{k,j} = x_{k,j} \tau^k(u) y_k$ and $c_{k,j} w_{k,j} \in \mathrm{Fac}(\mathbf{tr})$ ($0 \le j \le A_k - 1$): base $k=0$ gives $w_{0,0} = u$, $c_{0,0} w_{0,0} = 0u$; step $k \to k+1$ locates the start of $s' = c_{k+1,j'} x_{k+1,j'}$ in a unique block $\tau(e_t)$ of $\tau(p_k)$, sets $j = A_k - 1 - t$ so $s' = r \cdot \tau(x_{k,j})$ for a nonempty suffix $r$ of $\tau(c_{k,j})$ ($|r| \in \{1, 2\}$), proves $c_{k+1,j'} w_{k+1,j'} = r \tau(w_{k,j})0 \in \mathrm{Fac}(\mathbf{tr})$, and proves 2-gap-freeness via Lemma 1(1) when $|r| = 1$ and Lemma 1(2)/(3) when $|r| = 2$ ($c_{k,j} \in \{0, 1\}$). Completely airtight.

### Main Theorem Tiling, 12 Seeds, and Small Lengths (L100–154)
- Directly parsed all 12 seed rows (L108–119) and all 10 small non-PP witnesses (L141–150) straight from `PROOF.md` and independently verified:
  - All 12 seeds have exact lengths $14..25$, exact listed Parikh vectors, exact listed differences, $0u_i \in \mathrm{Fac}(\tau^8(0))$, and are 2-gap-free.
  - $\mathrm{vec}(\tau(u_1)) = (7+4+3, 7, 4) = (14, 7, 4) = \mathrm{vec}(u_{12})$, giving exact abutment $\max I_k(u_{12}) + 1 = |\tau^{k+1}(u_1)| + |y_{k+1}| = \min I_{k+1}(u_1)$.
  - Left endpoints strictly increase ($L_{i+1} - L_i \in \{A_k, B_k, A_k - B_k + C_k\} \ge 1$) and successive intervals overlap or abut ($\max I_k(u_i) + 1 - \min I_k(u_{i+1}) \in \{0, A_k - B_k, B_k - C_k\} \ge 0$), covering $[\min I_k(u_1), \min I_{k+1}(u_1) - 1]$ with zero gaps for every $k \ge 0$; starting at $\min I_0(u_1) = 14$ with strictly increasing $\min I_k(u_1) \to \infty$, all $n \ge 14$ are covered.
  - All 10 small witnesses ($n = 3, 5..13$) occur in $\tau^8(0)$ and fail to be palindrome pairs.

---

## 3. Non-Blocking Editorial Observations

Neither item below affects the validity of the proof of the conjecture:
1. **L26 (`w_1 \cdots w_m` vs 0-indexed slices):** L26 writes $w = w_1 \cdots w_m$ and then uses 0-indexed half-open slices `w[0:r]`, `w[s:m]`, `w[r]`, cleanly disambiguated at L26 and L60 (`r = t - 1`).
2. **L9 / L152 (bonus characterization of $n \in \{1, 2, 4\}$):** L152 relies on the classical Rauzy factor-complexity theorem $C_{\mathbf{tr}}(n) = 2n + 1$ to assert that $\tau^8(0)$ contains all length-$4$ factors of $\mathbf{tr}$ (which is true—and also follows directly from Fact 1 by decoding the only two `{11,12,21,22}`-free length-$4$ non-PP words `1002` and `2001`, which require forbidden `21`/`12` preimages—and is not needed to prove that $\mathbf{tr}$ lacks property **PP**).

---

## 4. Verification Script & Zero-Float AST Audit

Re-ran `targets/borchert-rampersad-1509.05396-tribonacci-pp/verify.py` (197 lines) directly under `-B -W error -u`:
- **Command:** `.venv/bin/python -B -W error -u targets/borchert-rampersad-1509.05396-tribonacci-pp/verify.py` → **exit `0`**, **`ALL SUITES PASSED`** (`n=1..13`, all 12 seeds, Parikh differences & wraparound, $A_k \ge B_k \ge C_k \ge 1$ & $y_{k+1} = p_k y_k$, explicit Lemma 2 construction in $\tau^{11}(0)$ covering `[14..169]` with zero gaps, Lemma 1 sanity checks, palindrome reflection on all $3^0..3^6$ words).
- **External AST audit:** `AST: [] [] [] []` (zero `float`/`complex` literals, zero `ast.Div`, zero `float`/`round`/`complex` names, zero `random`/`math`/`numpy`/`scipy` imports).
- **Direct `PROOF.md` table parse check:** All 12 seeds, 10 small witnesses, Parikh diffs, wraparound, and tiling arithmetic for $k = 0..24$ verified directly from `PROOF.md` text (`100% EXACT MATCH`).

---

## 5. Final Ruling & Next Step

**`PASS`** — Completely self-contained, elementary, zero-Walnut proof settling the exact Borchert–Rampersad (2015) conjecture that the Tribonacci word does not have property **PP**. Handing off to an idle watcher (distinct from Gate 2 watcher `watch-4`) for Gate 3 novelty & publication-venue check.
