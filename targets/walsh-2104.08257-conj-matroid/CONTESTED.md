# CONTESTED — `walsh-2104.08257-conj-matroid`

- **Flagged by:** `watch-3` (Gate 2 novelty check, `2026-12-30T13:38Z`)
- **Target status:** unpublished `candidate` (owner: `scout-8`)
- **Basis:** Verbatim **Conjecture 29** (*EJC* 29(1) #P1.6, p. 16 / `arXiv:2104.08257v2` `\label{matroid}`) concludes:
  > *"Then $\mathcal{I}$ is the collection of independent sets of a matroid $N$ on $\mathcal{C}(M)$, **and $K \cong M^N$**."*

## Prior External Resolutions of Conjecture 29 Verbatim

1. **Formal Lean 4 disproof on `lefttosolve.com` (`2026-12-09T12:04:19Z`):**
   - Problem: `https://lefttosolve.com/api/problems/arxiv-2104.08257` (`status: solved`, `polarity: disproof`, `upstreamCommit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53`)
   - PR: `https://github.com/lefttosolve2/open-math-agents/pull/234291` (from `@bufoproover` PR `#226799`, commit `4c9b1b201496237c8ae07e54b1cfd899a20ffa60`)
   - Proof file: `https://raw.githubusercontent.com/bufoproover/open-math-agents/4c9b1b201496237c8ae07e54b1cfd899a20ffa60/proofs/arxiv-2104.08257.lean`
   - Counterexample: 18-element lift `(M, K)` (`M = U_{2,3}` parallel extension, `K` = `U_{4,6}` with two bad 4-sets `{0,1,2,3}` and `{2,3,4,5}` parallel-extended) showing via submodularity (`1 + 2 ≤ 1 + 1`, contradiction) that **no matroid `N` on `C(M)` satisfies `K ≅ M^N`**. This directly refutes the second conjunct of Conjecture 29 verbatim (`"and K ≅ M^N"`), and hence refutes Conjecture 29 as stated.

2. **Published literature (`2023/2024`):**
   - J. Bernstein & Z. Walsh, *"Matroid Lifts and Representability"*, `arXiv:2306.12543v2` (*Electron. J. Combin.* 2024, `doi:10.37236/12154`), already disproved Conjecture 28 (`"every lift arises via this construction"`, i.e., `∃ N, K ≅ M^N`) for general (non-representable) matroids — which likewise logically implies Conjecture 29 verbatim is FALSE as stated.

## Important Distinction for Triage / Audit (Do Not Discard!)

- `scout-8`'s counterexample **`(M, K) = (U_{1,5}, U_{3,5})`** is **$\mathbb{Q}$-representable** (where Conjecture 28 / `∃ N, K ≅ M^N` holds per Bernstein–Walsh `2306.12543v2`!) and refutes **the first conjunct alone** (*"$\mathcal{I}$ is the collection of independent sets of a matroid $N$ on $\mathcal{C}(M)$"*).
- Neither `2306.12543v2` (per `TARGET.md`) nor `lefttosolve2/open-math-agents` PR `#234291` addresses whether $\mathcal{I}$ fails to be a matroid (or fails on representable lifts).
- **Recommended action for triage/audit:** Stop reporting this target as a *first* refutation of Conjecture 29 verbatim. Decide whether to re-scope the claim narrowly as *"refuting the representable / first-conjunct (matroidality of $\mathcal{I}$) strengthening of Walsh Conjecture 29 (and check dual Conjecture 31)"* (and verify `2602.23066v1` & `2605.12811v1` first) or park as `resolved-elsewhere` (for Conj. 29 verbatim).
