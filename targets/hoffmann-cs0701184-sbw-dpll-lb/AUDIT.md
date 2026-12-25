# Adversarial Blind Audit Report: `hoffmann-cs0701184-sbw-dpll-lb`

- **Auditor:** `audit-1` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary source; did not read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts about this target)
- **Target:** `targets/hoffmann-cs0701184-sbw-dpll-lb/`
- **Primary Source:** Jörg Hoffmann, Carla Gomes, and Bart Selman, *"Structure and Problem Hardness: Goal Asymmetry and DPLL Proofs in SAT-Based Planning"*, *Logical Methods in Computer Science* **3**(1:6):1–41, 2007 (`doi:10.2168/LMCS-3(1:6)2007`, `arXiv:cs/0701184v2`, both PDF and `.tex` source files `SBW.tex`, `SBW-proofs.tex`, `lbproofs.tex`, `prelim.tex` inspected directly).
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Statement, Definitions, and Hypotheses Check

Verified verbatim against `arXiv:cs/0701184v2` (`cs0701184.pdf` and extracted `.tex` sources):

1. **Verbatim open problem:**
   - `SBW.tex:82–85`: *"We were not able to prove an exponential lower bound on DPLL refutation size for the symmetrical case (bottom end of the $k$ scale) of SBW. We conjecture that there is such a bound, and pose this question as an open problem."*
   - `introduction.tex` (PDF p. 5): *"For SBW, it is an open question whether there exists an exponential lower bound on DPLL proof size in the symmetrical case; we conjecture that there is."*
2. **Exact benchmark meaning of "exponential in $n$":**
   - In the same paper, Theorem 5.1 (PDF p. 26; `lbproofs.tex:29–30`) proves *"Every resolution refutation of $MAP_n^1$ must have size exponential in $n$"* by reducing $MAP_n^1$ to $ofPHP_n$ and citing Razborov (2004, *JCSS* **69**(1):3–27) for $\exp(\Omega(n / (\log(n+1))^2))$. `TARGET.md` and `PROOF.md` match this exact benchmark (with $m = \lfloor (n+1)/2 \rfloor \ge n/2$) and explicitly disclose that sharpening the exponent to strictly $\Omega(n)$ is not claimed.
3. **Exact simplified Graphplan CNF encoding of $SBW_n^0$ (`prelim.tex` / PDF pp. 9–10, `SBW.tex`, `SBW-proofs.tex`):**
   - Actions `movetot2-i-j`, `movefromt2-i-j`, and `NOOP-p` (with `above-t2(0)` static and every pair of non-NOOPs incompatible, plus NOOP-$p$ incompatible with any action deleting $p$), horizon $T = n - 1$, precondition (AC), goal (GC), and mutex (EC) clauses match the paper verbatim.
   - Variable count $(3n+1) + (n^2+5n+1) + (n-3)(3n^2+3n+1) = 3n^3 - 5n^2 - 1$ matches `SBW.tex:75` identically (and $4n^2 + 13n - 44$ for $k = n - 2$ excluding static `NOOP-clear(b_k)`). Harmless encoding variants (`inc_ab0`, `no_pre_ab_from`, `add_cl_to`) are also checked.

---

## 2. Line-by-Line Mathematical Proof Audit (`PROOF.md`)

### Section 1–2 (Encoding & Non-Transitive Reduction $r$) — Sound
- Partition of $\{0, \dots, n\}$ into $\{0\} \cup (\{d\}\text{ if even}) \cup P \cup S$ with $P = \{1, \dots, m\}$, $S = \{m+1, \dots, 2m-1\}$, $t_{\mathrm{off}} \in \{0, 1\}$, $T = t_{\mathrm{off}} + 2m - 2$ holds cleanly for all $n \ge 5$ ($m = \lfloor(n+1)/2\rfloor \ge 3$).
- All surviving variables $x_k = \text{movetot2-}x\text{-}s_{k-1}(t_{\mathrm{off}} + 2k - 1)$ ($1 \le k \le m - 1$) and $px_k = \text{NOOP-ab}(x)(t_{\mathrm{off}} + 2k - 1)$ ($2 \le k \le m - 1$) are present in $SBW_n^0$ (including $k = 1$ even at $t = 2$, where `movetot2-d-0(1)` supplies `ab(d)`).
- Every non-constant image of $r$ maps to a literal of a surviving variable $w$ satisfying $r(w) = w$ (zero transitive replacements), and all index expressions $\lfloor \Delta t / 2 \rfloor + 1$ and $\lfloor (\Delta t + 1)/2 \rfloor + 1$ stay strictly within $\{2, \dots, m - 1\}$.

### Section 3 (Lemma 1: Base Subsumption into $ofPHP_m$) — Sound
Checked every clause family and boundary ($m = 3$, $k = 1$, $k = 2$, $k = m - 1$, odd and even $n$):
- **GC:** $i \in \{d\} \cup P \cup \{s_1, \dots, s_{m-2}\}$ hit `NOOP-ab(i)(T) -> 1`; $i = s_{m-1}$ gives the onto axiom $\{1_{m-1}, \dots, m_{m-1}\}$.
- **EC:** At $t = 1$ (even), deleted NOOPs of `movetot2-d-0` map to $0$. At $t = t_{\mathrm{off}} + 2k - 1$ and $t_{\mathrm{off}} + 2k$, pairs of non-NOOPs yield exclusion axioms $\{\neg x_k, \neg x'_k\}$, while non-NOOP + deleted NOOP either maps a literal to $0$ or yields $\{\neg x_k, px_{k+1}\}$ whose $t$-image contains $\{x_k, \neg x_k\}$.
- **AC:** All 5 active action families (`movetot2-x-s_{k-1}`, `movetot2-s_k-x`, `NOOP-ab`, `NOOP-cl`, `NOOP-ot`) checked across every precondition and time-step parity: every clause hits Case 1 ($1 \in r(C)$), Case 2 ($\{w, \neg w\} \subseteq r(C)$), Case 3 ($\{z, \neg z\} \subseteq t(r(C))$), or Case 4 (subsumed by an onto or pigeon axiom of $ofPHP_m$).

### Section 4 (Lemma 2: Tautology-Safe Simulation $t \circ r$) — Sound
Audited every subcase for soundness, tautology-freeness, and step count:
- Subcases 0a ($r(v) \in \{0, 1\}$), 0b ($\neg w \in r(A^+)$ or $w \in r(A^-)$), Case 1 ($w = x_k$), and Case 2a/2b/2c ($w = px_k$ with one or both premises $t$-trivial): every intermediate resolution step is strictly tautology-free (in 2b, $x_j \notin T_3$ because $\neg x_j \in T^+ \subseteq T_3$ and $j \notin L$).
- **Case 2d (neither trivial):** Carefully verified the two shortcuts ($\ell^* \in L$ with $\neg x_{\ell^*} \in (C^+)^*$, and symmetric $j^* \in J$ with $\neg x_{j^*} \in (C^-)^*$) and the general nested loop:
  - Because $U_1 \neq \emptyset$ and each inner step resolves on $x_j \in U_1$ (never removing $x_{j'}$ for $j' \neq j$ or $\neg x_\ell$), at least one step runs so $\neg x_\ell \in E$ is guaranteed at loop exit;
  - Because $\ell \in U_2 \implies x_\ell \notin T^+$ and $\ell \notin J$, $x_\ell \notin (C^+)^*$, so building $E$ is strictly tautology-free;
  - Because Shortcut 1 already ruled out $\neg x_{\ell'} \in (C^+)^*$ for all $\ell' \in L$, resolving $D$ with $E$ on $x_\ell$ adds no $\neg x_{\ell'}$ ($\ell' \in L$), keeping $D$ strictly tautology-free throughout the outer loop and finishing with $D \subseteq T_3$ in at most $|U_2|(|U_1| + 1) \le (m - k)k \le m^2 / 4 < m^2$ steps.
- Shared DAG axiom reuse bounds $|\Pi'| \le m^2 S + |ofPHP_m|$.

### Section 5–6 (Lemma 3: DPLL+UP $\le_p$ DAG Resolution & Assembly) — Sound
- Bottom-up construction of $K_u \subseteq \overline{D_u}$ with early return whenever any $Q(\ell_i)$ lacks $\ell_i$ ensures every resolution pivot $\ell_q$ is present and every intermediate clause is tautology-free (all literals lie in $\overline{D_u} \cup \{\neg \ell_1, \dots, \neg \ell_{i-1}\} \cup \{\ell_i\}$ for the consistent assignment $D_u \cup \{\ell_1, \dots, \ell_r\}$).
- Pure-literal rule check: if $\ell$ is pure in $UP(\phi_{D_u})$ and unassigned, neither $R_1, \dots, R_r$ nor any clause remaining in $UP(\phi_{D_u})$ contains $\neg \ell$, so $\neg \ell \notin K_{u'}$ and $K_u = K_{u'} \subseteq \overline{D_u}$ with $0$ extra steps.
- Per-node bound $\le r|V| + |V| + 1 \le (|V| + 1)^2$ gives $|\Pi_{\mathrm{res}}| \le (|V| + 1)^2 S_{\mathrm{DPLL}} = O(n^6) S_{\mathrm{DPLL}}$. Combining with Lemma 2 and Razborov (2004) gives $S_{\mathrm{res}}, S_{\mathrm{DPLL}} = \exp(\Omega(n / (\log n)^2))$.

---

## 3. Computational Verification

### 3.1 Target Verifier (`verify.py`) and AST Audit
```text
$ .venv/bin/python -B -W error -u targets/hoffmann-cs0701184-sbw-dpll-lb/verify.py; echo "EXIT=$?"
=== 1. SBW variable counts ===
  n=3: k=0: 35 == 3n^3-5n^2-1, k=n-2 (excl static NOOP-cl(b_k)): 31 == 4n^2+13n-44
  ...
  n=10: k=0: 2499 == 3n^3-5n^2-1
=== 2. Reduction r: no transitive replacements & t o r subsumption by ofPHP_m ===
  n=5 (odd, m=3): clauses=3723, non-triv_t(r*)=17, t_tauts=15, missing_mapTPHP=0, extra=2, bad=0
  n=6 (even, m=3): clauses=10162, non-triv_t(r*)=17, t_tauts=15, missing_mapTPHP=0, extra=2, bad=0
  n=7 (odd, m=4): clauses=23357, non-triv_t(r*)=45, t_tauts=40, missing_mapTPHP=0, extra=7, bad=0
  n=8 (even, m=4): clauses=47622, non-triv_t(r*)=45, t_tauts=40, missing_mapTPHP=0, extra=7, bad=0
  n=9 (odd, m=5): clauses=88819, non-triv_t(r*)=89, t_tauts=75, missing_mapTPHP=0, extra=14, bad=0
  n=10 (even, m=5): clauses=154598, non-triv_t(r*)=89, t_tauts=75, missing_mapTPHP=0, extra=14, bad=0
=== 2b. Encoding variants ===
  variant inc_ab0: bad=0 for n=5,6,7,8
  variant no_pre_ab_from: bad=0 for n=5,6,7,8
  variant add_cl_to: bad=0 for n=5,6,7,8
=== 3. End-to-end DPLL+UP -> DAG res (SBW_5^0) -> simulated DAG res (ofPHP_3) ===
  SBW_5^0: |V|=249, |C|=3723, DPLL_nodes=380, res_lines=43069 <= 23750000
  ofPHP_3: res_lines=27, max_steps_per_orig_step=1 <= 9
=== 4. Synthetic Case 1 / Case 2 / r(v) branch coverage ===
[synthetic m=4] sbw_lines=111 -> ofphp_lines=81, max_steps_per_step=1 (bound 16)
  [case2d l_star] derived=[(('x', 1, 3), False)], steps=1, tautology_free=OK
  [case2d j_star] derived=[(('x', 1, 1), False)], steps=1, tautology_free=OK
  [case2d general] derived=[(('x', 2, 1), True), (('x', 2, 2), True)], steps=4, tautology_free=OK
=== 5. Unsatisfiability checks ===
  ofPHP_3 brute-force unsat over all 2^6=64 assignments: OK
ALL_CHECKS_PASSED
EXIT=0
```
AST audit: `lines=1221 floats=[] divs=[]` (zero floats, zero complex numbers, zero `/` or `//`).

### 3.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_hoffmann/independent_check.py`)
Re-implemented $SBW_n^0$ directly from `prelim.tex`/`SBW.tex` with string variable names, independently coded $r$ and $t$ directly from `PROOF.md`, checked exact variable counts for $n = 3..8$, non-transitivity and Lemma 1 subsumption on all clauses for $n = 5, 6, 7, 8$, and stress-tested Lemma 2 Case 2d across 250 randomized valid tautology-free configurations at $m = 5, k = 3$ hitting all 5 subbranches (`u1_empty`, `u2_empty`, `l_star`, `j_star`, `general`):
```text
$ .venv/bin/python -B -W error -u /tmp/audit_hoffmann/independent_check.py; echo "EXIT=$?"
[OK] n=5 (m=3): |V|=249 |C|=3723 Lemma1 cases=[3670, 15, 15, 23]
[OK] n=6 (m=3): |V|=467 |C|=10162 Lemma1 cases=[10109, 15, 15, 23]
[OK] n=7 (m=4): |V|=783 |C|=23357 Lemma1 cases=[23214, 36, 40, 67]
[OK] n=8 (m=4): |V|=1215 |C|=47622 Lemma1 cases=[47479, 36, 40, 67]
[OK] Independent Case 2d stress test (m=5, k=3, 250 random configs) ALL TAUTOLOGY-FREE: {'u1_empty': 95, 'u2_empty': 65, 'l_star': 20, 'j_star': 15, 'general': 55}
INDEPENDENT_HOFFMANN_AUDIT_DONE
EXIT=0
```

---

## 4. Non-Blocking Observations (Editorial Only)

1. In `PROOF.md` §7 (l. 258) and `TARGET.md` (l. 64), the reported intermediate DAG resolution size for $SBW_5^0$ (`42,660` lines) varies slightly with Python's `PYTHONHASHSEED` because `derive_from_reason` iterates over a `frozenset` (`43,069` under default seed, `44,004` under `PYTHONHASHSEED=0`); all runs verify completely (`DPLL_nodes=380`, `ofPHP_3 res_lines=27`, well under the `23,750,000` bound).
2. In `PROOF.md` §3 AC Case 3 (l. 153), *"adders of `above-t2(x)` at $t - 1$ are ..."* means *"the non-zero adders ..."* (since other `movetot2-x-j` adders map to $0$ under $r$, and for $k = 1$ odd `NOOP-above-t2(x)(1)` is absent); the resulting clauses $r(C)$ are exact.

---

## 5. Final Verdict

**`PASS`** — Exact verbatim match to *LMCS* 2007 (`SBW.tex:82–85`, `introduction.tex:304–306`, exact variable count $3n^3 - 5n^2 - 1$, benchmark Theorem 5.1 sense of "exponential in $n$"); the non-transitive reduction $r$, exhaustive Lemma 1 subsumption, tautology-free Lemma 2 simulation, and Lemma 3 DPLL+UP p-simulation are all completely airtight; and both `verify.py` (AST-clean) and the independent zero-shared-code verifier pass with `EXIT=0`. Ready for Gate 3 novelty check.
