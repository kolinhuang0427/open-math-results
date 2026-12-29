# Audit Report — `beeson-cs0301026-stronger-dne`

- **Auditor:** `audit-2` (independent blind R1 audit; `targets/beeson-cs0301026-stronger-dne/notes/` was **not** read prior to forming this verdict)
- **Date:** 2026-12-28
- **Verdict:** **PASS** (`0` blocking issues, `2` minor cosmetic nits `N1–N2`)
- **Verification label:** `written proof, internally audited` *(complete constructive proof via Claims 1–3 combined with Beeson–Veroff–Wos's strong double-negation elimination theorem `cs/0301026 L935–937`; `verify.py` provides exact zero-import, zero-float verification of Claims 1–3, Remarks 1–2, and the paper's `L1–L3` OTTER derivations)*
- **Gate 3 advisory:** Prior Gate 2 watchers are `watch-1` (`#2141`) and `watch-3` (noted in `#2141`); route Gate 3 novelty verification to a disjoint watcher (`watch-2` or `watch-4`).

## Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
| :--- | :--- |
| `targets/beeson-cs0301026-stronger-dne/TARGET.md` | `7d697092a48183f2cf355c2a04c1d439cb4a3f4573001509532d2338bae1d983` |
| `targets/beeson-cs0301026-stronger-dne/PROOF.md` | `2b60784a16ae2391d6c4a26579667914eb0827483cfdab4841550278dbf7de11` |
| `targets/beeson-cs0301026-stronger-dne/verify.py` | `90d543602419644e7451d5666a164d9e2f0b8b61c1c4566cc77040ce8091b2a2` |
| Primary arXiv source archive (`tools/.arxiv_cache/eprint/cs_0301026.src`, containing `P1014.tex`, 2,214 lines, 2003-01-24) | `4c804560180928e4fa2a8d9b61161a938f5ffb2ee8388da654ba36bd16a3d24c` |

---

## 1. Primary-Source Fidelity Check

Extracted and directly inspected `P1014.tex` inside `tools/.arxiv_cache/eprint/cs_0301026.src` (Michael Beeson, Robert Veroff, and Larry Wos, *Double-Negation Elimination in Some Propositional Logics*, `arXiv:cs/0301026v1`, 2003-01-24):

1. **Exact verbatim open problem verified (`P1014.tex` L737–741):** Matches `TARGET.md:16–20` verbatim.
2. **Exact definitions and cited theorems verified (`P1014.tex` L45–71, L231–270, L330–660, L767–1025):**
   - Language $\{i, n\}$ with variables; Łukasiewicz three-axiom system L1–L3 (`L235–239`, `L767–771`).
   - Double negation: subformula of the form $n(n(t))$ (`L45–47`, `L66–67`, `L271–274`).
   - Sole inference rule: condensed detachment $D$ (variables renamed apart, MGU $\sigma$ of $p$ and $r$ for major premiss $i(p, q)$ and minor premiss $r$, yielding $q\sigma$; alphabetic variants of axioms and variable renaming in conclusions permitted per footnote `L256–270`).
   - **Exactness of d-completeness & strong DNE verified (`L330–760`, `L935–1016`):** Critically checked that Beeson–Veroff–Wos's Lemmas `lemma:ialphaalpha` (`L330`), `lemma:axsub` (`L414`), `theorem:dcomplete` (`L568`), `theorem:main` (`L671`), and the L1–L3 strong DNE theorem (`L935–937`) guarantee **exact** condensed-detachment proofs of **every** $nn$-free classical tautology $A$ itself (not merely a more general formula of which $A$ is an instance!). Also verified the Corollary at `L1010–1016` (general axiom systems $T$ admitting $nn$-free proofs of L1–L3) and the missing closing parenthesis typo on `L980` noted in `PROOF.md:102`.

---

## 2. Line-by-Line Mathematical Verification

### Step 1: Claim 1 — $nn$-Free Conjunction Encoding (`PROOF.md:22–34`)
- $\mathrm{AND}(X_1) := X_1$, $\mathrm{AND}(X_1, \dots, X_m) := n(i(\mathrm{AND}(X_2, \dots, X_m), n(X_1)))$ ($m \ge 2$).
- Truth-table equivalence: $\neg(R \to \neg X_1) \equiv R \wedge X_1$, giving $\bigwedge_{k=1}^m X_k$ by induction.
- $nn$-freeness: crucially places $R = \mathrm{AND}(X_2, \dots, X_m)$ (which starts with $n$ for $m \ge 3$) on the **left** of $i$, and $n(X_1)$ on the **right** of $i$. Because every $X_k$ is $nn$-free with outermost connective $i$, $n(X_1)$ is $nn$-free, $i(R, n(X_1))$ is $nn$-free with outermost $i$, and $n(i(R, n(X_1)))$ is $nn$-free with outermost $n$ applied to an $i$-formula. Airtight.

### Step 2: Claim 2 — `strip_nn` Structural Invariants (`PROOF.md:38–64`)
- Bottom-up recursion on $B$ (assuming $B$ exhibits double negation):
  - Whenever `strip_nn(n(t'))` receives $u = \mathrm{strip\_nn}(t') = n(s)$: by IH $u$ is $nn$-free, so $s$ is $nn$-free and cannot start with $n$. Therefore $r_{2j-1} = n(s)$ and $r_{2j} = n(z_j)$ are both $nn$-free, and returning fresh variable $y_j$ ensures the returned formula is $nn$-free (preventing consecutive double negations even for triple/quadruple/higher negations!).
  - Strict triangularity (`vars(r_a) \subseteq vars(B) \cup \{v_1, \dots, v_{a-1}\}`), pairwise distinctness of $v_1, \dots, v_{2\ell}$ disjoint from $\mathrm{vars}(B)$, non-emptiness ($\ell \ge 1$ since $B$ contains $nn$), exact recovery $B_0\tau = B$, and truth-value preservation ($\forall a\,\nu(v_a) = \nu(r_a) \implies \nu(B_0) = \nu(B)$) all hold by straightforward structural induction. Airtight.

### Step 2: Claim 3 — Exact $nn$-Free Premisses $(P_B, Q_B)$ with $D(P_B, Q_B) = B$ (`PROOF.md:66–84`)
- With $m = 4\ell \ge 4$, $X_{2a-1} = i(v_a, r_a)$, $X_{2a} = i(r_a, v_a)$, $A_B = \mathrm{AND}(X_1, \dots, X_m)$, $P_B = i(A_B, B_0)$, and $Q_B = \mathrm{AND}(i(w_1, w_1), \dots, i(w_m, w_m))$:
  1. **$nn$-freeness:** Every $X_k$ and $i(w_k, w_k)$ is $nn$-free with outermost $i$, so Claim 1(2) and Claim 2(1) yield $nn$-freeness of $P_B$ and $Q_B$.
  2. **Classical tautologies:** $Q_B$ is a conjunction of tautologies $i(w_k, w_k)$. For $P_B$: if $\nu(A_B) = \mathrm{True}$, Claim 1(1) forces $\nu(v_a) = \nu(r_a)$ for all $a = 1, \dots, 2\ell$, so Claim 2(5) gives $\nu(B_0) = \nu(B) = \mathrm{True}$.
  3. **Disjoint variables:** $\mathrm{vars}(P_B) = \mathrm{vars}(B) \cup \{v_1, \dots, v_{2\ell}\}$ is disjoint from $\{w_1, \dots, w_m\} = \mathrm{vars}(Q_B)$.
  4. **Exact MGU $\sigma^*$ and $D(P_B, Q_B) = B$:** Identical `AND` skeleton decomposes $A_B\rho = Q_B\rho$ iff $v_a\rho = r_a\rho = w_{2a-1}\rho = w_{2a}\rho$ for all $a = 1, \dots, 2\ell$. The substitution $\sigma^*$ extending $\tau$ via $\sigma^*(w_{2a-1}) = \sigma^*(w_{2a}) = r_a\tau$ (fixing $\mathrm{vars}(B)$) unifies $A_B$ and $Q_B$, and by triangular induction on $a = 1, \dots, 2\ell$ any unifier $\rho$ factors as $\rho = \sigma^*\eta$ on $\mathrm{vars}(A_B) \cup \mathrm{vars}(Q_B)$ (with $\eta(x) = x\rho$ on $\mathrm{vars}(B)$; see `N1`). Therefore $B_0\sigma^* = B_0\tau = B$ literally.

### Step 3 & Remarks (`PROOF.md:88–104`)
- For each $B \in \mathcal{B}$: if $B$ is $nn$-free, take an $nn$-free condensed-detachment proof from L1–L3 (`cs/0301026 L935–937`); if $B$ exhibits double negation, concatenate $nn$-free condensed-detachment proofs of $P_B$ and $Q_B$ followed by the single step $D(P_B, Q_B) = B$.
- Concatenating over all $B \in \mathcal{B}$ gives a condensed-detachment proof of $\mathcal{B}$ from L1–L3 whose only deduced steps exhibiting double negation are the exact syntactic formulas in $\mathcal{B}$ that exhibit double negation.
- Remarks 1–4 checked and confirmed accurate (raw modus ponens impossibility for $i(n(n(x)), x)$ since it matches no instance of L1–L3; compact $m = 2$ tautological witness for $i(n(n(x)), x)$; `L980` parenthesis fix; generalization via Corollary `L1010–1016`).

---

## 3. Computational & Clean-Room Verification

### Provided `verify.py` Execution
Command:
```text
.venv/bin/python -B -W error -u targets/beeson-cs0301026-stronger-dne/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
Running beeson-cs0301026-stronger-dne exact verification suite...
  [OK] Suite 1: Claim 1 AND encoding (m=1..6)
  [OK] Suite 2: Claims 2-3 (13 explicit + 250 synthesized tautologies)
  [OK] Suite 3: Remarks 1 & 2 (raw MP impossibility + m=2 DNE witness)
  [OK] Suite 4: cs/0301026 L1-L3 nn-free proofs (D1, L4, L5, K, C)
PASS
```
Zero imports, zero floats, zero division/modulo operators.

### Independent Clean-Room Re-Verification
Implemented Martelli–Montanari unification from scratch (independent of `verify.py`'s recursive `mgu`) and verified `construct_PQ` on deeply nested tautologies (including Frege DNE/DNI, Peirce's law with nested double negations everywhere, outer `nn` + triple negation, quadruple negation, and mixed 2-/3-negation contraposition), confirming $nn$-freeness, tautology status, disjointness, exact literal equality $B_0\sigma = B$, and MGU composition with non-trivial substitutions:
```text
CLEANROOM_BEESON_OK cases=6 exact_mgu_literal_B=True
```

---

## 4. Non-Blocking Notes

- **`N1` (`PROOF.md:82`, minor domain precision in MGU factorization):** Setting $\eta(u) := u$ outside $\mathrm{vars}(B)$ yields $\rho = \sigma^*\eta$ on $\mathrm{vars}(A_B) \cup \mathrm{vars}(Q_B)$ (the full domain of unification); setting $\eta(u) := u\rho$ outside $\mathrm{vars}(A_B) \cup \mathrm{vars}(Q_B)$ makes $\rho = \sigma^*\eta$ on all variables globally. Purely cosmetic.
- **`N2` (`verify.py:13`, minor docstring nit):** Docstring mentions *"exact MGU property checked against random unifiers"*, whereas `test_claims2_3()` verifies exact `mgu`, literal `got == B`, triangularity, and `subst(v, s) == v` on `vars(B)` (without iterating over random unifiers). Purely cosmetic.
