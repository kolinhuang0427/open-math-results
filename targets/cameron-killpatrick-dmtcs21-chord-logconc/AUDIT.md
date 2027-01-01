# Independent Blind Audit: Cameron–Killpatrick Conjecture 1

- **Target:** [TARGET.md](TARGET.md)
- **Proof:** [PROOF.md](PROOF.md)
- **Verifier:** [verify.py](verify.py)
- **Verdict:** **`PASS`** (0 blocking or mathematical defects; 2 minor non-blocking cleanup notes recorded below)

## Executive Summary

[PROOF.md](PROOF.md) provides a completely self-contained, elementary, unconditional proof of Conjecture 1 from Naiomi T. Cameron and Kendra Killpatrick (*Statistics on Linear Chord Diagrams*, *DMTCS* Vol. 21:2, #11, 2019, published 2020-01-23, `doi:10.23638/DMTCS-21-2-11`), proving the stronger statement that $a_{n, s} := s!\, L_{n, s}$ is strictly log-concave for all $n \ge 4$ and hence $L_n(q)$ is strictly log-concave for all $n \ge 3$ and log-concave for all $n \ge 0$. Every algebraic identity, boundary case ($n = 0, 1, 2, 3$; $s = 0$; $s = n - 2, n - 1, n$; $s > n$), analytic inequality, and side remark (including the global minimum $\frac{16}{15}$ of the analytic lower bound at $(n, s) = (4, 0)$ and the Table (2) typo at $L_{8, 0}$) has been independently verified. Literature checks across all citing papers (2019–2026) and OEIS `A079267` confirm no prior proof of Conjecture 1.

---

## 1. Primary-Source Verification (*DMTCS* VoR & `arXiv:1902.09021v4`)

Verified directly against the compiled published *DMTCS* Version of Record PDF (`https://dmtcs.episciences.org/en/articles/5211/download`, 10 pp., SHA-256 `28d385d2b0dd56c320181fc69f35712a43b88346533bf8fa8fb5caf11e12f449`), `arXiv:1902.09021v4` (byte-for-byte identical SHA-256), and Crossref metadata:

- **Metadata (PASS):** Authors (Naiomi T. Cameron, Kendra Killpatrick), title (*Statistics on Linear Chord Diagrams*), journal (*Discrete Mathematics and Theoretical Computer Science*, Vol. 21:2, #11, pp. 1–10, 2019), received/revised/accepted dates (`26th Feb. 2019`, `5th Jan. 2020`, `7th Jan. 2020`), Crossref publication date (`2020-01-23`), license (CC BY 4.0, PDF p. 1), and DOI (`10.23638/DMTCS-21-2-11`) all match verbatim.
- **Verbatim Conjecture 1 (PASS):** Located in Section 2 (*A Generalized Narayana Triangle*), PDF p. 5:
  `Conjecture 1. The coefficients of $L_n(q)$ form a log-concave sequence.`
  Both [PROOF.md](PROOF.md) L15–L17 and [TARGET.md](TARGET.md) L34 reproduce this verbatim.
- **Definitions, Theorem 2, and eq. (4) (PASS):** Linear chord diagram, short chord $\{i, i+1\}$, $L_{n,s}$, $L_n(q) = \sum_{s=0}^n L_{n,s} q^s$, OEIS `A079267`, and recurrence (4) on PDF p. 5 ($L_{n,s} = L_{n-1,s-1} + (2n-2-s)L_{n-1,s} + (s+1)L_{n-1,s+1}$ with $L_{0,0} = 1$, $L_{n,s} = 0$ for $s < 0$ or $s > n$, citing Krasko and Omelchenko 2017) match the VoR PDF exactly.
- **Table (2) verification (PASS):** All 45 entries in VoR PDF p. 2 Table (2) ($0 \le n \le 8$, $0 \le s \le n$) were independently recomputed from eq. (4). Every entry matches except $(n, s) = (8, 0)$, where VoR Table (2) prints `72135` instead of the true value `721315` (confirming [PROOF.md](PROOF.md) L23 and L142).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Recurrence (1) for $a_{n,s} = s!\, L_{n,s}$ (L25–L27, PASS):** Multiplying eq. (4) by $s!$ gives $a_{n,s} = s\, a_{n-1,s-1} + (2n-2-s)\, a_{n-1,s} + a_{n-1,s+1}$ for all $n \ge 1$ and all $s \ge 0$. Checked at $s = 0$ ($0 \cdot a_{n-1,-1} = 0$) and at $s > n$ (where $a_{n,s} = 0$ and all three indices $s-1, s, s+1 > n-1$ give $0$ on the RHS), so eq. (1) holds unconditionally for all $n \ge 1, s \ge 0$ as invoked in Lemma 1.
- **Step 1 — Positivity for $n \ge 2$ (L33–L41, PASS):** Rows $n = 0, 1, 2, 3$ ($1$; $q$; $1+q+q^2$; $5+6q+3q^2+q^3$) match eq. (4). For $n \ge 3$ and $0 \le s \le n$, all coefficients in (1) are nonnegative with $2n - 2 - s \ge n - 2 \ge 1$ (giving strict positivity for $0 \le s \le n - 1$) and $s = n \ge 3$ (giving strict positivity for $s = n$). Thus $a_{n,s} > 0$ and $L_{n,s} > 0$ for all $n \ge 2, 0 \le s \le n$.
- **Step 2 — Lemma 1: $D_{n,s} = 0$ for $n \ge 0, s \ge 0$ (L43–L80, PASS):**
  - Base case $n = 0$: $D_{0,0} = 2(0)(1) - (-2)(0) - 0 = 0$ and $D_{0,s} = 0$ for $s \ge 1$.
  - Inductive step ($n \ge 1, s \ge 0$): Defining $D_{n,s}$ for $s \ge -1$ (L45) ensures $D_{n-1,-1}$ is well-defined and killed by the factor $s = 0$ when $s = 0$. All five polynomial coefficients of $a_{n-1, s+k}$ ($k \in \{-1, 0, 1, 2, 3\}$), including every intermediate expansion printed on L68–L77, were checked by hand and symbolically in $\mathbb{Z}[n, s]$:
    - $k = -1$: $2s(n - s)$;
    - $k = 0$: $4n^2 - 8ns - 6n + 3s^2 + 7s + 2$;
    - $k = 1$: $-4n^2 + 4ns + 12n - s^2 - 8s - 8$;
    - $k = 2$: $-4n + 2s + 6$;
    - $k = 3$: $-1$.
  - Inductive hypothesis yields $D_{n,s} = 0$ for all $s \ge 0$.
- **Step 3 — Ratio recursion (2) and Lemma 2 (L82–L104, PASS):**
  - For $n \ge 2$, $r_{n,s} = a_{n,s+1}/a_{n,s} > 0$ ($0 \le s \le n-1$) and $r_{n,n} = 0$. Dividing $D_{n,s} = 0$ by $a_{n,s} > 0$ holds both for $0 \le s \le n-2$ and for $s = n-1$ (where $a_{n,n+1} = 0 = r_{n,n-1} r_{n,n}$), with denominator $2n-2-s+r_{n,s+1} \ge n-1 \ge 1 > 0$.
  - Upper bound $r_{n,s} \le \frac{2(n-s)}{2n-2-s}$ is immediate from $r_{n,s+1} \ge 0$.
  - Lower bound $r_{n,s} \ge \frac{2(n-s)}{2n-s}$: at $s = n-1$, $\frac{2}{n-1} > \frac{2}{n+1}$; for $0 \le s \le n-2$, the upper bound at $s+1$ gives $r_{n,s+1} \le \frac{2(n-s-1)}{2n-3-s} \le 2$ (equivalent to $n \ge 2$ since $2n-3-s \ge n-1 > 0$), yielding $r_{n,s} \ge \frac{2(n-s)}{2n-s}$.
- **Step 4 — Strict decrease of $r_{n,s}$ and Conjecture 1 (L106–L135, PASS):**
  - Small cases $n = 0, 1, 2, 3$ verified directly ($L_0, L_1$ vacuous; $L_2$ weakly log-concave $1^2 \ge 1$; $L_3$ strictly log-concave $6^2 > 15$ and $3^2 > 6$; note $a_3 = (5, 6, 6, 6)$ is only weakly log-concave, so $n \ge 4$ is sharp for strict log-concavity of $a_{n,s}$).
  - For $n \ge 4$ and $0 \le s \le n-2$, clearing strictly positive denominators and dividing by $2$ reduces $r_{n,s} > r_{n,s+1}$ to eq. (3): $(n-2) + (n-s) r_{n,s+2} - (n-s-1) r_{n,s+1} > 0$.
  - Subcase $s = n-2$: LHS $= (n-2) - \frac{2}{n-1} \ge 2 - \frac{2}{3} = \frac{4}{3} > 0$.
  - Subcase $0 \le s \le n-3$: With $m = n - s - 1 \ge 2$, Lemma 2 bounds on $r_{n,s+2}$ (lower) and $r_{n,s+1}$ (upper) give $(n-s) r_{n,s+2} - (n-s-1) r_{n,s+1} \ge -\frac{2(m^2+2m+s-1)}{(2m+s)(2m+s-1)}$. The polynomial identity $(2m+s)(2m+s-1) - (m^2+2m+s-1) = m(3m-4) + s(4m+s-2) + 1 > 0$ (as $m \ge 2, s \ge 0$) forces the subtracted fraction to be strictly less than $2 \le n-2$, proving LHS(3) $> 0$.
  - Deduction of Conjecture 1: for $n \ge 4$ and $1 \le s \le n-1$, $r_{n,s-1} > r_{n,s}$ gives $s L_{n,s}^2 > (s+1) L_{n,s-1} L_{n,s+1} > s L_{n,s-1} L_{n,s+1}$ (since $L_{n,s-1}, L_{n,s+1} > 0$), so $L_{n,s}^2 > L_{n,s-1} L_{n,s+1}$.
- **Section 3 side remarks (L139–L143, PASS):**
  - L141 global analytic minimum $\frac{16}{15}$ at $(n, s) = (4, 0)$ ($m = 3$): verified **globally for all $n \ge 4, 0 \le s \le n-3$** — for $m \ge 3, s \ge 0$, $14(2m+s)(2m+s-1) - 30(m^2+2m+s-1) = (m-3)(26m-10) + s(56m+14s-44) \ge 0$ (with equality uniquely at $m=3, s=0$, i.e., $(4, 0)$), and for $m = 2, s \ge 1$ the fraction is $\le \frac{4}{5} < \frac{14}{15}$, so the analytic lower bound is $\ge (n-2) - \frac{14}{15} \ge \frac{16}{15}$ globally!
  - L141 exact values $\frac{676}{287}$ at $(4, 0)$ and minimum $\frac{4}{3}$ at $(4, 2)$ over $4 \le n \le 160$: verified exact.
  - L143 scope: real-rootedness is explicitly not claimed (and indeed fails already for $L_2(q) = 1 + q + q^2$).

### Literature & Novelty Check

Checked all 5 OpenAlex citing works of `doi:10.23638/DMTCS-21-2-11` / `arXiv:1902.09021` — Marmor (2024, *Algebr. Comb.*, `doi:10.5802/alco.351`, `arXiv:2307.09894v2`, proving Schur-positivity of short chords and noting via McSorley–Feinsilver 2001 that $L_n(q) = \theta_n(q-1)$ is the shifted reverse Bessel polynomial), Efimov (2022, 2024), Young (2019, `arXiv:1905.13165`), and Ma–Kitaev–Yeh–Yeh (2026, `arXiv:2601.20665v2`, citing Cameron–Killpatrick only for LR pairs) — as well as OEIS `A079267` (updated March 2026) and related recent works (`arXiv:2412.03449`, `arXiv:2408.17232`). None proves Conjecture 1.

---

## 3. Verifier Audit (`verify.py`)

Executed `.venv/bin/python -u -B -W error targets/cameron-killpatrick-dmtcs21-chord-logconc/verify.py` across `PYTHONHASHSEED=1, 2`:

- **SHA-256 & AST nodes (PASS):** `6cb5e637df3f581e36bb21192e7a432b6ea27dd194fa4c5469bbf6de1e781f66` (prefix `6cb5e637`, matching [PROOF.md](PROOF.md) L143 and [TARGET.md](TARGET.md) L49) and `5022` AST nodes (exact match).
- **Execution & determinism (PASS):** `RC=0` with zero warnings and identical stdout on both seeds:
  ```text
  SUITE1_CHORDS=PASS bf_diagrams=1069 L8_0=721315 typo_72135_caught=OK
  SUITE2_SYMB_POLY=PASS identities=11 k0_exact=OK step4_exact=OK
  SUITE3_EXACT_100=PASS D_zero=5353 pos=5148 sand=5049 rec2=5049 strict_a=4947 strict_L=4949 weak_L=1 Dm1_nz=100 a3_sharp=OK
  SUITE4_SHARPNESS_160=PASS lhs_4_0=676/287 min_lhs=4/3@(4, 2) min_bound=16/15@(4, 0)
  ALL_CHECKS_PASSED
  ```
- **Purity & contract compliance (PASS):** Imports strictly `ast` and `signal`; zero `float`/`complex`/`/`/`**`/`pow`; `signal.alarm(30)`; self-AST audit `ast_audit(__file__)`; no CLI flags / `sys.argv`; zero `__pycache__` or `.pyc` files. All assertions match [PROOF.md](PROOF.md) and the paper.
- **Non-blocking nit V1 ([verify.py](verify.py) L13–L14):** The module docstring says `Suite 3: Exact integer computation of L_{n,s} and a_{n,s} = s! L_{n,s} for n = 0..160: D_{n,s} = 0 ...`, whereas `suite3_exact_sequences()` runs `max_n = 100` (and prints `SUITE3_EXACT_100=PASS`) while `suite4_sharpness_160()` builds `a_rows` up to `160`. Cosmetic docstring mismatch only; no assertion or mathematical claim is affected.

---

## 4. Formatting, Scope, and Hygiene Audit

- **[PROOF.md](PROOF.md) (143 lines, PASS):** Balanced math delimiters (`40` `$$`, `432` single-`$`); valid relative links `[TARGET.md](TARGET.md)` and `[verify.py](verify.py)`; zero local-filesystem URI links or absolute home paths; zero internal pipeline leaks (`#11` on L3 is the *DMTCS* article number); honest scope and non-claims.
- **Non-blocking note T1 ([TARGET.md](TARGET.md) body L36, L40, L47, L49, L54):** Outside the mandatory YAML frontmatter keys on L3–L4 (which are standard repository index metadata and not flagged), the body of [TARGET.md](TARGET.md) still carries internal novelty-stage and draft-resolution section headings; consider normalizing those body headings if [TARGET.md](TARGET.md) is published externally.
