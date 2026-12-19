# Blind Adversarial Audit (Round 2 — Final) — `ssw-2003-q11-cipp-reed-solomon`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, blind to author scratch notes)
- **Target:** `targets/ssw-2003-q11-cipp-reed-solomon/`
- **Primary Sources Inspected Directly:**
  - Alice Silverberg, Jessica Staddon, & Judy L. Walker, *"Applications of List Decoding to Tracing Traitors"* (*IEEE Trans. Inf. Theory* **49**(5):1312–1318, May 2003; `DOI:10.1109/TIT.2003.810630`; verbatim Theorem 8 and Question 11 verified via UNL Digital Commons search snippets — Cloudflare gate not bypassed).
  - `tools/.arxiv_cache/eprint/2103.02341.src` (`ippv1.tex` L142–156, L307–311), `1311.2346.src` (`main.tex` L135–175), `1208.2076.src` (`main.tex` L114–155).
- **Files Audited (Blind):** `TARGET.md`, `PROOF.md` (Round 1 and patched Round 2), `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-4.md`.
- **Verdict:** **`PASS`** (both Round 1 wording defects and both optional polishes resolved cleanly; zero remaining defects).

---

## 1. Exact Statement & `CHARTER.md` L15 Verification — **PASS**

- **SSW03 Question 11 (verbatim):** *"Is it the case that $d > r - r/c^2$ for all $c$-IPP Reed–Solomon codes of length $r$ and minimum distance $d$?"*
- **SSW03 Definition of Reed–Solomon code (Theorem 8, verbatim):** Evaluations at an arbitrary $r$-element subset $T \subseteq \mathbb{F}_q$ of all polynomials over $\mathbb{F}_q$ of degree at most $s = k - 1$ (indeed, Theorem 8 itself takes $T \subset \mathbb{F}_q$ of size $r = c^2 s$ inside an arbitrarily large extension $\mathbb{F}_q$, as independently confirmed by `2103.02341/ippv1.tex` L307–311).
- **Counterexample match:** $C = \mathrm{RS}_T[15, 5, 11]_q$ with $T \subset \mathbb{F}_q^*$, $c = 2$, $r = 15$, $k = 5$, $d = 11 < 11.25 = 15 - 15/2^2$, $q = 31{,}531{,}627$ prime (and any $q = p^m > 31{,}531{,}606$ with $p \notin \{2, 3, 7, 11\}$) directly refutes Question 11 verbatim (and the general-RS versions of `2103.02341` Questions 1–2), while transparently distinguishing the narrower full-length $r = q - 1$ regime of `1311.2346`/`1208.2076`. **`CHARTER.md` L15: PASS.**

---

## 2. Round 2 Patch Verification — **PASS**

Checked line-by-line in patched `PROOF.md`:
1. **`PROOF.md` L25:** Now accurately states $(r, k, c) = (15, 5, 2)$ is the smallest parameter triple with $3(k-1) + 3 \le r < 4(k-1)$ (ruling out triangles, giving $|T_4| \ge 3$ equations for the $3$ unknowns $(-\alpha, \beta, \gamma)$, and strictly satisfying $d < r - r/4$, with $(12, 4, 2)$ attaining equality $d = r - r/4$).
2. **`PROOF.md` L107:** Now accurately states *"Define three polynomials of degree at most $4$:"* for $a := 0$, $z := P_{A_0}$, $b := P_{A_0} + \lambda P_{B_0}$.
3. **`PROOF.md` L63 & L123:** Cleaned up exact $a \leftrightarrow b$ exchange and added $\operatorname{ord}(\alpha) \ge 15$ for distinctness of the $15$ powers.

---

## 3. Complete Mathematical Audit & Independent Verification of `verify.py` — **PASS**

- **Theorem 1, Step 1 (Claim 1, L29–74):** Exact symmetry of $\Delta$, exact partition count $|\Pi_{15}| = \frac{15!}{(4!)^3 (3!)^2} = 2{,}627{,}625$, exhaustive 3-case analysis (Case 1: $|T| \le 8 < 15$; Case 2: triangle $\implies |T| \le 12 < 15$; Case 3: disjoint pairs $\implies$ partition sizes $\{4,4,4,3\}$, Klein $4$-group transitivity, $d - b = -\alpha P_{T_1} + \beta P_{T_2} + \gamma P_{T_3}$ vanishing on $T_4 \implies \Delta = 0$).
- **Theorem 1, Step 2 (L75–105):** Exact homogeneity degree $12$ of $\Delta_\pi(\mathbf{x})$, independent hand recomputation of every entry of $M$ and $\det M = 24^3 \cdot 39424 = 2^{18} \cdot 3^3 \cdot 7 \cdot 11 = 544{,}997{,}376$, non-vanishing mod every $p \notin \{2, 3, 7, 11\}$, exact total degree $\deg F = 105 + 12 \cdot 2{,}627{,}625 = 31{,}531{,}605$, exact Schwartz–Zippel threshold $q - 1 \ge 31{,}531{,}606 > \deg F$ on $S = \mathbb{F}_q^*$, and primality of $q = 31{,}531{,}627$.
- **Theorem 1, Step 3 (L106–116):** $\lambda$ exclusion over $A_1 \cup B_1$ ($7 < q - 1$ values) guarantees $b(t) \ne 0$ on all four blocks $A_0, A_1, B_0, B_1$, yielding $|I(a, w)| = 8$, $|I(b, w)| = 7$, $|I(z, w)| = 8$ with $z \notin \{a, b\}$, so $C$ is not $2$-TA.
- **Remark 1 (L123) & Proposition 2 (L124–129):** Independently verified Remark 1's proportionality factor $\alpha^{4(13-j)-26}$ and every algebraic step of Proposition 2's Rédei norm-1 torus construction (including $a(b-1) < r'$, exact $\beta^2$ cancellation, $\mathbb{F}_q$-linear independence of $f_s, g_s$, automatic $s < q - 1$, coset separation $\beta^{-2} = g^{-2} \notin C_4$ for $r' = 4, s \ge 3$, and exact ceiling match $\lceil q/4 \rceil = \lceil (q-1)/4 \rceil = (q+1)/4 = s$).
- **`verify.py` re-run & AST audit:** `.venv/bin/python -B -W error -u targets/ssw-2003-q11-cipp-reed-solomon/verify.py` → **exit `0`**, Suites 1–5 `ALL SUITES PASSED`; external AST audit `floats=[]`, `divs=[]`, `calls=[]` (`math.factorial` & seeded `random.Random` test helpers only — zero floating-point arithmetic).

**Final Verdict: `PASS`.** Ready for Gate 3 independent novelty audit (by a watcher strictly distinct from Gate 2's `watch-4`).
