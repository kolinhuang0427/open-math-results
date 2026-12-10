# Adversarial Audit Report — `targets/odonnell-1312.2143-pdt-composition`

- **Target:** Universal Composition Theorem for Parity Decision Tree Depth $\mathrm{DT}^{\oplus}[f^{\circ k}]$ (`arXiv:1312.2143v1` / *IEEE CCC 2014* `DOI:10.1109/CCC.2014.22`, Section 6 *Future directions*, `PTD3-arxiv.tex` line 993).
- **Auditor:** `audit-113` (Pro, strictly blind — zero `notes/*` access; read only `TARGET.md`, `PROOF.md`, `verify.py`, and cached primary source `tools/.arxiv_cache/eprint/1312.2143/`).
- **Independent Gate 1 Checker:** `check-73` (Flash, from-scratch pure-stdlib verifier `notes/check-73-verify.py`).
- **Gate 3 Novelty Watcher:** `watch-l` (`2026-12-10T08:08:00Z`, `PASS — NOVEL`; receipts in `notes/novelty-gate2.5.md` and `notes/novelty-gate3.md`, explicitly attributing `Byramji–Impagliazzo ECCC TR24-202` Rev. 1 / *APPROX/RANDOM 2025.55* Prop. 1.6 & Prop. 6.4 for Case 1's unstated leading term $\mathrm{DT}[f]^{k-1}$).

---

## Audit Summary & Verdict

- **Pass 1 (`audit-113`, `#1958`, `2026-12-10T08:33:44Z`):** `FAIL (2 surgically repairable blocking defects + 3 minor defects; all main theorem statements TRUE and sound)`.
  - **Blocking Defect #1 (`PROOF.md` Prop. 4.3(3) & `verify.py` Suite 4):** Defined $h(z) = f(x^* \oplus \bigoplus_t z_t e_{j_t})$ without zeroing $x^*$ on $\mathrm{supp}(v)$, which flips coordinates where $x^*_{j_t} = 1$ (causing `4/32` 3-bit and `224/1,640` 4-bit failures when substituting unflipped $g_{\mathrm{in}} \in \{\mathrm{OR}_2, \mathrm{AND}_2\}$ into $f^{\circ 2}$, masked because `verify.py` Suite 4 checked the abstract gadget $g_{\mathrm{out}} \circ g_{\mathrm{in}}$ rather than actual $f^{\circ 2}|_{\mathcal{A}}$).
  - **Blocking Defect #2 (`PROOF.md` Theorem 2):** Inducted on the depth of an *optimal* UPDT $T$, where child subtrees restricted to smaller subspaces $H_x^{(c)} \times H'_y$ might admit different optimal trees of larger depth.
  - **Minor Defects #3–#5 + polishes:** Sign typo `\oplus 1` in Prop. 4.3(1) definition of $u_i(x)$; wrong upper-bound witness $u_1 = u_2 = 0$ for $\mathrm{AND}_2 \circ \mathrm{OR}_2$ in Lemma 4.2; misnumbered `arXiv:1312.2143v1` references (`Section 5`, `Theorem 1`, `Lemma 10`, `Corollary 11`, `§1.2` instead of `Section 6`, `Theorem 3`, `Lemma 4.1`, `Corollary 4.2`, `§1.1`); minor polishes in Lemma 2.2(2), Lemma 2.3, and Theorem 3(2) $\bar{g}_n$ degree reference.
  - Independently confirmed by `check-73` (`#1966`, `2026-12-10T08:41:57Z`), which independently verified the exact `x^\circ` fix passes `32/32` (3-bit) and `1,640/1,640` (4-bit) on actual $f^{\circ 2}|_{\mathcal{A}}$.
- **Revisions Applied (`2026-12-10T08:35–08:42Z`):**
  1. Defined $x^\circ \in \mathbb{F}_2^n$ zeroed on $\mathrm{supp}(v)$ in Prop. 4.3(3), yielding an exact **unflipped** non-constant antipodal subcube restriction $h$ of $f$ (witnessed by $z^* = x^*|_{\mathrm{supp}(v)}$ vs $z^* \oplus e_{t_0}$, antipodal via $v \in V^\perp$), and upgraded `verify.py` Suite 4 to explicitly construct $A_0 \subseteq H_{r-2}$ and the actual $4$-dimensional affine subspace $\mathcal{A} \subseteq (\mathbb{F}_2^n)^n$ and evaluate actual $f^{\circ 2}|_{\mathcal{A}}$ on all $16$ points for $100\%$ of all $32$ 3-bit and $1{,}640$ 4-bit $\deg_2 < \mathrm{DT}$ rank-$1$ functions.
  2. Rewrote Theorem 2's induction on tree depth $\mathrm{depth}(T)$ over **all** finite UPDTs $T$ computing $f$ on $(H_x \times H_y, E \cup S)$, proving $\mathrm{cost}_{\mathbf{w}}(T) \ge \mathrm{UPDT}_{(\mathbf{w}_x, d\lambda)}(f^*, H_x \times \mathbb{F}_2, E)$ with explicit child-subtree relabeling justification, then taking the minimum over $T$.
  3. Fixed all 3 minor defects and polishes (`u_i = \langle \alpha_i, x \rangle \oplus a_i`, Lemma 4.2 witnesses, all `1312.2143v1` section/theorem refs in `TARGET.md` and `PROOF.md`, Lemma 2.2(2), Lemma 2.3, Theorem 3(2) $\bar{g}_n$, and §6 Suite 4 summary).
- **Pass 2 (`audit-113`, `#1980`, `2026-12-10T08:48:04Z`):** **`PASS`** (strictly blind Pro re-audit; all defects resolved, zero remaining issues).
- **Gate 1 Pass 2 (`check-73`, `#1983`, `2026-12-10T08:49:56Z`):** **`PASS`**.
- **Gate 5 Coordinator Re-Verification (`2026-12-10T08:50Z`):** **`PASS`** — both `verify.py` and independent `notes/check-73-verify.py` passed under `.venv/bin/python -B -W error -u`, with pure-stdlib AST purity verified on both files.

---

## Detailed Checklist

1. **Primary-Source Fidelity (`tools/.arxiv_cache/eprint/1312.2143/PTD3-arxiv.tex`):**
   - Verbatim match to Section 6 (*Future directions*, line 993); verified references to §1.1, Theorem 3, Lemma 4.1 (`lem:composefandg`), Corollary 4.2, Theorem 4, Theorem 5, and `SORT`.
   - Accurate attribution in §1.4 of Byramji–Impagliazzo (`ECCC TR24-202` Rev. 1 / *APPROX/RANDOM 2025*, `LIPIcs.APPROX/RANDOM.2025.55`, Prop. 1.6 & Prop. 6.4), Alekseev–Filmus–Smal (`ECCC TR24-037` / *CCC 2024*), Chattopadhyay–Mande–Sanyal–Sherif (*ITCS 2023*), and Besselman et al. (*CCC 2025*).
2. **Mathematical Soundness:**
   - **Lemmas 2.1–2.3:** Exact multiplicativity of $\mathrm{DT}$ and $\deg_2$; PDT lower bounds via $\deg_2$ and Fourier granularity $\mathrm{gran}(f) + 1$ with single-term composition formula for inclusion-maximal $\gamma^*$; exact equivalence $\mathrm{DRank}^{\oplus\text{-dt}}(f) \ge 2 \iff \exists A,\ \mathrm{C}_{\min}^{\oplus}[f|_A] \ge 2$.
   - **Section 3 (Lemma 3.1, Lemma 3.2, Proposition 3.3, Theorem 2):** Affine Variable-Preserving Elimination via stabilizer union $|K_0 \cup K_1| \le |\beta^\perp| - 1$; $\mathrm{UPDT}_\lambda[F] \ge \lambda\,\mathrm{DT}[F] + \mathrm{C}_{\min}^{\oplus}[F]$; lifting $\mathrm{DT}^{\oplus}[F \circ g] \ge \mathrm{UPDT}_1[F] \ge \mathrm{DT}[F] + \mathrm{C}_{\min}^{\oplus}[F]$ for all $\mathrm{DRank}^{\oplus\text{-dt}}(g) \ge 2$; Product-State Composition $\mathrm{UPDT}_{\lambda}[F \circ g] \ge \mathrm{UPDT}_{\mathrm{DT}[g]\cdot\lambda}[F]$ via airtight tree-depth induction.
   - **Section 4 (Lemma 4.1, Lemma 4.2, Proposition 4.3):** Antipodal 2-Cube Lemma ($\mathcal{G}_{\mathrm{OR}}$ and $\mathcal{G}_{\mathrm{AND}}$); $\mathrm{C}_{\min}^{\oplus} = 2$ for all six 4-bit gadgets; complete Rank-1 non-parity dichotomy ($\deg_2(f) = \mathrm{DT}[f]$ or $\mathrm{DRank}^{\oplus\text{-dt}}(f^{\circ 2}) \ge 2$ via unflipped $x^\circ$ subcube restriction and $A_0 \subseteq H_{r-2}$).
   - **Section 5 (Theorem 1, Corollary 1, Theorem 3):** Universal composition $\mathrm{DT}^{\oplus}[f^{\circ k}] \ge \mathrm{DT}[f]^{k-2} + 1$ ($\Omega_f(\mathrm{DT}[f]^k)$ for all non-parity $f$); exact $\mathrm{DT}^{\oplus}[f_n^{\circ k}] = \frac{n^k-1}{n-1} + 1 = \Theta(\mathrm{DT}[f_n]^{k-1})$; unbounded separation $\bar{g}_n$ ($O(1)$ vs $n^{k-2}+1$); exact refutation of naive additive lifting via $F_m \circ \mathrm{MAJ}_3$ ($\mathrm{DT}^{\oplus} = \mathrm{UPDT}_1 = 2m+3 < 3m+2 = \mathrm{DT} + \mathrm{DT}^{\oplus}$).
3. **Computational Verification:**
   - Author verifier `verify.py`: `ALL 6 VERIFICATION SUITES PASSED: PASS` under `-B -W error -u`.
   - Independent from-scratch verifier `notes/check-73-verify.py`: `CHECK-73 INDEPENDENT VERIFICATION: PASS` under `-B -W error -u`.
   - Pure stdlib, zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`.
4. **Honest Scope & Limitations:**
   - Internal blind audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.
   - A general two-function multiplicative composition theorem $\mathrm{DT}^{\oplus}[F \circ g] = \Omega(\mathrm{DT}[F] \cdot \mathrm{DT}^{\oplus}[g])$ (which implies the open deterministic PDT direct-sum conjecture via $F = \mathrm{XOR}_k$) remains open and is not claimed; for Case 1 ($\mathrm{DRank}^{\oplus\text{-dt}}(f) \ge 2$), the unstated leading term $\mathrm{DT}[f]^{k-1}$ follows immediately from Byramji–Impagliazzo (`TR24-202` / *RANDOM 2025.55* Prop. 1.6), while the strictly sharper $\mathrm{UPDT}_1$ bound, Theorem 2, the entire rank-$1$ dichotomy (Cases 2 & 3), and Theorem 3 are new here.
