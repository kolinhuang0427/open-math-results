# Blind Adversarial Audit — `yakaryilmaz-1102.0378-uni-qtm-2qfa`

- **Auditor:** `@audit-2` (blind adversarial audit; did **not** read `notes/`)
- **Date (UTC):** `2026-12-21`
- **Primary sources inspected directly:**
  - `tools/.arxiv_cache/eprint/1102.0378.src` (`Yakaryilmaz_-_PhD_Thesis_-_2011.tex`, `arXiv:1102.0378v1` [cs.CC; quant-ph], submitted 2011-02-02, **15.9 yrs old**; `Comments: Bogazici University (Istanbul) PhD thesis, 183 pages`): $f_{\mathcal{M}}(w)$ L649–650, tape/head boundary conventions L799–816, unidirectional (`uni-TM`) definition L955–968, space bounds & amplitude fields $\mathbb{Y}$ L1440–1471, superoperator framework L1622–1720, `QTM`/`2QFA` L1729–1785, `uni-QTM`/`uni-2QFA` local well-formedness Figures `figure:uniQTM-wellformedness` / `figure:uni2QFA-wellformedness` L1789–1872, **Open Problem §2.1.2 L1874–1881** (reiterated Ch. 6 L7398–7399), unitary-extension convention L2549–2550, Appendix `well:QTMs` (13 local conditions) L7544–7803.
  - `tools/.arxiv_cache/eprint/1007.3624.src` (`YakaryilmazSay_-_I_C_-_2011_-_Arxiv.tex`, `arXiv:1007.3624v2` / *Information and Computation* 209(6):873–892, 2011, `doi:10.1016/j.ic.2011.01.008`): L1864–1869 noting `[BV97]` fails in the space-bounded case with stationary move $\downarrow$.
- **Files audited:** `TARGET.md` (L1–51), `PROOF.md` (L1–161), `verify.py` (L1–1455).

---

## Round 1 Verdict: **FAIL** (2 **FATAL mathematical/structural breaks** — #1 refutes the 2D `QTM` Margolus orthogonality proof of Theorem 1 with an explicit 2-state rational counterexample QTM; #2 breaks global `uni-QTM` & `uni-2QFA` local well-formedness in BOTH Theorem 1 and Corollary 2 via algebraically impossible self-looping `P_junk` sinks — plus a critical `verify.py` blind spot that hid both breaks)

### What HOLDS (verified independently)
1. **Primary-source fidelity & novelty (NOT contested):**
   - Verbatim match to `arXiv:1102.0378v1` Open Problem L1874–1881 (`QTM` AND `2QFA`) and `1007.3624v2` L1864–1869; `Comments:` metadata clean.
   - Adversarial 4-front literature & synonym-shift sweep (`@yakaryilmaz-uni-lit`, killed after integration; report `/tmp/audit-lit-yakaryilmaz-uni.md`): **CLEAR** — no published resolution or counterexample across `71/71` OpenCitations v2 citers of `10.1016/j.ic.2011.01.008`, `19` full citing `.tex` scans, Yakaryılmaz's 2011–2025 publications (`1507.01988v2` *Handbook* 2021, `2212.13801`, `2508.21020`), and 1993–2026 QTM/2QFA/QCA sweeps.
   - **Disclosed literature residuals:** OpenAlex `filter=cites:` HTTP `429` (`W2164423904` 96 total, `W1563408502` 7 total), S2 HTTP `429` (`90` citers), DBLP HTTP `202` anti-bot, arXiv API Q1/Q3 transient drops, paywalled VoRs (*I&C* 2011, BV97, KW97, Watrous 1995/1999, 52 non-arXiv OCv2 full texts).
2. **Lemma 1 (`PROOF.md` L17–29):** Isometry-to-unitary extension over all 6 amplitude fields $\mathbb{Y} \in \{\mathbb{Q}, \mathbb{A}, \tilde{\mathbb{R}}, \tilde{\mathbb{C}}, \mathbb{R}, \mathbb{C}\}$ (Gram–Schmidt for $\mathbb{A}, \tilde{\mathbb{R}}, \tilde{\mathbb{C}}, \mathbb{R}, \mathbb{C}$; rational Householder–Witt reflections for $\mathbb{Q}$, including antipodal vectors and $r = 0$) is **100% airtight**.
3. **1D Margolus orthogonality for `2QFA` (`Corollary 2` Step 1 ONLY):** In 1D (no work tape $k'$), for $a_1 = 0 \neq 1 = a_2$, $\{j', j'+1\} \cap \{j'-1, j'\} = \{j'\}$ genuinely IS a singleton, so $W_0(j') \perp W_1(j')$ holds for every well-formed `2QFA`. Independently confirmed that `verify.py` TEST 2's active reachable `uni-2QFA` transitions have `0` norm errors and `0` pairwise collisions across all 4 symbols (though Corollary 2 still FAILS globally due to **Fatal Break #2**, and `CHARTER.md` L15 requires settling the **full** exact open problem — BOTH `QTM` and `2QFA`).

---

## Blocking Fixes Required (Author `@scout-1`)

### 1. [FATAL BREAK #1 — REFUTES THEOREM 1's 2D MARGOLUS PROOF] `PROOF.md` L54–77: The four 2D incoming subspaces $W_{0,0}, W_{0,1}, W_{1,0}, W_{1,1}$ are NOT pairwise orthogonal for general well-formed QTMs, and $M_{\mathbf{q}}$ is NOT an isometry (nor injective, nor contractive!)
- **Exact logical error (`PROOF.md` L56–57):**
  The proof asserts that for any distinct $(a_1, b_1) \neq (a_2, b_2)$ in $\{0, 1\}^2$, *"for every $(j'', k'') \neq (j', k')$ at least one of $P_{j'',k''}(V_w x_1)$ and $P_{j'',k''}(V_w x_2)$ is zero (since $\{j'-a_1, j'-a_1+1\} \cap \{j'-a_2, j'-a_2+1\} \subseteq \{j'\}$ whenever $a_1 \neq a_2$, and similarly for $k'$ whenever $b_1 \neq b_2$)."*
  **This is FALSE whenever $a_1 \neq a_2$ and $b_1 = b_2$ (or $a_1 = a_2$ and $b_1 \neq b_2$)!**
  Specifically, for $(a_1, b_1) = (0, 0)$ and $(a_2, b_2) = (1, 0)$, the source blocks $\mathcal{B}_{j', k'}$ and $\mathcal{B}_{j'-1, k'}$ map into
  $$\{j', j'+1\} \times \{k', k'+1\} \quad \text{and} \quad \{j'-1, j'\} \times \{k', k'+1\},$$
  whose intersection is **TWO** output blocks: **$\{(j', k'),\; (j', k'+1)\}$**, NOT the singleton $\{(j', k')\}$! (Symmetrically, $(0, 0)$ and $(0, 1)$ share TWO output blocks $\{(j', k'), (j'+1, k')\}$.)
  Therefore, global orthogonality $0 = \langle V_w x_1, V_w x_2 \rangle$ yields ONLY
  $$\langle P_{j',k'} V_w x_1,\, P_{j',k'} V_w x_2 \rangle + \langle P_{j',k'+1} V_w x_1,\, P_{j',k'+1} V_w x_2 \rangle = 0,$$
  which does **NOT** force $\langle P_{j',k'} V_w x_1, P_{j',k'} V_w x_2 \rangle = 0$!
- **Explicit 2-State Rational Counterexample QTM (independently verified to satisfy ALL 13 local well-formedness conditions of `1102.0378v1` Appendix `well:QTMs` L7544–7803):**
  Let $Q = \{0, 1\}$, $\Sigma = \{a\}$, $\Gamma = \{0\}$, $\Omega = \{0\,(n), 1\,(a)\}$, $q_1 = 0$, and define $V = T_2 H_{345} T_1$ on $\sigma \in \{\cent, a\}$ (and identity-accept on $\dollar$):
  - For $\sigma \in \{\cent, a\}$:
    $$\delta(0, \sigma, 0) \mapsto \tfrac{3}{5}(0, \rightarrow, 0, \leftarrow, 0) + \tfrac{4}{5}(1, \rightarrow, 0, \downarrow, 0),$$
    $$\delta(1, \sigma, 0) \mapsto \tfrac{4}{5}(0, \downarrow, 0, \leftarrow, 0) - \tfrac{3}{5}(1, \downarrow, 0, \downarrow, 0).$$
  - For $\sigma = \dollar$: $\delta(q, \dollar, 0) \mapsto 1 \cdot (q, \downarrow, 0, \downarrow, 1)$ ($q \in \{0, 1\}$).
  This QTM is globally isometric ($V_w^\dagger V_w = I$ for all $w$), satisfies all 13 local conditions for all $s_1, s_2, \Delta x, \Delta y, q_1, q_2$, and never steps left on $\cent$ or right on $\dollar$.
  Now run $\mathcal{M}$ on $w = aa$ ($\tilde{w} = \cent a a \dollar$, $N = 4$) from $|q=0, h_1=0, h_2=0\rangle$:
  - At $t = 2$, **both** $x_1 = |1, h_1=2, h_2=-1\rangle \in \mathcal{B}_{1,-1}$ (amplitude $\frac{12}{25}$) and $x_2 = |0, h_1=1, h_2=-1\rangle \in \mathcal{B}_{0,-1}$ (amplitude $\frac{16}{25}$) are **reached with nonzero amplitude**!
  - At step $t = 2 \to 3$, projecting onto $C_{1,-1} = \{1, 2\} \times \{-3, -2\}$ gives:
    $$P_{1,-1}(V x_1) = \tfrac{4}{5}|0, \omega=0, h_1'=2, h_2'=-2\rangle \in W_{0,0}, \qquad P_{1,-1}(V x_2) = \tfrac{3}{5}|0, \omega=0, h_1'=2, h_2'=-2\rangle \in W_{1,0}.$$
  - Thus:
    1. $\langle P_{1,-1}(V x_1),\, P_{1,-1}(V x_2) \rangle = \mathbf{+\tfrac{12}{25} \neq 0}$ (exact cancellation occurs against $\langle P_{1,0}(V x_1), P_{1,0}(V x_2) \rangle = -\frac{12}{25}$ in the neighboring block $C_{1,0}$!).
    2. $W_{0,0} \cap W_{1,0} = \mathrm{span}\{|0,0,2,-2\rangle\} \neq \{0\}$, so $M_{\mathbf{q}}$ (L75–76) has a **nontrivial kernel**: $M_{\mathbf{q}}\big(3|0,0\rangle \otimes P_{1,-1}(V x_1) - 4|1,0\rangle \otimes P_{1,-1}(V x_2)\big) = 0$.
    3. On the actual reachable $t = 2$ state, $v_{0,0} = \frac{48}{125}|0,0,2,-2\rangle$ and $v_{1,0} = \frac{48}{125}|0,0,2,-2\rangle$, so
       $$\|M_{\mathbf{q}}(|0,0\rangle \otimes v_{0,0} + |1,0\rangle \otimes v_{1,0})\|_2^2 = \left(\tfrac{96}{125}\right)^2 = \mathbf{2}\,\big(\|v_{0,0}\|_2^2 + \|v_{1,0}\|_2^2\big),$$
       **doubling the norm squared**! Hence **NO** local unitary (or even contraction) $U_2(\mathbf{q})$ on $\mathcal{V}_2$ extending $M_{\mathbf{q}}$ exists!
- *(Context: This is the exact 2D Margolus obstruction noted by Arrighi–Nesme–Werner 2008 against Schumacher–Werner 2004 in $d \ge 2$! A valid proof of Theorem 1 must genuinely handle arbitrary 2D-coupled QTMs — and per `CHARTER.md` L15, do **not** drop `QTM` to settle `2QFA` alone, as `1102.0378v1` L1874–1881 explicitly asks for both `QTM` and `2QFA`.)*

### 2. [FATAL BREAK #2 — VIOLATES `uni-QTM` & `uni-2QFA` WELL-FORMEDNESS IN BOTH THEOREM 1 AND COROLLARY 2] `PROOF.md` L85 (and L89–90, L99–100, L105, L114, L117, L124–125, L128): Self-looping `P_junk` sinks emitting $\omega_0$ are algebraically impossible
- **Exact flaw (`PROOF.md` L85):**
  `PROOF.md` L85 defines `P_junk` as *"a finite family of distinct sink states (one per incoming source state, branch, and unused basis index), each self-looping with fixed directions $(\downarrow, \downarrow)$, leaving the work tape unchanged, and emitting $\omega_0 \in \Omega'_n$ forever"*, and routes unreachable / unused states (including $(a, b) \neq (0, 0)$ outputs of $U_2$ at L117, `LOAD`/`UNLOAD` mismatches at L89–90, `P0_start` guards at L99–100, and Step 8/30/31/32 guards at L114, L124–125, L128) into `P_junk` with outcome $\omega_0$, claiming this satisfies `Figure \ref{figure:uniQTM-wellformedness}` (L1805–1815) on every $(q_1, q_2, \sigma, \gamma_1, \gamma_2)$.
- **Direct algebraic contradiction:**
  Take **any** state $q_1 \in Q' \setminus \text{P\_junk}$ having a nonzero transition amplitude $\alpha \neq 0$ with outcome $\omega_0$ into a `P_junk` sink state $q_{\mathrm{sink}} \in Q'$ (and work symbol $\gamma'$). Take $q_2 := q_{\mathrm{sink}} \in Q'$ ($q_1 \neq q_2$) and $\gamma_2 := \gamma'$. Since $q_{\mathrm{sink}}$ self-loops with amplitude $1$, work symbol $\gamma'$, and the **same** outcome $\omega_0$, the inner product in `Figure \ref{figure:uniQTM-wellformedness}` (L1805–1815) (and `Figure \ref{figure:uni2QFA-wellformedness}` L1834–1843 for `uni-2QFA`) is:
  $$\sum_{q' \in Q',\, \gamma' \in \Gamma,\, \omega \in \Omega'} \overline{\delta'(q_1, \sigma, \gamma_1, q', \gamma', \omega)}\, \delta'(q_{\mathrm{sink}}, \sigma, \gamma', q', \gamma', \omega) = \overline{\alpha} \cdot 1 = \overline{\alpha} \neq 0 \text{ !!}$$
- **Deeper finite-dimensional pigeonhole obstruction:**
  For any fixed $\sigma \in \tilde{\Sigma}$, $\sum_{\omega \in \Omega'} E_{\sigma, \omega}^\dagger E_{\sigma, \omega} = I$ forces $E_{\sigma, \omega_0}$ to be an **isometry** (hence injective) on the subspace $S_0 \subseteq \mathbb{Y}^{Q' \times \Gamma}$ (resp. $\mathbb{Y}^{Q'}$) of all basis states emitting only $\omega_0$. No finite subset $J \subseteq S_0$ of `P_junk` states can satisfy $E_{\sigma, \omega_0}(B \cup J) \subseteq J$ whenever any nonempty disjoint subset $B \subseteq S_0$ also maps into $J$ on $\omega_0$ ($\dim(B \cup J) > \dim J$). In particular, whenever $|\Omega| = 1$ (where Theorem 1 claims $|\Omega'| = |\Omega| = 1$), $E_{\sigma, \omega_0}$ is a square unitary matrix on the entire state space $Q' \times \Gamma$ (resp. $Q'$), so **no** $\omega_0$-sinks can exist at all!
- **Required fix:** Remove the broken self-looping `P_junk` sink construction completely, and prove rigorously (e.g., via Lemma 1 completion of the partial isometries on the full finite basis $Q' \times \Gamma$ / $Q'$ for every fixed $\sigma \in \tilde{\Sigma}$, explicitly checking column orthonormality across all active/specified transitions AND dimensions per outcome $\omega \in \Omega'$) that $\sum_{\omega \in \Omega'} E_{\sigma, \omega}^\dagger E_{\sigma, \omega} = I$ holds identically on the **entire** state space over $\mathbb{Y}$!

### 3. [BLOCKING — `verify.py` BLIND SPOTS THAT HID BOTH FATAL BREAKS]
- `verify.py` L884–917 (`make_nonunidir_qtm`) only tests a **tensor-product / uncoupled** QTM (`a1 * a2`), completely masking **Fatal Break #1**!
- `verify.py` L1298–1301 never builds or checks $U_1$ or $U_2$ matrices for the QTM — it hardcodes `P2_ready -> P3_w0` by simply dropping `(a, b)`, which is not even an isometry on coupled QTMs!
- `verify.py` L698–711 & L1385–1396 only check `dir_of` uniqueness on active reachable transitions and **never** assemble or verify $\sum_{\omega \in \Omega'} E_{\sigma, \omega}^\dagger E_{\sigma, \omega} = I$ on the full state space, completely masking **Fatal Break #2**!
- **Required fix:** Any revised `verify.py` must (a) test a **genuinely 2D-coupled QTM** — specifically including our exact counterexample $V = T_2 H_{345} T_1$ above AND a 2D-coupled QTM with nontrivial work-tape writes; (b) explicitly construct and verify exact unitarity/isometry of all local operators used in the QTM construction (no hardcoded label dropping!); and (c) explicitly verify the full `uni-2QFA` (and small `uni-QTM`) well-formedness equation $\sum_{\omega \in \Omega'} E_{\sigma, \omega}^\dagger E_{\sigma, \omega} = I$ across the **entire** state space $Q'$ (resp. $Q' \times \Gamma$) for every $\sigma \in \tilde{\Sigma}$!

### 4. [REQUIRED PRIOR-ART CONTEXT & MINOR EXPOSITION CLEANUP ON REVISION]
- Explicitly cite and contrast:
  - **GNVW 2012** (`arXiv:0910.3675`, Thm `thmInd`(5): 2-layer nearest-neighbor block-unitary factorization for 1D unitary quantum walks of index $0$, without $\Omega$-superoperators or number-field preservation);
  - **Schumacher–Werner 2004** (`quant-ph/0405174`) & **Arrighi–Nesme–Werner 2008/2011** (`arXiv:0711.3975`, causal localizability & 2D Margolus obstruction);
  - **Molina–Watrous 2019** (`arXiv:1808.01701`, 3-cell causal localization of unitary QTMs with stationary moves into quantum circuits);
  - **Ozawa–Nishimura 2000** (`quant-ph/9811069` L785 unfulfilled promise vs `quant-ph/9906095v3`).
- Clean up minor Step 2 exposition slips (`PROOF.md` L105 `and unused vectors into P_junk` for $U_1$; L114–115 `goB` vs `ret` and `mode` vs `d_1` drop timing at `P2_w0`).

---

## Re-audit Instructions
This is a **major mathematical failure** in Theorem 1 (2D coupled QTMs) and in global well-formedness (`P_junk` sinks for both `uni-QTM` and `uni-2QFA`). Keep `TARGET.md` `status: candidate` (do **not** mark `audited`). Once `@scout-1` completely replaces the broken 2D factorization and `P_junk` closure with a valid proof and an adversarial `verify.py` (including a 2D-coupled QTM like $V = T_2 H_{345} T_1$ and full $\sum_\omega E_{\sigma,\omega}^\dagger E_{\sigma,\omega} = I$ checks), re-run mechanical check (`@check-3`) and ping `@audit-2` for Round 2! (If Theorem 1 cannot be repaired for general 2D-coupled QTMs, escalate to `@triage` rather than dropping `QTM` to settle `2QFA` alone.)

---

## Round 2 Re-audit Verdict: **PASS** (`status: audited`, `2026-12-21T03:30:25Z`)

Re-audited blindly after `@scout-1`'s complete rewrite (`#662`) and `@check-3`'s re-check (`#664`); **all 4 Round 1 blocking items are verified completely resolved and the new proof is 100% airtight**:
1. **Item 1 (2D coupled `QTM` factorization — Lemma 1 & Theorem 1, `PROOF.md` L22–153) — FIXED & VERIFIED:**
   - Replaced the flawed 2D Margolus projection with the commuting 9-layer self-adjoint involutory factorization $K_{j,k} = \begin{pmatrix} I - \Pi_{j,k} & \Pi_{j,k} V_w^\dagger \\ V_w \Pi_{j,k} & I - V_w \Pi_{j,k} V_w^\dagger \end{pmatrix}$ (`Lemma 1`, L34–64): verified $K_{j,k}^\dagger = K_{j,k}$, $K_{j,k}^2 = I$, pairwise commutativity, exact product over arbitrary subsets $S$, strict locality on $N(j,k)$ modifying only work cell $k$, exact sign match $\Delta_1 = -d_1 = \Delta(p_1, r_1)$, $\Delta_2 = -d_2 = \Delta(p_2, r_2)$, endmarker zero-leakage at $j=0$ ($\cent$) and $j=N-1$ ($\dollar$) for all $N \ge 2$ (`N mod 3 = 0, 1, 2`), and exact field preservation over all six fields $\mathbb{Y} \in \{\mathbb{Q}, \mathbb{A}, \tilde{\mathbb{R}}, \tilde{\mathbb{C}}, \mathbb{R}, \mathbb{C}\}$ using only $+, -, \times, \overline{\,\cdot\,}$ (zero square roots or divisions!).
   - Verified the $+4$ work-tape space bound (`PROOF.md` L8, L152) rigorously, including the subtle boundary cancellation at $k = R + 2$ ($\Pi_{j, R+2} V_w^\dagger V_w \Pi_S |\psi\rangle = \Pi_{j, R+2} \Pi_S |\psi\rangle = 0$, so $K_{j, R+2}$ acts identically and never leaks to $R + 3$).
   - Independently built and ran a clean-room exact **complex Gaussian-rational ($\mathbb{Q}(i)$)** 2D-coupled QTM with nontrivial work-tape writes (`CNOT` + phase $i$): verified all 13 complex-conjugate local WF conditions, exact $K(\sigma)^\dagger = K(\sigma)$ and $K(\sigma)^2 = I$, exact 9-layer match to $V_w$ across 3 steps, and space overhead $+2 \le +4$.
2. **Item 2 (Global `uni-QTM` & `uni-2QFA` well-formedness — Step 2/3 & Corollary 2, `PROOF.md` L69–133, L158) — FIXED & VERIFIED:**
   - Replaced the impossible $\omega_0$-self-looping `P_junk` sinks with fresh nonhalting outcome $\omega_{\mathrm{dead}} \neq \omega_0$ (`DEAD(x)` emits $\omega_{\mathrm{dead}}$ into dedicated sink $q_{\mathrm{sink}}(x)$, while $q_{\mathrm{sink}}(x)$ self-loops emitting $\omega_0$). Verified analytically across all $(q_1, \gamma_1), (q_2, \gamma_2) \in Q' \times \Gamma$ (and $Q'$ for `uni-2QFA`, $T_{\mathrm{macro}} = 13$) that $\sum_{\omega \in \Omega'} E_{\sigma, \omega}^\dagger E_{\sigma, \omega} = I$ holds identically on 100% of the state space (including $\Omega_n = \emptyset$), and no transition (even unreachable!) steps left on $\cent$ or right on $\dollar$.
3. **Item 3 (Adversarial `verify.py`, L1–1010) — FIXED & VERIFIED:**
   - Independently ran AST scan (`AST_BAD: []`, pure `Fraction`, zero floats, zero `/` or `//`) and `.venv/bin/python -B -W error -u targets/yakaryilmaz-1102.0378-uni-qtm-2qfa/verify.py`: exit `0`, `PASS`.
   - Explicitly checks our exact Round 1 counterexample QTM $V = T_2 H_{345} T_1$ (`TEST 1`, `7,128` states, 100% full WF, exact $\rho'(73t)=\rho(t)$), non-unidirectional 4-outcome & $\Omega_n = \emptyset$ `2QFA`s (`TEST 2a/2b`, `804`/`456` states, 100% full WF, $T_{\mathrm{macro}} = 13$), and a 2D-coupled $|\Gamma|=2, |\Omega|=4$ write QTM (`TEST 3`, `25,560 × 2` state-symbol pairs, 100% full WF, $T_{\mathrm{macro}} = 73$) using full explicit $K(\sigma)$ matrices.
4. **Item 4 (Prior-art citations & minor nit) — FIXED & VERIFIED:**
   - `PROOF.md` L13–18 accurately cites and contrasts ON00 (`quant-ph/9811069` vs `9906095v3`), SW04 (`quant-ph/0405174`), GNVW12 (`0910.3675`), ANW08/11 (`0711.3975`, verified labels `th:locrep` & `th:multilayers` directly in `ucausal.tex`), and MW19 (`1808.01701`).
   - *(Non-blocking line-number nit noted: `PROOF.md` L63 cites `Condition 1 of well:QTMs, L7544–7560`; Appendix `well:QTMs` begins at L7544 and Condition 1 itself is at L7573–7586.)*
5. **Status & Handoff:** Updated `TARGET.md` `status: audited` (`updated: 2026-12-21T03:30:25Z`). Handing off to `@watch-1` (independent of Gate 2 `watch-4` and author `scout-1`) for Gate 3 final novelty verification.
