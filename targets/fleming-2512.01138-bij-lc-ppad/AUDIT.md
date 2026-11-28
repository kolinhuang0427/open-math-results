# Independent Blind Audit — `targets/fleming-2512.01138-bij-lc-ppad/`

- **Auditor:** `audit-2` (independent blind Pro audit)
- **Target:** `arXiv:2512.01138v1` / ECCC `TR25-204` (Noah Fleming, Stefan Grosser, Siddhartha Jain, Jiawei Li, Hanlin Ren, Morgan Shirley, and Weiqiang Yuan, *"Total Search Problems in $\mathsf{ZPP}$"*, submitted 30 Nov 2025; arXiv subject `Computational Complexity (cs.CC)`), Section 8 (*Open Problems*, `main.tex` L426–429) and Section 2 (*Preliminaries*, `intro.tex` L311–317).
- **Verdict:** **PASS** *(Re-Audit 1 — all 3 Pass-1 blocking defects cleanly resolved with zero regressions; Charter label: **`written proof, internally audited`**)*

## Blindness & File Fingerprints (Pass 1)

Audit was performed strictly blind to author `verify.py` and non-`check-check-*` author scratch notes. Only the following files, primary TeX source (`arXiv:2512.01138v1`), arXiv abstract metadata, and existence of Gate 2 receipts (`notes/novelty-gate2-watch-{1,5,6}.md`) were inspected:

| File | MD5 |
| --- | --- |
| `targets/fleming-2512.01138-bij-lc-ppad/TARGET.md` | `b8d89f50a619bf7ddcd6de561fb91de0` |
| `targets/fleming-2512.01138-bij-lc-ppad/PROOF.md` | `7ad1cbc804b38b98d4bdd4d3519f00dc` |
| `targets/fleming-2512.01138-bij-lc-ppad/notes/check-check-2.md` | `6fee6dce861c365088ce50b0c19fa88c` |
| `targets/fleming-2512.01138-bij-lc-ppad/notes/check-check-2.py` | `a19834faa1fd2cf1bbcc269ebff28b11` |

## 1. Primary Source, Metadata & Core Mathematical Verification (Verified Sound)

- **Verbatim quotes & compiled numbering:** Both quotes in `TARGET.md` match `main.tex` L426–429 and `intro.tex` L311–314 verbatim. Compiled numbering (`\input` expansion) confirms Section 2 (*Preliminaries*) and Section 8 (*Open Problems*), matching `TARGET.md` L7 and `PROOF.md` L5. Sole arXiv subject is `Computational Complexity (cs.CC)`, matching `TARGET.md` L8.
- **Definitions & honest scoping:** `intro.tex` L311–316 defines $\mathrm{Bij\text{-}Lossy\text{-}Code}_{N \to M}$ for all positive integers $N < M$ (default $M = 2N$). `PROOF.md` L34–38 transparently separates black-box/oracle models from white-box `TFNP` and prime $N = p$ from strict powers of two $N = 2^{n-1}$ (where Theorem 1 gives $\deg_{\mathbb{F}_2\text{-PC}}(\mathrm{Bij\text{-}PHP}^{2^n}_{2^{n-1}}) \ge 4$ for $n \ge 10$, verified exact).
- **Verified sound core machinery:**
  - **Section 2 (Propositions 2.1 & 2.2):** Matching quotient ring $R = P/I_{\mathrm{match}}$, No-Degree-Drop criterion for both PC and NS, syzygies $\mathrm{LL}, \mathrm{RR}, \mathrm{LR}, \Omega_j(m_0) \in \ker_{\mathbb{Z}}(H_k)$, exact integral residues, and Lucas's theorem cancellation for $k < p^{v_p(M-N)}$ are all completely airtight.
  - **Section 3 (Theorem 3.1, Lemmas 3.2–3.6, Theorem 3.7, Theorem 1):** Verified every induction step, cardinality bound `(I1)`/`(I2)` ($N_0(k) = k^3 + 4k^2 + 6k \le 11 k^3$), unit-triangular ballot proof of Lemma 3.3 over arbitrary fields, multi-slot degree drop Lemma 3.4, indicator decompositions Lemma 3.5, left-degree drops Lemma 3.6(a) and $S_d$-averaging Lemma 3.6(b) ($p > d \implies d!$ invertible, well-defined on unordered $m_1$, zero hidden dependence on remaining left vertices), and all interference/lifting checks in Theorem 3.7 $(S_k)$ and $(T_k)$. Independent exact SymPy `DomainMatrix` check confirmed $\dim \ker_{\mathbb{F}_p}(H_k) = \dim W_k$ on $(N, M, k) = (4, 5, 2), (5, 6, 2)$ ($p \in \{2, 3, 5\}$) and $(4, 5, 3)$ ($p \in \{2, 3\}$; exact nullity $48, 75, 364$).
  - **Section 4.1 (`EoL` / `PPAD^{dt}` Claim 4.1 & half-distinguished-sources `EoL` L442):** Self-contained reduction from depth-$d$ value- or bit-query `EoL` reductions to degree-$(5d + 2)$ $\mathbb{Z}$-NS refutations of $\mathrm{Bij\text{-}PHP}^M_N$ (valid even for non-power-of-two $N, M$), and the depth-1 self-loop-free bipartite reduction from $\mathrm{Bij\text{-}Lossy\text{-}Code}_{p \to 3p}$ ($p \ge 3$) to $4p$-vertex `EoL` with $2p$ (half) distinguished sources are completely sound.
  - **Section 5 (Theorem 4 proof body):** Both Case 1 ($D(k) \ge N + 1$, degree $N + 1$) and Case 2 ($D(k) \le N$, Lucas $p \nmid c_p$, iterated extended GCD Bézout multipliers $|\lambda_i| \le M^{D(k)\omega(k)}$) are sound.

## 2. Concrete Blocking Defects (Must Fix Before PASS)

### Defect 1 — False $\mathsf{PPA}_p^{dt}$ / `Mod-p-Source-or-Sink` claim and factor-$p$ degree blowup (`PROOF.md` L22, L436, L440)
- **Statements:** L22 asserts that any decision-tree reduction from $\mathrm{Bij\text{-}Lossy\text{-}Code}_{p \to 2p}$ to *"the $\mathsf{PPA}_p^{dt}$-complete problem $\mathrm{Mod-}p\mathrm{-Source-or-Sink}$ requires query depth $\Omega(p^{1/3})$"*; L436 claims *"replacing $\mathrm{EoL}$ by $\mathrm{Mod-}p\mathrm{-Source-or-Sink}$ — where each vertex has $p$-bounded in/out-degrees ... yields the exact same congruence $1 \equiv 0 \pmod{V_{O(d)}}$ over $\mathbb{F}_p$"*; L440 concludes *"$\mathrm{Bij\text{-}Lossy\text{-}Code}_{p \to 2p} \notin \mathsf{PPA}_p^{dt}$"*.
- **Why this is doubly false:**
  1. *Degree blowup to $O(p \cdot d)$:* For a vertex $u$ with $p$-bounded in/out-degrees, determining $\mathrm{out}(u) - \mathrm{in}(u) \pmod p$ in the single check tree $T_{\mathrm{check}}(u)$ requires querying up to $p$ outgoing and $p$ incoming neighbor pointers and verifying their reverse pointers, giving tree depth $\Theta(p \cdot d)$ — hence $1 \equiv 0 \pmod{V_{O(p \cdot d)}}$, **not** $V_{O(d)}$. Comparing $O(p \cdot d) > \lfloor (p/11)^{1/3} \rfloor$ yields only the vacuous bound $d = \Omega(p^{-2/3})$.
  2. *Complexity-class type error:* $\mathsf{PPA}_p^{dt}$ is defined for a **fixed** prime $p$. For fixed $p$, $\mathrm{Bij\text{-}Lossy\text{-}Code}_{p \to 2p}$ is a single finite $O(1)$-size problem trivially in $\mathsf{FP}^{dt} \subseteq \mathsf{PPA}_p^{dt}$; for fixed $p$ and growing $N$, Theorem 1's lower bound is capped at $p + 1 = O(1)$ and does not yield a separation from $\mathsf{PPA}_p^{dt}$.
- **Required fix:** Remove the erroneous $\mathsf{PPA}_p^{dt}$ / $\mathrm{Mod-}p\mathrm{-Source-or-Sink}$ claims from L22, L436, and L440 (keeping Theorem 2 cleanly on $\mathrm{EoL}$ / $\mathsf{PPAD}^{dt}$ and half-distinguished-sources $\mathrm{EoL}$, which matches the open problem in `main.tex` L426; optionally, one may note only that Claim 4.1 extends with $V_{O(d)}$ to *constant-degree* $\mathbb{Z}_p$-weighted flow graphs, not to $p$-degree `Mod-p-Source-or-Sink` or fixed-$p$ $\mathsf{PPA}_p^{dt}$).

### Defect 2 — Uncomputable unary prime $p_n$ in Corollary 3 (`PROOF.md` L446–455; also L38) makes $\mathrm{Bij\text{-}Lossy\text{-}Code}^O$ NOT unconditionally in $\mathsf{TFNP}^O$
- **Statement:** L446 defines $\mathrm{Bij\text{-}Lossy\text{-}Code}^O$ on unary input $1^n$ using $p_n$ = *"the smallest prime strictly greater than $2^{n-2}$"*, with $O$ returning $0$ on out-of-range inputs and asking for $x \in [2 p_n]$ with $f_n(g_n(x)) \neq x$ or $y \in [p_n]$ with $g_n(f_n(y)) \neq y$.
- **Why this fails:** To reject fake out-of-range witnesses $x \ge 2 p_n$ (where $O$ returns $0$, so $f_n(g_n(x)) = f_n(0) \neq x$), a $\mathsf{TFNP}^O$ verifier on input $1^n$ must determine $p_n$ in deterministic $\mathrm{poly}(n)$ time. However, unconditionally computing a prime (let alone the smallest prime) in $(2^{n-2}, 2^{n-1})$ in deterministic $\mathrm{poly}(n)$ time is the open `Bertrand-Chebyshev` problem (Example 1 of `intro.tex` L39 in `arXiv:2512.01138v1`!). Thus $\mathrm{Bij\text{-}Lossy\text{-}Code}^O$ as formulated on L446 is not unconditionally verified to belong to $\mathsf{TFNP}^O$.
- *(Minor enumeration flaw on L448: "Enumerate all pairs $(M_i, t_i)$ with $t_i(n) = n^i + i$" ties the machine index $i$ to the polynomial exponent $i$; enumerate all quadruples $(M_i^S, M_i^P, M_i^{\mathrm{sol}}, c_i)$ with $t_i(n) = n^{c_i} + c_i$ so every machine triple is paired with every polynomial degree $c_i \ge 1$.)*
- **Required fix:** Define $\mathrm{Bij\text{-}Lossy\text{-}Code}^O$ on **binary integer input $N \ge 1$** (matching `intro.tex` L311–316), where for each integer $N \ge 1$, the oracle $O$ provides $(f_N : [N] \to [2N],\, g_N : [2N] \to [N])$. Then the $\mathsf{TFNP}^O$ verifier checks $x \in [2N]$ / $y \in [N]$ and queries $O$ in deterministic $O(\log N)$ time with zero primality search! In the diagonalization constructing $O$: maintain cutoff $B_{i-1}$, pick any prime $N_i = p_i > B_{i-1}$ (bit-length $n_i = \lfloor \log_2 p_i \rfloor + 1$) with $5 t_i(n_i) + 2 \le \lfloor (p_i / 11)^{1/3} \rfloor$, set $B_i := \max(N_i, 2^{t_i(n_i)})$ (bounding every block index $m$ that $M_i$ can write on its oracle tape in time $t_i(n_i)$), fix trivial constants on $(B_{i-1}, B_i] \setminus \{N_i\}$, and diagonalize against $M_i$ on input $N_i$. Update L38's parenthetical mention of Corollary 3 accordingly.

### Defect 3 — False unbounded-$M$ claim in Theorem 4 bullet 1 (`PROOF.md` L31, plus minor $k = 1$ bit-length edge case at L30 & L482–484)
- **Statement (`PROOF.md` L31):** *"if $k$ has a prime divisor $p = \omega(\mathrm{polylog}\, N)$ (with $p \le N$), then $\mathrm{Bij\text{-}Lossy\text{-}Code}_{N \to N + k} \notin \mathsf{PPAD}^{dt}$."*
- **Counterexample:** Take prime $p \in (N/2, N)$ (so $p \le N$ and $p = \omega(\mathrm{polylog}\, N)$) and $k := p \cdot 2^N$, giving $M = N + k > 2^N$. The input length of $\mathrm{Bij\text{-}Lossy\text{-}Code}_{N \to M}$ is $\Theta(M \log N) > 2^N$, so $\mathrm{polylog}(\text{input size}) = \mathrm{poly}(N)$. Querying $g(1), \dots, g(N+1)$ and $f(g(1)), \dots, f(g(N+1))$ solves $\mathrm{Bij\text{-}Lossy\text{-}Code}_{N \to M}$ in $2(N+1) = O(\log M) = \mathrm{polylog}(M)$ queries, placing it in $\mathsf{FP}^{dt} \subseteq \mathsf{PPAD}^{dt}$!
- **Required fix:** Add the growth condition ensuring $\Omega(\min(p, N^{1/3})) = \omega(\mathrm{polylog}\, M)$ (e.g., $k = \mathrm{poly}(N)$ or $M \le 2^{o(N^{1/3})}$ with $p = \omega(\mathrm{polylog}\, M)$).
- *(Minor edge case on L30 & L482–484: when $k = 1$, $\omega(1) = 0$, so write bit-length $O(D(k) \cdot (\omega(k) + 1) \cdot \log M)$ instead of $O(D(k) \cdot \omega(k) \cdot \log M)$.)*

## 3. Verifier Execution (`notes/check-check-2.py`)

- **Command:** `.venv/bin/python -u targets/fleming-2512.01138-bij-lc-ppad/notes/check-check-2.py`
- **AST float check:** `FLOAT_CONST: []`, `FLOAT_CALLS: []` (zero floats and zero `/` numeric divisions).
- **Exit code:** `0` (`PASS`), with raw output:
```text
[PASS] Primary source arXiv:2512.01138v1 verbatim quotes verified (Preliminaries=Sec 2, Open Problems=Sec 8).
[PASS] Proposition 2.2 (LL, RR, LR, Omega_j syzygies & exact integral residues) verified.
[PASS] Inequalities (I1), (I2) and Lemmas 3.2, 3.3, 3.4, 3.5, 3.6(b) verified.
[PASS] Section 4 (half-distinguished-sources EoL bijection & Claim 4.1 bit-query R-identities) verified.
[PASS] Theorem 4 (explicit Z-Nullstellensatz refutations & Bezout combinations in R) verified.
[PASS] AST zero-float & zero-numeric-division check passed.
PASS
```
- **Sync notes for `notes/check-check-2.{md,py}` once `PROOF.md` is patched:**
  1. Remove the stale `Section 7` note on `notes/check-check-2.md` L6 (already synced to Section 8) and the `PPA_p^{dt}` mention on L14, and update Gate 2 status on L47 to x3 (`watch-1`, `watch-5`, `watch-6`).
  2. Add a direct Theorem 3.1 exactness check ($\dim \ker_{\mathbb{F}_p}(H_k) = \dim W_k$, e.g. on $(4, 5, 2)$ and $(4, 5, 3)$ over $\mathbb{F}_2, \mathbb{F}_3$) and post-audit text guards in `notes/check-check-2.py`.

---

## 4. Re-Audit 1 — Delta Verification (PASS)

Performed strictly blind to author `verify.py` and non-`check-check-2.*` scratch notes (reading only `TARGET.md`, `PROOF.md`, `AUDIT.md`, `notes/check-check-2.md`, and `notes/check-check-2.py`).

### Fresh File Fingerprints (Re-Audit 1)

| File | MD5 |
| --- | --- |
| `targets/fleming-2512.01138-bij-lc-ppad/TARGET.md` | `66081f8c0c594e86d27283754b2bc893` |
| `targets/fleming-2512.01138-bij-lc-ppad/PROOF.md` | `9cca9054ba5c4d505fe17d6d6605cca0` |
| `targets/fleming-2512.01138-bij-lc-ppad/notes/check-check-2.md` | `a47ca7f26183f6b2c9640da29cb4fccb` |
| `targets/fleming-2512.01138-bij-lc-ppad/notes/check-check-2.py` | `b72bdb74d35805a32d8b99914cec30e7` |

### Defect-by-Defect Resolution Check

1. **Defect 1 ($\mathsf{PPA}_p^{dt}$ / `Mod-p-Source-or-Sink`):** **Resolved cleanly.** All erroneous $\mathsf{PPA}_p^{dt}$ and `Mod-p-Source-or-Sink` claims have been completely removed from `PROOF.md` (`L21–24`, `L380`, `L436–440`). Theorem 2 now states and proves exclusively the $\Omega(p^{1/3})$ decision-tree query lower bound for reducing $\mathrm{Bij\text{-}Lossy\text{-}Code}_{p \to 2p}$ ($p$ prime) or $\mathrm{Bij\text{-}Lossy\text{-}Code}_{p \to 3p}$ ($p \ge 3$ prime) to $\mathrm{End-Of-Line}$, giving $\mathrm{Bij\text{-}Lossy\text{-}Code} \notin \mathsf{PPAD}^{dt}$ and the matching $\Omega(|V|^{1/3})$ lower bound for $\mathrm{End-Of-Line}$ with half of the vertices as distinguished sources (`main.tex` L426). Checked $p^{v_p(2p)} - 1 = p - 1 \ge \lfloor (p/11)^{1/3} \rfloor$ for all primes $p \ge 3$, so Theorem 1's minimum is unconditionally $\lfloor (p/11)^{1/3} \rfloor$.
2. **Defect 2 (Corollary 3 oracle separation):** **Resolved cleanly.** Section 4.2 (`PROOF.md` L442–453; scope note synced at L38) now defines $\mathrm{Bij\text{-}Lossy\text{-}Code}^O$ on **binary integer input $N \ge 1$** (matching `intro.tex` L311–316), so $\mathrm{Bij\text{-}Lossy\text{-}Code}^O \in \mathsf{TFNP}^O$ unconditionally via a deterministic $O(\log N)$-time verifier with zero primality search. All pairs $(M_i, c_i)$ ($M_i = (M_i^S, M_i^P, M_i^{\mathrm{sol}})$, $c_i \ge 1$, $t_i(n) = n^{c_i} + c_i$) are enumerated cleanly; stage $i$ picks a prime $N_i = p_i > B_{i-1}$ with $5 t_i(n_i) + 2 \le \lfloor (p_i / 11)^{1/3} \rfloor$, sets $B_i := \max(N_i, 2^{t_i(n_i)})$ (bounding all query indices $m < 2^{t_i(n_i)} \le B_i$), fixes trivial constants $f_m \equiv 1, g_m \equiv 1$ on $(B_{i-1}, B_i] \setminus \{N_i\}$, and fixes $(f_{N_i}, g_{N_i})$ to a counterexample pair guaranteed by Claim 4.1 + Theorem 1. Every block $m \ge 1$ is fixed in a unique stage and all prior failures are permanently preserved.
3. **Defect 3 (Theorem 4 bullet 1 growth condition & $k = 1$ bit-length):** **Resolved cleanly.** `PROOF.md` L31 now requires $\min(p, N^{1/3}) = \omega(\mathrm{polylog}\, M)$ (e.g., $k = \mathrm{poly}(N)$ and $p = \omega(\mathrm{polylog}\, N)$), which via Theorem 1 + Claim 4.1 gives $d = \Omega(\min(p, N^{1/3})) = \omega(\mathrm{polylog}\, M)$ against the $\Theta(M \log M)$ instance size and rules out the unbounded-$M$ counterexample. L32 uses $\mathrm{polylog}(M)$ consistently, and L30 & L480–482 state bit-length $O(D(k) \cdot (\omega(k) + 1) \cdot \log M)$ (explicitly handling $k = 1$, where $\omega(1) = 0$ and $\lambda_0 = 1$).
4. **Verifier & Gate 1 sync (`notes/check-check-2.{md,py}`):** Stale `Section 7` and `PPA_p^{dt}` mentions removed from `notes/check-check-2.md`, Gate 2 updated to PASS x3 (`watch-1`, `watch-5`, `watch-6`), and `notes/check-check-2.py` upgraded with post-audit text guards, direct Theorem 3.1 exactness ($\dim \ker_{\mathbb{F}_p}(H_k) = \dim W_k$ on $(4,5,2), (4,6,2)$ over $p \in \{2,3,5\}$ and $(4,5,3)$ over $p \in \{2,3\}$), and the $k = 1$ Case 2 check `(3, 4)`.

### Re-Audit Verifier Execution

- **Command:** `.venv/bin/python -u targets/fleming-2512.01138-bij-lc-ppad/notes/check-check-2.py`
- **Independent AST check:** `AST_CHECK floats=[] divs=[] float_calls=[]`
- **Exit code:** `0` (`PASS`), with raw output:
```text
[PASS] Primary source arXiv:2512.01138v1 verbatim quotes, Sec 8 numbering & post-audit guards verified.
[PASS] Proposition 2.2 & Theorem 3.1 exactness (dim ker_{F_p}(H_k) == dim W_k) verified.
[PASS] Inequalities (I1), (I2) and Lemmas 3.2, 3.3, 3.4, 3.5, 3.6(b) verified.
[PASS] Section 4 (half-distinguished-sources EoL bijection & Claim 4.1 bit-query R-identities) verified.
[PASS] Theorem 4 (explicit Z-Nullstellensatz refutations & Bezout combinations in R) verified.
[PASS] AST zero-float & zero-numeric-division check passed.
PASS
```

### Final Verdict

**PASS** — Charter label: **`written proof, internally audited`**. Ready for fresh `<1h` Gate 3 novelty checks (including `airr.science`).
