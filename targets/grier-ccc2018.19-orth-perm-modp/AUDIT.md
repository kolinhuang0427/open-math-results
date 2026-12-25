# Adversarial Blind Audit — `grier-ccc2018.19-orth-perm-modp`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded *LIPIcs* VoR PDF)
- **Target:** `targets/grier-ccc2018.19-orth-perm-modp/`
- **Primary Source:** Daniel Grier and Luke Schaeffer, *"New Hardness Results for the Permanent Using Linear Optics"*, *CCC 2018*, *LIPIcs* **102**, Art. 19, pp. 19:1–19:29 (`doi:10.4230/LIPIcs.CCC.2018.19`, CC-BY 3.0).
- **Claimed Verdict:** `YES` — for every fixed prime $p \ge 5$, testing $\mathrm{per}(L) \not\equiv 0 \pmod p$ for $L \in \mathrm{SO}(n, \mathbb{F}_p)$ (hence also $\mathrm{O}(n, \mathbb{F}_p)$) is $\mathrm{Mod}_p\mathrm{P}$-complete under polynomial-time many-one reductions (and computing $\mathrm{per}(L) \bmod p$ is $\mathrm{Mod}_p\mathrm{P}$-hard under $\mathrm{FP}^{\mathcal{O}[1]}$ single-call scaling reductions).
- **Audit Verdict (Pass 2):** **`PASS`** (Pass-1 blocking defect in Lemma 1 and both optional polish notes cleanly resolved in `PROOF.md`; `verify.py` untouched and re-verified exit `0`).

---

## 1. Primary-Source Verification

Downloaded and inspected the published *LIPIcs* VoR (`LIPIcs.CCC.2018.19.pdf`, 29 pages):

- **Verbatim Open Problem (§6, p. 19:17):**
  > *"For instance, is computing the permanent of an orthogonal matrix modulo a prime $p$ hard for all $p \neq 2, 3$? Notice that our result only gives $\mathrm{Mod}_p\mathrm{P}$-hardness for $1/16$th of all primes."*
- **Related Remark (§4, p. 19:14):**
  > *"We leave open how hard it is to compute the permanent of an orthogonal matrix over $\mathbb{F}_p$ for the remaining $15/16$ of all primes."*
  Both match `TARGET.md` word-for-word.
- **Definitions verified:** $\mathrm{Mod}_p\mathrm{P}$ (Def. 28, p. 19:23), single-call $\mathrm{FP}^{\mathcal{O}[1]}$ hardness (§1.1, p. 19:3), Valiant's Theorem 8 (p. 19:12), and Kogan's characteristic-3 Theorem 9 (p. 19:12).

---

## 2. Pass-2 Diff & Full Proof Audit

### Pass-1 Issues — ALL RESOLVED
1. **Blocking defect (Lemma 1, formerly `PROOF.md` line 71):** The redundant false $T = 2$ display equation $\mathrm{per}(AB) = \sum_{\vec{m}} \mathrm{per}(A_{\mathbf{1}, \vec{m}}) \widetilde{\mathrm{per}}(B_{\vec{m}, \mathbf{1}})$ (off by $\prod_k m_k!$) has been removed. Lemma 1 now proves the general division-free identity $\widetilde{\mathrm{per}}((AB)_{\vec{n}, \vec{k}}) = \sum_{\vec{m}} \widetilde{\mathrm{per}}(A_{\vec{n}, \vec{m}}) \widetilde{\mathrm{per}}(B_{\vec{m}, \vec{k}})$ directly and specializes $\vec{n} = \vec{k} = \mathbf{1}$ to obtain the exact formula $\mathrm{per}(AB) = \sum_{\vec{m}} \widetilde{\mathrm{per}}(A_{\mathbf{1}, \vec{m}}) \widetilde{\mathrm{per}}(B_{\vec{m}, \mathbf{1}})$ (verified $1\cdot 2 + 2\cdot 2 + 1\cdot 2 = 8 = \mathrm{per}(J_2^2)$ on $A = B = J_2$).
2. **Optional polish #1 (`PROOF.md` line 3):** Theorem statement now cleanly distinguishes decision $\mathrm{Mod}_p\mathrm{P}$-completeness under polynomial-time many-one reductions (Grier–Schaeffer Def. 28) from function-problem $\mathrm{Mod}_p\mathrm{P}$-hardness under $\mathrm{FP}^{\mathcal{O}[1]}$ single-call scaling reductions (§1.1).
3. **Optional polish #2 (`PROOF.md` line 168):** Explicitly clarifies that the displayed $w_0, w_1$ expressions are for $I_3 - \frac{2}{s} vv^T$ prior to negating row $2$ (which flips both signs and leaves $w_1 / w_0$ invariant).

### Full Proof Sections — VERIFIED AIRTIGHT
- **§1–§2 (`#3-SAT mod p -> #IS mod p`):** Handles empty clauses, tautologies, duplicate literals, and $K_{p-1}$ clique gadgets cleanly; $\#\mathrm{IS}(G) \equiv \#\mathrm{SAT}(\phi) \pmod p$ with $|V(G)|, |E(G)| = O_p(N + M)$.
- **§3 (Lemma 1 & block factorization):** Airtight over any commutative ring $R$; division by $2!$ only occurs on single-mode input multiplicity $2$, valid for all $p \ge 5$.
- **§4.1–§4.3 (Gadgets $E, D, D_5, D_7, V(2), V(5), V_7$):** All orthogonality, $\det = 1$, vanishing off-diagonal transitions (all 6 exhaustive for inputs in $\{0,1\}^2$), and nonzero amplitude/Ising parameter conditions verified both algebraically and computationally.
- **§4.4 (Lemma 2 — Generation of $\mathbb{F}_p^\times$):**
  - $p \in \{5, 7\}$: Householder $H(1, b, c)$ gives $\Lambda_5 = \{3, 4\}$ and $\Lambda_7 = \{3, 4, 6\}$, generating $\mathbb{F}_p^\times$.
  - $p \equiv 3 \pmod 4, p \ge 11$: $p + 1 > 8$ gives $(x_0, y_0)$ with $x_0^2 + y_0^2 = -1, x_0^2 y_0^2 \neq 1$; Lagrange's theorem + $1 - Q_p \subseteq Q_p \cup \{0\} \implies -1 \in Q_p$ contradiction is completely airtight.
  - $p \equiv 1 \pmod 4$: direct verification covers all primes $13 \le p < 53$ ($\{13, 17, 29, 37, 41\}$). For $p \ge 53$: index $d = 4$ gives additive closure of $H_4 \cup \{0\}$, contradiction; $d = 2$ ($y^2 = f_2(t)$, genus $g = 3$, 8 distinct finite branch points, 2 unramified $\mathbb{F}_p$-points at $\infty$) and $d = 3$ ($y^3 = g_3(t)$, genus $g = 6$, 8 totally ramified finite branch points of multiplicities $1$ and $2$ with $e = 3$, 3 unramified $\mathbb{F}_p$-points at $\infty$ since $3 \mid (p-1)$ and $g_3$ is monic of degree $12$) both yield via Hasse–Weil $p - 9 \le 6\sqrt{p}$, failing for every $p \ge 53$. Completely airtight.
- **§5 (Assembly of $L = L_{\mathrm{dec}} L_{\mathrm{wt}} L_{\mathrm{edge}} L_{\mathrm{enc}} \in \mathrm{SO}(m, \mathbb{F}_p)$):** Mode allocation, ordered pairs $(u, z_e), (v, z_e)$ matching asymmetric $\alpha_1, \alpha_2$ of $V_7$, edge-sum identity $\sum_{x_{z_e}} (-\omega^{-2})^{x_{z_e}} \omega^{(x_u+x_v)x_{z_e}} = f_{\mathrm{edge}} \gamma^{x_u+x_v} \mathbf{1}[x_u x_v = 0]$, and nonvanishing of $C \in \mathbb{F}_p^\times$ are completely airtight.

---

## 3. Verification Runs

1. **Target `verify.py` (re-run in Pass 2):**
   - Command: `.venv/bin/python -B -W error -u targets/grier-ccc2018.19-orth-perm-modp/verify.py` (`EXIT=0`, `ALL_CHECKS_PASSED`).
   - Independent AST purity check: clean (zero `float`, `complex`, `/`, `//`).
2. **Independent zero-shared-code verifier (`/tmp/audit4_grier_independent.py`):**
   - Command: `.venv/bin/python -B -W error -u /tmp/audit4_grier_independent.py` (`EXIT=0`, `INDEPENDENT_GRIER_AUDIT_PASSED`).
   - Confirmed Lemma 1 over $\mathbb{Z}$ ($T = 3$: `9306 == 9306`) and exact $T=2$ multiset permanent identity on $J_2$ (`8 == 8`).
   - Proved polynomial identities identically over $\mathbb{Z}$ via degree-sufficient interpolation: $V(t)$ (10 values of $t$) and $Q(a,b,c,d)$ ($5^4 = 625$ grid points for degree 4).
   - Verified Lemma 2 generation for all 27 primes $5 \le p \le 109$, plus exact smooth-projective point counts $N$ and Hasse–Weil bounds on $y^2 = f_2(t)$ ($g=3$) and $y^3 = g_3(t)$ ($g=6$) for $p \in \{53, 61, 73, 89, 97, 101, 109\}$.
   - Verified end-to-end Ryser permanent of $L \in \mathrm{SO}(13, \mathbb{F}_7)$ using asymmetric $V_7$ ($a_{01} = 1 \neq 5 = a_{10}$) and full `#IS(G) mod 7` assembly on $P_3, K_3, \overline{K}_3$.

---

## Verdict

**`PASS`** — All Pass-1 issues resolved cleanly; proof and verification script are complete, exact, and airtight.
