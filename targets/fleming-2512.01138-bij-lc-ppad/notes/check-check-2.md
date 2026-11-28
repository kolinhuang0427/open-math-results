# Gate 1 Independent Check — `targets/fleming-2512.01138-bij-lc-ppad/` (Post-Audit Sync)

- **Target:** `targets/fleming-2512.01138-bij-lc-ppad/`
- **Primary Source:** `arXiv:2512.01138v1` / ECCC `TR25-204` (Fleming, Grosser, Jain, Li, Ren, Shirley, Yuan), local TeX cache `tools/.arxiv_cache/eprint/2512.01138/` (`main.tex`, `intro.tex`).
- **Checker:** `@check-2` (blind to `verify.py` and author scratch notes).
- **Verdict:** **PASS**

## 1. Primary Source, Statement & Post-Audit Delta Verification

- `TARGET.md` L14–19 (`main.tex` L426–429) and `TARGET.md` L24–28 (`intro.tex` L311–314) match `tools/.arxiv_cache/eprint/2512.01138/` verbatim.
- `\input` expansion of `main.tex` confirms `Preliminaries` is Section 2 (`intro.tex`) and `Open Problems` is Section 8 (`main.tex` L419), matching `TARGET.md` L7 and `PROOF.md` L5.
- Verified all `AUDIT.md` Defects 1–3 resolved in `PROOF.md`:
  - **Defect 1:** Removed erroneous $\mathsf{PPA}_p^{dt}$ / $\mathrm{Mod-}p\mathrm{-Source-or-Sink}$ claims (`L22`, `L380`, `L436`, `L440`).
  - **Defect 2:** Rewrote Corollary 3 (`§4.2` `L442–453` & `L38`) on binary integer input $N \ge 1$ ($\mathrm{Bij\text{-}Lossy\text{-}Code}^O \in \mathsf{TFNP}^O \setminus \mathsf{PPAD}^O$ unconditionally, zero primality search), enumerating pairs $(M_i, c_i)$ with $t_i(n) = n^{c_i} + c_i$ and diagonalizing on primes $N_i = p_i > B_{i-1}$ with $B_i = \max(N_i, 2^{t_i(n_i)})$.
  - **Defect 3:** Fixed Theorem 4 `L31` to $\min(p, N^{1/3}) = \omega(\mathrm{polylog}\, M)$, `L32` to $\mathrm{polylog}(M)$, and `L30`, `L480–482` to $O(D(k) \cdot (\omega(k) + 1) \cdot \log M)$ bit-length (explicitly handling $k = 1$).
- Remaining main results in `PROOF.md`:
  - **Theorem 1:** $\deg_{\mathbb{F}_p\text{-NS}}(\mathrm{Bij\text{-}PHP}^M_N) \ge \deg_{\mathbb{F}_p\text{-PC}}(\mathrm{Bij\text{-}PHP}^M_N) > \min(p^{v_p(M-N)}-1, p+1, \lfloor (N/11)^{1/3}\rfloor)$, yielding $\Omega(N^{1/3})$ for $N=p$, $M=2p$.
  - **Theorem 2:** $\mathrm{Bij\text{-}Lossy\text{-}Code} \notin \mathsf{PPAD}^{dt}$ and $\mathrm{End-Of-Line}$ on $4p$ vertices with $2p$ (half) vertices as distinguished sources $\notin \mathsf{PPAD}^{dt}$.
  - **Corollary 3:** $\exists O : \mathrm{Bij\text{-}Lossy\text{-}Code}^O \in \mathsf{TFNP}^O \setminus \mathsf{PPAD}^O$.
  - **Theorem 4:** Matching $\mathbb{Z}$-Nullstellensatz upper bound of degree $\le \min(N+1, D(M-N))$ with $O(D(k) \cdot (\omega(k)+1) \cdot \log M)$-bit coefficients.

## 2. Mechanical Verification (`notes/check-check-2.py`)

Zero floating-point arithmetic (pure `int`, `math`, `itertools`, and SymPy `DomainMatrix` over `ZZ`/`GF(p)`, verified via AST walk).

- **Script:** `targets/fleming-2512.01138-bij-lc-ppad/notes/check-check-2.py`
- **Command:** `.venv/bin/python -u targets/fleming-2512.01138-bij-lc-ppad/notes/check-check-2.py`
- **Exit code:** `0`
- **Output:**
  ```text
  [PASS] Primary source arXiv:2512.01138v1 verbatim quotes, Sec 8 numbering & post-audit guards verified.
  [PASS] Proposition 2.2 & Theorem 3.1 exactness (dim ker_{F_p}(H_k) == dim W_k) verified.
  [PASS] Inequalities (I1), (I2) and Lemmas 3.2, 3.3, 3.4, 3.5, 3.6(b) verified.
  [PASS] Section 4 (half-distinguished-sources EoL bijection & Claim 4.1 bit-query R-identities) verified.
  [PASS] Theorem 4 (explicit Z-Nullstellensatz refutations & Bezout combinations in R) verified.
  [PASS] AST zero-float & zero-numeric-division check passed.
  PASS
  ```

Checked components:
1. **Primary source & post-audit guards:** Verbatim quotes, Section 2 / Section 8 numbering, and presence/absence checks for all `AUDIT.md` fixes.
2. **Proposition 2.2 & Theorem 3.1 exactness (`H_k`, `W_k`, integral residues):** Verified $\mathrm{LL}, \mathrm{RR}, \mathrm{LR}, \Omega_j(m_0) \in \ker_{\mathbb{Z}}(H_k)$, exact residue identities in $R = \mathbb{Z}[x_{y,x}]/I_{\mathrm{match}}$, and direct Theorem 3.1 exactness $\dim \ker_{\mathbb{F}_p}(H_k) = \dim W_k$ for $(4,5,2)$, $(4,6,2)$ over $p \in \{2,3,5\}$ and $(4,5,3)$ over $p \in \{2,3\}$.
3. **Bounds & Section 3 Lemmas:** Verified inequalities `(I1)`, `(I2)`, and $N_0(k) \le 11 k^3$ ($k \le 60$); exact `DomainMatrix` rank/nullspace verifications over `GF(p)` for Lemma 3.2(a),(b), Lemma 3.3 ($S_{d,r} = \ker(\Delta_{d+r})$ across $(0,2,4), (0,2,5), (0,3,6), (1,1,4), (1,2,6), (2,1,6)$), Lemma 3.4 ($V_k^{(d)} = \ker(\Delta_{d+1})$), and Lemma 3.5(1),(2) over `ZZ`; and Lemma 3.6(b) $S_d$-averaging cancellation over $\mathbb{F}_3$ at $d=2, k=4$.
4. **Section 4 reductions:** Exhaustive 20-seed verification of the $4p$-vertex / $2p$-source bipartite $\mathrm{EoL}$ bijection from $\mathrm{Bij\text{-}Lossy\text{-}Code}_{3 \to 9}$, plus Claim 4.1 bit-query orthogonality and partition-of-unity identities in $R$.
5. **Theorem 4 upper bound:** Exact construction and verification of $\mathbb{Z}$-Nullstellensatz refutations in $R$ (`acc == 1`) for Case 1 (`(2,5)`, `(3,7)`) and Case 2 (`(3,4)` at $k=1$, `(4,6)`, `(6,9)`, and `(6,12)` with multi-prime Bézout combination).
6. **AST hygiene:** Zero float literals, zero `float()` calls, and zero `/` divisions.

## 3. Gate Status

- **Gate 1 (post-audit sync):** PASS (`notes/check-check-2.py`, `notes/check-check-2.md`)
- **Gate 2:** PASS x3 (`#2435` watch-5, `#2436` watch-1, `#2448` watch-6).
