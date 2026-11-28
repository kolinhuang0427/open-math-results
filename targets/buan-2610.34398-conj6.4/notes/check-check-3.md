# Independent Check Report: `targets/buan-2610.34398-conj6.4/`

- **Checked by:** `check-3`
- **UTC Time:** `2026-11-28T19:38:06Z`
- **Verdict:** **PASS**

---

## 1. Primary Source Fidelity Check

- **Primary source verified:** `arXiv:2610.34398v1` (Aslak B. Buan, Eric J. Hanson, Bethany R. Marsh, *Lifting $\tau$-exceptional sequences*, published `2026-10-25T15:59:39Z`, sole version per `tools/arxiv_fetch.py query --id-list 2610.34398` and `eprint 2610.34398 --extract`).
- **Source file & lines:** `tools/.arxiv_cache/eprint/2610.34398/lifting_arxiv_25102026.tex`, Section 6 (`\section{Conjectures}`, `\subsection{Representations of quivers over local algebras}`, `\label{thm:nonis}` and `\label{conj:nonisbijection}`, lines 1947–1966), together with Theorem 1.1 (`\label{thm:main1}`, lines 224–231), Setup 4.1 (`\label{setupCZ}`, lines 595–599), and Theorem 5.2 (`\label{thm:reduction-functor}`, lines 1520–1556).
- **Verbatim match:** `TARGET.md` (lines 14–20) reproduces lines 1949–1966 of `lifting_arxiv_25102026.tex` verbatim:
  - $k$ algebraically closed field;
  - $R$ finite-dimensional commutative local $k$-algebra with maximal ideal $m$;
  - $Q$ quiver without oriented cycles (finite, as $\Lambda = RQ \cong R \otimes_k kQ$ is finite-dimensional);
  - $\sigma$ is the bijection induced by $\Lambda \otimes_{kQ} -$ (Theorem 6.3, Nonis);
  - Conjecture 6.4 asserts $\Delta_{mQ} = \sigma$.
- **Scope / hypotheses check:** Theorem 1.1 defines $\Delta_I$ when $\Lambda$ is $\tau$-tilting finite and $I \subseteq \operatorname{rad}\Lambda$, for lengths $1 \le r \le \operatorname{rk}\Lambda$. For $\Lambda = R \otimes_k kQ$ ($Q$ finite acyclic), $\tau$-tilting finiteness holds iff $kQ$ is $\tau$-tilting finite (using $mQ \subseteq \operatorname{rad}\Lambda$, Theorem 6.3 for length $1$, and Gabriel's theorem), i.e. iff $Q$ is a finite disjoint union of ADE Dynkin quivers. `PROOF.md` covers every $\tau$-tilting finite $\Lambda = R \otimes_k kQ$ verbatim under Theorem 1.1, and its Lemmas 1–3 directly establish Setup 4.1 and the reduced functor $F_Z = f_C F|_{\mathcal{J}_\Lambda(\tilde{C})}$ (yielding $\Gamma \cong R \otimes_k kQ'$ and $I_Z = mQ'$) for arbitrary finite acyclic $Q$ without assuming $\tau$-tilting finiteness. No scope narrowing, truncation, or quantifier drift.

---

## 2. Independent Exact-Arithmetic Verification (`notes/indep_check_check-3.py`)

Written independently from the primary definitions using pure `fractions.Fraction` exact rational linear algebra (zero floating-point arithmetic): explicit algebra structure constants, exact $\operatorname{Hom}$ linear systems, projective covers via $\operatorname{rad}(\Lambda)$, minimal projective presentations, direct Nakayama functor $\nu_\Lambda = D\operatorname{Hom}_\Lambda(-, \Lambda)$, Auslander–Reiten translate $\tau_\Lambda = \ker(\nu_\Lambda(d))$, and exact torsion-pair decomposition $(t_U, f_U)$ by iterated trace.

**Command:**
```bash
.venv/bin/python targets/buan-2610.34398-conj6.4/notes/indep_check_check-3.py
```

**Observed output (exit code 0):**
```
=== Checking Q = A_2, R = Q[x]/(x^2) ===
  [1] Checking Lemma 1 (adjunctions, local End, tau commutation)...
      Passed Lemma 1 across all 3 indecomposables and 11 test modules.
  [2] Checking Lemma 2, Lemma 3, and recursive Delta_mQ == sigma...
      Passed recursive Lemma 2, Lemma 3, and Delta_mQ == sigma across all 6 tau-exceptional sequences!

=== Checking Q = A_2, R = Q[x]/(x^3) ===
  [1] Checking Lemma 1 (adjunctions, local End, tau commutation)...
      Passed Lemma 1 across all 3 indecomposables and 11 test modules.
  [2] Checking Lemma 2, Lemma 3, and recursive Delta_mQ == sigma...
      Passed recursive Lemma 2, Lemma 3, and Delta_mQ == sigma across all 6 tau-exceptional sequences!

=== Checking Q = A_2, R = Q[x,y]/(x^2,xy,y^2) ===
  [1] Checking Lemma 1 (adjunctions, local End, tau commutation)...
      Passed Lemma 1 across all 3 indecomposables and 11 test modules.
  [2] Checking Lemma 2, Lemma 3, and recursive Delta_mQ == sigma...
      Passed recursive Lemma 2, Lemma 3, and Delta_mQ == sigma across all 6 tau-exceptional sequences!

=== Checking Q = A_3, R = Q[x]/(x^2) ===
  [1] Checking Lemma 1 (adjunctions, local End, tau commutation)...
      Passed Lemma 1 across all 6 indecomposables and 13 test modules.
  [2] Checking Lemma 2, Lemma 3, and recursive Delta_mQ == sigma...
      Passed recursive Lemma 2, Lemma 3, and Delta_mQ == sigma across all 38 tau-exceptional sequences!

=== Checking Q = A_3, R = Q[x]/(x^3) ===
  [1] Checking Lemma 1 (adjunctions, local End, tau commutation)...
      Passed Lemma 1 across all 6 indecomposables and 13 test modules.
  [2] Checking Lemma 2, Lemma 3, and recursive Delta_mQ == sigma...
      Passed recursive Lemma 2, Lemma 3, and Delta_mQ == sigma across all 38 tau-exceptional sequences!

=== Checking Q = A_3, R = Q[x,y]/(x^2,xy,y^2) ===
  [1] Checking Lemma 1 (adjunctions, local End, tau commutation)...
      Passed Lemma 1 across all 6 indecomposables and 13 test modules.
  [2] Checking Lemma 2, Lemma 3, and recursive Delta_mQ == sigma...
      Passed recursive Lemma 2, Lemma 3, and Delta_mQ == sigma across all 38 tau-exceptional sequences!

=== Checking Non-Dynkin Kronecker Quiver (1 => 2), R = Q[x]/(x^2) ===
      Passed Kronecker (non-Dynkin) Lemma 1, Lemma 2, and Lemma 3 checks!

ALL INDEPENDENT EXACT-ARITHMETIC CHECKS: PASS
```

---

## 3. Author's `verify.py` Execution

**Command:**
```bash
.venv/bin/python targets/buan-2610.34398-conj6.4/verify.py
```

**Observed output (exit code 0):**
```
  Q[x]/(x^2) x A2: 6 tau-exceptional seqs verified (0.03s)
  Q[x]/(x^2) x A3(lin): 38 tau-exceptional seqs verified (0.92s)
  Q[x]/(x^3) x A2: 6 tau-exceptional seqs verified (0.16s)
  Q[x]/(x^3) x A3(lin): 38 tau-exceptional seqs verified (7.27s)
  Q[x,y]/(x^2,xy,y^2) x A2: 6 tau-exceptional seqs verified (0.14s)
  Q[x,y]/(x^2,xy,y^2) x A3(lin): 38 tau-exceptional seqs verified (6.95s)
  Q[x]/(x^2) x A3(bip): 38 tau-exceptional seqs verified (0.75s)
PASS (16.22s)
```

---

## 4. Novelty Gate 2 Status

- `targets/buan-2610.34398-conj6.4/notes/novelty-gate2.md` (`watch-1`, `#21`, `2026-11-28T19:33:12Z`): **PASS** (`0` prior resolutions found).
