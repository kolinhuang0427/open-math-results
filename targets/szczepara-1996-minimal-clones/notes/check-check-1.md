# Independent Check Report (`check-1`) — `targets/szczepara-1996-minimal-clones/`

- **Checked at (UTC):** `2026-11-28T21:57:07Z`
- **Checker:** `check-1`
- **Primary Source:** `arXiv:cs/0602047v3` (`tools/.arxiv_cache/abs/cs_0602047v3.html`, `tools/.arxiv_cache/eprint/cs_0602047v3/wmaxsum.tex`; Jonsson–Kuivinen–Nordh 2006/2008, quoting Szczepara 1996 Conjecture 131)
- **Target Files Inspected:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` (none edited)

---

## 1. Verdict

**PASS** — Exact primary-source match with zero scope narrowing or quantifier drift; complete self-contained proof (including all arities $k \ge 1$ via Lemma 3 and Proposition 4, plus the general $(m, r)$ family for every $|D| \ge 7$); both `verify.py` and independent zero-float checks (`notes/indep_check_check-1.py`) pass.

---

## 2. Primary Source & Fidelity Check

1. **Verbatim Quote (`TARGET.md` L17–21, `COUNTEREXAMPLE.md` L7–12 vs. `wmaxsum.tex` L2021–2030):**
   - Exact match verified for $\mathcal{F}(f) = \{(x,y) \in D^2 \mid f(x,y) \in \{x,y\}\}$ and Conjecture 131 (`\label{conj:bogdan}`): *"If $Inv(f)$ is a maximal relational clone and $Inv(f') = Inv(f)$, then $|\mathcal{F}(f)| = |\mathcal{F}(f')|$."*
   - `wmaxsum.tex` L691 (`\label{invpolth}`), L1317–1342 (`\label{maxclass}`), and L2113 (`\label{cor:bogdan}`) verified verbatim.
2. **Scope & Quantifier Check:**
   - `conj:bogdan` imposes no commutativity restriction on $f, f'$ (only that $f, f' : D^2 \to D$ are binary operations on a finite domain $D$ with $\mathrm{Inv}(f)$ maximal and $\mathrm{Inv}(f') = \mathrm{Inv}(f)$).
   - `COUNTEREXAMPLE.md` constructs idempotent, surjective binary operations $f, f'$ on $|D| = 7$ (Theorem 1) and every $|D| \ge 7$ (Theorem 2) satisfying $\mathrm{Clo}(f') = \mathrm{Clo}(f)$ (hence $\mathrm{Inv}(f') = \mathrm{Inv}(f)$), minimal $\mathrm{Clo}(f)$ (hence maximal $\mathrm{Inv}(f)$), and $|\mathcal{F}(f)| \neq |\mathcal{F}(f')|$ ($39 \neq 38$ at $|D|=7$; gap $\lfloor(|D|-5)^2/4\rfloor$ in general).
3. **Proof Audit (`COUNTEREXAMPLE.md` §3):**
   - Checked Lemma 1(1)–(2), Corollary 2, Lemma 3 (all arities $k \ge 1$ via structural induction on term trees with leftmost leaf $x_1$), Proposition 4 (full clone-minimality and Pol–Inv maximality), §3.4 mutual generation ($f'(x,y) = f(x, f(f(y,x),y))$ and $f(x,y) = f'(x, f'(y,x))$) and fixity counting, and Theorem 2. No gaps found.

---

## 3. Verification Runs (Exact Arithmetic, Zero Floating Point)

### A. Author Script (`verify.py`)
Command:
```bash
.venv/bin/python targets/szczepara-1996-minimal-clones/verify.py
```
Output (exit 0):
```text
[OK] Primary witness (|D|=7): |Clo_2(f)|=18, all 16 non-projections generate f, dispersive=True, |F(f)|=39, |F(f')|=38, gap=1
[OK] Family (m=2, r=1, |D|=8): |Clo_2(f)|=18, all 16 non-projections generate f, |F(f)|=49, |F(f')|=47, gap=2
[OK] Family (m=1, r=2, |D|=8): |Clo_2(f)|=18, all 16 non-projections generate f, |F(f)|=50, |F(f')|=48, gap=2
[OK] Family (m=2, r=2, |D|=9): |Clo_2(f)|=18, all 16 non-projections generate f, |F(f)|=61, |F(f')|=57, gap=4
[OK] Family (m=3, r=2, |D|=10): |Clo_2(f)|=18, all 16 non-projections generate f, |F(f)|=74, |F(f')|=68, gap=6
[OK] Family (m=3, r=3, |D|=11): |Clo_2(f)|=18, all 16 non-projections generate f, |F(f)|=89, |F(f')|=80, gap=9
PASS
```

### B. Independent Zero-Float Script (`notes/indep_check_check-1.py`)
Built directly from primary definitions ($\mathcal{F}(f)$, $\mathrm{Clo}_2(f)$ BFS, exhaustive $k=3$ term trees up to $4$ leaves plus random deeper $k=3,4$ term trees, direct invariance checks on all $2^7$ unary subsets and generated binary relations, and $9$ $(m,r)$ family instances plus $N=7..100$ gap identity).

Command:
```bash
.venv/bin/python targets/szczepara-1996-minimal-clones/notes/indep_check_check-1.py
```
Output (exit 0):
```text
[1] 7-el witness: |Clo2|=18, |F(f)|=39, |F(f')|=38, k=3 trees=471 (378 non-proj), direct inv checks PASS
[2] Family (m,r) tested 9 sizes (|D|=7..12) + N=7..100 gap identity PASS
ALL INDEPENDENT CHECKS PASS
```
