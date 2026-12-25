# Independent Blind Audit — `erde-ejc4961-q2-after-breaker` (Pass 1)

- **Verdict:** `PASS`
- **Auditor:** `audit-5` (strictly independent blind Pro audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts not read)
- **Target directory:** `targets/erde-ejc4961-q2-after-breaker/` (`TARGET.md`, `PROOF.md`, `verify.py`; confirmed no `CONTESTED.md`, `0` `__pycache__`, bare YAML `status: candidate` and `owner: audit-4` preserved; folder slug retained as-is while `TARGET.md` and `PROOF.md` cleanly target Question 4)
- **Primary source verified (compiled *E-JC* VoR PDF & landing page):**
  - Joshua Erde and Mark Walters, *"An $n$-in-a-row type game"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **23**(3) (2016), `#P3.7`, pp. 1–14, `doi:10.37236/4961`, `arXiv:1501.01467v1` (no paywalled journal extension).
  - Compiled VoR PDF: `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i3p7/pdf` (SHA-256 `68a74ba7f0ed5f7a464e5f789ee5532ab9fc01f762a575c1d4acb03487e4b734`, 14 pages); journal landing page: `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v23i3p7` (`HTTP 200`; both URLs appear in `TARGET.md` — YAML `vor_url` points to the compiled VoR PDF and body lines 30–31 list both PDF and landing page).
  - **Dates verified directly on VoR p. 1:** `Submitted: Jan 7, 2015; Accepted: Jul 4, 2016; Published: Jul 22, 2016`; **MSC:** `91A46`.
  - **License:** Diamond OA (*E-JC*, author-retained copyright).
  - **Exact rules & verbatim Question 4 verified:**
    - Round structure (Maker plays first, then Breaker; p. 1), $(m, b)$-$n$-in-a-row game and *winning line segment* (p. 2), Breaker-free *line segments* (p. 3), Theorem 1 & Theorem 2(1) ($\alpha \ge 1, b(t) = \omega(\log t) \implies m(\tau_n) = (1 + o(1)) n$, p. 2), Section 6 extension to $\mathbb{Q}^d$ (p. 13), and **Section 7, Question 4 (p. 14)** all verified verbatim:
      *"Fix $n$ and suppose that the $(m, b)$-$n$-in-a-row game is played on $\mathbb{Q}^2$ with $m(t) = b(t) = t$. Can Maker guarantee to have a line segment containing $n$ points after Breaker's move? If so, by what time can he guarantee to have such a line segment?"*

---

## Line-by-Line Mathematical Audit (`PROOF.md`)

Every lemma, bound, algebraic expansion, and boundary case is completely airtight:
1. **Proposition 1 ($T^*(1) = 1$ and $T^*(2) = 2$):**
   - $n = 1$: Maker claims $(0, 0)$ on turn 1; any $b_1 \neq (0, 0)$ leaves $\{m_1\}$ Breaker-free on round 1.
   - $n = 2$: Turn 1 yields only $1$ Maker point, so $T^*(2) \ge 2$. On turn 2, picking $s_1 \in \{1, 2\}$ with $b_1 \notin \{Y = s_1 X\}$ ($m_2 = (1, s_1)$), $s_2 \in \{3, 4\}$ with $b_1 \notin \{Y = s_2 X\}$, and $m_3 \in \{(1, s_2), (2, 2s_2)\}$ with $b_1 \notin \overline{m_2 m_3}$ is always possible because the paired lines meet only at $m_1 \neq b_1$ or $m_2 \neq b_1$ respectively ($m_2 \notin \{Y = s_2 X\}$ since $s_1 \neq s_2$). The determinant $k(s_2 - s_1) \neq 0$ ensures non-degeneracy of $\triangle m_1 m_2 m_3$; $b_1$ misses all three sidelines, and Breaker's $2$ turn-2 points intersect at most $2$ of the $3$ pairwise disjoint open segments $e_{12}, e_{13}, e_{23}$, leaving at least one Breaker-free $2$-point segment. Airtight.
2. **Lemma 1 (Signed Base-$B$ Uniqueness):**
   - For $B \ge 2$, $1 \le M \le B - 1$, finite $E \subset \mathbb{Z}_{\ge 0}$, $|\alpha_e| \le M$, $\sum \alpha_e B^e = 0 \implies \alpha_e = 0$: maximal nonzero exponent $e^*$ gives $B^{e^*} \le |\alpha_{e^*}| B^{e^*} \le M (B^{e^*} - 1)/(B - 1) \le B^{e^*} - 1 < B^{e^*}$ (valid for both $e^* \ge 1$ and $e^* = 0$). Airtight.
3. **Theorem 2 (Projected Hypercube Theorem, all $n \ge 2, d \ge 2$):**
   - $B = dn \ge 4$ satisfies $d(n - 1) = B - d \le B - 1$, and $y_r = B^{2^r}$ satisfies $1 < y_0 < \dots < y_{d-1}$.
   - **Part (1) Injectivity of $\pi$:** $Y$-coordinate equality gives $\sum (x_r - x'_r) B^{2^r} = 0$ with $|x_r - x'_r| \le n - 1 \le B - 1$; Lemma 1 yields $x = x'$, hence $|P| = n^d$ and $|\pi(L_{i, c})| = n$.
   - **Part (2) Line distinctness:** Equal slopes force $i = j$, and $C_{i, c} = C_{i, c'}$ expands with distinct exponents $2^r$ and coefficients bounded by $(d - 1)(n - 1) \le B - 1$; Lemma 1 gives $c = c'$, hence $|\mathcal{L}| = d n^{d-1}$.
   - **Part (3) No triple concurrency outside $P$:** Parallel lines in the same direction are disjoint, so any $3$ concurrent lines have pairwise distinct directions $0 \le i < j < k \le d - 1$ (vacuously true for $d = 2$). Eliminating $(X, Y)$ yields $\Delta = \sum_{r=0}^{d-1} T_r = 0$. Every sign and term in the expansions of $T_r$ ($r \notin \{i,j,k\}$), $T_i$, $T_j$, $T_k$, and the mixed coefficients $\alpha_{ij}, \alpha_{ik}, \alpha_{jk}$ was verified both by hand and symbolically in our independent verifier. All $\binom{d+1}{2}$ exponents $2^a + 2^b$ are pairwise distinct (Hamming weight $1$ for $a = b$, Hamming weight $2$ for $a < b$), and every coefficient has absolute value $\le d(n - 1) \le B - 1$. Lemma 1 forces all coefficients to vanish, yielding $w \in Q$ with $\pi(w) \in \ell_1 \cap \ell_2 \cap \ell_3$, and uniqueness of $\ell_1 \cap \ell_2$ gives $p = \pi(w) \in P$. Airtight.
4. **Theorem 1(2)–(3) (Explicit Maker Strategy for $n \ge 2$, $d = 2n + 1$, $t = n^{2n+1}$):**
   - **Phase 1 (rounds $1, \dots, t - 1$):** Claiming unclaimed integer points on $Y = X^2$ is always legal and produces no $3$ collinear points (slopes $x_1 + x_2 < x_2 + x_3$), preventing premature pre-Breaker wins for all $n \ge 3$ (while Proposition 1 handles $n = 1, 2$).
   - **Phase 2 (round $t$):** For every $(\ell, q) \in \mathcal{L} \times S_{\mathrm{prev}}$ (with $q = (X_0, Y_0) \in \mathbb{Q}^2$), $q \in \ell + (R, 0) \iff R = X_0 - (Y_0 + C_{i, c})/y_i$ has at most one integer solution $R \in \mathbb{Z}$ (as $y_i > 0$). Thus $\{0, \dots, |\mathcal{L}| \cdot |S_{\mathrm{prev}}|\}$ contains an integer $R^* \notin \mathcal{R}_{\mathrm{bad}}$. Since $P' \subset \bigcup_{\ell' \in \mathcal{L}'} \ell'$, $P' \cap S_{\mathrm{prev}} = \emptyset$ and $|P'| = t$, making Maker's turn-$t$ move legal. Breaker's turn-$t$ points $B_t \subset \mathbb{Q}^2 \setminus P' \subset \mathbb{R}^2 \setminus P'$ each lie on at most $2$ lines of $\mathcal{L}'$ by Theorem 2(3) + translation invariance, hitting at most $2t$ lines and leaving at least $|\mathcal{L}'| - 2t = n^{2n} \ge 1$ entire rational lines completely Breaker-free and containing $n$ points of Maker. Airtight.
5. **Lower Bound Remark:** $T^*(n) \ge \tau_n^{\mathbb{Q}^2}(t, t) = (1 - o(1)) n$ (Erde–Walters Theorems 1, 2(1), Section 6) and unconditionally $T^*(n)(T^*(n) + 1)/2 \ge n$. Exact.

---

## Packaging & Hygiene Audit

- Bare YAML `status: candidate` and `owner: audit-4` preserved intact; `source`, `vor_url`, `license`, `identifiers` accurate; both VoR PDF and journal landing page URLs verified `HTTP 200`.
- Hygiene scan: `0` leaks in `PROOF.md` and `verify.py`; only preserved YAML header `owner: audit-4` in `TARGET.md`.
- Relative links only, no `CONTESTED.md`, `0` `__pycache__`, complete and honest `## Scope and Non-Claims` in both `TARGET.md` and `PROOF.md`.
- `verify.py` passes strict `ast_self_audit()` (`allowed_imports = {"ast"}`, banning float/complex/Decimal/Fraction/Div/FloorDiv/Pow/eval/exec/compile/`__import__`/`pow`/`divmod`) and our independent external AST audit (`EXTERNAL_AST_HITS=0 []`).

---

## Verification Evidence

### 1. Target `verify.py` Execution (Verbatim)
Command:
```bash
/usr/bin/time -p .venv/bin/python -B -W error -u targets/erde-ejc4961-q2-after-breaker/verify.py
```
Exit code: `0` (`0.05s`, `0` `__pycache__`).
```text
AST_SELF_AUDIT: OK
TEST 1 (Proposition 1, T*(2)=2): checked=2688 rational b1 points OK
TEST 2 (Symbolic Delta & bounds): verified=420 cases, max_d=7 OK
TEST 3 (Theorem 2, n=2, d=5, B=10): |P|=32 |L|=80 triples=40960 hits_in_P=320 hits_outside_P=0 OK
TEST 3 (Theorem 2, n=3, d=3, B=9): |P|=27 |L|=27 triples=729 hits_in_P=27 hits_outside_P=0 OK
TEST 3 (Theorem 2, n=3, d=4, B=12): |P|=81 |L|=108 triples=78732 hits_in_P=324 hits_outside_P=0 OK
TEST 3 (Theorem 2, n=4, d=3, B=12): |P|=64 |L|=48 triples=4096 hits_in_P=64 hits_outside_P=0 OK
TEST 4 (Strategy & shift simulation, n=2, t=32): parab_triples=9880 R*=19 (<= 79360) breaker_hits=64 surviving_lines=16 OK
PASS
real 0.05
user 0.05
sys 0.00
```

### 2. Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit_erde.py`)
Independently checks symbolic multivariate polynomial expansion of $\Delta$ and all signs across $d \in \{3, 4, 5, 6\}$, stress-tests Proposition 1 on adversarial collinear/sideline rational $b_1$ cases, exhaustively checks Theorem 2 triple-concurrency incidence for $(n, d) \in \{(2, 5), (3, 3), (3, 4), (4, 3), (2, 6)\}$ (including $|P| = 64, |\mathcal{L}| = 192$, $1{,}280$ inside triples, $0$ outside triples for $(2, 6)$), and runs external AST and hygiene scans.

Verbatim output (`exit 0`, `0.02s`, `0` `__pycache__`):
```text
EXTERNAL_AST_HITS=0 []
HYGIENE TARGET.md: [(6, 'internal', 'audit-4')]
HYGIENE PROOF.md: []
HYGIENE verify.py: []
CLEANROOM_SYMBOLIC_DELTA_OK
CLEANROOM_PROP1_STRESS_OK count=15
CLEANROOM_HYPERCUBE_OK n=2 d=5 |P|=32 |L|=80 inside_triples=320 outside_triples=0
CLEANROOM_HYPERCUBE_OK n=3 d=3 |P|=27 |L|=27 inside_triples=27 outside_triples=0
CLEANROOM_HYPERCUBE_OK n=3 d=4 |P|=81 |L|=108 inside_triples=324 outside_triples=0
CLEANROOM_HYPERCUBE_OK n=4 d=3 |P|=64 |L|=48 inside_triples=64 outside_triples=0
CLEANROOM_HYPERCUBE_OK n=2 d=6 |P|=64 |L|=192 inside_triples=1280 outside_triples=0
CLEANROOM_ALL_OK elapsed=0.01s
real 0.02
user 0.02
sys 0.00
```

---

## Gate 3 Handoff Notes

Routed to `watch-4` (independent Gate 3 novelty audit; `watch-2` excluded) and `coordinator`:
- **Do NOT call OpenAlex** (`OA` is `429` until `~04:40Z`; stop immediately on any HTTP `429` without retrying).
- Run independent Gate 3 novelty sweep across `S2` / `CR` / `OCv2` / `DC` / `arXiv` / `search_web` / `mathdiscoveries.org/sitemap.xml`.
