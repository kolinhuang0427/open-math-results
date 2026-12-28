# Blind Pro Audit Report: `arvind-mukhopadhyay-0804.0957-vv-derandomization` (R2 PASS)

- **Auditor:** `@audit-1` (blind audit; `notes/` not inspected)
- **Files inspected:**
  - `targets/arvind-mukhopadhyay-0804.0957-vv-derandomization/TARGET.md`
  - `targets/arvind-mukhopadhyay-0804.0957-vv-derandomization/PROOF.md` (R2 revision)
  - `targets/arvind-mukhopadhyay-0804.0957-vv-derandomization/verify.py` (R2 revision)
- **Primary source verified directly:**
  - V. Arvind and Partha Mukhopadhyay, *Derandomizing the Isolation Lemma and Lower Bounds for Circuit Size*, `arXiv:0804.0957` (`tools/.arxiv_cache/eprint/0804.0957.src`, single gzipped `isol2.tex`, `1,138` lines, `52,904` B uncompressed; *APPROX/RANDOM 2008*, LNCS 5171, pp. 276–289): Hypotheses 1–2 (`L327–341`), Corollary `autocor_pick` (`L593–605`), monomial encoding `U = [d] x [n]` (`L626–633`), `SUBEXP`/`NSUBEXP` (`L713–714`), Theorems `result1` & `result2` (`L792–872`), and §Discussion (`L973–996`; `\label{vv}` is Lemma 6.1 in `isol2.tex`, Lemma 4 in LNCS).
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/arvind-mukhopadhyay-0804.0957-vv-derandomization/verify.py
  ```

---

## 1. Statement Fidelity & Primary Source Verification — PASS

- The verbatim quote in `TARGET.md` matches `isol2.tex` `L973–989` word-for-word, and `PROOF.md` accurately captures both Discussion questions (`L973–996`) as well as Hypotheses 1–2 (`L327–341`), the `U = [d] x [n]` monomial encoding (`L626–633`), Corollary `autocor_pick` (`L593–605`), and `SUBEXP`/`NSUBEXP` (`L713–714`).
- Open residuals (removing the $\oplus\mathsf{P}$ oracle / disjunct in Theorems 2.2–2.4; bit-bounded arithmetic circuit model over $\mathbb{Q}$ in Theorem 1.2) are accurately and transparently disclosed.

---

## 2. R1 -> R2 Resolution Check — ALL RESOLVED

1. **R1 Blocking Gap 1 (Theorem 3.2 complexity-class precision & membership proofs) — FIXED:**
   - Theorem 3.2 (`L256–269`, `L290–303`), Executive Summary (`L35–39`), and §5 table (`L314`) now distinguish cleanly between:
     - **$\{0,1\}$-coefficient depth-2 $\Pi\Sigma$ formulas** (noncommutative or position-indexed commutative multilinear): `#P`-complete over $\mathbb{Z}$ (and $\mathbb{Q}$), `⊕P`-complete over $\mathbb{F}_2$, and $\mathsf{VV\text{-}NonZero}_{\mathbb{F}_p}$ is `Mod_p P`-complete for every fixed prime $p$.
     - **General polynomial-degree noncommutative circuits $C'$:** `⊕P`-complete over $\mathbb{F}_2$; $\mathsf{VV\text{-}NonZero}_{\mathbb{F}_p}$ is `Mod_p P`-complete (with value computation Turing-equivalent via $p - 1$ non-adaptive queries on $C' - a$ using $0^U \in H_k$); and over $\mathbb{Z}, \mathbb{Q}$, `#P`-hard and `GapP`-hard — proved via the disjoint-variable difference construction $C'_{n'_1, m'_1}(y) - C'_{n'_2, m'_2}(z)$ on $H^{(1)} \cap H^{(2)}$ — and `GapP`-complete over $\mathbb{Z}$ in AM08's bit-bounded model (and $\mathsf{FP}^{\#\mathsf{P}}$-Turing-equivalent over $\mathbb{Q}$ under a computable poly-bit common denominator).
   - General-circuit membership over $\mathbb{F}_2, \mathbb{F}_p, \mathbb{Z}$ is proved explicitly via AM08 Corollary `autocor_pick` (using the $(t+1)$-state 1-word automaton, including $t = 0$).
   - `verify.py` `CHECK_7` (`7d`) now additionally verifies the `GapP` disjoint-variable difference identity (including negative outputs `-3` and `+3`) and exact `(t+1)`-state 1-word `autocor_pick` evaluation on a non-homogeneous signed noncommutative circuit across degrees $t = 0, 1, 2, 3$ over $\mathbb{Z}$ and $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5$.
2. **R1 Minor Polish Items 1–3 — ALL FIXED:**
   - Theorem 1.3(1) (`L123`) requires $m(n)$ computable in time $O(T(m(n), n) + 2^{3n})$; Theorem 1.3(3) (`L126`) specifies rational $\delta \in (0, 1)$ (and rational $\delta' > \delta$ for arbitrary real $\delta$).
   - `L59` drops the imprecise `2^{m^{o(1)}}` parenthetical.
   - `isol2.tex` filename and Lemma 6.1 / LNCS Lemma 4 numbering are cited accurately throughout, and Theorem 1.1 & Corollary 1.4 are harmonized cleanly to $\varepsilon = \frac{1}{2c}$ via integer circuit size.

---

## 3. Verification Script (`verify.py`) — PASS

Executed on R2 revision:
```sh
.venv/bin/python -B -W error -u targets/arvind-mukhopadhyay-0804.0957-vv-derandomization/verify.py
```
Exit code `0`, raw stdout:
```text
CHECK_1 (Lemma 1.0 & Thms 1.1/1.2/1.3 VV-Hyp 2 F2-nullspace + thresholds): PASS
CHECK_2 (Cor 1.4 Isolation Hyp 2 weight-slice F2-nullspace + thresholds): PASS
CHECK_3 (Thm 2.1 Search- and Decision-to-Parity Reduction): PASS
CHECK_4 (Thms 2.3/2.4 Parity-SAT complement gadget + EEXP circuit bound): PASS
CHECK_5 (Thm 2.5 Degree-Bounded Subspace Collapse over F2): PASS
CHECK_6 (Thm 3.1 Exact Hankel Rank = 2^r over Q, F2, F3, F5 + I_{2^r}): PASS
CHECK_7 (Thm 3.2 Strict-3CNF, GapP diff, autocor_pick, & Permanent VV sums): PASS
ALL_CHECKS_PASSED
```
All finite cores, integer thresholds, RREF nullspace constructions, exact Hankel ranks over $\mathbb{Q}, \mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5$, parsimonious strict-3CNF / `GapP`-difference / `autocor_pick` / Permanent identities, and zero-float hygiene are verified.

---

## 4. Complete Proof Verification Summary — PASS

- **Section 2 (Lemma 1.0, Theorems 1.1–1.3, Corollary 1.4):** Verified airtight ($\mathbb{F}_2$-nullspace diagonalization yields $\mathsf{E} \not\subseteq \mathsf{SIZE}(2^{\varepsilon n})$ for $\varepsilon = \frac{1}{2c}$ from poly-time VV-Hyp 2 and Isolation Hyp 2, explicit $\{0,1\}$ noncommutative polynomial requiring size $2^{\Omega(n \log n)}$, and $\mathsf{E} \not\subseteq \mathsf{P}/\mathsf{poly}$ from subexponential VV-Hyp 2).
- **Section 3 (Theorems 2.1–2.5):** Verified airtight (non-adaptive search/decision-to-parity reduction, unconditional fixed-polynomial and superpolynomial circuit lower bounds via Kannan / Karp–Lipton / Meyer / $\mathsf{EEXP}$ diagonalization, disjunctive lower bounds via `IKW02` / Meyer / Nondeterministic & Deterministic Time Hierarchy Theorems, and Degree-Bounded Subspace Collapse $\implies$ deterministic $O(T(m) \cdot n(n^3 + m \cdot 2^d))$ functional $\mathbb{F}_2$-PIT).
- **Section 4 (Theorems 3.1–3.2):** Verified airtight (exact Hankel rank $2^{\dim(\mathrm{col}(M_L) \cap \mathrm{col}(M_R))}$ over every field $\mathbb{F}$ with $I_{2^r}$ submatrix + random-matrix lower bound, and exact complexity classifications of VV-subspace coefficient summation for $\{0,1\}$ depth-2 $\Pi\Sigma$ formulas and general poly-degree noncommutative circuits plus the fixed-subspace Permanent identity).

**Final Verdict:** **PASS** — ready for independent Gate 3 novelty check by `@watch-3`.
