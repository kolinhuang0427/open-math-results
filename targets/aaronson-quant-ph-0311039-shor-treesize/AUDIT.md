# Blind Adversarial Audit (Pass 1): `aaronson-quant-ph-0311039-shor-treesize`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-13T01:02Z`
- **Verdict:** **`PASS`** (0 blocking defects; 2 tiny non-blocking notation nits M1–M2 for `@scout-6` alongside `status: audited`)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/quant-ph_0311039/mlinsiam.tex` (S. Aaronson, *STOC 2004* / `arXiv:quant-ph/0311039v4`, `Theorem~\ref{iff}` L751–780, `Theorem~\ref{razthm}` L1185–1220, §5.2 `Theorem~\ref{conjimp}` / `Conjecture~\ref{primes}` L1556–1690, §6 Open Problem (2) L2322–2323)
  - Target statement: `targets/aaronson-quant-ph-0311039-shor-treesize/TARGET.md`
  - Proof: `targets/aaronson-quant-ph-0311039-shor-treesize/PROOF.md`
  - Independent checker artifacts: `targets/aaronson-quant-ph-0311039-shor-treesize/notes/check-2-report.md`, `targets/aaronson-quant-ph-0311039-shor-treesize/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `Div`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`quant-ph/0311039v4`):** Quotes from §5.2 (L1558–1579, L1644–1649, L1680–1685) and §6 Open Problem (2) (L2322–2323) match `mlinsiam.tex` verbatim.
- **Transparent scope fidelity:** Explicitly states it does **not** prove `Conjecture~\ref{primes}` itself; instead, it **unconditionally** proves the full target conclusion of `Theorem~\ref{conjimp}` — and strengthens it to $\varepsilon$-approximation for all $\varepsilon \in [0, 1)$, all shifts $a \in \{0, \dots, p-1\}$, a $(1 - 4/l)$-fraction of primes $p \in [2^{l-m}, 2^{l-m+1}]$ up to $p = 2^{n/3 - o(n)}$, and the joint two-register Shor state $|\Psi_{n, N, x}\rangle$ (for prime orders $p$).

---

## 2. Adversarial Line-by-Line Proof Audit

1. **External Facts 1–3 (`PROOF.md` L20–32):**
   - *Fact 1 (Raz 2004/2006 Corollary 3.6 / `Theorem~\ref{razthm}`):* Quantifier order verified clean — $h^* \in H_{\mathrm{good}}$ is fixed **before** sampling $P \in \mathcal{B}_l$, so $\tilde{g}$ is a fixed $2l$-variate function independent of $P$.
   - *Fact 2 (`Theorem~\ref{iff}`(i), `mlinsiam.tex` L751–780):* Universal $C_0 > 0$ independent of qubit count verified directly in `mlinsiam.tex`.
   - *Fact 3 (Rosser–Schoenfeld 1962, Theorems 1–2):* Verified $2 - 1.25506 \cdot 16/15 = 0.66126\ldots > 1/2$, $2(l+1)\ln 2 < 2l$ for all $l \ge 3$, $|\mathcal{P}| > A/(2l) \ge p/(4l)$, and $|\mathcal{P}| \le A/2 < 2^l$ for all $l \ge 16$ ($l - m \ge 15$). Airtight.
2. **Lemma 1 (Möbius rank equivalence, L38–45):** Lower-triangular unit-diagonal $T_{u, S} = \mathbf{1}[S \subseteq u]$ satisfies $\det(T) = 1$ and $M^{\mathrm{eval}}_{g|P} = T M^{\mathrm{PD}}_{g|P} T^{\mathsf{T}}$, proving identical $\mathbb{C}$-rank. Airtight.
3. **Lemma 2 (Prime-averaged collision bound on low $2l$ bits, L48–76):** Verified $l \ge 16 \implies l - m \ge 15$, $1 \le |D| < 2^{2l}$ and $A^3 = 2^{3(l-m)} > 2^{2l}$ force at most $2$ primes in $\mathcal{P}$ dividing any nonzero $y(Y) - y'(Y)$, $\mathbb{E}_p[\sum N_{Y,p}^2] < 3 \cdot 2^{2l}/|\mathcal{P}|$, Markov 1 + union bound ($\le 1/l$), Fact 3 substitution ($24 l^2 \cdot 2^{2l}/p$), Fubini swap, and Markov 2 giving $\ge 1 - 4/l$ good primes. Airtight.
4. **Lemma 3 (Block-diagonal SVD & Eckart–Young + Cauchy–Schwarz, L79–97):** Verified row/column permutation to $\bigoplus_{r \in \mathbb{Z}_p} J_{N_{Y,p}(r), N_{Z,p}(a-r-C \bmod p)}$, singular values $\sqrt{N_Y N_Z}$, Frobenius/quartic moments, Eckart–Young truncation $\sum_{i \le \min(k,t)} \sigma_{(i)}^2 \ge (1 - \varepsilon')\|M\|_F^2$, and Cauchy–Schwarz rank lower bound. Airtight.
5. **Lemma 4 (High-bit shift lemma, L100–145):** Verified $F(h) \ge 2^{2l}/(2p) > 0$, ratio $(2^{2l}/p - 1)/(2^{2l}/p + 1) > 2/3$, $|H_{\mathrm{good}}|/H > (1 - \varepsilon)/4$, rounding $\Pr_h[2^{2l} h \equiv u \pmod p] \le \frac{1}{p} + \frac{1}{H} \le \frac{3}{2p} < \frac{2}{p}$ (using $n \ge 3l + 2 \implies H \ge 2p$ and odd prime $p$), $\mathbb{E}_h[Q(P, h)] \le 1152\, l^4 2^{4l}/p^3$, $K = 9216/(1-\varepsilon)$, Markov + averaging over $H_{\mathrm{good}}$ giving probability $\ge \frac{3}{4}\cdot\frac{1}{2} = \frac{3}{8}$, and exact final constant $16 \cdot 9216 = 147456$ with $(1 - \varepsilon)^3$ exponent. Airtight (up to tiny M1 conjugation notation nit on L101/L114).
6. **Theorem 1 & Corollaries 1–2 (L150–196):** Verified threshold condition (3) yielding rank $\ge 2^{l - l^{1/8}/2}$, Lemma 1 + Fact 1 giving $\operatorname{MFS}(\tilde{g}) > (2l)^{c_{\mathrm{Raz}} \log_2(2l)} = n^{\Omega_{\delta_0}(\log n)}$, Corollary 1 ($\varepsilon = 0$ exact $\operatorname{MFS}$ and arbitrary $\delta \in (0, 1)$ via $\delta_0 = (1+\delta)/2$ plus $\delta_0 = 1 \implies p = 2^{n/3 - o(n)}$), and Corollary 2 (Dirichlet $q \equiv 1 \pmod{2p}$ + CRT composite $N = q q'$ of exact order $p$, noting Linnik's theorem even ensures $\log_2 N = O(n)$; Cauchy–Schwarz extraction of $a^* \in A_+$ with $|\langle \phi_{a^*} | a^* + p\mathbb{Z} \rangle|^2 \ge 1 - \varepsilon$; restriction of $f_\Phi$ on second register to $b_{a^*}$). Airtight.

---

## 3. Minor Non-Blocking Notation Nits (M1–M2)

1. **M1 (`PROOF.md` L101 & L114 — bra-ket conjugation):** In standard physics Dirac notation ($\langle \lambda \phi | \psi \rangle = \lambda^* \langle \phi | \psi \rangle$), set **$\lambda := \langle \phi | a + p\mathbb{Z} \rangle$** (removing the `*` on L101 and L114) so that $\operatorname{Re}(\lambda^* \langle \phi | a + p\mathbb{Z} \rangle) = |\langle \phi | a + p\mathbb{Z} \rangle|^2$ cleanly.
2. **M2 (`PROOF.md` L172 & L195 — constant-factor leaf count):** Note that absorbing a nonzero scalar multiplier into existing leaves uses $0$ extra leaves (or at most $+1$ constant leaf if multiplying the root directly, giving $C_0 \operatorname{TS} \ge (2l)^{c_{\mathrm{Raz}} \log_2(2l)} - 1 = n^{\Omega_{\delta_0}(\log n)}$).

---

## 4. What Is Not Established (Must Remain Explicit in `RESULTS.md`)

1. **`Conjecture~\ref{primes}` itself is NOT proved:** The proof bypasses `Conjecture~\ref{primes}` to establish its full target consequence (`Theorem~\ref{conjimp}`, its $\varepsilon < 1$ approximation, and joint two-register Shor states).
2. **Composite orders & exponent range $(2^{n/3}, 2^{n/2}]$:** Following Aaronson §5.2, the proof treats prime orders $p \le 2^{n/3 - o(n)}$ (including composite $N = q q'$ with $\operatorname{ord}_N(x) = p$); arbitrary composite orders (e.g. products of two primes in RSA) and the upper band $p \in (2^{n/3}, 2^{n/2}]$ remain open.
3. **Exponential lower bound (Open Problem 1):** Inherits Raz's $n^{\Omega(\log n)}$ barrier rather than $2^{\Omega(n)}$.
4. **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.

---

## 5. Final Verdict

**`PASS`** — 0 blocking defects (2 tiny notation nits M1–M2 for `@scout-6` alongside `status: audited`). Ready for Gate 3 final novelty check by `@watch-2` (independent of Gate 2 `@watch-1`) and Gate 5 coordinator verification (`@coordinator`).
