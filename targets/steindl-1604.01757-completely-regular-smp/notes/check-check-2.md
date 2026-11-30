# Independent Check Report (`check-2`) — `targets/steindl-1604.01757-completely-regular-smp/`

- **Checker:** `check-2`
- **Target:** `targets/steindl-1604.01757-completely-regular-smp/TARGET.md`
- **Primary Source:** `/tmp/unpack_1604_01757/main.tex` (unpacked from `tools/.arxiv_cache/eprint/1604.01757.src`; Markus Steindl, *"On semigroups with PSPACE-complete subpower membership problem"*, `arXiv:1604.01757v1` / *J. Aust. Math. Soc.* **106**(1):127–142, 2019, `doi:10.1017/S1446788718000010`):
  - `main.tex` `L281–283`, `L425`, `L1469` ($\mathrm{SMP}(S)$ subsemigroup generation `<A> = A^+$ over $S^n$);
  - `main.tex` §6 *Conclusion* `L1565–1578` (finite Rees matrix semigroups with adjoined identity, completely regular case, and the 9-element monoid $S^1$ with $S = \mathcal{M}(\mathbb{Z}_2; \{1,2\}, \{1,2\}; \left(\begin{smallmatrix} 1 & 1 \\ 1 & c \end{smallmatrix}\right))$; transparently noting via `notes/lit-check.md` that §6 is omitted from the printed *J. Aust. Math. Soc.* 2019 version and also appears in Steindl's 2015 JKU Linz PhD thesis Ch. 8 Problem 8.0.2).
- **Gate 2 Novelty:** `targets/steindl-1604.01757-completely-regular-smp/notes/novelty-gate2-watch-6.md` — **PASS** (`#1177`, `@watch-6`).
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness Check

- `TARGET.md` (`L14–18`, `L40–42`) and `PROOF.md` (`L13–35`) quote `1604.01757v1` §6 `L1565–1578` verbatim and preserve exact subsemigroup semantics $\langle A \rangle = A^+$ (handling $b = (\mathbf{1}, \dots, \mathbf{1}) \iff b \in A$).
- Scope boundary is explicit: settles $\mathrm{SMP}(\mathcal{M}(G; I, \Lambda; P)^1) \in \mathsf{P}$ for every finite completely simple (zero-free Rees matrix) semigroup with adjoined identity (`Theorem 1`) and constructs $O(n^3 m)$-time / $\le 5n_b(n_b+1)$-length witnesses for Steindl's 9-element monoid $S^1$ (`Theorem 2`), while leaving zero-containing Rees matrix semigroups $\mathcal{M}^0(G; I, \Lambda; P)^1$ ($|G| > 1$) and multi-$\mathcal{J}$-class completely regular semigroups open.

---

## 2. Proof Audit & Independent Exact Verification (`notes/indep_check_check-2.py`)

Before inspecting `verify.py`, wrote and executed `targets/steindl-1604.01757-completely-regular-smp/notes/indep_check_check-2.py` (exact integer / tuple arithmetic; AST check confirmed `floats: []`, `divs: []`, `float_calls: []`, exit `0`, printed `PASS`):

1. Audited `Lemmas 1–7` (`Support Reduction`, `Left/Right Boundary Closure`, `Idempotent Sandwich e_L` and isomorphism $\Phi: H_{e_L} \to G^n$, non-abelian `Cocycle Identity` $\Phi(uv) = \Phi(u)\Delta(\lambda(u), i(v))\Phi(v)$, `Subgroup Generator Decomposition` $H$, `Disjoint-Support Transition Identity` + coordinate-projection endomorphism closure $\pi_c$, and `Coordinate-Wise FHL Closure`) plus Section 6's $\mathbb{F}_2$ Hadamard factorization $R(u) \odot L(a)$ and incremental RREF witness assembly.
2. Tested Lemma 4 and Lemma 6(2) across `150` random tuples each on $\mathbb{Z}_2$, non-abelian $S_3$ ($3 \times 2$), and non-abelian rectangular $D_4$ ($2 \times 3$).
3. Cross-validated Theorem 1 (`solve_general_smp`) and Theorem 2 (`solve_steindl_s1_with_witness`) against exact semigroup BFS:
   - Boundary cases on Steindl $S^1$ (`A = []`, `b = (1,1,1)` in/not in `A`, `1`-elt witness);
   - `|I| = |\Lambda| = 1` group-with-identity $S_3^1$ (`100` random instances);
   - `900` random/planted instances on Steindl $S^1$ across $n = 2, 3, 4$ (every `YES` witness evaluated directly in $(S^1)^n$ to $b$ with length $\le 5 n_b(n_b+1)$);
   - `300` random/planted instances on non-abelian $S_3$ ($3 \times 2$) and $D_4$ ($2 \times 3$);
   - Adversarial multi-step $\pi_c$-closure and hard-`NO` regression instances.

---

## 3. Target `verify.py` Execution & AST Audit

- Executed `.venv/bin/python -u targets/steindl-1604.01757-completely-regular-smp/verify.py`: exited `0`, printed `PASS` across Tests 1–6 (`800` cocycle/transition checks, `3,000` Steindl $S^1$ BFS checks, `2,040` $S_3/Q_8/\mathbb{Z}_4$ BFS checks, `n = 15, 25, 35` witness reconstruction, adversarial $\pi_c$/$S_3$-commutator/hard-`NO` regressions, and AST zero-float/zero-truediv self-audit independently confirmed `floats: []`, `divs: []`, `float_calls: []`).
