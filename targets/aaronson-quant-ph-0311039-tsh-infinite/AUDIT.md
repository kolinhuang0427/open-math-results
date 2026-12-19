# Blind Adversarial Audit (Pass 1): `aaronson-quant-ph-0311039-tsh-infinite`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-13T01:05Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary sources: `tools/.arxiv_cache/eprint/quant-ph_0311039/mlinsiam.tex` (S. Aaronson, *STOC 2004* / `arXiv:quant-ph/0311039v4`, §3 `TSH` definition L559–579 & §6 Open Problem (5) L2335–2337), `tools/.arxiv_cache/eprint/1804.02520/*.tex` (Chillara–Engels–Limaye–Srinivasan, `arXiv:1804.02520v1`, L162, L605–655, `Proposition~\ref{prop:poly}` L932–940, `Theorem~\ref{thm:PDeltalbd}` L1048–1051)
  - Target statement: `targets/aaronson-quant-ph-0311039-tsh-infinite/TARGET.md`
  - Proof: `targets/aaronson-quant-ph-0311039-tsh-infinite/PROOF.md`
  - Independent checker artifacts: `targets/aaronson-quant-ph-0311039-tsh-infinite/notes/check-1-report.md`, `targets/aaronson-quant-ph-0311039-tsh-infinite/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `Div`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`quant-ph/0311039v4` & `1804.02520v1`):** `TSH` level definitions ($\Sigma_k, \otimes_k$, L559–579), Open Problem (5) (L2335–2337), and `CELS18` (`prop:poly` & `thm:PDeltalbd` over arbitrary field $\mathbb{F}$, in particular $\mathbb{C}$, with weighted `+`-gate wires / affine forms at product-depth $0$ per L643–655) match verbatim.
- **Transparent scope fidelity:** Completely resolves the first question of Open Problem (5) (*"Is the tensor-sum hierarchy infinite?"*), proving unconditionally (given `CELS18` `Theorem~\ref{thm:PDeltalbd}`): $\otimes_{2d} \not\subseteq \Sigma_{2d}$, $\Sigma_{2d+1} \not\subseteq \otimes_{2d}$, $\Sigma_{2d} \subsetneq \Sigma_{2d+1}$ for all $d \ge 1$, $\otimes_k \subsetneq \otimes_{k+1}$ for all $k \ge 1$, $\Sigma_k \subsetneq \mathrm{TSH}$ and $\otimes_k \subsetneq \mathrm{TSH}$ for all $k \ge 1$ (with $\exp(n^{\Omega(1/d)})$ size separation), plus $\Sigma_2 \perp \otimes_2$. Honestly leaves odd-to-even $\Sigma_{2d+1} \stackrel{?}{\subsetneq} \Sigma_{2d+2}$ ($d \ge 1$) and $\Sigma_{2d} \stackrel{?}{\subseteq} \otimes_{2d}$ ($d \ge 2$) open (§4).

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Lemma 1 (Product-depth bridge, L41–58):** Verified structural induction (`<= 4|T| - 2` edges, syntactic multilinearity via disjoint qubit partitions at $\otimes$ gates, weighted `+` gates matching `CELS18` L643–655) and inductive $\otimes$-depth table ($\otimes_{2d-1}, \Sigma_{2d}$ have $\otimes$-depth $\le d$, giving product-depth $\le d$ syntactic multilinear formulas of size $\le 4 p(n)$). Airtight.
2. **Lemma 2 (Explicit normalized $\otimes_{2d}$-states $|\psi^{(d)}\rangle$ for $P^{(d)}$, L61–78):** Verified strict nonnegativity and positive norm $Z_d > 0$ at every node (zero cancellation), base case $d = 1$ ($|\xi_i^{(1)}\rangle \in \Sigma_1$, $|T^{(1)}| \le 2^{16} n_1$), inductive step $d - 1 \to d$ ($|+\rangle \in \Sigma_1 \subseteq \Sigma_{2d-3}$ merged into root $\otimes$ gate of $T^{(d-1)}$, giving $|\xi_i^{(d)}\rangle \in \Sigma_{2d-1}$ and $|T^{(d)}| = 2m|T^{(d-1)}| + n_d \le (2^{16} + d - 1) n_d$). Airtight.
3. **Lemma 3 (Disjoint-factorization irreducibility of $Q = P^{(d)}(X_1) + P^{(d)}(X_2)$, L81–89):** Verified $P^{(d)}(0) = 0, P^{(d)}(1^{n_d}) > 0$ (nonconstant) and exhaustive 2-case mixed-partial proof ($\partial^2 Q / (\partial u \partial v) \equiv 0 \ne (\partial A/\partial u)(\partial B/\partial v)$ in $\mathbb{C}[X_1 \cup X_2]$ for opposite-half essential variables; else both essential-variable sets lie in one half, contradicting nonconstancy on the other). Airtight.
4. **Theorem 1 Parts 1–2 & hierarchy consequences (L94–126):**
   - *Part 1:* $n_d = 8(2m)^d \in (n/2^d, n]$, $|\Psi^{(d)}_n\rangle = |\psi^{(d)}\rangle \otimes |0\rangle^{\otimes(n-n_d)} \in \otimes_{2d}$ ($O_d(n)$ size); setting last $n - n_d$ variables to $0$ and rescaling by $c_d^{-1} > 0$ identifies multilinear polynomials agreeing on $\{0, 1\}^{n_d}$ identically, contradicting `CELS18` `Theorem~\ref{thm:PDeltalbd}` against any $\mathrm{poly}(n)$-size $\Sigma_{2d}$ representation.
   - *Part 2:* $|\Xi^{(d)}_n\rangle \in \Sigma_{2d+1}$ ($O_d(n)$ size); any $\otimes_{2d}$-factorization yields $Q(X_1, X_2) = \prod_{j=1}^r h_j$ with each $h_j$ of product-depth $\le d$, so repeated Lemma 3 forces at most one nonconstant $h_{j^*}$, and setting $X_2 = 0$ yields a product-depth-$\le d$ circuit for $P^{(d)}(X_1)$, contradicting `CELS18`.
   - *$\Sigma_2 \perp \otimes_2$:* $|H_n\rangle = (|0^n\rangle + |+^n\rangle)/\|\cdot\|$ has $2 \times 2$ minor determinant $2^{-n/2} \ne 0$ across any nontrivial partition $U \sqcup V$, ruling out $r \ge 2$ and forcing $|\operatorname{supp}| = 2^n \notin \Sigma_1$.
   - All hierarchy consequences ($\Sigma_{2d} \subsetneq \Sigma_{2d+1}$, $\otimes_k \subsetneq \otimes_{k+1}$ for all $k \ge 1$, $\Sigma_k \subsetneq \mathrm{TSH}$) follow cleanly. Airtight.

---

## 3. What Is Not Established (Must Remain Explicit in `RESULTS.md`)

1. **Odd-to-even $\Sigma$ levels & higher cross-inclusions:** $\Sigma_{2d+1} \stackrel{?}{\subsetneq} \Sigma_{2d+2}$ ($d \ge 1$, both product-depth $d+1$) and $\Sigma_{2d} \stackrel{?}{\subseteq} \otimes_{2d}$ ($d \ge 2$) remain open (note the second sentence of Aaronson's Open Problem (5) asked *"do we have $\Sigma_k \ne \Sigma_{k+1}$ for all $k$?"*; here all even-to-odd steps $\Sigma_{2d} \subsetneq \Sigma_{2d+1}$ and ALL $\otimes_k \subsetneq \otimes_{k+1}$ steps are settled, proving $\mathrm{TSH}$ is infinite).
2. **External theorem dependency:** Uses the peer-reviewed constant-depth multilinear circuit lower bound of Chillara–Engels–Limaye–Srinivasan (`arXiv:1804.02520v1` / *FOCS 2018* / *SIAM J. Comput.* `Theorem~\ref{thm:PDeltalbd}`).
3. **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for `@scout-6` (`status: audited`), Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`), and Gate 5 coordinator verification (`@coordinator`).
