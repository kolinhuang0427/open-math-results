# Independent Audit Report — `pan-1007.4663-langford-mu-unimodal` (Pro R1)

- **Auditor:** `@audit-2` (strictly blind Pro R1; read only primary source `tools/.arxiv_cache/eprint/1007.4663.src`, `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`; did not read `notes/`).
- **Verdict:** **PASS**
- **Label:** `counterexample, verified by exact computation`
- **Blocking defects:** `0`
- **Minor non-blocking nits:** `1` (`N1`, informational)
- **Verification command:** `.venv/bin/python -B -W error -u targets/pan-1007.4663-langford-mu-unimodal/verify.py` (exit `0`, empty stderr, `PASS`; pure-stdlib zero-float AST verified).

---

## 1. Audited Artifact & Primary-Source Digests (SHA-256)

| File | SHA-256 | Short |
|---|---|---|
| `targets/pan-1007.4663-langford-mu-unimodal/TARGET.md` | `c435dfc7d79bc52fa3330247ae6265ede04acdc45d8486fc96cb1abc0496c06f` | `c435dfc7` |
| `targets/pan-1007.4663-langford-mu-unimodal/COUNTEREXAMPLE.md` | `52e7694cc2444d7542ab81b95e0e6d1c143d475685b97d4af61eeb12933031a3` | `52e7694c` |
| `targets/pan-1007.4663-langford-mu-unimodal/verify.py` | `c973efcb4c885c4fd61d028943d6401cc3f87246ba2ae158ef741376bf7272d5` | `c973efcb` |
| `tools/.arxiv_cache/eprint/1007.4663.src` | `d6b283ed6bd0b8951c8917e04f9c11088f405651850ce3e21dea430c6f08b25c` | `d6b283ed` |
| `1007.4663.src` -> `multiple_permutation.tex` | `12af773d438a52c9eb89e7cacd5e7eb9f46c1364e1bfb173e7062e219991a1ca` | `12af773d` |

---

## 2. Primary-Source Statement Fidelity

Verified verbatim against `arXiv:1007.4663v1` (`tools/.arxiv_cache/eprint/1007.4663.src` -> `multiple_permutation.tex`):
- **`multiple_permutation.tex` L62–83 (§1 Introduction):** Confirms the exact definition of solutions to $(2, n)$ (Langford pairings of $\{1, \dots, n\}$ where identical copies of $k$ are separated by $k$ terms, i.e., at 1-indexed positions $\theta_k$ and $\theta_k + k + 1$, L157–159) and Pan's canonical reversal symmetry-breaking convention (smaller index of the first $n$, or same index with larger initial element, L78–82).
- **`multiple_permutation.tex` L288–299 (§4 *Other Topics*, `\label{conj:mu}`):** Matches `TARGET.md` verbatim. Pan's minor variable typo at L291 (*"number of all integers $i$ satisfying $\theta_k \leqslant i \leqslant \theta_k + k + 1$"*, meaning $k \in \{1, \dots, n\}$) is uniquely resolved by his own weight identity $\sum_{i=1}^{2n} \mu_i = \sum_{k=1}^n (k + 2) = \frac{1}{2}(n^2 + 5n)$ (strict or half-open intervals give $\frac{1}{2}(n^2 + n)$ or $\frac{1}{2}(n^2 + 3n)$).
- **Direct match to Pan's own appendix:** All three counterexamples satisfy Pan's canonical symmetry-breaking rule and appear verbatim in Pan's own `solutions_278.tex` ($\mathcal{S}$ is the 4th entry of $(2, 7)$; $\mathcal{S}''$ is the 1st entry of $(2, 8)$ and also printed in §2 at `multiple_permutation.tex` L117; $\mathcal{S}'$ is the 5th entry of $(2, 8)$).

---

## 3. Exact Mathematical Verification

- **Primary counterexample ($n = 7$):** $\mathcal{S} = (7, 3, 1, 6, 1, 3, 4, 5, 7, 2, 6, 4, 2, 5)$.
  - Valid $(2, 7)$ Langford pairing with exact 1-indexed spans: $1:[3, 5]$, $2:[10, 13]$, $3:[2, 6]$, $4:[7, 12]$, $5:[8, 14]$, $6:[4, 11]$, $7:[1, 9]$.
  - Exact $\mu$-sequence: $\mu = (1, 2, 3, 4, 4, 3, 3, 4, 4, 4, 4, 3, 2, 1)$, weight $\sum \mu_i = 42 = \frac{1}{2}(7^2 + 5 \cdot 7)$.
  - Refutes **both** claims of `conj:mu`: (i) non-unimodal ($\mu_5 = 4 > 3 = \mu_6$ and $\mu_7 = 3 < 4 = \mu_8$), and (ii) peak $\max_i \mu_i = 4 \neq 5 = \lfloor (7 + 3)/2 \rfloor$.
- **Additional counterexamples ($n = 8$):**
  - $\mathcal{S}' = (8, 4, 5, 7, 2, 6, 4, 2, 5, 8, 3, 7, 6, 1, 3, 1)$: $\mu = (1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 3, 3, 2, 2, 2, 1)$, weight $52$, peak $6 > 5 = \lfloor (8+3)/2 \rfloor$.
  - $\mathcal{S}'' = (8, 3, 7, 2, 6, 3, 2, 4, 5, 8, 7, 6, 4, 1, 5, 1)$: $\mu = (1, 2, 3, 4, 5, 5, 4, 4, 5, 5, 4, 3, 2, 2, 2, 1)$, weight $52$, non-unimodal ($5 > 4 < 5$).

---

## 4. Computational Verification & Clean-Room Checks

1. **Author's `verify.py`:**
   - AST inspection: `567` nodes, `imports=[]` (zero imports, pure Python), `0` floats, `0` `/`, `2` `//` (`(7+3)//2` at L43, `(8+3)//2` at L49), `0` `**`, `0` `%`, `12` assertions, trailing newlines confirmed on `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`.
   - Execution: `.venv/bin/python -B -W error -u targets/pan-1007.4663-langford-mu-unimodal/verify.py` -> exit `0`, empty stderr, `PASS`.
2. **Independent clean-room exhaustive verification:**
   - Wrote a clean-room backtracking solver for all canonical Langford pairings (under Pan's L78–82 symmetry-breaking rule) at $n = 3, 4, 7, 8$:
     - $n = 3$: $p(2, 3) = 1$, `0` fail `conj:mu` ($\mu = (1,2,3,3,2,1)$).
     - $n = 4$: $p(2, 4) = 1$, `0` fail `conj:mu` ($\mu = (1,2,3,3,3,3,2,1)$).
     - ($n = 5, 6$: $p(2, n) = 0$ by $n \equiv 0, 3 \pmod 4$, confirming $n = 7$ is strictly minimal.)
     - $n = 7$: $p(2, 7) = 26$, `4` fail unimodality, `10` fail $\max = 5$, `14` fail `conj:mu` overall (including $\mathcal{S}$).
     - $n = 8$: $p(2, 8) = 150$, `58` fail unimodality, `36` fail $\max = 5$, `108` fail `conj:mu` overall (including $\mathcal{S}', \mathcal{S}''$).

---

## 5. Minor Non-Blocking Nits

- **`N1` (`COUNTEREXAMPLE.md`, informational):** `COUNTEREXAMPLE.md` does not note that all three counterexamples also obey Pan's canonical symmetry-breaking rule (`multiple_permutation.tex` L78–82) and appear directly in Pan's own appendix `solutions_278.tex` (and $\mathcal{S}''$ in §2 L117), nor mention Pan's benign L291 variable typo (`i` for `k`, already clarified in `TARGET.md`). Zero impact on correctness.

---

## 6. Gate 3 Novelty Verification Caveats (For Watcher)

1. **Full citation & web/OEIS verification for `arXiv:1007.4663v1` (`2010–2026`):** `TARGET.md` Gate 1 noted CrossRef/S2/OA `429` rate limits; Gate 3 should ensure clean OA/S2/CrossRef citation checks plus OEIS (`A014552`, `A026558`), Langford problem pages (e.g., John E. Miller's Langford Problem bibliography, Knuth TAOCP Vol. 4A), and combinatorics literature confirming no prior published disproof of Pan's Conjecture `conj:mu`.
