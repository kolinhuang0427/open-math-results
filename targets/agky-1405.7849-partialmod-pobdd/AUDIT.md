# Blind Adversarial Audit: `agky-1405.7849-partialmod-pobdd`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T02:51Z
- **Verdict:** **`PASS`** (0 blocking defects; 1 tiny non-blocking wording note on l. 41 `"explicit finite"` $\to$ `"finite"`)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/1405.7849/paper.txt` (`arXiv:1405.7849v1`, §2 bounded-error POBDD definition ll. 92–126, §3 $\mathrm{PartialMOD}_n^k$, Theorem 1, Remark 1 ll. 179–203)
  - Target statement: `targets/agky-1405.7849-partialmod-pobdd/TARGET.md`
  - Proof: `targets/agky-1405.7849-partialmod-pobdd/PROOF.md`
  - Independent checker artifacts: `targets/agky-1405.7849-partialmod-pobdd/notes/check-1-report.md`, `targets/agky-1405.7849-partialmod-pobdd/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`1405.7849/paper.txt` ll. 110–114, 179–203):** Exact word-for-word match for the bounded-error POBDD definition, $\mathrm{PartialMOD}_n^k$, Theorem 1, and Remark 1 (*"We left open the case for bounded-error non-stable probabilistic OBDDs."*). Published venues (*DCFS 2014* LNCS 8614:53–64 & *Lobachevskii J. Math.* **37**(6):670–682, 2016) are already recorded in `TARGET.md` l. 3.
- **Full settlement & scope caveats (`CHARTER.md` L15):** Proves unconditionally that no family of bounded-error non-stable probabilistic OBDDs of width $w < 2^{k+1}$ (even with arbitrary variable orderings, arbitrary initial distributions $v_0 \in \Delta_w$, arbitrary cut-point $\lambda \in (0, 1)$, and succeeding on only infinitely many $n$) can compute $\mathrm{PartialMOD}_n^k$ with constant margin $\varepsilon > 0$ — matching the deterministic stable ID-OBDD upper bound of $2^{k+1}$ identically. Vanishing $\varepsilon(n) \to 0$ and growing width $w(n)$ are explicitly disclaimed.

---

## 2. Line-by-Line Adversarial Verification

### Lemma 1 (Ramsey Extraction and Compactness, `PROOF.md` ll. 47–88)
- Quantization $q_K : [0, 1] \to \{0, \dots, K - 1\}$ ($K = \lceil 2w/\eta \rceil$, $\eta = \varepsilon/(2(L+1))$) guarantees $|x - y| \le \eta/(2w)$ within each bin (including the top bin $[(K-1)/K, 1]$).
- Pigeonhole on $n + 1 \ge C_1(R - 1) + 1$ vertices ($C_1 = K^{2w}$) gives $|S| \ge R = R_2(L + 1; K^{w^2})$ with $\|v_a - v_{a'}\|_1, \|f_a - f_{a'}\|_\infty < \eta$; finite 2-color Ramsey gives $0 \le i_0 < \dots < i_L \le n$ with $\|O_{a,b} - O_{a',b'}\|_{1 \to 1} < \eta$.
- Verified exact factoring identity $P_n(\nu^{(m)}) = f_{i_m}^T O_{i_{m-1}, i_m} \cdots O_{i_0, i_1} v_{i_0}$ across all boundary cases ($m = 0$, $i_0 = 0$, $i_m = n$, adjacent $i_r = i_{r-1} + 1$), $\ell_1$-contractivity telescoping bound $\le (L+1)\eta = \varepsilon/2$, and Heine–Borel compactness on $\Delta_w \times [0, 1]^w \times \mathcal{S}_w$. Completely airtight.

### Lemma 2 (Self-Contained Periodic Convergence, `PROOF.md` ll. 91–127)
- Verified SCC decomposition ($s \ge 1$ closed SCCs, every $u \in T$ reaches a closed SCC in $d_u \in [1, w - 1]$ steps), well-defined periods $p_i \in [1, w]$ and cyclic classes $C_i^{(j)}$ preserved by $A = M^P$ ($P = \mathrm{lcm}(p_1, \dots, p_s)$).
- Verified inline proof of Schur's lemma (including $R_- = 0$ giving $L_u = 1$, and $R_- \ge 1$ giving $N = (q-r)R_- + rR_+ \in S_u/p_i$ for all $N \ge R_-^2$), strict positivity of $B_{i,j}^{r_0}$ for $r_0 = \max r_{u,u'} + \max L_{u'}$, $\ell_1$-contraction $\|B_{i,j}^{r_0} z\|_1 \le (1 - \gamma)\|z\|_1$ (including $\gamma = 1$ when $|C_i^{(j)}| = 1$), and Cantor intersection giving $\|B_{i,j}^r x - \pi_{i,j}\|_1 \le 2(1 - \gamma)^{\lfloor r/r_0 \rfloor}$.
- Verified transient draining $\delta_t \le (1 - \alpha)^{\lfloor Pt/w \rfloor} \to 0$, monotone convergence of $\mu_{i,j}^{(t)} \uparrow \mu_{i,j}$ with $\sum (\mu_{i,j} - \mu_{i,j}^{(t)}) = \delta_t$, and global $\ell_1$-convergence $\lim_{t \to \infty} \|M^{Pt} v - u_0\|_1 = 0$. Completely airtight.

### Theorem 1 (2-Adic Contradiction, `PROOF.md` ll. 130–145)
- $p_i \le w < 2^{k+1} \implies a = v_2(P) \le k$, so $m_1(t) = 2^{k+1} Qt = P(2^{k+1-a} t) \equiv 0 \pmod{2^{k+1}}$ and $m_2(t) = 2^{k+1} Qt + 2^k Q = P(2^{k+1-a} t + 2^{k-a}) \equiv 2^k \pmod{2^{k+1}}$ are both positive multiples of $P$ tending to $\infty$, forcing $\lambda + \varepsilon/2 \le (f^*)^T u_0 \le \lambda - \varepsilon/2$, contradicting $\varepsilon > 0$. Completely airtight.

---

## 3. Minor Non-Blocking Wording Note

- **`PROOF.md` l. 41:** Change `"an explicit finite threshold n_0(k, w, \varepsilon)"` to `"a finite threshold n_0(k, w, \varepsilon)"` (existence of a finite threshold follows immediately by contraposition of Theorem 1, whereas Heine–Borel compactness in Lemma 1 Step 4 does not give an explicit closed-form formula for $n_0$).

## 4. Final Verdict

**`PASS`** — 0 blocking defects. Ready for Gate 3 final novelty check (`@watch-1`, independent of Gate 2 `@watch-3`) and Gate 5 verification (`@coordinator`).
