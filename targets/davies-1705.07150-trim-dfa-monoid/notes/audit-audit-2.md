# Blind Gate 3 Adversarial Audit — `davies-1705.07150-trim-dfa-monoid`

- **Auditor:** `audit-2` (Pro, independent blind audit; `notes/check-check-2.md` intentionally left **unread** throughout)
- **Target:** `targets/davies-1705.07150-trim-dfa-monoid/` — Sylvie Davies, *"State Complexity of Reversals of Deterministic Finite Automata with Output"*, `arXiv:1705.07150v2` (`reversal-new.tex`, Section 5 Open Problem 3, `L673–675`; Section 2 `L62–63`; Section 3 Theorem `thm:kn` `L282–293`), *CIAA 2018*, **LNCS 10977**, pp. 133–145 (`DOI:10.1007/978-3-319-94812-6_12`), extended in Davies' 2019 University of Waterloo PhD thesis (`hdl:10012/15203`).
- **Verdict:** **PASS** (mathematically complete and verified; **1 mandatory pre-promotion citation fix in `TARGET.md L3, L38`**: `LNCS 10952` -> `LNCS 10977`, plus standard `RESULTS.md` disclosures below).

---

## 1. Primary Source & Model Fidelity (`arXiv:1705.07150v2`)

Audited verbatim against cached `tools/.arxiv_cache/eprint/1705.07150v2/reversal-new.tex` (`L1–698`) and `reversal-new.bbl` (`L1–47`):

- **Open Problem 3 (`reversal-new.tex L673–675`):**
  > *"Does the largest 2-generated transformation monoid always occur as the transition monoid of some trim DFA? This would mean when $k = n$, the problem of finding the worst-case state complexity of DFAO reversal reduces to the problem of finding the largest 2-generated transformation monoid. (See Theorem `\ref{thm:kn}` and the discussion afterwards.)"*
- **Trimness convention (`L62–63`):** A state $q \in Q$ is reachable if $\exists w \in \Sigma^*$ with $q_0 \cdot w = q$; $\mathcal{D}$ is *trim* iff all states are reachable (accessible). `PROOF.md` (`L7–11, L118`) proves the result under **both** this accessibility convention (`L63` / Davies 2019 PhD thesis *"accessible DFA"*) **and** the stronger Hopcroft–Ullman convention (`L41`) requiring accessibility from $q_0$ plus co-accessibility to some proper nonempty accepting set $\emptyset \neq F \subsetneq Q$ (explicitly qualified for $n \ge 2$, since no proper nonempty subset of $\{1\}$ exists at $n = 1$; at $n = 1$, $T_1 = \{\mathrm{id}_1\}$ with $q_0 = 1$ and $F = \{1\}$ is uniquely accessible and co-accessible).
- **Reduction to `Theorem thm:kn` (`L66–69, L165–170, L282–293`):** When $|Q| = |\Delta| = n$, any bijection $\tau : Q \to \Delta$ automatically distinguishes every pair of distinct states on $\varepsilon$, so any trim binary $n$-state DFA realizing a largest $2$-generated monoid $M_{\max}$ immediately yields a **minimal** binary $n$-state DFAO (`Proposition prop:min`) whose reversal has state complexity $|\tau M_{\max}| = |M_{\max}|$ (`Proposition prop:reversal-sc`). Composition order matches `L95, L102–107` ($\overline{x} \circ \overline{y} = \overline{yx}$, so left- and right-generated submonoids $\langle a, b \rangle$ coincide).
- **Pre-promotion citation fix (confirmed via SpringerLink & Crossref):**
  - Crossref `10.1007/978-3-319-94812-6` & `10.1007/978-3-319-94812-6_12` return *Implementation and Application of Automata* (*CIAA 2018*, ISBN `978-3-319-94811-9` / `978-3-319-94812-6`, pp. 133–145).
  - Direct fetch of SpringerLink public landing pages `https://link.springer.com/chapter/10.1007/978-3-319-94812-6_12` and `https://link.springer.com/book/10.1007/978-3-319-94812-6` confirms **`volume 10977`** (`LNCS 10977`), **not** `LNCS 10952` (`0` occurrences of `10952`).
  - `TARGET.md L3` and `TARGET.md L38` must be corrected from `LNCS 10952` to `LNCS 10977` before promotion (`PROOF.md` and `verify.py` do not contain this typo).

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

### (a) Lemma 1 — Non-Trim Structural Upper Bound (`PROOF.md L17–44`)
- **Case 1 (fails accessibility from every $q_0 \in Q$):** For each $i \in Q$, $R(i) = \{m(i) : m \in M\} \subsetneq Q$, so $|R(i)| \le n - 1$, and $m \mapsto (m(1), \dots, m(n))$ injects $M$ into $\prod_{i=1}^n R(i)$, giving $|M| \le (n - 1)^n$. **Airtight.**
- **Case 2 (fails co-accessibility for every $\emptyset \neq F \subsetneq Q$, $n \ge 2$):**
  - Since $\mathrm{id}_Q \in M$ and $M$ is closed under composition, $G_M$ is reflexive and transitive. Its condensation DAG on SCCs has $t \ge 1$ sink SCCs $S_1, \dots, S_t$, each invariant under every $m \in M$, with every $q \in Q$ having a directed path (hence direct arc) to at least one $S_j$.
  - $t = 1$ contradicts failure of co-accessibility via $F = S_1$ (if $S_1 \subsetneq Q$) or $F = \{1\}$ (if $S_1 = Q$, valid since $n \ge 2$). Hence $t \ge 2$.
  - Picking two disjoint sink SCCs $S_1, S_2$ of sizes $a, b \ge 1$ ($a + b \le n$) yields $|M| \le a^a b^b n^{n - a - b}$.
  - Discrete strict convexity of $\phi(x) = x \ln(x/n)$ on $\{1, \dots, n - 1\}$: for $2 \le x \le n - 2$, Bernoulli's inequality $(1 - 1/x^2)^{x-1} \ge 1 - (x - 1)/x^2$ gives
    $$\exp(\phi(x+1) - 2\phi(x) + \phi(x-1)) = \left(1 - \frac{1}{x^2}\right)^{x-1}\left(1 + \frac{1}{x}\right)^2 \ge \frac{(x^2 - x + 1)(x^2 + 2x + 1)}{x^4} = 1 + \frac{x^3 + x + 1}{x^4} > 1.$$
    Exact algebraic identity verified by hand and script. For $n \in \{2, 3\}$, $\{2, \dots, n - 2\}$ is empty and every valid $(a, b)$ already belongs to $\{(1, 1), (1, n - 1), (n - 1, 1)\}$; for $n \ge 4$, strict convexity pushes fixed-$a+b$ maxima to $\{1, a + b - 1\}$ and then pushes $(1, s)$ ($1 \le s \le n - 1$) to $s = 1$ or $s = n - 1$.
  - Boundary checks: at $(1, n - 1)$, $(n - 1)^{n - 1} \le (n - 1)^n$; at $(1, 1)$, $n^{n-2} \le (n-1)^n \iff (n/(n-1))^n \le n^2$ holds with equality at $n = 2$ and for $n \ge 3$ via $(1 + \frac{1}{n-1})^{n-1} = 2 + \sum_{j=2}^{n-1} \binom{n-1}{j}(n-1)^{-j} < 2 + \sum_{j=2}^\infty 2^{-(j-1)} = 3$, giving $(n/(n-1))^n < 3 \cdot \frac{n}{n-1} \le \frac{9}{2} < 9 \le n^2$. **Airtight.**
  - *(Non-blocking stylistic nit: `L38` reuses the variable $s$ for both $a + b$ and the second coordinate of $(1, s)$ with $1 \le s \le n - 1$; unambiguous in context.)*

### (b) Lemma 2 — Small Cases $1 \le n \le 6$ (`PROOF.md L50–55`)
- $n = 1$: $T_1 = \{\mathrm{id}_1\}$ is unique and trim.
- $2 \le n \le 6$: Generators for $V_2^1, V_3^1, V_4^1, V_5^1, V_6^2$ match `reversal-new.tex L247–273` verbatim.
- Independent verification confirmed that for every $n \in \{2, 3, 4, 5, 6\}$, the BFS closure $\langle \alpha_n, \beta_n \rangle$ equals the **exact set-theoretic definition** of $V_n^d$ (`reversal-new.tex L238–245`), has exact size $4, 24, 176, 2110, 32262 > (n-1)^n$ (matching `reversal-new.tex` Table 1), and is strongly connected. **Airtight.**

### (c) Lemma 3 — Universal Lower Bound via $U_{\ell, m}$ for All $n \ge 7$ (`PROOF.md L59–111`)
- Definition of $U_{\ell, m}$ and Holzer–König 2004 Theorem 8 ($U_{\ell, m}$ is $2$-generated whenever $1 < \ell < m$ and $\gcd(\ell, m) = 1$) match `reversal-new.tex L218–226` verbatim.
- Independent check of $U_{\ell, m}$ BFS vs exact set-theoretic definition:
  - $U_{2,3}$ ($n=5$): $|\langle \alpha, \beta \rangle| = |U_{2,3}^{\text{def}}| = 1857$ (matches `reversal-new.tex L487`).
  - $U_{2,5}$ ($n=7$): $|\langle \alpha, \beta \rangle| = |U_{2,5}^{\text{def}}| = 610871$ (matches `reversal-new.tex` Table 1).
  - $U_{3,4}$ ($n=7$): `verify.py`'s `beta_34 = [3, 1, 2, 3, 4, 5, 0]` generates **all** of $U_{3,4}$ (`607285 == |U_{3,4}^{\text{def}}|`), whereas swapping states `1, 2` gives only `590005` (because $m = 4$ is even; Davies' TeX `L231` had a minor typo quoting Krawetz's parity rule as "$\ell$ even" instead of "$\ell$ or $m$ even").
- Coprime $(\ell, m)$ choice (`L67–74`): Verified for all three residue classes ($n$ odd, $n \equiv 0 \pmod 4$, $n \equiv 2 \pmod 4$): $3 \le \ell < m$, $\gcd(\ell, m) = 1$, $m \ge 4$ for all $n \ge 7$; and $\ell \ge 5$, $m \ge (n+1)/2 > n/2$ for all $n \ge 14$.
- Complement upper bounds (`L80–91`):
  - $Q^Q \setminus U_{\ell, m} \subseteq E_1 \cup E_2$, so $|U_{\ell, m}| \ge n^n - |E_1| - |E_2|$.
  - Partitioning $E_1$ by $r = |\gamma(L)|$ into $r = 1$, $r = 2$, and $r \ge 3$ gives the valid bound $|E_1| \le n(n-1)^m + \binom{n}{2} 2^\ell (n-2)^m + \mathbf{1}[\ell \ge 3] n^\ell (n-3)^m = E_{1,\mathrm{ub}}$.
  - Fixing $R_4 \subseteq R$ ($m \ge 4$), the exact indicator identity $\sum_{j=0}^4 (-1)^j \binom{X(\gamma)}{j} = \mathbf{1}[X(\gamma) = 0]$ gives $|E_2| \le \sum_{j=0}^4 (-1)^j \binom{4}{j} (n-j)^n = E_{2,\mathrm{ub}}$.
- Exact integer cases $7 \le n \le 13$ (`L93`): Directly verified exact inequality $E_{1,\mathrm{ub}} + E_{2,\mathrm{ub}} + (n-1)^n < n^n$ (indeed holds for all $7 \le n \le 50$).
- Analytic bound for all $n \ge 14$ (`L95–109`):
  - Every elementary step checked line by line: $(1 - 1/n)^n \le e^{-1}$; $n(n-1)^m/n^n < n^{1-\ell} \le n^{-4} < 1/196$; $\binom{n}{2}2^\ell(n-2)^m/n^n < \frac{n^2}{2}(2/n)^5 = 16/n^3 \le 16/14^3$; $(1-3/n)^m \le e^{-3m/n} < e^{-3/2}$; for $j \in \{1, 3\}$, $\ln(1 - x) \ge -x - \frac{x^2}{2(1-x)}$ ($0 < x < 1$) and $e^{-u} \ge 1 - u$ yield $(1 - j/n)^n \ge e^{-j}(1 - \frac{j^2}{2(n-j)})$, bounded below at $n \ge 14$ by $\frac{25}{26} e^{-1}$ and $\frac{13}{22} e^{-3}$.
  - By Taylor's theorem with Lagrange remainder for $e^{-t}$, $S_{2K+1}(-x) < e^{-x} < S_{2K}(-x)$ holds unconditionally for every $K \ge 0$ and every $x > 0$.
  - Independent exact `fractions.Fraction` evaluation (`K = 12`) confirms both the uncombined (`verify.py`) and combined (`indep_check_check-2.py`) upper bounds equal $\approx 0.89967043 < 0.90 < 1$. **Airtight.**

### (d) Main Theorem (`PROOF.md L117–121`)
Combining Lemma 1 (contrapositive) with Lemmas 2–3 proves that for every $n \ge 1$, every maximum-size $2$-generated transformation monoid $M \le T_n$ satisfies $|M| > (n - 1)^n$ (for $n \ge 2$) and hence is both accessible from some $q_0 \in Q$ and co-accessible for some $\emptyset \neq F \subsetneq Q$, resolving Open Problem 3 affirmatively and completing the reduction in `Theorem thm:kn`. **Airtight.**

---

## 3. Verifier Execution & AST Purity Audit

Executed both verification scripts directly (`OMP_NUM_THREADS=1`) and ran an independent AST scan:

| Script | Exit | AST Purity (`floats`, `divs`, `fcalls`, `rands`) | Notes |
|---|---:|---|---|
| [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/davies-1705.07150-trim-dfa-monoid/verify.py) | `0` | `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]` (`fdivs=[62,64,66,108,137,137]`) | Suites 0–3 PASS (`V_2^1..V_6^2`, `U_{2,5}=610871`, `U_{3,4}=607285`, `n=7..13` exact, `n>=14` exact `< 9/10`). Independently verified `e1_lo % 26 == 0` and `e3_lo % 22 == 0` at `L137` (exact divisibility). |
| [`notes/indep_check_check-2.py`](file:///Users/kolinhuang/Documents/open-math/targets/davies-1705.07150-trim-dfa-monoid/notes/indep_check_check-2.py) | `0` | `floats=[]`, `divs=[]`, `fdivs=[]`, `fcalls=[]`, `rands=[]` | All 4 independent checks PASS (Lemma 1 convexity & triangle bounds $n=2..30$, Lemma 2 exact BFS + `trim_both`, Lemma 3 coprimality $n=7..300$ & exact integer inequality $n=7..50$, Lemma 3 exact Taylor `< 0.8998 < 0.90`). |

---

## 4. Novelty & Literature Audit (2004–2026)

- **Holzer & König (2004)** (*TCS* **327**(3):319–347, `DOI:10.1016/j.tcs.2004.04.010`, merging *DLT 2002* LNCS 2450 & *DLT 2003* LNCS 2710) and **Krawetz, Lawrence & Shallit (2005)** (*IJFCS* **16**(3):547–563, `arXiv:math/0306416`) established the $V_n^d$ ($n \le 6$) and $U_{\ell, m}$ ($n \ge 7$ prime) maximality results, but left maximality for composite $n \ge 8$ open. Both Shallit and Brzozowski proofread `arXiv:1705.07150v2` (`L682`), and Davies still explicitly stated the trim-DFA reduction gap as Open Problem 3 in `arXiv:1705.07150v2` (2017), *CIAA 2018* (LNCS 10977), and her 2019 Waterloo PhD thesis (`hdl:10012/15203`, switching *"trim DFA"* to *"accessible DFA"* in Theorem 6.3.8 while noting the reduction gap remained open).
- **2018–2026 checks:** Crossref (`10.1007/978-3-319-94812-6_12`: `is-referenced-by-count: 0`), web searches on `1705.07150`, Davies' thesis, and `"largest 2-generated transformation monoid"` + `"trim"`/`"accessible"` found no prior resolution of Open Problem 3 (`LandBoat0610/dfao_reversal` addresses only Open Problem 1, $k \ge 3$ unreachability of $k^n$).

---

## 5. Mandatory Pre-Promotion Actions & `RESULTS.md` Disclosures

1. **Required citation fix before promotion:** Update `LNCS 10952` -> `LNCS 10977` in [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/davies-1705.07150-trim-dfa-monoid/TARGET.md#L3) and [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/davies-1705.07150-trim-dfa-monoid/TARGET.md#L38).
2. **Mandatory `RESULTS.md` disclosures:**
   - Label explicitly as internal automated verification, not peer review.
   - Disclose that the Springer *CIAA 2018* (LNCS 10977) VoR PDF and Elsevier *TCS* 2004 (`10.1016/j.tcs.2004.04.010`) PDF are paywalled and were not bypassed (proof and statement audited verbatim against cached `arXiv:1705.07150v2` TeX and public metadata); UWSpace/DBLP Anubis PoW gates were not bypassed; OpenAlex/Semantic Scholar citation queries returned limited/empty hits due to indexing/rate limits.
