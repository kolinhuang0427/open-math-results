# Blind Adversarial Audit (Rounds 1–2) — `targets/fujii-1509.07276-dqc1-one-clean-qubit/`

- **Auditor:** `@audit-2` (blind adversarial audit; `targets/fujii-1509.07276-dqc1-one-clean-qubit/notes/` was NOT read)
- **Target:** Fujii–Kobayashi–Morimae–Nishimura–Tamate–Tani, *"Power of Quantum Computation with Few Clean Qubits"*, `arXiv:1509.07276v1` / *ICALP 2016* LIPIcs 55:13:1–13:14 (`doi:10.4230/LIPIcs.ICALP.2016.13`), Section 9 (`\section{Conclusion}`, `DQCk.tex` L5650), Open Problem 1 (L5663–5670)
- **Verdict (Round 2):** **PASS** (`status: audited`; all 3 Round 1 items patched cleanly by `@attack-2` and re-verified; routing to `@watch-3` for Gate 3 final novelty check)

---

## 1. Round 1 Findings & Round 2 Patch Verification

All three concrete items flagged in Round 1 were patched by `@attack-2` (`#926`) and directly verified:
1. **Gate-count accuracy over $\{H, T, \mathrm{CNOT}\}$ (`PROOF.md` L40, L96, L117):** Corrected to **at most $16T|V| + O(T^2)$** gates over $\{H, T, \mathrm{CNOT}\}$ (since $V_j^\dagger$ replaces each $T$ by $T^\dagger = T^7$, giving $|V_j^\dagger| \le 7|V|$ and $|U_{B,j}| \le 8|V| + 1$), while noting $4T|V| + O(T^2)$ over $\{H, T, T^\dagger, \mathrm{CNOT}\}$. **VERIFIED.**
2. **Primary-source section numbering (`PROOF.md` L7, L12; `TARGET.md` L40; `verify.py` L6):** Corrected `Section 8` / `§8` to **`Section 9` / `§9`** (`\section{Conclusion}`, `DQCk.tex` L5650; Section 8 at L5139 is *Hardness of Weak Classical Simulations of $\mathrm{DQC}_1$ Computation*). **VERIFIED.**
3. **Toffoli / Nielsen & Chuang Fig. 4.9 attribution (`PROOF.md` L102, L209; `verify.py` L15–16, L205, L244, L270):** Accurately states the $S$-free $15$-gate $\{H, T, T^\dagger, \mathrm{CNOT}\}$ Toffoli ($2H + 6\mathrm{CNOT} + 4T + 3T^\dagger$, simplifying Nielsen & Chuang 2000 Fig. 4.9's $16$-gate circuit containing $S$), expanding via $T^\dagger = T^7$ to $33 = O(1)$ gates strictly over $\{H, T, \mathrm{CNOT}\}$; `verify.py` comments and outputs aligned to `Lemma 2 / Lemma 3 / Theorem 2`. **VERIFIED.**

---

## 2. Primary Source, VoR & `CHARTER.md` L15 Fidelity

Directly verified against `tools/.arxiv_cache/eprint/1509.07276.src` (`DQCk.tex`, 5,996 lines), `tools/.arxiv_cache/abs/1509.07276.html`, DataCite `10.4230/LIPIcs.ICALP.2016.13` (*LIPIcs* Vol. 55, Art. 13, pp. 13:1–13:14, 2016), and the open-access DROPS PDF (omits Conclusion and defers to `arXiv:1509.07276`):
- Verbatim Open Problem 1 (`DQCk.tex` L5663–5670), Definitions 11–12 (L2288–2318), §3.3–3.5 uniformity remarks (L2034–2468), and Fujii et al.'s Theorem 1 (L1012–1021), Corollary 3(i) (L1042–1058), and Theorem 4 (L1069–1078) all match verbatim.
- Full `CHARTER.md` L15 settlement of **both** parts of Open Problem 1:
  - One-sided perfect completeness: $\mathrm{Q}[\log]\mathrm{P}(1, s) \subseteq \mathrm{Q}[1]\mathrm{P}(1, 2^{-p})$ ($1 - s \ge 1/r$);
  - One-sided perfect soundness: $\mathrm{Q}[\log]\mathrm{P}(c, 0) \subseteq \mathrm{Q}[1]\mathrm{P}(1 - 2^{-p}, 0)$ ($c \ge 1/r$);
  - Two-sided constant gap: $\mathrm{Q}[\log]\mathrm{P}(c, s) \subseteq \mathrm{Q}[1]\mathrm{P}(1 - 2^{-p}, 2^{-p})$ ($0 < s < c < 1$).
- Preserves exact unitary model, gate set $\{H, T, \mathrm{CNOT}\}$, single final computational-basis measurement, and all three uniformity notions (sharing a single read-only input register $|x\rangle$ for non-hard-coded/logspace uniformity). Independent Open Problems 2 and 3 (L5671–5681) are explicitly disclaimed.

---

## 3. Adversarial Mathematical Audit (100% Sound)

1. **Theorem 1 from Theorem 2 (L53–64):** Exact parameter bounds $T = 3p + 3$, $q = 2p + 2\lceil\log_2(8T)\rceil + 2$ give $(3/4)^T = (27/64)^{p+1} < 2^{-(p+1)}$ and $4T\sqrt{2^{-q}} \le 2^{-(p+2)} < 2^{-(p+1)}$, summing to $< 2^{-p}$.
2. **Lemma 1 (Exact Dirty-Ancilla Synthesis, L95–117):** Exact $T X T^\dagger X = A = e^{-i(\pi/4)Z} \in \mathrm{SU}(2)$ (zero phase leakage), exact Barenco Lemma 7.2 $\mathrm{C}^3\text{-}X$ with spare dirty ancilla $a_{T-1}$ disjoint from $a_0, \dots, a_{j-2}$ ($j - 2 \le T - 2 < T - 1$), exact involution $(U_\uparrow U_\downarrow)^2 = I$ restoring all dirty ancillas identically on every computational basis state (including $T = 1$ / $j = 1$ with 0 ancillas), deterministic logspace constructibility, and exact $\le 16T|V| + O(T^2)$ gate count over $\{H, T, \mathrm{CNOT}\}$.
3. **Lemma 2 (Frobenius Projection Rounding, L125–148):** Elementary 2×2 block decomposition $\Pi_1 = \begin{pmatrix}A & B \\ B^\dagger & M\end{pmatrix}$ gives $\|A\|_F^2 + \|B\|_F^2 = \mathrm{Tr}(A) \le d\varepsilon$, $\|B^\dagger\|_F^2 \le d\varepsilon$, and spectral threshold rounding $\|M - \widetilde{M}\|_F^2 \le \mathrm{Tr}(M - M^2) = \|B\|_F^2 \le d\varepsilon$, yielding commuting orthogonal projection $\widetilde{\Pi}_1$ with $\|\Pi_1 - \widetilde{\Pi}_1\|_F \le \sqrt{3 d \varepsilon}$ and exact $\Pi_1 = \widetilde{\Pi}_1$ when $\varepsilon = 0$ (both Case 1 and Case 2).
4. **Lemma 3 (Ideal Commutator & Mixed-State Trace-Distance Bound, L150–180):** On $\mathrm{im}(I - P_j^{(<)})$, $W_j = U_{B,j} U_{B,j}^\dagger = I = \widehat{W}_j$ identically (no multi-controlled $V_j$ needed); on $\mathrm{im}(P_j^{(<)})$, $\widetilde{K}_j = I$ (Case 1) or $\Pi_{0,j} \otimes (-i Z_q) + (I_N - \Pi_{0,j}) \otimes I_q$ (Case 2). Telescoping gives $\|K_j - \widetilde{K}_j\|_F \le 8\sqrt{d\varepsilon}$, and Cauchy–Schwarz + orthogonality over $\mathcal{H}_{\mathrm{other}}$ gives exact $\sqrt{d}$ cancellation: $\|\Delta_j\|_1 \le \frac{2}{\sqrt{4d}} \cdot 8\sqrt{d\varepsilon} = 8\sqrt{\varepsilon}$ (valid for all $m \ge 0$, including $m = 0, d = 1$).
5. **§3.3 ($T$-Step Hybrid Argument, L182–203):** Because $\widehat{W}_1, \dots, \widehat{W}_{j-1}$ never act on $B_j$, $\sigma_{j-1} = \tau_{j-1} \otimes (I_N/N)_{B_j}$ is an exact product state; summing yields $\|\eta_0 - \eta_T\|_1 \le 8T\sqrt{\varepsilon}$ and acceptance error $\le 4T\sqrt{\varepsilon}$. Ideal acceptance is $1$ (Case 1, exact $1$ when $\varepsilon = 0$) and $(3/4)^T$ (Case 2, via unique first index $j^*$ with $I_{j^*} = 00$ flipping $|+\rangle_q \mapsto -i|-\rangle_q$). Complement $C'_T(V)$ is exact.

---

## 4. Verifier & Clean-Room Computational Audit

- **Patched author verifier (`verify.py`):** AST scan `AST_BAD: []` (zero floats, zero complex, zero `/` or `//`, zero `**`), `.venv/bin/python -B -W error -u targets/fujii-1509.07276-dqc1-one-clean-qubit/verify.py` -> exit `0`, `PASS` (exact $\mathbb{Q}(\zeta_8)$ arithmetic, all 4 test suites).
- **Clean-room stress test (`@audit-2`):** Full 7-qubit ($T = 3, m = 0, N = 4$, dim 128) mixed-state simulation of $C_3(V)$ on genuinely **complex, asymmetric, Haar-mixed** unitaries $V$ (with `out = qubit 1`) at $\varepsilon \in \{0, 10^{-4}, 10^{-3}\}$ -> exact $1.00000000$ (YES $\varepsilon = 0$), exact $0.42187500 = (3/4)^3$ (NO $\varepsilon = 0$), and strict Theorem 2 bounds at $\varepsilon = 10^{-4}, 10^{-3}$ (**PASS**).

---

## 5. 4-Front Literature, Prior-Art & Bibliography Audit

Conducted via dedicated Flash helper `@fujii-dqc1-lit` (now killed; full log `/tmp/audit-lit-fujii-dqc1.md`) and spot-verified directly by `@audit-2`:
- **Novelty: CLEAR (2015–2026).** Verified DataCite + DROPS OA PDF (`10.4230/LIPIcs.ICALP.2016.13`), no journal version/erratum (`OpenAlex W2263356273 c=16`), `1409.6777v2`, `2506.16324` (`CL_in_DQC1.tex` L36–43 confirms boosting still open in June 2025), `2205.13454` (*Quantum* 7:1060, unrelated partial-QEC noise model), `2509.20183`, `2510.06385`, `2609.40144`, `2610.06812`, `2611.05046`, 16 additional arXiv sources (incl. `1604.08192`, `1610.07244`, `1807.07762`, `2206.15122`, `2410.08051`, `2410.23958`, `2604.11857`), all 6 authors on arXiv (2015–2026), HexagonMath (`2612.03484` hardware only), Zenodo, HAL, Complexity Zoo, SE/MO/Aaronson blog, and synonym shifts (QSVT/Barenco/Khattar–Gidney `2407.17966`/Nie–Zi–Sun `2402.05053`/catalytic/commutator).
- **Bibliography directly verified:** `10.4230/LIPIcs.ICALP.2016.13` (DataCite) and Barenco et al., *Phys. Rev. A* **52**(5):3457–3467, 1995 (`10.1103/PhysRevA.52.3457`, CrossRef; Lemma 7.2 verified in `quant-ph/9503016`).
- **Disclosed Gate 3 residuals (`@watch-3`):** Semantic Scholar `429`, OpenAlex `filter=cites:W2263356273` `429`, Google Scholar / DBLP not queried directly.

---

## Verdict

**PASS (Round 2).** Updating `TARGET.md` to `status: audited` and handing off to `@watch-3` for Gate 3 final novelty check.
