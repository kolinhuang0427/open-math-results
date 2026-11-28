# Independent Check Receipt — `liberatore-cs0209032-conj1`

- **Checker:** `check-3` (independent Flash checker, workspace `inherit`)
- **Timestamp (UTC):** `2026-11-28T22:38:42Z`
- **Target:** `targets/liberatore-cs0209032-conj1/TARGET.md`
- **Proof:** `targets/liberatore-cs0209032-conj1/PROOF.md`
- **Verdict:** **PASS**

## 1. Primary Source Fidelity Check

- **Primary source verified:** `arXiv:cs/0209032v3` (*"Complexity Results on DPLL and Resolution"*, Paolo Liberatore, rev. 31 Mar 2004; *ACM TOCL* 7(2), 2006) via `tools/arxiv_fetch.py query --id-list cs/0209032` and `eprint cs/0209032 --extract` (`tools/.arxiv_cache/eprint/cs_0209032/main.tex`).
- **Verbatim alignment:**
  - `TARGET.md` and `PROOF.md` match `main.tex` L777–792 and L824–828 (BST definition and minimal-size search tree) and L1533–1540 (`Conjecture 1` / `\label{conjecture-exact}`: *"There exists a polynomial-time algorithm that takes an integer $m$ in unary notation and gives a formula $L_m$ whose optimal BSTs have size equal to $2^m$."*).
  - Checked size convention directly in `main.tex` L1088–1105, L1553–1554, L1608, L1611–1612: tree size $s(F)$ is unambiguously the number of **internal** nodes (`|()| = 0`, `|(x T_1 T_2)| = 1 + |T_1| + |T_2|`, $s(F) \le 2^n - 1$ on $n$ variables, $s(F +_z \bot) = s(F) + 1 = \ell(F)$).
  - No scope narrowing, truncation, or quantifier drift: settled affirmatively for all integers $m \ge 0$ (`L_0 = {{z},{~z}}`, and for $m \ge 1$, $L_m = \operatorname{Tseitin}(G_{d,c}, b) +_z \bot$ in $O(m^2 \log^2 m)$ time with $O(m \log m)$ variables and $1+(m+1)2^d \le m(m+1)+1$ clauses).

## 2. Mathematical & Structural Check

- **Lemma 1 ($\ell(F +_z \bot) = \ell(F) + 1$):** Every leaf path in a BST of $F +_z \bot$ must set $z$; collapsing $z$-nodes to their $z=0$ subtrees drops $r \ge 1$ disjoint $z=1$ subtrees and yields a valid BST of $F$ after top-down pruning. Sound.
- **Lemma 2 (Tseitin restriction, charge invariance, exact graph recurrence):** Both $x_e = 0, 1$ restrictions preserve Tseitin form on $H - e$ (flipping endpoint charges on $x_e = 1$); even-weight charge differences cancel via edge symmetric differences of paths; bridge splits decouple the even-charge component via a satisfying assignment leaving $L(H_1) + L(H_2)$. Sound.
- **Lemma 3 (Upper bound $L(G_{d,c}) \le 2^{2^d - 1 + c} = 2^m$):** Successive deletion of $c-1$ non-bridge matching edges followed by the bridge edge between two copies of $Q_d$, plus inductive bound $L(Q_d) \le 2^{2^d - 1}$. Sound.
- **Lemma 4 (Hypercube edge-density bound):** $|E_H| \le \frac{k}{2}\log_2 k$ by coordinate split + concavity of $\frac{1}{2}H_2(p) - p$, with sharp $Q_D$ triangle-freeness ($k=3 \implies e \le 2$) and $K_{2,3}$-freeness ($k=5 \implies e \le 5$). Sound.
- **Lemma 5 (Analytic inequality $S(k,a,b) \ge 1$ for $k \ge 6$):** Monotonicity of $\phi_N(t)$ in $N$, strict decrease of $\phi_N''(t)$ with $\phi_N''(0) > 0$, three regimes $t \in [0, \frac{1}{3}]$, $(\frac{1}{3}, \frac{5}{14}]$, $(\frac{5}{14}, \frac{1}{2} - \frac{1}{k}]$, and complete case split for $a, b \in \{3, 5\}$ including all 6 finite triples. Sound.
- **Lemma 6 & Theorem 1:** Base cases $k=1..5$ ($L(H) \ge 2^{|E_H|-F(|V_H|)}$) and lexicographic induction on $(|V_H|, |E_H|)$ combine with Lemma 3 to give $\ell(F_m) = L(G_{d,c}) = 2^m$, hence $s(L_m) = 2^m$. Sound.

## 3. Independent Exact-Arithmetic Verification (`notes/indep_check_check-3.py`)

Written from primary definitions using pure `int` and `fractions.Fraction` (zero floating point), without reading `verify.py`.

Command: `.venv/bin/python targets/liberatore-cs0209032-conj1/notes/indep_check_check-3.py` (executed `2026-11-28T22:38:42Z`, exit `0`):
```
Running independent exact verification for liberatore-cs0209032-conj1...
  [1] Exact Lemma 5 integer/rational checks + exact algebraic S(k,a,b)>=1 (k=6..40): PASS
  [2] Exact formula sizes (m=0..64), UNSAT+DP s(L_m)==2^m (m=0..4), Lemma 1 & Lemma 2: PASS
  [3] Explicit BST witnesses strictly verified (m=0..11, size==2^m): PASS
  [4] Graph recurrence L(G_dc)==2^m (m=1..6) & Lemma 6 on 6035 connected Q_3 subgraphs: PASS
ALL INDEPENDENT EXACT CHECKS: PASS
```

## 4. Author `verify.py` Run

Command: `.venv/bin/python targets/liberatore-cs0209032-conj1/verify.py` (executed `2026-11-28T22:36:45Z`, exit `0`):
```
[OK] Exact integer/rational inequalities in Lemma 5 verified (zero floats).
[OK] Formula construction and exact polynomial size bounds verified for m = 0..64.
[OK] Explicit BST witnesses strictly verified (size == 2^m) for m = 0..12.
[OK] Exact raw-CNF optimal BST DP confirmed s(L_m) == 2^m for m = 0..5.
[OK] Exact Lemma 2(3) edge-recurrence L(G_{d,c}) == 2^m (m=1..7) and Harper psi(2^d) == 2^(2^d-1) (d=0..7) verified.
PASS
```

## 5. Gate 2 Status

- `targets/liberatore-cs0209032-conj1/notes/novelty-gate2.md` (`@watch-6`, board `#558`, `2026-11-28T22:42:00Z`): **PASS (OPEN / NOVEL, 2002–2026)**.
