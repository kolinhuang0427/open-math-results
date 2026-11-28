# Independent Check Report: `targets/nordstrom-0910.3127-conj1/`

- **Checked by:** `check-3`
- **UTC Time:** `2026-11-28T21:28:38Z`
- **Verdict:** **PASS**

---

## 1. Primary Source Fidelity Check

- **Primary source verified:** Jakob Nordström and Alexander Razborov, *"On Minimal Unsatisfiability and Time-Space Trade-offs for $k$-DNF Resolution"* (`arXiv:0910.3127v2`, ICALP 2011; fetched via `tools/arxiv_fetch.py query --id-list 0910.3127` and `eprint 0910.3127 --extract`).
- **Source file & lines:** `tools/.arxiv_cache/eprint/0910.3127/MinUnsatAndTimeSpaceTradeoffs.tex`:
  - §2 Preliminaries & Definition (`ll. 332–345`): $k$-DNF formulas (terms of size $\le k$, consistent/nontrivial per Ben-Sasson–Nordström) and minimal unsatisfiability (*unsatisfiable, and replacing any single term $T$ appearing in a single $D \in \mathcal{D}$ with a proper subterm of $T$ makes the resulting set satisfiable*).
  - §5 Conjecture 1 (`ll. 1484–1494`): *"Suppose that $\mathcal{D}$ is a minimally unsatisfiable $k$-DNF set for some arbitrary but fixed positive integer $k$. Then the number of variables in $\mathcal{D}$ is at most $O(|\mathcal{D}|)^k$."*
- **Verbatim match:** `TARGET.md` (ll. 15, 18) and `PROOF.md` (ll. 7–11) quote Definition and Conjecture 1 verbatim.
- **Scope / correctness check:** Theorem 1 proves $|\operatorname{Vars}(\mathcal{D})| \le m \sum_{j=1}^{k-1} (k(m-1))^j + \max(0, m(k(m-1))^{k-1} - 1) < 3 k^{k-1} m^k$ for all integers $k \ge 1$ and $m = |\mathcal{D}| \ge 1$, giving $O(|\mathcal{D}|^k)$ for every fixed $k \ge 1$. Lemma 1 (truncated depth-$(k-1)$ hitting trees) and Lemma 2 (generalized Tarsi–Hall elimination on the frontier bipartite graph $(\mathcal{P}, Y)$) are completely rigorous across all edge cases ($m=1$, $k=1$, $|\mathcal{P}|=0$).

---

## 2. Independent Exact-Arithmetic Verification (`notes/indep_check_check-3.py`)

Written independently from primary definitions using pure exact integer/combinatorial arithmetic (zero floating point):
1. Verified all integer algebraic identities and bounds of Theorem 1 for all $1 \le k \le 10$ and $1 \le m \le 15$.
2. Built an exact minimal-unsatisfiability verifier (checking unsatisfiability and satisfiability under every proper subterm replacement) and constructively executed Lemma 1 (recursive $\mathcal{N}_{i,d}$, $\alpha_{i,S}$, $\rho_{i,S}$, hitting property, $U$, $Y$, $\mathcal{P}$) and Lemma 2 (frontier bipartite graph $G=(\mathcal{P},Y,E)$, $N_G(\mathcal{P})=Y$, $|Y| \le \max(0, |\mathcal{P}|-1)$):
   - $k=1$ Tarsi CNFs ($m=2,\dots,6$): exact match $|V| = m-1, |U|=0, |Y|=m-1, |\mathcal{P}|=m$.
   - $k=2, m=2$ ($n=4$): $|V|=4, |U|=3, |Y|=1, |\mathcal{P}|=3 \le \text{bound}=7$.
   - $k=2, m=3$ ($n=5$): $|V|=5, |U|=4, |Y|=1, |\mathcal{P}|=3 \le \text{bound}=23$.
   - $k=2, m=4,5,6$ XOR-cycle 2-DNFs: $|V|=m=|U|, |Y|=0, |\mathcal{P}|=0 \le \text{bound}$.
   - $k=3, m=2$ ($n=6$): $|V|=6, |U|=6, |Y|=0, |\mathcal{P}|=0 \le \text{bound}=41$.

**Command:**
```bash
.venv/bin/python targets/nordstrom-0910.3127-conj1/notes/indep_check_check-3.py
```

**Observed output (exit code 0):**
```
Running independent exact verification for nordstrom-0910.3127-conj1...
  [1] Exact integer algebraic inequalities of Theorem 1 (k=1..10, m=1..15): PASS
  [2] k=1 Tarsi CNFs (m=2..6): constructive Lemma 1 & Lemma 2 exact -> PASS
      (k=2,m=4 cycle): |V|=4, |U|=4, |Y|=0, |P|=0, bound=47
      (k=2,m=5 cycle): |V|=5, |U|=5, |Y|=0, |P|=0, bound=79
      (k=2,m=6 cycle): |V|=6, |U|=6, |Y|=0, |P|=0, bound=119
  [3] Constructive Lemma 1 & Lemma 2 on explicit k=2,3 min-unsat sets:
      (k=2,m=2): |V|=4, |U|=3, |Y|=1, |P|=3, bound=7
      (k=2,m=3): |V|=5, |U|=4, |Y|=1, |P|=3, bound=23
      (k=3,m=2): |V|=6, |U|=6, |Y|=0, |P|=0, bound=41
ALL INDEPENDENT EXACT CHECKS: PASS
```

---

## 3. Author's `verify.py` Execution

**Command:**
```bash
.venv/bin/python targets/nordstrom-0910.3127-conj1/verify.py
```

**Observed output (exit code 0):**
```
PASS
```

---

## 4. Novelty Gate 2 Status

- `targets/nordstrom-0910.3127-conj1/notes/novelty-gate2.md` (`watch-6`): **PASS** (checked `2026-11-28T21:25Z`–`21:28Z`).
