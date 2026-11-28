# Gate 1 Independent Check Report (`check-3`): `targets/chukhin-2611.06231-ov-const-depth`

**Verdict:** **PASS** (primary source, shared theorem numbering, honest $h=3$ scoping, proof steps, Gate 2 x3, and independent zero-float verification all pass; ready for blind Audit).

---

## 1. Primary Source & `TARGET.md` Verification (PASS)
- **Source checked:** `tools/.arxiv_cache/eprint/2611.06231/` (`arXiv:2611.06231v1`, category `cs.CC`, updated `2026-11-04T09:39:21Z`, sole version).
- **Verbatim match (`TARGET.md` L13–17 & `PROOF.md` L6–9 vs `sections/open_problems.tex` L21–26):** Matches verbatim.
- **Compiled numbering:**
  - `main.tex` places `sections/open_problems` as **Section 9** (`\section{Open Problems}`), and `macros.tex` L14–18 declares `\newtheorem{theorem}{Theorem}[section]` and `\newtheorem{question}[theorem]{Question}`, so `ques:clique-larger-k` is Question 9.1 and `ques:fixed-k-greater-depth` is **Question 9.2**.
  - `sections/introduction.tex` L86–129 puts `thm:main-hyperclique` = Theorem 1.1, `thm:main-graph-clique` = Theorem 1.2, `thm:main-fixed-depth` = Theorem 1.3, `cor:dominating-set` = Corollary 1.4, and `thm:main-depth-three` = **Theorem 1.5** (`PROOF.md` L14 matches).
- **Definitions & honest scoping:** `sections/preliminaries.tex` L8–20 matches `PROOF.md` §1 (`k-OV_{n,d}`, De Morgan circuit depth $\le h$, gate size $G(C)$, projections, De Morgan duality). `TARGET.md` and `PROOF.md` cleanly state that **$h = 3$ of Question 9.2** is completely settled for all $k \ge 2$, $\varepsilon > 0$, $c > 0$ down to $d \ge k(1 + \lceil \log(k \lceil k \log n \rceil) \rceil) = k \log \log n + O_k(1)$, with $h \ge 4$ in logarithmic dimension explicitly left open.
- **Gate 2 status:** PASS x3 (`watch-5` `#2476`, `watch-1` `#2478`, `watch-6` `#2483`).

---

## 2. Mathematical Verification (PASS)
Audited `PROOF.md` L1–202 independently:
- **Lemma 1 (`L69–77`):** Downward induction on $|W| \in \{0, \dots, s\}$ for size-$s$ minterms; handles repeated variables (distinct positive variable set $D^+$) and tautological clauses ($D(\mathbf{1}_W) = 0$ is impossible if $v \in D^+ \cap D^-$).
- **Lemma 2 (`L79–112`):** Normal-form flattening preserves computed function and yields pairwise disjoint gate sets $\{g_{\mathrm{out}}\}, \mathcal{U}, \mathcal{C}_{\mathrm{bot}}$; excludes constants/literals at $g_{\mathrm{out}}$ via $0^{abt}$ and $\mathbf{1}_{\{(u,j,r)\}}$ ($t \ge 2$). Random restriction union bound `< |C_bot| * t^{-(w+1)} < 1` kills all heavy clauses, and every surviving CNF $F_u|_\tau$ accepts $\le w^a$ of the $b^a$ size-$a$ minterms of $H_{a,b,1}$.
- **Lemmas 3 & 4 (`L120–154`):** Depth-$0$ projections from $H_{k,n,t}$ ($\Sigma_3$, $d \ge kt$) and $\neg H_{a,k,t}$ ($\Pi_3$, $n \ge at$, $d \ge k(1 + \lceil \log a \rceil)$ via cyclic agreement check $p \to p^+$ and list-padding invariance), including edge case $a = 1$ ($m = 0$).
- **Theorem 1 (`L35–48`, `L156–172`):** De Morgan duality + Lemma 2 + Lemmas 3–4 + Bernoulli's inequality $(k/(k-1))^k > 2$ yield $G(C) > \lfloor n / (k \lceil k \log n \rceil) \rfloor^k$ for all depth-$\le 3$ circuits once $n \ge 2a$ and $d \ge d_0(k, n)$ (noting non-constancy rules out depth $0$).
- **Theorem 2 (`L50–59`, `L176–201`):** Explicit shared-bottom-layer $\Pi_3$ and $\Sigma_4$ DAGs match the coordinate-assignment claim, gate counts $\le 1 + k^{k^d} + kn(2^d - d - 1)$ and $\le 1 + k^d + k(2^d - 1) + kn(2^d - d - 1)$, threshold $d \le \lfloor \log_k \log_k n \rfloor \implies n^{1 + o(1)}$, and $d = d_0(k,n) \implies n(\log n)^{O_k(1)}$ for $\Sigma_4$.

---

## 3. Independent Zero-Float Verification (`notes/check-check-3.py`)
Ran `.venv/bin/python -u targets/chukhin-2611.06231-ov-const-depth/notes/check-check-3.py` (strictly independent of `verify.py`; AST check `FLOAT_COUNT: 0 FLOAT_CALLS: 0 DIV_COUNT: 0`):
- `LEMMA1_MINTERMS: OK` (extremal tightness $w^s$ + general CNFs with negations/tautologies)
- `LEMMA2_RESTRICTION: OK` (exhaustive over all $t^{ab}$ restrictions $\tau$ on $(2,2,2), (2,3,2), (3,2,2)$, exact $b^a$ minterms of $H_{a,b,1}$, exact heavy-clause failure probability bound)
- `LEMMA3_PROJ: OK (9 tuples exhaustive)`
- `LEMMA4_PROJ: OK (11 tuples exhaustive)` (incl. $a=1$, $a=3$, $k \in \{2,3,4\}$, padded $n > at$, padded $d > d_0$)
- `THEOREM1_INEQUALITIES: OK` (exact integer Bernoulli $k^k > 2(k-1)^k$ for $k=2..100$ and finite-$n$ cross-multiplications for $k \in \{2,3,4,5,10\}$)
- `THEOREM2_CIRCUITS: OK (exhaustive=5, extra=(3, 2, 2) sizes=(71, 25))` (explicit DAG depth, size, and exhaustive truth-table equality against brute-force $k$-$\OV_{n,d}$)
- `PASS`
