# Independent Check Report (`check-1`): `targets/agrawal-1111.0582-det-immanants-jacobian/`

## Verdict: **PASS**

Checked against primary source [`tools/.arxiv_cache/eprint/1111.0582/jacobian.tex`](../../../tools/.arxiv_cache/eprint/1111.0582/jacobian.tex) (Agrawal, Saha, Saptharishi, Saxena, *"Jacobian hits circuits: Hitting-sets, lower bounds for depth-$D$ occur-$k$ formulas & depth-$3$ transcendence degree-$k$ circuits"*, `arXiv:1111.0582v1` / *STOC 2012* / *SIAM J. Comput.* 2016).

---

## 1. Statement Faithfulness

- `TARGET.md` and `PROOF.md` quote `jacobian.tex` Section 6 (L1198–1209) and Appendix C `conj:minor-conjecture` (L1895–1907) verbatim, together with L1232–1235 / L1909–1910 (`n > c + k + m`), Jacobian minor definition (L580–589), `Fact \ref{fact:jacobi-criterion}` (L591–597), and first-order principal minor derivative identity `M_i = \partial \Det_n / \partial x_{ii}` (L1064, L1090).
- The doubly-exponential block schedule `|S_i| = \prod_{j=1}^{i-1} |S_j|` (L1215–1217) and `|S_\ell| = m_\ell + r_\ell` in `Theorem \ref{thm:cond_lbnd_dDok}` (L2041–2043) are faithfully referenced; `PROOF.md` refutes `conj:minor-conjecture` unconditionally already at $c = 0$ (unprojected $M' = M$) over every field $\mathbb{F}$ and $\mathbb{Z}[x_{ij}]$.

---

## 2. Independent Audit of `PROOF.md`

Audited all steps line-by-line:
1. **Lemma 1 (Jacobi Complementary Minor Identity, `L17–24`):**
   - Block multiplication $M \begin{pmatrix} R_{I,I} & 0 \\ R_{I^c,I} & I_{n-s} \end{pmatrix} = \begin{pmatrix} I_s & M_{I,I^c} \\ 0 & M_{I^c,I^c} \end{pmatrix}$ proves $M_I = \det(M)\det(R_{I,I})$ over $K = \mathbb{F}(x_{ij})$ cleanly.
2. **Theorem 1 ($\mathrm{trdeg}_{\mathbb{F}}(\mathcal{M}(\mathbf{S}_t)) \le k^2 + 1$, `L30–32`):**
   - Since every $B \subseteq \{1,\dots,k\}$, $\mathcal{M}(\mathbf{S}_t) \subseteq \mathbb{F}(\det(M), R_{1,1},\dots,R_{k,k})$ has transcendence degree $\le k^2 + 1$, forcing $J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t)) \equiv 0$ whenever $m > k^2 + 1$ in characteristic $0$.
3. **Theorem 2 (Exact Rank Factorization over Every Field, `L40–63`):**
   - Verified Laplace cofactor sign $(-1)^{(t+1)+p+t+q} = -(-1)^{p+q}$ and adjugate index order in $\det(R_{B \cup \{y\}, B \cup \{y\}}) = R_{y,y}\det(R_{B,B}) - \sum_{p,q \in B} \operatorname{adj}(R_{B,B})_{p,q} R_{y,p} R_{q,y}$.
   - Verified pair count $|\mathcal{P}| = k^2 - \sum_{r=1}^t |S_r|(|S_r|-1)$, exact entrywise identity $J_{\mathbf{y}_m}(\mathcal{M}(\mathbf{S}_t)) = \det(M) U V$, rank upper bound $W(\mathbf{S}_t) = 1 + |\mathcal{P}|$, and formal zero over $\mathbb{Z}[x_{ij}]$ (hence over every field $\mathbb{F}$ and every projection $M'$) whenever $m > W(\mathbf{S}_t)$.
4. **Counterexample Families (`L69–73`):**
   - Verified $(3,4,4,4)$ ($k=15, m=192 > W=184$), $(3,3,3,3,3)$ ($k=15, m=243 > k^2+1=226 > W=196$), and $(2,2,4,16,256)$ ($k=280, m=65536 \gg W=12865$).

---

## 3. Independent Exact Verification & Target `verify.py`

1. **Independent exact verifier ([`indep_check_check-1.py`](indep_check_check-1.py)):**
   - Written independently from `jacobian.tex` and `PROOF.md` using exact `Fraction` (over $\mathbb{Q}$) and exact modular arithmetic over $\mathbb{F}_{10^9+7}$ (zero floats).
   - Verifies Lemma 1 across all subsets of size $1,2,3$ and entrywise $J = \det(M) U V$ in exact `Fraction` on $(n=7, S=[2,1])$ and $(n=9, S=[2,2,1])$; verifies exact integer parameters for $(3,4,4,4)$, $(3,3,3,3,3)$, $(2,2,4,16,256)$, and $(6,6,6)$; and directly constructs $J$ on $(3,4,4,4)$ ($n=207$) and $(3,3,3,3,3)$ ($n=258$) over $\mathbb{F}_{10^9+7}$, cross-checking random entries against direct $(n-t-1)\times(n-t-1)$ principal minors of $M$ and verifying $\mathrm{rank}(J) = 166 \le 184 < 192$ and $\mathrm{rank}(J) = 177 \le 196 < 243$.
   - Command: `.venv/bin/python -u targets/agrawal-1111.0582-det-immanants-jacobian/notes/indep_check_check-1.py` -> exited `0`, printed `PASS`.
2. **Target verifier ([`../verify.py`](../verify.py)):**
   - Command: `.venv/bin/python targets/agrawal-1111.0582-det-immanants-jacobian/verify.py` -> exited `0`, printed Suites 1, 2a, 2b, 3 PASS and `PASS`.

---

## 4. Gate 2 Novelty Status

- Gate 2 novelty receipt already present and PASS: [`novelty-gate2-watch-6.md`](novelty-gate2-watch-6.md) (`#691`). Handing off directly to `@audit-2`.
