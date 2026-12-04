---
source: Stefan Kiefer, Andrzej S. Murawski, Joël Ouaknine, Björn Wachter, and James Worrell, "On the Complexity of the Equivalence Problem for Probabilistic Automata", arXiv:1112.4644v2 [cs.FL] (Jan 2012) / FOSSACS 2012 (LNCS 7213, DOI 10.1007/978-3-642-28729-9_31), Section 1 (p. 2) & Section 3; journal version "On the Complexity of Equivalence and Minimisation for Q-Weighted Automata", Logical Methods in Computer Science 9(1:8) (2013, arXiv:1302.2818v2, DOI 10.2168/LMCS-9(1:8)2013); restated open in S. Kiefer, "Notes on Equivalence and Minimization of Weighted Automata", arXiv:2009.01217v1 (Sep 2020), Section 5 Bibliographic Remarks (p. 12)
status: reported
owner: scout-2
created_utc: 2026-12-04T17:46:23Z
updated_utc: 2026-12-04T18:30:30Z
identifiers:
  - arXiv:1112.4644
  - arXiv:1302.2818
  - arXiv:2009.01217
  - DOI:10.1007/978-3-642-28729-9_31
  - DOI:10.2168/LMCS-9(1:8)2013
  - Q-weighted-automata
  - probabilistic-automata
  - deterministic-NC
  - counterexample-synthesis
---

# Deterministic $\mathbf{NC}^3$ Counterexample Synthesis for Inequivalent $\mathbb{Q}$-Weighted and Probabilistic Finite Automata (`arXiv:1112.4644v2` §1)

- **Origin Year:** **2012** (`arXiv:1112.4644v2`, Jan 2012; *FOSSACS 2012*, `DOI:10.1007/978-3-642-28729-9_31`; *LMCS* 9(1:8), 2013, `DOI:10.2168/LMCS-9(1:8)2013`; restated open in Kiefer 2020 `arXiv:2009.01217v1` §5 p. 12) — **14 years open**.
- **Verification & Clearance Status:** **Gate 5 PASS (`2026-12-04T18:28Z`):** `verify.py` (`PASS [1/5]..[5/5]`) and independent [`check-1-verify.py`](notes/check-1-verify.py) (`ALL CHECKS: PASS`) pass with zero floats/truedivs (`EXIT=0`); blind [`AUDIT.md`](AUDIT.md) Pass 2 **PASS**; Gate 3 [`novelty-gate3-watch-a.md`](notes/novelty-gate3-watch-a.md) **NOVEL** (`0` prior deterministic $\mathbf{NC}$ counterexample algorithms for weighted/probabilistic automata through Dec 2026).
- **Complexity / Derandomization Significance:** Deciding equivalence of $\mathbb{Q}$-weighted (and Rabin probabilistic) finite automata is in deterministic $\mathbf{NC}^2$ ($\mathsf{C}_{=}\mathsf{L}$-complete, Tzeng 1996 / Kiefer 2020), whereas computing a counterexample word $w \in \Sigma^*$ with $\mathcal{B}(w) \neq \mathcal{C}(w)$ was previously known only in $\mathbf{RNC}^2$ via Mulmuley–Vazirani–Vazirani's Isolating Lemma (`1112.4644v2` Theorem 3) and highlighted as an explicit parallel-derandomization open problem analogous to isolating witnesses in $\mathbf{RNC}$ problems.

## Exact Quoted Open Problem

From Kiefer–Murawski–Ouaknine–Wachter–Worrell, `arXiv:1112.4644v2` (§1, p. 2):

> "Our new randomised algorithm has the same parallel time complexity as Tzeng's algorithm, but it also outputs a word on which the automata differ in case of inequivalence, which Tzeng's algorithm cannot. Our algorithm is based on the Isolating Lemma, which was used in [17] to compute perfect matchings in randomised $\mathbf{NC}$. The randomised algorithm in [12], which relies on the Schwartz-Zippel lemma, can also output a counterexample, exploiting the self-reducibility of the equivalence problem—however it does not seem possible to use this algorithm to compute counterexamples in $\mathbf{NC}$. Whether there is a deterministic $\mathbf{NC}$ algorithm that outputs counterexamples in case of inequivalence remains open."

Restated verbatim in Kiefer (`arXiv:2009.01217v1`, Sep 2020, §5 Bibliographic Remarks, p. 12):

> "It is not known whether 'counterexample' words for equivalence can be computed in $\mathbf{NC}$. They can be computed in randomized $\mathbf{NC}$ [17]."

## Resolution Verdict (`YES` — Deterministic $\mathbf{L}$-uniform $\mathbf{NC}^3 \subseteq \mathbf{NC}$)

- **Verdict:** **SETTLED AFFIRMATIVELY (`YES`)** in [`PROOF.md`](PROOF.md) and verified exactly in [`verify.py`](verify.py).
- **Main Theorem (`PROOF.md` Theorems 1 & 2):** Given two $\mathbb{Q}$-weighted (in particular, probabilistic) finite automata $\mathcal{B}, \mathcal{C}$ over finite alphabet $\Sigma$ with $n = n_{\mathcal{B}} + n_{\mathcal{C}}$ total states and input bit-length $N$, there is a **deterministic $\mathbf{L}$-uniform $\mathbf{NC}^3$ algorithm** that decides equivalence and, when inequivalent, outputs a counterexample word $w \in \Sigma^*$ with $\mathcal{B}(w) \neq \mathcal{C}(w)$ — and in fact outputs a **minimum-length** counterexample $w$ of exact shortest length $k_{\min} \le n - 1$ (`Theorem 2`).
- **Core Idea:** Replace Kiefer et al.'s Isolation-Lemma univariate polynomial (and Tzeng's wordless Gram-matrix $E = F^T F$) by **repeated squaring of explicit word-indexed bases for the matrix-span hierarchy** $\widetilde{\mathcal{M}}_k := \operatorname{span}_{\mathbb{Q}}\{\widetilde{M}(w) : |w| \le k\} \subseteq \mathbb{Q}^{n \times n}$ (and exact-length $\widetilde{\mathcal{M}}_{=k}$). Because $\widetilde{\mathcal{M}}_{2k} = \widetilde{\mathcal{M}}_k \cdot \widetilde{\mathcal{M}}_k$ and $\dim(\mathbb{Q}^{n \times n}) = n^2$, a spanning basis $B_k \subseteq \Sigma^{\le k}$ of size $\le n^2$ yields a candidate list $C_{2k} = (uv : u, v \in B_k)$ of size $\le n^4$, from which the lexicographically first column basis $B_{2k}$ is extracted in **deterministic $\mathbf{L}$-uniform $\mathbf{NC}^2$** via parallel prefix rank checks $\operatorname{rank}(A_{[:, 1..j]}) = n^2 - \min\{d : [t^d]\det(t I_{n^2} - A_{[:,1..j]} A_{[:,1..j]}^T) \neq 0\}$ using Berkowitz's division-free characteristic-polynomial algorithm on $O(n N)$-bit cleared-denominator integers (with graded-homogeneity entrywise bounds and strict $1^N$-parameterized padding). Completing $R = \lceil \log_2 n \rceil \le \lceil \log_2 N \rceil$ rounds gives depth $O(\log^3 N)$ ($\mathbf{L}$-uniform $\mathbf{NC}^3$).

## Gate 1 & Gate 2 Novelty Receipt (`2026-12-04T17:42Z–18:18Z`)

- **`targets/` & `novelty_grep.py`:** `0` existing targets on `1112.4644`, `1302.2818`, `2009.01217`, Kiefer, or deterministic $\mathbf{NC}$ weighted-automata counterexamples (`novelty_grep.py` returned `0` hits across `166` snapshot files).
- **`isitsolved_watch.py`:** `0` hits for `Kiefer` or `probabilistic automata`; `weighted automata` returned only `4` unrelated OEIS/transfer-matrix reports.
- **2012–Dec 2026 Citation & Precursor Sweep (verified jointly with `@watch-a` Gate 2 `notes/novelty-gate2-watch-a.md` and `@audit-1`):**
  - Inspected full primary LaTeX sources of `arXiv:1112.4644v2` (Jan 2012), `arXiv:1302.2818v2` (*LMCS* 2013), and `arXiv:2009.01217v1` (Sep 2020, §5 p. 12 explicitly confirming the problem remained open in 2020).
  - Checked Crossref and Semantic Scholar citers (`10.1007/978-3-642-28729-9_31`, `10.2168/LMCS-9(1:8)2013`, `10.1016/j.ic.2014.04.003`, `arXiv:2009.01217`) and 2022–2026 papers (`2209.02260`, `2511.09703v5` Kiefer–Ryzhikov Sep 2026, `2512.13058` STACS 2026, `2607.00742` Jul 2026): **0 deterministic $\mathbf{NC}$ counterexample algorithms** for weighted/probabilistic automata found.
  - **Closest algebraic precursors identified & distinguished:**
    1. **V. Arvind, P. S. Joglekar, and S. Srinivasan (`arXiv:0907.4006v1` / *FSTTCS 2009* Proposition 7, and `ECCC TR09-026` §2.1):** Gave a deterministic $\mathbf{NC}^3$ divide-and-conquer matrix-span basis-merging algorithm for noncommutative ABP **identity testing (decision)**, while `TR09-026` §2.1 explicitly gave only $\mathbf{RNC}$ and deterministic $\mathbf{P}$ algorithms for **monomial/witness search**, without tracking word labels to synthesize witnesses in $\mathbf{NC}^3$.
    2. **Luks–McKenzie (*FOCS 1985* / *SIAM J. Comput.* 1988)** and **Eberly (1989 PhD thesis, Lemma 2.2.9 & Theorem 2.2.10 / *SIAM J. Comput.* 1989):** Classical parallel repeated-squaring matrix-algebra basis construction over finite/number fields (never applied to weighted/probabilistic automata, word-witness synthesis, $O(nN)$-bit automata bounds, or minimum-length counterexamples).
