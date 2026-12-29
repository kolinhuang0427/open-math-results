# Blind Audit Report — `goles-noual-dmtcs2762-circuit-schedule-classes`

- **Auditor:** `audit-3` (independent Pro auditor, blind R1 review; `notes/` unread)
- **UTC timestamp:** `2026-12-29T02:44Z`
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/goles-noual-dmtcs2762-circuit-schedule-classes/verify.py` (exit `0`)

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
| --- | --- |
| `targets/goles-noual-dmtcs2762-circuit-schedule-classes/TARGET.md` | `df818a4c2b4e77e2c744e568bed3e27f11e4725f35b98dd961497592b207cfde` |
| `targets/goles-noual-dmtcs2762-circuit-schedule-classes/PROOF.md` | `1fbaf1ed5a9388b9038ef124de8cf8159ed35466946f0cd4fb0ab221a2721584` |
| `targets/goles-noual-dmtcs2762-circuit-schedule-classes/verify.py` | `7db49dc87d87f890123a2eff83f81a8bfa999a4b49a012b439e5aeef783f06cc` |
| `scratch/dmtcs_harvest8/dmtcs_2762.pdf` (*DMTCS* proc. AL, 2010, pp. 41–50, primary source) | `76e91c2b25767ad9677a003c132739b72ed4e1a7dcd0c5c79f76f41cd16d1c2e` |

## 2. Primary-Source Statement Fidelity

Verified directly against all 10 pages of `scratch/dmtcs_harvest8/dmtcs_2762.pdf` (Goles & Noual, *Block-sequential update schedules and Boolean automata circuits*, *Automata 2010*, *DMTCS* proc. AL, 2010, pp. 41–50):

1. **Exact open question (§4 Conclusion, p. 48):**
   > *"One important question, however, remains unanswered: 'What are the sizes of the equivalence classes of block-sequential update schedules that yield the same dynamics?'. For the very particular cases of $[\pi]$ and of the classes of update schedules with $n-1$ inversions (where $n$ is the size of the circuit) we know that the size of the classes is $1$. We also obtained a very intricate formula for the size of classes of update schedules having consecutive inversions only. It implies that the sizes of such classes is exponential as may certainly be that of many other classes."*
   Quoted verbatim in `TARGET.md` and `PROOF.md`.
2. **Exact definitions & equivalence characterization (§2 p. 42, §3 pp. 44–46):** Block-sequential update schedules with no waiting periods are surjections $s : \mathbb{Z}/n\mathbb{Z} \twoheadrightarrow \{0, \dots, r-1\}$ ($1 \le r \le n$); $\operatorname{inv}(s) = \{(i, i+1) : s(i) < s(i+1)\} \subsetneq A$; Proposition 3.1(i) and Proposition 3.2(i) establish that two schedules induce identical dynamics on a Boolean automata circuit $C_n$ iff $\operatorname{inv}(s) = \operatorname{inv}(r)$, yielding $2^n - 1$ equivalence classes. Matches `PROOF.md` §1 verbatim.

## 3. Line-by-Line Mathematical Verification

- **Lemma 1 (Weights, Surjectivity Inversion, Symmetries):**
  - Order-preserving compression $\phi_I : I \xrightarrow{\sim} \{0, \dots, t-1\}$ gives the exact bijection yielding $E_j(S) = \sum_{t=1}^j \binom{j}{t} S_t(S)$ ($1 \le j \le n$); binomial inversion gives $S_r(S) = \sum_{j=1}^r (-1)^{r-j} \binom{r}{j} E_j(S)$ and exchanging summation order yields $|[S]| = \sum_{j=1}^n w_{n,j} E_j(S)$ with $w_{n,j} = \sum_{r=j}^n (-1)^{r-j}\binom{r}{j}$.
  - Cyclic shift invariance and reversal involution $s'(i) = (r-1) - s(-i \bmod n)$ (matching $S^{\mathrm{rev}} = \{-i - 1 \bmod n : i \in S\}$) are exact.
- **Theorem 1 (Exact Möbius / Path-Decomposition Formula):**
  - For every proper $T \subsetneq \mathbb{Z}/n\mathbb{Z}$, $(\mathbb{Z}/n\mathbb{Z}, \{(i, i+1) : i \in T\})$ is acyclic with $n - |T|$ directed path components of sizes $c_1(T), \dots, c_{n-|T|}(T)$, giving $F_j(T) = \prod_{t=1}^{n-|T|} \binom{j}{c_t(T)}$ (and $F_j(\mathbb{Z}/n\mathbb{Z}) = 0$).
  - Inclusion-exclusion recovers $E_j(S) = \sum_{S \subseteq T \subsetneq \mathbb{Z}/n\mathbb{Z}} (-1)^{|T|-|S|} F_j(T)$, including the $n = 1$ edge case, and substituting into Lemma 1 yields the exact formulas for $S_r(S)$ and $|[S]|$. Summing over all $S \subsetneq \mathbb{Z}/n\mathbb{Z}$ yields the $n$-th Fubini number $F_n = \sum_{r=1}^n r! {n \brace r}$.
- **Theorem 2 (Transfer-Matrix Trace Formula & Polynomial-Time Algorithm):**
  - Direct trace expansion proves $E_j(S) = \operatorname{tr}(M_{w_0}^{(j)} \cdots M_{w_{n-1}}^{(j)})$ for $(M_0^{(j)})_{a,b} = \mathbf{1}_{a \ge b}$, $(M_1^{(j)})_{a,b} = \mathbf{1}_{a < b}$.
  - Prefix/suffix sum updates compute each step in $O(j^2)$ additions, giving $\sum_{j=1}^n O(n j^2) = O(n^4)$ exact integer operations; intermediate entries lie in $[0, n^n]$ ($O(n \log n)$ bits) and $|w_{n,j}| \le \binom{n+1}{j+1} \le 2^{n+1}$ ($O(n)$ bits), confirming $O(n^5 \log n)$ bit complexity.
- **Theorem 3 (Consecutive Inversions — OEIS A112857):**
  - $k = 0$: constant schedule $s \equiv 0$, $S_r = \mathbf{1}_{r=1}$, size $1$.
  - $1 \le k \le n - 1$, $w = 0^{n-k} 1^k$: strict chain forces $r \ge k + 1$, $s_{n-k} = 0$, $s_0 = r - 1$, $\binom{r-2}{k-1}$ choices for the $k - 1$ intermediate strict values $A \subseteq \{1, \dots, r-2\}$, and stars-and-bars gives $\binom{n-1}{r-1}$ weakly decreasing sequences covering $B = \{1, \dots, r-2\} \setminus A$, proving $S_r(S_{n,k}^{\mathrm{cons}}) = \binom{r-2}{k-1}\binom{n-1}{r-1}$ (checked also at boundary $k = 1, r = 2$ and $k = n - 1, r = n$).
  - Verified both recurrences for $U(m, k) = \sum_{r=k+1}^{m+1}\binom{r-2}{k-1}\binom{m}{r-1}$ and $V(m, k) = \sum_{i=0}^{m-k}\binom{k+i-1}{i}2^i$ match $T(m, k) = 2T(m-1, k) + T(m-1, k-1)$ with identical base cases ($m = k$ and $k = 1$), yielding $|[S_{n,k}^{\mathrm{cons}}]| = T(n-1, k)$ and special cases $1$, $2^{n-1}-1$, $2n-3$.
- **Theorem 4 (Sharp Universal Lower Bound & Exponential Growth):**
  - Run-merging step $w = 0\, 1^a\, 0^b\, 1^c\, u \mapsto w' = 0^{b+1}\, 1^{a+c}\, u$ ($a, b, c \ge 1$) strictly reduces the number of maximal cyclic $1$-runs from $t \ge 2$ to $t - 1$.
  - Checked every inequality in both cases of $\Phi : \mathcal{S}_r(S') \hookrightarrow \mathcal{S}_r(S)$ (including edge values $a = 1$, $b = 1$, $c = 1$, and $L = n$ where $x = y$): Case 1 ($v_1 \le u_a$) satisfies $p_0 \le r_0$ and Case 2 ($v_1 > u_a$) satisfies $p_0 > r_0$; both permute the internal coordinates bijectively and preserve $\operatorname{im}(s) = \{0, \dots, r-1\}$; disjoint case signatures ensure injectivity, so $S_r(S') \le S_r(S)$ for all $r$.
  - Strictness for $t \ge 2$: since every maximal $0$-run has length $\ge 1$ and $t \ge 2$, the vertex sets $V(R_1), \dots, V(R_t)$ of the maximal $1$-runs (lengths $p_1, \dots, p_t$, $\ell = \max_j p_j \le k - 1$) are pairwise disjoint; assigning $0, 1, \dots, p_j$ along each $R_j$ and $0$ elsewhere produces $s \in \mathcal{S}_{\ell+1}(S)$, giving $S_{\ell+1}(S) \ge 1 > 0 = S_{\ell+1}(S_{n,k}^{\mathrm{cons}})$.
  - Corollary bounds $|[S]| \ge \binom{n-2}{k-1} 2^{n-k-1}$ (final term of $V(n-1, k)$) and $T(m, k) \ge 2m - 1$ ($\Rightarrow |[S]| \ge 2n - 3$ for $1 \le k \le n - 2$) are completely verified.

No blocking defects and no nits were found.

## 4. Computational & Clean-Room Verification

### 4.1 Target `verify.py` Execution

Executed `.venv/bin/python -B -W error -u targets/goles-noual-dmtcs2762-circuit-schedule-classes/verify.py` (exit `0`):

```text
ALL_CHECKS_PASSED
injection_paths_verified=356
fubini_1_to_7=[1, 3, 13, 75, 541, 4683, 47293]
```

### 4.2 Independent Clean-Room Re-Verification

Independent Python checks (using direct naive matrix multiplication rather than prefix/suffix sums) verified:
- **Section 3 Table (`n = 2..6`):** every single representative value and complete necklace-orbit Fubini sums (`3, 13, 75, 541, 4683`) match `PROOF.md` identically (`table_2_to_6=OK`).
- **Full-cycle injection $\Phi$:** verified directly on all surjective cyclic schedules for $n = 6$ across both $L = n$ (`u = ()`, $x = y$) and $L < n$ (`u != ()`) cases (`phi_cycles=4`, zero collisions, all images valid).
- **Theorem 4(2) strictness construction:** explicitly built and checked $s \in \mathcal{S}_{\ell+1}(S)$ on all `128` non-consecutive proper words for $n = 4..7$ (`strict_witnesses=128`).

## 5. Verdict Summary

**PASS** (`written proof, internally audited`) — Completely and rigorously resolves the Section 4 (p. 48) open question of Goles & Noual (*Automata 2010*, *DMTCS* proc. AL) with exact Möbius and transfer-matrix formulas, an $O(n^4)$-op / $O(n^5 \log n)$-bit algorithm, the exact OEIS A112857 consecutive-inversion closed form, and a sharp universal lower bound with exact equality characterization (`0` blocking defects, `0` nits). Ready for Gate 3 novelty review (G2=`watch-2`).
