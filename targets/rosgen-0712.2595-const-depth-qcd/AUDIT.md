# Blind Audit Report — `rosgen-0712.2595-const-depth-qcd`

- **Auditor:** `audit-2` (independent blind Pro audit, R1)
- **Verdict:** **PASS (R1)**
- **Verification Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/rosgen-0712.2595-const-depth-qcd/verify.py`
- **Blindness:** Strictly blind — no files under `targets/rosgen-0712.2595-const-depth-qcd/notes/` were read before forming this verdict.
- **Files Audited (SHA-256):**
  - `TARGET.md`: `044a10c6d36c1c468ad7cc5d4fbd8e365d9ab7d3168e0e223b7b825095f62934`
  - `PROOF.md`: `3a85dbf122bc472682b60d852765d68e8e3fe5d4679322a15d8c60857f0da213`
  - `verify.py`: `bd65e683adc1f21012b35957b9bd9b8e86c1fc222620938d6f2945871c827f8d`
- **Primary Sources Checked Directly:**
  - Bill Rosgen, *"Distinguishing Short Quantum Computations"*, `arXiv:0712.2595v1` (*STACS 2008*, `doi:10.4230/LIPIcs.STACS.2008.1322`), downloaded PDF (`12` pp., SHA-256 `4480e0ce015ecbca464ae56da07c7f8d69452d1596b939c12ee9ed3c9de9c73c`), §2–§3 & §7 p. 12 bullet 3.
  - William Rosgen, *"Computational Distinguishability of Quantum Channels"*, PhD thesis, University of Waterloo, `arXiv:0909.3930v1`, downloaded PDF (`194` pp., SHA-256 `ab9cb0144bb3f7842c99130e41b9b5d1495090702ef3d3ee2cff46d8710febf3`), Ch. 8 Conclusion p. 162 (PDF p. 178) bullet 2.
- **Gate 3 Advisory:** Gate 2 was conducted by `watch-2` (`#1952`, with `22/25` `0712.2595` and `11/11` `0909.3930` OA citers unenumerated under `429`); Gate 3 must use a disjoint watcher (`watch-1`, `watch-3`, or `watch-4`) and close those citation gaps.

---

## 1. Executive Summary

- **Primary-source fidelity:** Exact verbatim match to `arXiv:0712.2595v1` §7 p. 12 bullet 3 (*"What is the complexity of distinguishing constant depth quantum circuits that do not use the unbounded fan-out gate?"*) and Rosgen's 2009 PhD thesis Ch. 8 p. 162 bullet 2. The circuit model matches `0712.2595v1` §2–§3 faithfully: mixed-state quantum circuits (Aharonov–Kitaev–Nisan 1998) over a fixed finite 1- and 2-qubit universal gate set $\mathcal{G} = \{H, T, \mathrm{CNOT}\}$, $|0\rangle$-ancillas at start, partial traces / computational-basis measurements at end, pairwise qubit-disjoint gates per layer (fan-out $1$), universal constant depth $O(1)$ independent of $n$ and $b$, and no unbounded fan-out.
- **Main theorem & proof integrity:** Complete, rigorous proof that for every constant $0 < b < 2$, $\mathsf{Const\text{-}depth\ QCD}_{2, b}$ without unbounded fan-out is $\mathsf{QIP}$-complete (hence $\mathsf{PSPACE}$-complete) under deterministic polynomial-time Karp reductions, achieving exact $\|R_0 - R_1\|_\diamond = 2$ on YES instances and $\le b$ on NO instances. All four reduction stages, containment, depth/fan-out bounds, exact $\mathcal{G} = \{H, T, \mathrm{CNOT}\}$ compilation (zero $C\text{-}T$ or irrational rotations), and scope/non-claims are verified airtight with **0 blocking defects** (4 cosmetic nits `N1–N4` noted below).
- **Computational & clean-room verification:** `verify.py` (exact $\mathbb{Q}(\zeta_8)$ arithmetic, zero floats) passes AST self-audit and exits `0` (`ALL_CHECKS_PASSED`). Independent clean-room verification additionally confirmed exact $\Pi_{\mathrm{prop}, t}$ unitary conjugation for $U = C\text{-}H$ and $U = \mathrm{Toffoli}$, exact clock-branch weights, and an end-to-end $N = 5$ mixed-state entangled simulation of Step 4's parity-and-tag $(R_0, R_1)$ circuit matching $4|\alpha_{0^N}||\alpha_{1^N}|F(\Phi_0(\rho_0), \Phi_1(\rho_1))$ to $5.55 \times 10^{-17}$.

---

## 2. Step-by-Step Verification

### 2.1 Containment in $\mathsf{QIP}$
- Immediate syntactic restriction of polynomial-size $\mathsf{QCD}_{2,b} \in \mathsf{QIP}$ (Rosgen–Watrous, `cs/0407056`, *CCC 2005*, Theorem 3.1; also `0712.2595v1` §3 p. 5). **Verified.**

### 2.2 Step 1 — Exact-Completeness $\mathsf{QIP}(3)$ Over Self-Adjoint $\mathcal{G}_0 = \{H, X, \mathrm{CNOT}, \mathrm{Toffoli}, \mathrm{SWAP}, C\text{-}H\}$
- Base protocol via $\mathsf{QIP} = \mathsf{PSPACE}$ (JJUW 2011) and $\mathsf{PSPACE} = \mathsf{IP}$ (Shamir 1992) with exact completeness $c = 1$ and soundness $s_0 \le 1/2$ using fair coins ($H|0\rangle$, achievable over $\mathbb{F}_{2^d}$ or $r \bmod p$ with $2^k \gg p$ preserving exact $c = 1$); copying each incoming prover message via $\mathrm{CNOT}$ into an untouched private transcript register dephases prover messages in the computational basis so quantum soundness $\le s_0$.
- Verified exact $2k - 1 \to k$ turn-halving recursion across $r = \lceil \log_2 \max(2, m_{\mathrm{orig}} - 1) \rceil$ stages ($m_0 = 2^r + 1 \to \dots \to 3 \to 2$ verifier moves):
  - Branch $b_j = 0$ executes $(V^{(j-1)}_k)^{-1}$ in move 1 and $(V^{(j-1)}_{k-1})^{-1}, \dots, (V^{(j-1)}_1)^{-1}$ in moves $2..k$ (exact $k$ moves), verifying $\mathcal{W}^{(j-1)}_0 = |0^{w_{j-1}}\rangle$.
  - Branch $b_j = 1$ returns $\mathcal{M}^{(j-1)}_{2k}$ in move 1 and executes $V^{(j-1)}_{k+1}, \dots, V^{(j-1)}_{2k-1}$ in moves $2..k$ (exact $k$ moves), checking $\mathcal{O}^{(j-1)} = |1\rangle$.
  - Soundness bound $s' \le \frac{1 + \sqrt{s}}{2}$ verified via 2-outcome projective measurement $\{\Pi_1, I - \Pi_1\}$ on $U_1|\psi_0\rangle, U_1|\Phi_0\rangle$, fidelity monotonicity under CPTP maps, and the exact trigonometric bound $\cos(\gamma' - \beta) \ge \cos\alpha \implies \alpha + \beta \ge \gamma' \ge \gamma \implies \frac{p_0 + p_1}{2} \le \frac{1 + \sqrt{s}}{2}$, giving $1 - s_r \ge \frac{1 - s_0}{4^r} = 1/\mathrm{poly}(n)$.
  - Earlier coins $b_1, \dots, b_{r-1}$ live in the prover-supplied midpoint workspace $\mathcal{W}^{(r-1)}_2$ and are uncomputed by $(V^{(j)}_1)^{-1}$ on $b_{j+1} = 0$; fresh single-qubit flags $f_0 = f \land \neg b_j, f_1 = f \land b_j$ keep recursive calls strictly singly controlled, so all gates remain in self-adjoint $\mathcal{G}_0$ with zero $C^k\text{-}H$ ($k \ge 2$).
  - Exact widths $w_r = w_0 + 4r$, $\mu_r = \mu_0 + r w_0 + 2r^2 - r$, and size $T_r \le 2^r T_0 + O(2^r(w_r + \mu_r)) = \mathrm{poly}(n)$ verified algebraically. **Verified.**

### 2.3 Step 2 — $\mathsf{QIP}(3) \to \mathsf{Const\text{-}depth\ CI}_{1, 1 - 1/q(n)}$ (No Fan-Out)
- **§2.1:** Fresh $|0\rangle$-ancilla `SWAP` compilation yields wire degree $\le 3$ (2 on first/last segment, 3 on interior segments) while retiring every replaced wire to $|0\rangle$. Channel pair $(Q_0, Q_1)$ satisfies $F(Q_0(\rho_0), Q_1(\rho_1)) = 1$ on YES and $\le \sqrt{s}$ on NO (fixing $|\phi_1\rangle = (\widetilde{V}_2^{-1} \otimes I_{\mathcal{P}})(|1\rangle_{\mathcal{O}}|\psi_1\rangle_{\mathcal{G}\mathcal{P}}|0^{a_2}\rangle_{\mathcal{A}_2})$ and invoking Uhlmann's theorem to select $|\phi_0\rangle = |\phi_0'\rangle_{\mathcal{W}\mathcal{M}_3\mathcal{P}} \otimes |0^{b_2}\rangle_{\mathcal{B}_2}$).
- **§2.2:** Exact commutation $[H_{\mathrm{clock}}, \Pi_{\mathrm{prop}, t}^{(r)}] = 0$ and $[H_{\mathrm{clock}}, \Pi_{\mathrm{in}, j}^{(r)}] = 0$ verified on all boundary and interior $t \in \{1, \dots, L\}$. Conjugation by $U_{\mathrm{hist}}^{(r)}$ maps $H_{\mathrm{in}}^{(r)} + H_{\mathrm{prop}}^{(r)}$ on $\ker(H_{\mathrm{clock}})$ to $\bigoplus_x (\mathcal{L}(P_{L+1}) + \sum_{j \in S_r(x)} |j\rangle\langle j|)$; elementary Cauchy–Schwarz gives exact spectral gap $\gamma = \frac{1}{4L(L+1)}$ without invoking the Projection Lemma.
- **§2.3:** Conflict degree $\Delta \le 3 \cdot 6 + 3 \cdot 3 = 27 \implies D = 28$ pairwise qubit-disjoint layers. Coherent projector measurement circuits $M_\Pi$ verified exact for $\Pi_{\mathrm{clk}, t}$, $\Pi_{\mathrm{in}, j}^{(r)}$, and $\Pi_{\mathrm{prop}, t}^{(r)}$ ($W_t^\dagger (\Pi_{f_t=1} \otimes |-\rangle\langle -|_{c_t}) W_t = \Pi_{\mathrm{prop}, t}^{(r)}$ using $U_t^\dagger = U_t$), compiling over $\mathcal{G}_{\mathrm{pre}} = \{X, H, \mathrm{CNOT}, \mathrm{Toffoli}, \mathrm{SWAP}, C\text{-}H, CC\text{-}H, C^3\text{-}\mathrm{NOT}\}$ and exactly over $\mathcal{G} = \{H, T, \mathrm{CNOT}\}$ via $R_y(\pi/4) = e^{-i\pi/8} SHTHS^\dagger$.
- **§2.4:** Dedicated per-qubit flags $z_1, \dots, z_{w'}$ flipped at steps $T+1..T+w'$ enable fan-out-$1$ parallel conditional reset of $\mathcal{K}[j]$, with $L = 2(T + w') + 1$ yielding exact $(c_{T+1}, c_{T+w'+1})$ branch probabilities $\frac{T+1}{L+1}, \frac{w'}{L+1}, \frac{1}{2}$ and exact marginal agreement on $(1, 0)$ for YES instances. Gentle Measurement + Hamiltonian energy + Fuchs–van de Graaf chain verified line-by-line: $\mathrm{tr}(H_r \rho^{(D)}) \le 5Dm\sqrt{\varepsilon}$, $\mathrm{tr}((I - P_r)\rho^{(D)}) \le \delta^2/16$, $\|\rho^{(D)} - \tilde{\rho}_r\|_{\mathrm{tr}} \le \delta/2$, $\frac{1}{2}\|C_0(\rho)|_{0^m} - C_1(\xi)|_{0^m}\|_{\mathrm{tr}} \ge \delta/2$, $F \le \sqrt{1 - \delta^2/4} \le 1 - \delta^2/8 \le 1 - \varepsilon/2$, $q(n) = 2/\varepsilon = \mathrm{poly}(n)$. **Verified.**

### 2.4 Step 3 — Parallel Amplification to $(1, b/2)$
- $k = \lceil q(n)\ln(2/b) \rceil = \mathrm{poly}(n)$ parallel copies preserve universal constant depth and fan-out $1$.
- Self-contained proof of $\omega(\Phi_0^{\otimes k}, \Phi_1^{\otimes k}) = \omega(\Phi_0, \Phi_1)^k$ verified via fidelity dual SDP (with `\inf`, see `N1`), Sion's minimax theorem on compact convex $\mathcal{D}(\mathcal{X})^2$ and convex closed spectrahedron $\mathcal{S}$, positive lower bound $\|\Phi_r^*(Y_r)\|_\infty > 0$ from trace preservation ($\Phi_r^*(I) = I, Y_r \succ 0$), rescaling + AM–GM, and tensor-power PSD preservation. **Verified.**

### 2.5 Step 4 — $\mathsf{Const\text{-}depth\ CI}_{1, b/2} \to \mathsf{Const\text{-}depth\ QCD}_{2, b}$ (No Fan-Out)
- Keeping $P_0, P_1$ in $\mathcal{G}_{\mathrm{pre}}$ (expanding $\mathrm{CSWAP}$ to $\mathrm{CNOT}, \mathrm{Toffoli}, \mathrm{CNOT}$) and placing each control $b_i$ *before* compiling to $\mathcal{G} = \{H, T, \mathrm{CNOT}\}$ yields only $\{\mathrm{CNOT}, C\text{-}H, \mathrm{Toffoli}, C^3\text{-}\mathrm{NOT}, \mathrm{CSWAP}, CC\text{-}H, C^3\text{-}H, C^4\text{-}\mathrm{NOT}\}$ — every one compiled exactly in constant depth with $\le 2$ uncomputed $|0\rangle$-ancillas (zero non-exact $C\text{-}T$ gates).
- Layers 1–6 compute $s_i = b_i \oplus b_{i+1}$ and $g_i = s_i \land b_i$ in universal constant depth with pairwise qubit-disjoint gates (odd/even split); Steps 2–3 apply each gate slot controlled on its dedicated $b_i$ (preserving constant depth and block-diagonality in $\mathbf{b}$); Step 4 applies $Z(b_1)$ in $R_1$ only.
- Exact block cancellation verified: $x_1 = x'_1 \implies 1 - 1 = 0$; $x_1 \neq x'_1$ and $s(x) = s(x') \implies x' = \overline{x}$; $g(x) = g(\overline{x}) \implies s(x) = 0^{N-1} \implies (x, x') \in \{(0^N, 1^N), (1^N, 0^N)\}$.
- Orthogonal block trace norm $4|\alpha_{0^N}||\alpha_{1^N}|\|\mathrm{tr}_{\mathcal{K}_{\mathrm{tot}}}(|\phi_{0^N}\rangle\langle\phi_{1^N}|)\|_{\mathrm{tr}}$ and exact partial-trace fidelity identity $\|\mathrm{tr}_{\mathcal{K}}(|u\rangle\langle v|)\|_{\mathrm{tr}} = F(\mathrm{tr}_{\mathcal{E}}|u\rangle\langle u|, \mathrm{tr}_{\mathcal{E}}|v\rangle\langle v|)$ verified, yielding $\|R_0 - R_1\|_\diamond = 2$ on YES and $\le b$ on NO, in universal constant depth over $\{H, T, \mathrm{CNOT}\}$ independent of $n$ and $b$. **Verified.**

---

## 3. Computational & Independent Clean-Room Verification

### 3.1 Verbatim `verify.py` Output
Command:
```bash
.venv/bin/python -B -W error -u targets/rosgen-0712.2595-const-depth-qcd/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT: PASS (nodes=7815, zero floats/banned imports)
CHECK_1_GATES_OVER_H_T_CNOT: PASS (X,Z,CZ,SWAP,Toffoli,CSWAP,C1..3-H,C3..4-NOT exact)
CHECK_2_FEYNMAN_KITAEV: PASS (commutation, M_prop exact, kernel=eta, gap PSD L=1..5, coloring=7<=28)
CHECK_3_STEP4_PARITY_AND_R_SIM: PASS (N=2..5 exhaustive, N=4 circuit, YES=2/NO=0/entangled exact)
CHECK_4_BOUNDS_AND_SDP: PASS (constants, AM-GM, SDP tensor-power PSD k=2)
ALL_CHECKS_PASSED
```

### 3.2 Independent Clean-Room Verification (In-Memory Python, Zero Repo Edits)
- Verified exact $W_2^\dagger (\Pi_{f_2=1} \otimes |-\rangle\langle -|_{c_2}) W_2 = \Pi_{\mathrm{prop}, 2}$ for $U = C\text{-}H$ and $U = \mathrm{Toffoli}$ (extending `verify.py`, which tested $U = H$).
- Simulated Step 4's full parity-and-tag $(R_0, R_1)$ channels on a non-trivial $N = 5$ mixed-state pair $(P_0, P_1)$ (`CNOT`, `H`, `C-H` with non-trivial $\mathcal{K}, \mathcal{B}, \mathcal{R}$) fed a random fully entangled pure state across all $2^5 = 32$ control strings: `tr_norm = 0.122491930465` matched `4|a_0||a_1|F(Phi_0(rho_0), Phi_1(rho_1)) = 0.122491930465` to `5.55e-17`.
- Verified exact clock-branch weights $(T+1)/(L+1)$, $w'/(L+1)$, $1/2$ across sample $(w_{\mathrm{init}}, T_0, w')$.

---

## 4. Minor Non-Blocking Nits (`N1–N4`)

1. **`N1` (`PROOF.md` Step 3):** The fidelity dual SDP formula writes `F(A, B) = \min{...}` (should be `\inf`, as the very next two lines use `\inf`, because singular $A, B$ do not attain the infimum over $Y_0, Y_1 \succ 0$); also cites raw LaTeX label ``Theorem `thm:outfid-mult` `` rather than **Theorem 2.1** (p. 3 of `0712.2595v1.pdf`).
2. **`N2` (`PROOF.md` Step 2.1):** In the Uhlmann argument, state fixing $|\phi_1\rangle = (\widetilde{V}_2^{-1} \otimes I_{\mathcal{P}})(|1\rangle_{\mathcal{O}}|\psi_1\rangle_{\mathcal{G}\mathcal{P}}|0^{a_2}\rangle_{\mathcal{A}_2})$ first and then applying Uhlmann's theorem to choose $|\phi_0\rangle$; drop the leftover `\mathcal{A}_2` subscript in `I_{\mathcal{G}\mathcal{A}_2\mathcal{P}}` on `(V_2 \otimes I_{\mathcal{P}})|\phi_0'\rangle`.
3. **`N3` (`PROOF.md` Step 1):** In move $V^{(j)}_1$ branch $b_j = 1$, "(via $\mathrm{CSWAP}$)" is unnecessary since applying $\mathrm{ctrl}_{\neg b_j}((V^{(j-1)}_k)^{-1})$ in-place already leaves $\mathcal{M}^{(j-1)}_{2k}$ intact when $b_j = 1$; note explicitly that clean reusable scratch ancillas (for the AND-tree and $2r$ recursion flags $f_0, f_1$) are verifier-internal and restored to $|0\rangle$ after each move, staying outside the midpoint width $w_j = w_{j-1} + 4$.
4. **`N4` (`TARGET.md` L17, L20):** Cites local cache paths (`tools/.arxiv_cache/eprint/0712.2595.src`, `conclusion.tex:45-49`) instead of the published section/page citations (`0712.2595v1` §7 p. 12 bullet 3; `0909.3930v1` Ch. 8 p. 162 bullet 2).
