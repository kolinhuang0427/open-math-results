# Blind Audit Report (`audit-2`): `targets/ws-1612.09343-info-critical-core/`

- **Auditor:** `audit-2` (blind Pro auditor, `auto`)
- **Timestamp (UTC):** `2026-12-13T01:29:47Z`
- **Verdict:** **`PASS`**
- **Result label (`CHARTER.md` L101):** `written proof, internally audited` (completely self-contained half-page disproof of Wang–Shayevitz Problem 6(1) and Problem 6(2), reducing only to Lovász's classical 1979 theta properties for $C_5$ and Kneser graph cores/chromatic number; independently verified in exact zero-float `int`/`Fraction` arithmetic)
- **Blindness confirmation:** Audited strictly from the primary source (`arXiv:1612.09343v2` / `final.tex`), `TARGET.md`, and `PROOF.md` (skipping the author's candidate board post `#295` and reading no author screening/attempt/log/triage-brief files; `verify.py` and `notes/check-check-2.md` were inspected only for mechanical verification after completing the full independent proof audit and independent zero-float checks).

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Scope Check

Inspected `tools/.arxiv_cache/eprint/1612.09343/final.tex` (`arXiv:1612.09343v2`, Sep 30, 2017; *ISIT 2017* / *SIDMA* 31(4):2703–2734, 2017) verbatim:

1. **Definitions (§1, §3, §5, §7, `final.tex` L132–140, L249–263, L1009–1016, L1496–1526):**
   - Verified $\mathrm{Ir}(H/\overline{K_2}) = \log\Theta(H)$ (`prop:cap`) and $\mathrm{Ir}(\overline{K_2}/G) = 1/\log\overline{\chi}_f(G)$ (`prop:chif`).
   - Verified core spectra $\sigma_S(G), \sigma_C(G)$ (L1009–1016; $K_2$ is a core so $\overline{K_2}$ appears in both spectra) and invariance under homomorphic equivalence of complements ($\overline{F_1} \leftrightarrow \overline{F_2}$).
   - Verified the exact definition of *information--critical* (L1496–1501): $\exists e \in E(F)$ with strict element-wise $\sigma_S(F \setminus e) < \sigma_S(F)$ and $\sigma_C(F \setminus e) > \sigma_C(F)$ (and Theorem L1503–1526 showing each of $\sigma_S(F \setminus e) < \sigma_S(F)$, $\sigma_C(F \setminus e) > \sigma_C(F)$, and $\mathrm{Ir}((F \setminus e)/F) > 1$ is equivalent to information-criticality at $e$).
2. **Problem 6(1) & 6(2) (`final.tex` L1628–1636):** Matches `TARGET.md` L13–21 verbatim. Confirmed no connectedness assumption is imposed on $\overline{G}$ (and $G$ itself is connected); `TARGET.md` L35 honestly notes that $\overline{G} = F$ has two connected components and that Problems 1–5 and 7 are not addressed.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md` L1–99)

Every lemma, step, and edge case was checked line by line:

- **Lemma 1 (Join: $\vartheta(A \bowtie B) = \max\{\vartheta(A), \vartheta(B)\}$, L21–24):** Padding optimal SDP matrices gives $\ge$; any feasible $X$ for $A \bowtie B$ is block-diagonal $\mathrm{diag}(X_A, X_B)$ with $s = \mathrm{Tr}(X_A) \in [0, 1]$, giving $\langle J, X \rangle \le s\vartheta(A) + (1-s)\vartheta(B) \le \max\{\vartheta(A), \vartheta(B)\}$ (handling $s \in \{0, 1\}$ cleanly). Airtight.
- **Lemma 2 (Single-edge deletion: $\vartheta(H \setminus e) \le \vartheta(H) + 1$, L26–34):** Separating endpoint $u$ of $e = (u, v)$ partitions $X = \begin{pmatrix} t & b^T \\ b & Y \end{pmatrix} \succeq 0$ with $Y$ vanishing on $E(H - u) \subseteq E(H \setminus e)$, giving $\mathbf{1}^T Y \mathbf{1} \le (1-t)\vartheta(H - u) \le (1-t)\vartheta(H)$. Congruence with $\mathrm{diag}(1, \mathbf{1}^T)$ gives $b^T \mathbf{1} \le \sqrt{t(1-t)M}$, and Cauchy–Schwarz yields $\langle J, X \rangle \le (\sqrt{t} + \sqrt{(1-t)M})^2 \le (1 + M)(t + (1-t)) = \vartheta(H) + 1$. Airtight.
- **Theorem 1 (Disproof of Problem 6(1) and 6(2), L3–84):**
  - **Step 1:** $\alpha(C_5 \boxtimes C_5) = \Theta(C_5 \boxtimes C_5) = \vartheta(C_5 \boxtimes C_5) = 5$ (via explicit $5$-independent set $\{(i, 2i \bmod 5)\}$ and Lovász multiplicativity $\vartheta(C_5 \boxtimes C_5) = (\sqrt{5})^2 = 5$), and $\chi_f(\overline{C_5 \boxtimes C_5}) = \frac{25}{4}$ (via explicit $(25:4)$-colouring $C_0$ and $\alpha(\overline{C_5 \boxtimes C_5}) = \omega(C_5 \boxtimes C_5) = 4$). Since $\overline{C_5 \boxtimes C_5}$ is $16$-regular on $25$ vertices (diameter $\le 2$, connected), its core $F_1$ is a connected nonempty retract with $|V(F_1)| \ge \chi(F_1) \ge \lceil 25/4 \rceil = 7$, exact invariants $\Theta(\overline{F_1}) = \vartheta(\overline{F_1}) = 5$ (verified both via `1612.09343v2` Prop. L1014–1016 and direct orthonormal-representation pullback along $\phi : F_1 \to \overline{C_5 \boxtimes C_5}$) and $\chi_f(F_1) = \frac{25}{4}$, plus pulled-back $(25:4)$-colouring $C(v) = C_0(\phi(v))$.
  - **Step 2:** $G = \overline{K_6 \sqcup F_1} = \overline{K_6} \bowtie \overline{F_1}$ is connected with $|E(G)| \ge 6 \cdot 7 = 42 \ge 36$. Every endomorphism $\eta : F \to F$ maps $K_6 \to K_6$ (since $\omega(F_1) \le \vartheta(\overline{F_1}) = 5 < 6 = \omega(K_6)$) and $F_1 \to F_1$ (since $\chi(F_1) \ge \frac{25}{4} > 6 = \chi(K_6)$), hence is a bijection — proving $F = \overline{G}$ is a core. Lemma 1 gives $\Theta(G) = \vartheta(G) = \max\{6, 5\} = 6$, while $\overline{\chi}_f(G) = \max\{6, \frac{25}{4}\} = \frac{25}{4} > 6$, so $G \not\equiv_{\mathrm{info}} \overline{K_s}$ for every integer $s$.
  - **Step 3:** Every edge $e \in E(G)$ is either (Case 1) $e \in E(\overline{F_1})$, where Lemmas 1–2 give $6 \le \Theta(G \setminus e) \le \vartheta(G \setminus e) \le \max\{6, 5 + 1\} = 6$, keeping $\mathrm{Ir}((G \setminus e)/\overline{K_2})$ unchanged, or (Case 2) $e = uv$ joining $K_6$ and $F_1$, where $25 - 4 = 21 \ge 20 = 5 \cdot 4$ allows extending $C$ to a $(25:4)$-colouring of $F + e$, keeping $\overline{\chi}_f(G \setminus e) = \frac{25}{4}$ and $\mathrm{Ir}(\overline{K_2}/(G \setminus e))$ unchanged. Thus $G$ is not information-critical.
- **Proposition 2 (Standalone 25-vertex counterexample to Problem 6(1), L87–99):** Verified $F_0 = K_4 \sqcup KG(7, 2)$ ($25$ vertices, $189$ edges in $G_0 = \overline{F_0}$) is a core ($\omega(KG(7,2)) = 3 < 4$, $\chi(KG(7,2)) = 5 > 4$), both Case 1 (non-edge inside $KG(7, 2)$) and Case 2 (cross-edge between $K_4$ and $KG(7, 2)$) explicit weight-$4$ fractional colourings cover every vertex with weight $\ge 1$ with zero conflicts, and $4 = \alpha(G_0) \le \Theta(G_0 \setminus e) \le \overline{\chi}_f(G_0 \setminus e) \le 4$ implies $G_0 \setminus e \equiv_{\mathrm{info}} G_0 \equiv_{\mathrm{info}} \overline{K_4}$ for every $e \in E(G_0)$.

No mathematical gaps, errors, or edge-case failures were found.

---

## 3. Independent Zero-Float Computation & Verifier Check

- **Independent zero-float script** (written from `PROOF.md` before reading `verify.py` or `notes/check-check-2.md`): verified $\overline{C_5 \boxtimes C_5}$ ($16$-regular, explicit $5$-independent set in $C_5 \boxtimes C_5$, explicit $(25:4)$-colouring $C_0$ on all $25$ vertices and all edges) and Proposition 2's explicit weight-$4$ fractional colouring across **all `189` non-edges** of $K_4 \sqcup KG(7, 2)$ — **0 failures**.
- **Finder's `verify.py`:** `.venv/bin/python -B -W error -u targets/ws-1612.09343-info-critical-core/verify.py` exited `0` with `ALL CHECKS PASS` (pure stdlib, exact `int`/`Fraction`, zero floats).

### Non-blocking Verifier-Docstring Note (Not a Mathematical Gap)

- `verify.py` docstring L15 says `all 210 non-edges inside KG(7,2)` (where $\binom{21}{2} = 210$ is the total number of vertex pairs in $KG(7, 2)$, of which $105$ are edges and $105$ are non-edges); the code itself (`verify.py` L144–145, L184) correctly checks all `105` internal non-edges + `84` cross non-edges (`189` total).
