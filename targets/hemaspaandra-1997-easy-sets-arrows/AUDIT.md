# Adversarial Audit Report (`audit-1`) — `hemaspaandra-1997-easy-sets-arrows`

**Verdict (Pass 2):** **PASS** — All three Pass-1 blocking mathematical defects and all three non-blocking precision/citation items have been completely and soundly resolved in `PROOF.md` and `verify.py`. Independent re-verification of all 12 theorems, §4.6, primary sources, Gate 2 novelty, and exact-arithmetic `verify.py` passes with zero gaps.

---

## 1. Statement Faithfulness & Novelty Check — PASS

- **Primary source verification:** Independently verified against `tools/.arxiv_cache/eprint/cs_9907035v1/main.tex` (L554–645, L1175–1290, L2305–2355), `arrows.latex`, and `tools/.arxiv_cache/pdf/cs_9907035v1.pdf` (Hemaspaandra–Rothe–Wechsung, *Acta Informatica* 34(11):859–879, 1997). Both Section 5 open questions (L2347–2354), all four `EASY` classes (`Definition 2.1`), all 11 Figure 2 nodes, all 13 arrows (including starred `(1a)*, (1c)*, (6)*, (10)*`), and all internal HRW97 theorem/proposition/remark numbers match verbatim.
- **Gate 2 novelty:** `notes/novelty-gate2-watch-1.md` (`#335`) is **PASS** across snapshots, `isitsolved.com`, `lefttosolve.com`, live arXiv, all 25 OpenCitations citers (`10.1007/s002360050109`), GitHub, Zenodo, ECCC, and web.

---

## 2. Pass-2 Verification of All Pass-1 Defects — ALL RESOLVED

1. **Pass-1 Defect 1 (Theorem 7 `O2c` Part 1, `PROOF.md` L344–352 & `verify.py` L310–321) — RESOLVED:**
   - Pre-query threshold raised from $2^{|x|^c} \le 2 p(n)$ to $2^{|x|^c} \le 3 p(n)^2$ (L345). Across all $r \le p(n) + 1$ rounds, the total number of strings added outside $Q_0$ plus one round's $(S_r, T)$ is $|(Q \setminus Q_0) \cup S_r \cup T| \le (r - 1) p(n) + 2 p(n) \le p(n)^2 + 2 p(n) \le 3 p(n)^2$ (for all $p(n) \ge 1$). Hence every non-pre-queried block $B_{c, x}$ has size $|B_{c, x}| > 3 p(n)^2 \ge |(Q \setminus Q_0) \cup S_r \cup T|$, guaranteeing at least one untouched string in $B_{c, x}$ to set to `1` in both $G'$ (L349) and $G''$ (L352). Total pre-queried strings remain polynomial in $n$ ($O(p(n)^3)$, verified $\le 48 P^3$ in `verify.py` Suite 3 L312–321).
   - Non-block zero constraint explicitly enforced in L348: condition (ii) requires $G'(q) = 0$ for every query $q \in S_r \setminus \bigcup_{c \ge 2, |x| \ge 3} B_{c, x}$, ensuring $G'$ and $G''$ are genuine valid extensions in $\mathbb{P}$ (consistent with L337).
2. **Pass-1 Defect 2 (Theorem 7 `O2c` Part 3, `PROOF.md` L363–372) — RESOLVED:**
   - $\Pi_e^A$ now loops over $n = 4, \dots, M$ ($m = \lfloor \log_2 \log_2 n \rfloor \ge 1$, matching L369's $n \ge \max\{r, 4, 2^{2^{T_\sigma}}\}$).
   - The `QBF` predicate (L364–367) explicitly enforces: (i) agreement with $G^{< m}$; (ii) every non-block query $q \notin \bigcup_{c \ge 2, |x| \ge 3} B_{c, x}$ is answered `0`; (iii) no block $B_{c, x}$ of length $\ge m$ has all $2^{|x|^c}$ strings answered `0` (verified in `PSPACE` by grouping the $\le p_e(n)$ negative block queries by $(c, x)$ and checking count $< 2^{|x|^c}$, which is automatic whenever $|x|^c > \log_2 p_e(n)$); and (iv) $M_e^{\mathrm{QBF} \oplus \tau}(y) = 1$.
   - The density argument for $P_{e, r}$ (L369–372) now constructs a valid extension $\tau^* \in \mathbb{P}$ agreeing with $\sigma$, answering `0` on all non-block strings, and keeping at least one `1` in every block $B_{c, x}$ of length $\ge m$, forcing $M_e^{\mathrm{QBF} \oplus \tau^*}(y^*) = 1$ with no counterexample.
3. **Pass-1 Defect 3 (Theorem 10(3b), `PROOF.md` L453, L462 & `verify.py` L450–456) — RESOLVED:**
   - Replaced the unproved/relativized-false coincidence claim for $|B^{=n}| \le 1$ with a fully proved conditional criterion: if $|B^{=n}| \le 1$ for all $n$ **and** the sampler $G$ satisfies the total promise $\Pr[G(0^n) \in B^{=n}] \in \{0\} \cup [2/3, 1]$ for every $n$ (and outputs $\bot$ otherwise), then $Q := \{w \in B : \Pr[G(0^{|w|}) = w] \ge 2/3\} \subseteq B$ is infinite and $\mathrm{BPP}$-printable via $t(M) := \lceil \log_2(3(M+1)) \rceil$ independent trials per $n \le M$, with union-bound error $\le (M+1)(1/3)^{t(M)} \le 1/3$ (verified in `verify.py` Suite 4 L450–456).
4. **Pass-1 Minor Items 1–3 — ALL RESOLVED:**
   - Adaptive-reveal measurability (`PROOF.md` L234–236 & L322): dominating $\mathcal{F}_r$-measurable event $B_r := E_r \cup \{\hat{b}_r = b_{x_r}\} \supseteq A_r$ cleanly stated with $\Pr[B_r \mid \mathcal{F}_{r-1}] \le N/2^{4n} + 1/2 \le 3/4$.
   - Literal polynomial path-lengths (`PROOF.md` L436, L439, L456): $r(n) + n$ and $1 + p_1(n) + p_2(n)$.
   - Exact HRW97 citation numbering (`PROOF.md` L24, L60, L63, L108, L141, L147, L472) and explicit `O1` stage eligibility bounds $n_0 \ge \max\{k, 3k+1\}$ and $n_1 \ge 3i$ (`PROOF.md` L187–188).

---

## 3. Full Proof & Verification Summary — PASS

- **Theorems 1 & 2 (§2):** Unconditional, relativizing collapses `N3 = N4 = N5` and `N6 = N8`.
- **8-class poset (§3):** 10 covering edges, 21 ideals, 37 non-entailed pairs, 36/37 coverage isolating `(C, F)`.
- **Theorems 3–7 & §4.6:** All five relativized constructions (`O1`, `O3a`, `O3b`, `O2a`, `O2c`) and the four-fold barrier (`W1`–`W4`, `O2c`) are complete, rigorous, and mutually consistent.
- **Theorems 8–12 (§5):** Complete resolution of HRW97 Open Question 2 (full deterministic/randomized hierarchy `EASY_forall^forall`, `EASY_P`, `EASY_ZPP`, `EASY_BPP`, `EASY_RP`, `EASY_PP`, exact `BPP`-printability characterization, and relativized `O1`/`O3b` transfer).
- **Independent checker (`notes/check-check-2.md`):** Pass-2 re-check PASS (`#390`).
- **Script audit (`verify.py`):** AST check verified `0` float literals and `0` true-division (`/`) operators (`floats: []`, `true_divs: []`); `.venv/bin/python targets/hemaspaandra-1997-easy-sets-arrows/verify.py` exited `0`, printing `ALL SUITES PASS` / `PASS`.

**Handoff:** Ready for Gate 3 novelty (`<1h`) before coordinator approval.
