# Independent Check Report — `fujii-1509.07276-dqc1-one-clean-qubit` (`check-2`)

- **Timestamp (UTC):** `2026-12-21T08:44:03Z`
- **Verdict:** **PASS**
- **Target:** `targets/fujii-1509.07276-dqc1-one-clean-qubit/`
- **Primary Source:** `arXiv:1509.07276v1` (`[quant-ph; cs.CC]`, *ICALP 2016*, LIPIcs 55:13:1–13:14, `doi:10.4230/LIPIcs.ICALP.2016.13`; gzipped `tools/.arxiv_cache/eprint/1509.07276.src` -> `DQCk.tex` §8 L5660–5682)

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

- **Verbatim match:** `TARGET.md` L20 and `PROOF.md` L8 match `DQCk.tex` L5663–5670 verbatim (Open Problem 1, Bullet 1: both one-sided and two-sided exponential error reduction using just one clean qubit rather than two).
- **Cited definitions & theorems verified:** `DQCk.tex` L1012–1021 (Theorem 1), L1042–1058 (Corollary 3(i)), L1069–1078 (Theorem 4), L2034–2075 (gate set & uniformity), L2255–2318 (Definitions 11–12), L2391–2468 (all 3 uniformity models). `abs/1509.07276.html` confirms `v1`, `Comments:` notes Section 8 overlaps `arXiv:1409.6777` (not Open Problem 1, which is in §8 Conclusion).
- **L15 compliance:** **PASS** — full affirmative settlement (**YES**) of both parts of Open Problem 1 (perfect completeness, perfect soundness, and simultaneous two-sided constant-gap exponential error reduction), preserving exact `{H, T, CNOT}` unitarity and all 3 uniformity models (non-hard-coded read-only input $x$ commutes across copies $V_j$). Open Problems 2 and 3 are explicitly marked as non-claims.
- **Minor non-blocking editorial nits:**
  - `PROOF.md` L117 cites $2|V| + 1$ gates for $U_{B,j}$ ($4T|V| + O(T^2)$ total); over strictly $\{H, T, \mathrm{CNOT}\}$ without primitive $T^\dagger$, replacing $T \mapsto T^7$ gives $|V^\dagger| \le 7|V|$, i.e., $\le 16T|V| + O(T^2)$ (still $O(T|V| + T^2)$).
  - `PROOF.md` L108–110 `\neg I_{k+1,1}, \neg I_{k+1,2}` implicitly un-negates with wrapping $X$ gates.
  - `verify.py` L297–314 uses `W_tgt (U_up U_down) W_tgt (U_up U_down)` while `PROOF.md` L113 writes `(U_up U_down) W_tgt (U_up U_down) W_tgt` (equivalent; clean-room script verified `PROOF.md`'s exact order).

## 2. Independent Line-by-Line Proof Review

- **Theorem 1 from Theorem 2 (L51–64):** $T(n)=3p(n)+3$, $q(n)=2p(n)+2\lceil\log_2(8T(n))\rceil+2$ give $(3/4)^T = (27/64)^{p+1} < 2^{-(p+1)}$ and $4T\sqrt{2^{-q}} \le 2^{-(p+2)} < 2^{-(p+1)}$, so sum $< 2^{-p}$ for all $p \ge 0$. Logspace-computable when $p, r, s, c$ are logspace-computable.
- **Lemma 1 (Exact Dirty-Ancilla Synthesis, L95–117):** $T X T^\dagger X = A = e^{-i(\pi/4)Z}$, $T^\dagger X T X = A^\dagger$, $T I T^\dagger I = I$ (exact matrix equality incl. phase). Barenco `C^3-X` uses 4 `CCX` gates and dedicated spare $a_{T-1}$ (disjoint from $a_0,\dots,a_{r-1}$ since $r-1 = j-2 \le T-2 < T-1$). Induction for `U_up U_down` and `F_j` restores all dirty ancillas identically and computes $q \oplus (P_j^{(<)} \land [I_j = 00])$. Works for $j=1$ and all $j \ge 2$ (incl. $m=0$).
- **Lemma 2 (Frobenius Projection Rounding, L125–148):** Block form $\Pi_1 = \begin{pmatrix}A&B\\B^\dagger&M\end{pmatrix}$ gives $\|A\|_F^2 + \|B\|_F^2 = \mathrm{Tr}(A) \le d\varepsilon$, $\|B^\dagger\|_F^2 \le d\varepsilon$, $\mathrm{Tr}(M-M^2) = \|B\|_F^2 \le d\varepsilon$. Spectral thresholding at $1/2$ satisfies $(\lambda - \mathbf{1}_{\lambda\ge 1/2})^2 \le \lambda(1-\lambda)$ on $[0,1]$, yielding $\|\Pi_1 - \widetilde{\Pi}_1\|_F^2 \le 3d\varepsilon \le 4d\varepsilon$ and exact equality $\Pi_1 = \widetilde{\Pi}_1$ at $\varepsilon=0$. Part (2) via $I_N - \Pi_1$ is exact.
- **Lemma 3 (Ideal Action & Single-Step Trace Distance, L156–180):** $P_j^{(<)}$ factorization cancels $U_{B,j} U_{B,j}^\dagger = I$ on $\mathrm{im}(I - P_j^{(<)})$ (no $P_j^{(<)}$ control needed on $U_{B,j}$!). Case (1) gives $\widehat{W}_j = I$; Case (2) gives $\widetilde{K}_j = \Pi_{0,j} \otimes (-i Z_q) + (I_N - \Pi_{0,j}) \otimes I_q$ via $A X A^\dagger X = -i Z$. Telescoping gives $\|K_j - \widetilde{K}_j\|_F \le 8\sqrt{d\varepsilon}$. Pure-state reduction, $2\sqrt{1-t^2} \le 2\||u\rangle-|v\rangle\|_2$, Cauchy–Schwarz, diagonalizing $P_j^{(<)}$ on $\mathcal{H}_{\mathrm{other}}$, and extending $\{|\chi_\mu\rangle_q\}$ to an ONB of $\mathbb{C}^2$ give $\le \frac{2}{\sqrt{4d}} \cdot 8\sqrt{d\varepsilon} = 8\sqrt{\varepsilon}$. **100% airtight.**
- **§3.3 ($T$-Step Hybrid Bound, L182–203):** $\sigma_{j-1} = \tau_{j-1} \otimes (I_N/N)_{B_j}$ exact because $\widehat{W}_1,\dots,\widehat{W}_{j-1}$ never touch $B_j$ (and $D_{\mathrm{anc}}$ is disjoint). Sum yields $\|\eta_0 - \eta_T\|_1 \le 8T\sqrt{\varepsilon}$, Helstrom gives $\le 4T\sqrt{\varepsilon}$. Case (2) evaluates $\mathrm{Tr}((|+\rangle\langle +|\otimes I)\eta_T) = (3/4)^T$ identically (diagonal in $(I_1,\dots,I_T)$; unique smallest $j^*$ with $I_{j^*}=00$ maps $|+\rangle\mapsto -i|-\rangle$ and disables all $j > j^*$). $C'_T(V)$ swaps accept/reject cleanly. **100% airtight.**

## 3. Independent Clean-Room Verification (before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1509_07276.py` (exact $\mathbb{Q}(\zeta_8)$ via `Fraction` 4-tuples, zero float, zero `/`).
- Command: `.venv/bin/python -B -W error -u .../cleanroom_1509_07276.py` -> **exit 0, `CLEANROOM_PASS`**.
- Output:
  - `[OK] Exact Q(zeta_8) gate & Barenco C^3-X identities PASS`
  - `[OK] Barenco dirty-ancilla V-ladder F_j exact on all basis states for j=1..4 PASS` (`PROOF.md` exact order)
  - `[OK] Exact 7-qubit C_2(V) / C'_2(V) sim PASS: exact1=1, exact2=9/16, exact2'=0, nc1=69156316499832316013846409/69257058455090700933273616 >= 809/1201, nc2=2435722865514649335069601/4328566153443168808329601 <= 17081/19216`

## 4. Author `verify.py` Audit & Execution

- **AST & logic audit:** `floats: [] divs: [] pows: []` (exact $\mathbb{Q}(\zeta_8)$ via `Fraction`). Non-tautological: verifies 15-gate `{H, T, CNOT}` Toffoli (all 8 states), 4-Toffoli Barenco `C^3-X` (all 32 states), Barenco V-ladder `F_j` for $j=1..5$ (up to 32,768 states), exact 7-qubit ($T=2, m=1, \dim=128$) mixed-state simulation of $C_2(V)/C'_2(V)$ (exact YES `1`, exact NO `0`, non-commuting Pythagorean `(2499,100,2501)` YES/NO + Lemma 2/3 Frobenius bounds), and pure-integer parameter bounds for $p=1..200$.
- **Command:** `.venv/bin/python -B -W error -u targets/fujii-1509.07276-dqc1-one-clean-qubit/verify.py` -> **exit 0, `PASS`**.
