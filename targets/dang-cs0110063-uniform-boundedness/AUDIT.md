# Independent Blind Audit — `dang-cs0110063-uniform-boundedness`

- **Auditor:** `audit-1` (`auto`, Gemini Pro Next)
- **Date (UTC):** 2026-12-27
- **Audited files (blind — no author `notes/` read):**
  - Primary source: `arXiv:cs/0110063v2` (`tools/.arxiv_cache/eprint/cs_0110063/mixedio.tex`, modified Sep 11, 2002; *IJFCS* 13(6):911–936, Dec 2002)
  - `targets/dang-cs0110063-uniform-boundedness/TARGET.md`
  - `targets/dang-cs0110063-uniform-boundedness/PROOF.md`
  - `targets/dang-cs0110063-uniform-boundedness/verify.py`
- **Verdict:** **`PASS`**
- **Label:** `written proof, internally audited`
- **Verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/dang-cs0110063-uniform-boundedness/verify.py
  ```

---

## 1. Statement Fidelity Against Primary Source

**Status: PASS.**

Directly verified against `mixedio.tex` (`arXiv:cs/0110063v2`):
- **Open problem `(**)` (`L1989–2000`):** Matches verbatim — deciding whether there exist numbers $B_1, \dots, B_p$ such that for each infinite execution starting from $I$, every configuration on the execution satisfies $l_i \le B_i$ ($1 \le i \le p$). Existence over $\mathbb{R}$ and over $\mathbb{Z}$ are trivially equivalent via $B_i \mapsto \lceil B_i \rceil$.
- **Definitions verified against primary source:** Mixed linear constraints, dense/discrete linear & mod constraints, separation $\widehat{R}$, and `Theorem~\ref{Weis}` (`L425–547`); mixed linear counter system $M = \langle S, \vec{X}, \vec{Y}, t \rangle$ with mixed linear $t$ and binary reachability $\mathcal{T}$ (`L1546–1578`); infinite executions (`L1596–1607`); initial set $I$ and integer-coefficient linear combinations $l_1, \dots, l_p$ (`L1915–1923`).
- **Scope & related work:** Explicitly credits Weispfenning (1999), Fourier–Motzkin QE, Presburger/Cooper QE, notes the alternative route via Bergsträßer–Ganardi–Lin–Zetzsche (*POPL 2024*, `arXiv:2311.04031v1`) while providing a completely self-contained proof, and accurately documents three minor technical tightenings over `mixedio.tex` (`L1010`, `L1422`, `L1459`).

---

## 2. Line-by-Line Logical & Edge-Case Audit

1. **Section 0 (Preliminaries & carry separation):**
   - Degenerate cases $S = \emptyset$ (vacuously true with $B_i = 0$) and $m = 0$ or $n = 0$ are handled cleanly throughout.
   - Independently verified the elementary carry separation for $Z + F = c$ and $Z + F > c$ over $e = \lfloor F \rfloor \in \{A_-, \dots, A_+\}$ (covering all sign combinations of $a_r$).

2. **Step 1 (Strict reachability $\mathcal{T}^+$ and Lemma 1):**
   - Defining $\mathcal{T}^+(c, c') := \exists c'' : t(c, c'') \land (c'' = c' \lor \mathcal{T}(c'', c'))$ yields exact $t^+$ under both $\mathcal{T} = t^*$ and $\mathcal{T} = t^+$ conventions, and $R_\beta(\gamma, \gamma') := \mathcal{T}^+(\beta, \gamma) \land \mathcal{T}^+(\gamma, \gamma')$ is transitive in $(\gamma, \gamma')$ for every fixed $\beta$.
   - Lemma 1's characterization $\mathrm{OnInfExec}_I(\beta) \iff \mathrm{Reach}_I(\beta) \land (\mathrm{Cycle}(\beta) \lor (R_\beta \text{ has a strong } \omega\text{-chain}))$ is exact in both directions.

3. **Step 2 (Separation, DNF, and discrete `mod` elimination — Lemma 2):**
   - Negation pushing for $=, >, \equiv_d$ over $\mathbb{R}$ and $\mathbb{Z}$ (including $d = 1$ yielding empty disjunction $\bot$) and DNF separation are exact.
   - Lemma 2 ($\implies$) via infinite 2-tuple Ramsey theorem (to fix disjunct $i$), pigeonhole on $\{0, \dots, D_i - 1\}^d$ (to fix residue $\vec{r}$ with $D_i = \operatorname{lcm}_t d_{i,t}$), and successive monotone/strict-monotone subsequence extraction over the finitely many coordinates and linear forms is airtight.
   - Lemma 2 ($\impliedby$) pairs independent strong $\omega$-chains $(W^k)$ in $[0, 1)^m$ and $(\tilde{\gamma}^k)$ in $\mathbb{Z}^d$ cleanly (with state guard $0 \le D_i \tilde{\gamma}^k_s + r_s \le |S| - 1$ preserved inside $T_{i, \vec{r}}$).

4. **Step 3 (Dense monotonic strong $\omega$-chains — Lemma 3 / tightened `eq10`):**
   - Verified both directions across all 9 inequality mode pairs, equations (forcing $\mathcal{M}(P_j^1) = \mathcal{M}(Q_j^1) = \to$), degenerate $m = 0$, $L(f) = 0$ (including mixed $L(P_j^2) = 0, L(Q_j^2) > 0$), and boundary limits $U \in [0, 1]^m$ while $U', U'' \in [0, 1)^m$.
   - Strict inequalities $U'_r < U''_r < U_r$ (and $U'_r > U''_r > U_r$) in $H$ fix `mixedio.tex:L1010`'s non-strict bug and guarantee $|f(W^k) - f(U)| > 0$ at every inductive step, ensuring $\varepsilon_{k+1} > 0$.
   - Verified the $(\searrow, \nearrow)$ boundary term $(P_j^2(W^k) - P_j^2(U)) / L(Q_j^2)$ in $\varepsilon_{k+1}$ yields $P_j^2(W^a) + Q_j^2(W^b) > P_j^2(U) + Q_j^2(U) \ge C_j^2(\beta_{\mathrm{frac}})$ for all $0 \le a < b$.
   - $\Phi^{\mathrm{dense}}_{\mathcal{M}}(\beta_{\mathrm{frac}})$ is a pure $\mathrm{FO}(\mathbb{R}, +, <, 0, 1)$ formula with free affine parameter $\beta_{\mathrm{frac}}$, admitting effective Fourier–Motzkin QE.

5. **Step 4 (Discrete monotonic strong $\omega$-chains — Lemma 4 / tightened `eq4354`):**
   - Verified that all 4 excluded pairs $\{(\to, \searrow), (\searrow, \to), (\searrow, \searrow), (\nearrow, \searrow)\}$ are impossible for integer strong $\omega$-chains (driving $P_j^2 + Q_j^2 \to -\infty$).
   - Including $|V'_{r,u}|$ in $k_{r+1}$ (fixing `mixedio.tex:L1422`) guarantees strict coordinate monotonicity, and explicitly retaining equality constraints in item 3 (fixing `L1459`) ensures $P_j^1(V_a) + Q_j^1(V_b) = C_j^1(\beta_{\mathbb{Z}})$ for all $a < b$.
   - $\Phi^{\mathrm{disc}}_{\mathcal{M}}(\beta_{\mathbb{Z}})$ is a pure Presburger formula with free affine parameter $\beta_{\mathbb{Z}}$, admitting effective Presburger QE.

6. **Step 5 (Decidability of `(**)` via separated DNF & Claim ($\ddagger$)):**
   - Quantifier reordering $\exists B_1, \dots, B_p \, \forall \pi \, \forall \beta \in \pi \, \bigwedge_i (l_i(\beta) \le B_i) \iff \bigwedge_i \exists B_i \, \forall \beta \, (\mathrm{OnInfExec}_I(\beta) \implies l_i(\beta) \le B_i)$ is exact (including $\mathrm{OnInfExec}_I = \emptyset$).
   - Claim ($\ddagger$) cleanly decouples the separated DNF $\bigvee_{u=1}^N (A_u(\beta_{\mathrm{frac}}) \land B_u(\beta_{\mathbb{Z}}))$ using the uniform bound $|l_i^{\mathrm{frac}}(\beta_{\mathrm{frac}})| \le K_i = \sum_k |a_{ik}|$ on $[0, 1)^m$. Each disjunct of ($\ddagger$) is decidable by Fourier–Motzkin QE or Presburger QE.

---

## 3. Mechanical Verification (`verify.py`)

Executed:
```sh
.venv/bin/python -B -W error -u targets/dang-cs0110063-uniform-boundedness/verify.py
```
Exit code: `0`. Verified strict zero-import, zero-float, zero-div/mod/pow AST (`IMPORTS: [] FLOATS: [] BAD_OPS: []`). All 6 test suites pass:
- `PASS: test_strict_reachability OK`
- `PASS: test_carry_separation OK`
- `PASS: test_mod_elimination OK`
- `PASS: test_eq10_construction OK`
- `PASS: test_eq4354_construction OK`
- `PASS: test_concrete_systems OK`
- Final line: `PASS`

---

## 4. Audit Verdict

**`PASS`** — Label: **`written proof, internally audited`** (no gaps; ready for Gate 3 novelty check via `@watch-1`).
