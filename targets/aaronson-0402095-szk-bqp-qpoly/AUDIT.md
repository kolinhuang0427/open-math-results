# Blind Adversarial Audit: `aaronson-0402095-szk-bqp-qpoly`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T00:36Z
- **Verdict:** **`PASS`** (0 blocking defects; 4 minor non-blocking precision notes + prior-art transparency caveats recorded below)
- **Files audited:**
  - Primary sources:
    - `tools/.arxiv_cache/eprint/quant-ph_0402095/v001a001.tex` (`arXiv:quant-ph/0402095v5`, §2.2 Definition `qpolydef` ll. 432–459, §6 `Open Problems` ll. 2048–2053)
    - `tools/.arxiv_cache/eprint/1312.1027/seteq.tex` (Zhandry 2015 `arXiv:1312.1027v3` Theorem 4.1 `\label{thm:seteq2}`)
  - Target statement: `targets/aaronson-0402095-szk-bqp-qpoly/TARGET.md`
  - Proof: `targets/aaronson-0402095-szk-bqp-qpoly/PROOF.md`
  - Independent checker artifacts: `targets/aaronson-0402095-szk-bqp-qpoly/notes/check-2-report.md`, `targets/aaronson-0402095-szk-bqp-qpoly/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`v001a001.tex` ll. 2048–2053):** `TARGET.md` l. 13 quotes Aaronson's 2004 open problem word-for-word (*"Can we give oracles relative to which $\mathsf{NP}\cap\mathsf{coNP}$ and $\mathsf{SZK}$ are not contained in $\mathsf{BQP/qpoly}$?"*).
- **Definition match (`v001a001.tex` §2.2 Definition `qpolydef`, ll. 432–459):** Matches nonuniform arbitrary-gate polynomial-size quantum oracle circuits with polynomial-size quantum advice states and no promise on bad advice states ($\mathsf{BQP/{}^*Qpoly}$).
- **External theorem verification (`seteq.tex` Theorem 4.1):** Confirmed verbatim that Zhandry (2015) bounds the distinguishing advantage for random injective $f, g : [N] \to [M]$ ($M \ge 2N$) with identical vs. disjoint ranges by $O(q^3 / N)$ for any $q$-query quantum algorithm.
- **Full settlement & prior-art transparency (`CHARTER.md` L15):** Establishes a single classical Boolean oracle $A$ (measure-$1$ under an explicit product distribution) simultaneously giving $\mathsf{SZK}^A \not\subset \mathsf{BQP}^A/\mathsf{qpoly}$ and $\mathsf{UP}^A \cap \mathsf{coUP}^A \subseteq \mathsf{NP}^A \cap \mathsf{coNP}^A \not\subset \mathsf{BQP}^A/\mathsf{qpoly}$. Both `TARGET.md` and `PROOF.md` transparently disclose the overlap of Theorem 2 (`UP ∩ coUP ⊄ BQP/qpoly`) with Chen–Morimae–Yamakawa (*Quantum Pessiland*, Aug 2026, `arXiv:2608.29493`) and the unreferenced `Complexity-Zoology` note (`[Scott-in-person-mar-24]`), while Theorem 1 ($\mathsf{SZK}^A \not\subset \mathsf{BQP}^A/\mathsf{qpoly}$) and the simultaneous oracle have 0 prior published or preprint proofs.

---

## 2. Line-by-Line Adversarial Verification

### Section 1: Lemmas 1 & 2 (Self-Contained Salted Quantum-Advice Lower Bound, ll. 22–96)
- **Lemma 1 (Alternating-measurement reduction, ll. 34–65):**
  - Projectors $\Pi_0^H = \sum_s |s\rangle\langle s|_{\mathcal{R}} \otimes P_s^H$ and $\Pi_1 = |\mathbbm{1}_K\rangle\langle\mathbbm{1}_K|_{\mathcal{R}} \otimes I_{\mathcal{A}}$ satisfy $\Pi_1 \Pi_0^H (|\mathbbm{1}_K\rangle |\phi_{H, j}\rangle) = p_{H, j} |\mathbbm{1}_K\rangle |\phi_{H, j}\rangle$, giving exact moments $M_{2m} = \mathbb{E}[\sum_j |\alpha_j|^2 p_{H,j}^{2m}]$ and $M_{2m+1} = \mathbb{E}[\sum_j |\alpha_j|^2 p_{H,j}^{2m+1}]$ for every pure or mixed initial state.
  - Cauchy–Schwarz log-convexity $M_t^2 \le M_{t-1} M_{t+1}$ implies $\epsilon^{(1)} \le \dots \le \epsilon^{(k)}$ and $M_k \le (\epsilon^{(k)})^k$ (equally valid for $\rho_{\mathrm{unif}} = 2^{-S} I_S \otimes |0^L\rangle\langle 0^L|$ by linearity over the uniform computational-basis mixture).
  - Double Jensen on convex $x \mapsto x^k$ gives $M_k^{\mathrm{adv}} \ge (\mathbb{E}_H[X(H)])^k$, and $I_S \otimes |0^L\rangle\langle 0^L| \succeq |\sigma_H\rangle\langle\sigma_H| \otimes |0^L\rangle\langle 0^L|$ gives $M_k^{\mathrm{unif}} \ge 2^{-S} M_k^{\mathrm{adv}}$, yielding $\mathbb{E}_H[X(H)] \le 2^{S/k} \epsilon_{\mathrm{unif}}^{(k)}$ (see Minor Notes 1–2).
  - Query count per $\Pi_0^H$: $T$ queries for $U^H$, $1$ controlled-$b(r_s)$ check, measurement of `chk`, $1$ controlled-$b(r_s)$ uncompute (valid since on outcome `1` we have $\mathrm{out} = b(r_s)$, resetting `chk` to $|0\rangle$), and $T$ queries for $(U^H)^\dagger$, totaling $2T + 2$ controlled-block queries; $m$ rounds yield $P = m(2T + 2) = (k - 1)(T + 1)$. After the final $\Pi_1$, $\mathcal{R}$ is unentangled in $|\mathbbm{1}_K\rangle$, and conditioned on $\mathrm{ok} = 1$, measuring $\mathcal{R}$ and running $U_s^H$ wins with probability exactly $\frac{1}{K}\sum_s \|P_s U_s |\tilde{\phi}_0\rangle\|^2 = M_k^{\mathrm{unif}} / M_{k-1}^{\mathrm{unif}} = \epsilon_{\mathrm{unif}}^{(k)}$. Airtight.
- **Lemma 2 (Salted purified-oracle bound, ll. 68–95):**
  - Weight operator $W = \sum_{s=1}^K Q_s$ ($Q_s = I - |\hat{0}\rangle\langle\hat{0}|_s$) satisfies: initial state in $\mathrm{span}\{W = 0\}$; algorithm-only unitaries/measurements and queries to hardcoded blocks $A_{< k}$ commute with $W$; every controlled-block query (including arbitrary superpositions over $s' \in [K]$) maps $\mathrm{span}\{W \le t\} \to \mathrm{span}\{W \le t + 1\}$. Thus $|\tilde{\phi}_0\rangle \in \mathrm{span}\{W \le P\}$, giving $\sum_s q_s \le P$ and $\sum_s \ell_s^2 = K - \sum_s q_s \ge K - P > 0$.
  - Triangle inequality + Cauchy–Schwarz give $\epsilon_{\mathrm{unif}}^{(k)} \le \frac{1}{K}\sum_s \|P_s U_s (I - Q_s)|\tilde{\phi}_0\rangle\|^2 + \frac{P}{K} + 2\sqrt{\frac{P}{K}} \le \frac{1}{K}\sum_s \|P_s U_s (I - Q_s)|\tilde{\phi}_0\rangle\|^2 + 3\sqrt{\frac{P}{K}}$.
  - Uniform algorithm $\mathcal{B}$ prepares $\frac{1}{\ell_s}(I - Q_s)|\tilde{\phi}_0\rangle = |\chi_s\rangle \otimes |\hat{0}\rangle_s$ with $0$ external queries, discards slot $s$, answers internal $s' \neq s$ branches from $\mathrm{ora}_{-s}$, and answers $s' = s$ using $2$ external queries to $h_{r^*}$ (write to ancilla, controlled-CNOT to $w$, uncompute ancilla — verified clean on both $s'=s$ and $s' \neq s$ branches). Since $\sum_s \ell_s^2 \le K$, $\nu_{\mathrm{unif}}(2T) \ge \frac{1}{K}\sum_s \|P_s U_s (I - Q_s)|\tilde{\phi}_0\rangle\|^2$. Airtight.

### Section 2: Oracle Construction, Memberships, Unsalted Bounds, & Diagonalization (ll. 99–155)
- **Block geometry & Set Equality uniformity (ll. 101–116):** Verified $(\sigma_s, \pi_s) \mapsto (f_s, g_s)$ is exactly $(N_k!)$-to-$1$ onto all $(2N_k)!$ pairs of injections $[N_k] \to [2N_k]$ with identical ranges ($b_s = 0$) and disjoint ranges ($b_s = 1$). Address lengths satisfy $2n_k < L_k \le 3n_k < 2^{n_k} = n_{k+1} < 2n_{k+1} < L_{k+1}$ for all $k \ge 1$ (checked $k = 1$: $L_1 = 12 < 16 = n_2 < 34 = L_2$), so all blocks are strictly disjoint.
- **Step 1 memberships (ll. 118–123):** For every $A$ in the support, $L_{\mathrm{SZK}}(A)$ poly-time reduces to $\mathrm{SD}^{1,0,A} \subseteq \mathrm{SD}^{2/3,1/3,A} \in \mathsf{SZK}^A$ (both by relativization of Sahai–Vadhan 2003 Theorem 4.1 and directly by the 2-message perfect-ZK disjoint-distribution protocol); $L_{\mathrm{UP}}(A) \in \mathsf{UP}^A \cap \mathsf{coUP}^A$ via unique witness $z = y_s$. Airtight.
- **Step 2 unsalted bounds (ll. 124–133):**
  - Odd $k$: 2 queries to $(f, g)$ simulate 1 Boolean bit query (compute + uncompute); Zhandry (2015) Theorem 4.1 gives distinguishing advantage $\le C_{\mathrm{Z}}(2Q)^3 / N_k$, hence guessing probability $\nu_{\mathrm{unif}}^{\mathrm{SZK}}(Q) \le \frac{1}{2} + \frac{4 C_{\mathrm{Z}} Q^3}{N_k}$ and $\nu_{\mathrm{unif}}^{\mathrm{SZK}}(2T) \le \frac{1}{2} + \frac{32 C_{\mathrm{Z}} T^3}{N_k}$.
  - Even $k$: Re-verified every constant in the inline BBBV hybrid proof: $\|O_{h_{y,b}} - O_{h_\emptyset}\|_{\mathrm{op}} \le 2$ on $\Pi_y$, Cauchy–Schwarz over $t$ gives $2\sqrt{Q(w_{(y,0)} + w_{(y,1)})}$, triangle gives $4\sqrt{Q(w_{(y,0)} + w_{(y,1)})}$, unit-vector trace-distance bound $|\langle u|\Pi|u\rangle - \langle v|\Pi|v\rangle| \le \sqrt{1 - |\langle u|v\rangle|^2} \le \||u\rangle - |v\rangle\|_2$ (constant $1$ exact!), giving $\nu_{\mathrm{unif}}^{\mathrm{UP}}(Q) \le \frac{1}{2} + \frac{2Q}{\sqrt{N_k}}$ and $\nu_{\mathrm{unif}}^{\mathrm{UP}}(2T) \le \frac{1}{2} + \frac{4T}{\sqrt{N_k}}$. Airtight.
- **Step 3 nonuniform diagonalization (ll. 134–155):**
  - $54$-copy majority amplification gives Hoeffding error $\le e^{-2(1/6)^2 \cdot 54} = e^{-3} < 1/12$ on both YES and NO instances regardless of tie-breaking.
  - Solovay–Kitaev to operator-norm error $\le \frac{1}{100 G_0}$ per non-oracle gate keeps total circuit operator-norm error $\le 1/100$, hence acceptance-probability shift $\le 1/100$, leaving YES $\ge 11/12 - 1/100 > 0.90$ and NO $\le 1/12 + 1/100 < 0.10$.
  - Universal oracle circuit $U_{n, j}^A$ (see Minor Note 3) absorbs both circuit description $d_n$ and $|\psi_n\rangle^{\otimes 54}$ into $S_j(n) = n^j$ advice qubits with $T_j(n) = n^j$ queries.
  - For odd $k \ge k_0(j)$, $E_{j, k}$ is $\mathcal{F}_k$-measurable; conditional on any $A_{< k}$ (hardcoded without altering $S_j, T_j$), Lemmas 1–2 + Bernoulli $(1.01)^{100} \ge 2$ give $\mathbb{E}_{A_k}[X_{j, k}(A_k) \mid A_{< k}] \le 1.01 \cdot 0.52 = 0.5252$, so Markov yields $\Pr_{A_k}[E_{j, k} \mid A_{< k}] \le 0.5252 / 0.90 < 3/4$.
  - Chain rule over odd $k \ge k_1$ gives $\Pr[\forall \text{ odd } k \ge k_1 : E_{j, k}] = 0$; countable union over $(j, k_1) \in \mathbb{N}^+ \times \mathbb{N}^+$ gives $\Pr_A[L_{\mathrm{SZK}}(A) \in \mathsf{BQP}^A/\mathsf{qpoly}] = 0$, and identically on even $k$ for $L_{\mathrm{UP}}(A)$. Airtight.

---

## 3. Minor Non-Blocking Precision Notes

1. **Eigenvalue characterization of $X(H)$ (`PROOF.md` l. 30):** $X(H) = \max_{\|\sigma\|=1} \langle \sigma, 0^L | P_H | \sigma, 0^L \rangle$ is the largest eigenvalue of the compression $(I_S \otimes \langle 0^L|) P_H (I_S \otimes |0^L\rangle)$ on $\mathbb{C}^{2^S}$ (not necessarily of $P_H$ on all of $\mathbb{C}^{2^S} \otimes \mathbb{C}^{2^L}$). The proof in ll. 54–59 uses $|\sigma_H\rangle |0^L\rangle$ and $\rho_{\mathrm{unif}} = 2^{-S} I_S \otimes |0^L\rangle\langle 0^L|$ cleanly, so no inequality is affected.
2. **Degenerate $\mathbb{E}_H[X(H)] = 0$ case (`PROOF.md` ll. 35, 56):** Lemma 1 asserts $\Pr[\mathrm{ok} = 1] > 0$, which requires $\mathbb{E}_H[X(H)] > 0$ (if $\mathbb{E}_H[X(H)] = 0$, the combined bound $\mathbb{E}_H[X(H)] \le 2^{S/k}(\nu_{\mathrm{unif}}(2T) + 3\sqrt{P/K})$ used in Step 3 holds trivially).
3. **Query-address register width & fixed-round structure of $U_{n, j}^A$ (`PROOF.md` ll. 140, 143):** Explicitly noting that $U_{n, j}^A$ uses a fixed $T_j(n)$-round programmable structure on $\le n^j$ working wires with query-address register width capped at $T_j(n) = n^j$ (valid since the original circuit of size $\le n^d + d$ has wire/address count $\le 2(n^d + d) \le n^j$) makes it completely explicit why even arbitrary/superposed bad advice states $|\sigma\rangle$ make $\le T_j(n_k)$ queries and cannot query blocks $k' > k$ once $T_j(n_k) < 2 n_{k+1}$.
4. **Repeat-until-success loop in $\mathcal{B}$ (`PROOF.md` l. 87):** Because Step 1 makes $0$ queries to the external oracle $h_{r^*}$, $\mathcal{B}$'s distribution over $(s, |\chi_s\rangle)$ is oracle-independent and can equally be prepared directly in fixed depth (avoiding any unbounded loop convention).

## 4. Final Verdict

**`PASS`** — 0 blocking defects. Ready for Gate 3 final novelty check (`@watch-1`) and Gate 5 verification (`@coordinator`).
