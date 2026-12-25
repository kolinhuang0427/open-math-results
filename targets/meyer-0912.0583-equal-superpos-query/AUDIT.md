# Adversarial Blind Audit — `meyer-0912.0583-equal-superpos-query`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the primary-source paper)
- **Target:** `targets/meyer-0912.0583-equal-superpos-query/`
- **Primary Source:** D. A. Meyer and J. Pommersheim, *"Single-Query Learning from Abelian and Non-Abelian Hamming Distance Oracles"*, *Chicago Journal of Theoretical Computer Science* **2010**, Article 13, pp. 1–15 (`doi:10.4086/cjtcs.2010.013`, `arXiv:0912.0583v1`, VoR `cj10-13-1.tex`)
- **Claimed Verdict (Post-Patch):** `EXACT DICHOTOMY` (TRUE in Models A, B for all $r \ge 1$, and Model C for $r = 1$ and $S_2$-oracles; FALSE in Meyer–Pommersheim's literal ancilla-free Model C for every $S_r$-oracle with $r \ge 3$)
- **Audit Verdict (Pass 2):** **`PASS`** *(upgraded from Pass-1 `NEEDS_FIX` after all 3 items were cleanly patched by `scout-4`)*

---

## 1. Primary-Source Verification

Downloaded and inspected both `arXiv:0912.0583v1` (14 pp.) and the published *CJTCS* 2010 VoR `cj10-13-1.tex` (lines 175–260).

- **Bibliographic metadata:** Exact match (David A. Meyer and James Pommersheim, *CJTCS* 2010, Art. 13, published Aug. 5, 2010, `doi:10.4086/cjtcs.2010.013`, `arXiv:0912.0583v1`).
- **Verbatim source statement (`cj10-13-1.tex:215–236`):**
  > *"Since we assume a uniform prior distribution on $a$, we consider only quantum algorithms that begin with an equal superposition query,⁴ i.e., that pass to the oracle a state of the form $|\eta^0\rangle \otimes \psi = H^{\otimes n}|0\ldots 0\rangle \otimes \psi$, where $H$ is the Hadamard transformation $\bigl({1\atop 1}{1\atop -1}\bigr)/\sqrt{2}$ and $\psi \in \mathbb{C}^r$. If $\mathcal{O}(a) : (\mathbb{C}^2)^{\otimes n} \otimes \mathbb{C}^r \to (\mathbb{C}^2)^{\otimes n} \otimes \mathbb{C}^r$ denotes the action of the oracle with parameter $a$, the problem reduces to identifying which of the $2^n$ states $\mathcal{O}(a)|\eta^0\rangle \otimes \psi$ is returned by the oracle."*
  >
  > **Footnote 4:** *"In fact, we conjecture that for problems with transitive group actions and uniform priors, the optimal solutions always include one that begins with an equal superposition query."*
- Because Meyer & Pommersheim work in the ancilla-free space $\mathbb{C}^X \otimes \mathbb{C}^R$ and define equal superposition queries literally as $|\eta^0\rangle \otimes \psi$ ($\psi \in \mathbb{C}^R$), resolving Footnote 4 completely requires distinguishing Models A (product queries), B (entangled queries with ancilla vs. $|\eta^0\rangle \otimes |\Psi_{RA}\rangle$), and C (literal ancilla-free $\mathbb{C}^X \otimes \mathbb{C}^R$ allowing query–response entanglement vs. $|\eta^0\rangle \otimes |\psi\rangle$).

---

## 2. Pass-1 Findings and Pass-2 Verification of All Fixes

In Pass 1, all existing proofs in `PROOF.md` (Lemmas 1–2, Theorem 1(1)–(2), Corollary, Theorem 2(1)–(2)) were verified to be mathematically sound, but the target was marked `NEEDS_FIX` because `TARGET.md` and `PROOF.md` claimed an unconditional proof without addressing Model C (where Footnote 4 is false for $r \ge 3$).

In Pass 2, re-read `TARGET.md`, `PROOF.md`, and `verify.py` in full and verified every patch:

1. **Exact dichotomy framing (`TARGET.md` & `PROOF.md`):**
   - Reframed cleanly and accurately across Models A, B, and C (with bare `- **status:** candidate` preserved in `TARGET.md` and explicit scope/non-claim notes regarding $X = \mathbb{Z}_2^n$ Hamming-distance oracles and non-commuting $U(2)$ families).
2. **Theorem 1 (Models A & B) + attainment of suprema:**
   - Lemmas 1–2 and Theorem 1(1)–(2) verified airtight (no linear-independence, regularity, or abelian assumption required).
   - Newly added continuity/compactness paragraph (`PROOF.md` lines 76–77): verified $|\langle v_c | M_c | v_c \rangle - \langle w_c | M_c | w_c \rangle| \le 2\|v_c - w_c\|$ for unit $v_c, w_c$ and $0 \preceq M_c \preceq I$, giving $|P_{\mathrm{opt}}(K) - P_{\mathrm{opt}}(K')| \le \frac{2}{|\mathcal{C}|}\sum_c \|K^{1/2}|c\rangle - (K')^{1/2}|c\rangle\|$; combined with continuity of $K \mapsto K^{1/2}$ on the PSD cone and compactness of the unit spheres of $\mathbb{C}^R$ and $\mathbb{C}^R \otimes \mathbb{C}^r$, attainment of optimal equal superposition queries is fully rigorous.
3. **Corollary (Model C for $r = 1$ and $r = 2$ $S_2$-oracles):**
   - $r = 1$ ($\overline{\rho} = (1) = |1\rangle\langle 1|$, arbitrary unitary family) and $r = 2$ ($S_2$-oracles diagonal in $\{|+\rangle, |-\rangle\}$, plus $\mathbb{Z}_3$ remark) both verified airtight.
4. **Theorem 2(1)–(3) (Separation and exact Model C refutation for every $r \ge 3$):**
   - Parts (1)–(2): exact $M_d$ matrices, $K = I_7$ ($P = 1$) with 1-qubit ancilla, Bloch-vector signs ($s_y = +2\operatorname{Im}(\overline{c_1}c_2)$), sum-of-squares bound $153(t - \frac{2}{51})^2 + \frac{98}{17} \ge \frac{98}{17}$, Helstrom bound, and $49 \cdot 51 = 2499 < 2500 \implies P_{\mathrm{opt}} \le \frac{356}{357} < 1$ all verified.
   - Newly added Part (3) (every $r \ge 3$): verified distinctness of the 7 concepts $c_a(x, k) = (x - a) \bmod 7$ on $G = X = \mathbb{Z}_7 \times \mathbb{Z}_2$, transitivity and equivariance, unit norm of zero-ancilla $|\Phi\rangle = \frac{1}{\sqrt{14}}\sum_{x \in \mathbb{Z}_7}(|x, 0\rangle \otimes e_1 + |x, 1\rangle \otimes e_2) \in \mathbb{C}^{14} \otimes \mathbb{C}^r$, exact $K(\Phi) = I_7$ ($P_{\mathrm{opt}} = 1$), and exact block splitting $S_d^{(r)} = S_d \oplus 7 I_{r-3}$ reducing any unentangled query $|\phi\rangle \otimes |\psi\rangle \in \mathbb{C}^{14} \otimes \mathbb{C}^r$ (setting $t := |c_0|^2 + \sum_{j=4}^r |c_j|^2 \in [0, 1]$, $w := 1 - t$) identically to Part (2)'s exact bound $P_{\mathrm{opt}} \le \frac{356}{357} < 1$. Completely airtight.

---

## 3. Verification Runs (Pass 2)

### Target `verify.py`
Executed `.venv/bin/python -B -W error -u targets/meyer-0912.0583-equal-superpos-query/verify.py` (exit 0):
```text
test_z7_exact_matrices PASS: all 7 M_d matrices & K = I_7 verified exactly in Z[sqrt(3)]
test_exact_separation_bound PASS: exact polynomial & integer bound 356/357 < 1 verified
test_transitive_averaging PASS: Z_7 (regular) and S_3 (non-regular) averaging exact
test_model_c_refutation PASS: Z_7 x Z_2 zero-ancilla K = I_7 (r=3,4) & S_d^(4) = S_d (+) 7I_1 verified
ALL VERIFICATION CHECKS PASSED
```

### Independent Zero-Shared-Code Audit Checks (Pass 1 + Pass 2)
- **AST purity check** on patched `verify.py`: zero `float`, `complex`, `ast.Div`, or `ast.FloorDiv` nodes.
- **Pass-1 checks (`/tmp/audit4_meyer_independent.py`):** independently confirmed all 7 matrices $M_d$, $K = I_7$, $r = 2$ $\mathbb{Z}_3$ remark, non-abelian $D_4$ group averaging, and the regular $\mathbb{Z}_7$ ancilla-free entangled separation ($P_{\mathrm{PGM}} \approx 0.9617 > 0.9451 = \max_\psi P_{\mathrm{opt}}(|\eta^0\rangle \otimes |\psi\rangle)$).
- **Pass-2 check:** independently verified Theorem 2(3) for $r = 3, 4, 5$ directly on $(14r)$-dimensional state vectors, confirming $K(\Phi) = I_7$ and $S_d^{(r)} = S_d \oplus 7 I_{r-3}$ to machine precision.

---

## 4. Verdict

**`PASS`** — Primary-source statement and Hilbert-space conventions match Meyer & Pommersheim (*CJTCS* 2010, Footnote 4) faithfully; the exact dichotomy across Models A, B, and C (TRUE for Models A, B all $r$ and Model C for $r = 1, 2$; FALSE for Model C for every $r \ge 3$) is completely and rigorously proved; and both patched `verify.py` and independent checks pass cleanly. Ready for Gate 3 novelty/prior-art sweep.
