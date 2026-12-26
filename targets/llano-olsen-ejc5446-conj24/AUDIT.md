# Independent Blind Pro Audit — `llano-olsen-ejc5446-conj24`

- **Auditor:** `audit-5` (blind Pro audit, `auto`)
- **Pass 1 Timestamp (UTC):** `2026-12-25T23:04:40Z` (`NEEDS_FIX`)
- **Pass 2 Timestamp (UTC):** `2026-12-26T00:05:38Z` (`PASS`)
- **Final Verdict:** **`PASS`**

---

## Summary

Pass 2 confirms that both issues flagged in Pass 1 have been fixed cleanly in `PROOF.md` (lines 74 and 161), with `TARGET.md` and `verify.py` untouched and all hygiene, AST, primary-source, and independent clean-room verification checks passing with exit `0` and `0` `__pycache__`. The proof of Conjecture 24 of Llano and Olsen (*Electron. J. Combin.* **24**(4) (2017), `#P4.5`) — establishing $B(s) \le 2b(s - 1) - 1$ for every $s \ge 3$ for circulant tournaments under both $\vec{\omega}_3$ and $\vec{\omega}$ — is complete, self-contained (modulo the five explicitly cited published results (F1)–(F5) in Llano–Olsen 2017), and mathematically airtight.

---

## Pass 2 Delta Verification (`PASS`)

1. **`PROOF.md`, Lemma 2, line 74 (Pass 1 blocking defect — FIXED):**
   - The erroneous color-collapsing clause (which had collapsed $\{1, \dots, \vec{\omega}_3(T_{k,a}) - 1\}$ to a single color $1$) has been deleted.
   - Line 74 now reads cleanly and directly on the uncollapsed surjective optimal coloring $\phi : \mathbb{Z}_n \to \{0, 1, \dots, \vec{\omega}_3(T_{k,a}) - 1\}$ with $\vec{\omega}_3(T_{k,a}) \ge 3$ and singleton class $\{0\}$: *"By (F2) and vertex-transitivity, we may assume $\phi(0) = 0$ and $\{0\}$ is a singleton color class. Observe that *every* pair $(u, v)$ with $u \in J_{k,a}$, $v \in -J_{k,a}$, and $v - u \in J_{k,a} \pmod n$ must satisfy $\phi(u) = \phi(v)$."*
2. **`PROOF.md`, Remark 1, line 161 (Pass 1 minor polish — FIXED):**
   - Replaced `=` with `\subseteq`: `$\{\overrightarrow{C}_3[\alpha] : \alpha \in \mathcal{F}_{15,6}\} \subseteq \mathcal{F}_{23,7}$` and `$\{\overrightarrow{C}_3[\alpha] : \alpha \in \mathcal{F}_{16,6}\} \subseteq \mathcal{F}_{24,7}$`, matching the definition of $\mathcal{F}_{r,s}$ on line 19.
3. **Regression & hygiene re-checks (`2026-12-26T00:05:38Z`):**
   - `.venv/bin/python -B -W error -u targets/llano-olsen-ejc5446-conj24/verify.py`: exit `0` (`ALL_CHECKS_PASSED`).
   - `.venv/bin/python -B -W error -u /tmp/audit_llano.py`: exit `0` (`EXT_AST_OK`, `HYGIENE_OK`, `INDEP_TKA_OK`, `INDEP_LEMMA1_QR7_WRAPAROUND_OK`, `INDEP_THEOREM_INDUCTION_OK`).
   - `tools/gen_index.parse_target_md`: parsed cleanly (`status: candidate`, `owner: scout-4`, `identifiers: ['doi:10.37236/5446']`, `contested: False`).
   - Balanced `$` / `$$`, zero `## Literature Check`, zero `notes/` links, zero internal telemetry / raw-TeX leaks, no `CONTESTED.md`, `0` `__pycache__` / `.pyc`.

---

## 1. Primary-Source & Metadata Verification (`PASS`)

Verified directly against the compiled *The Electronic Journal of Combinatorics* Version of Record PDF (`v24i4p5`, 15 pp., SHA-256 `40699eca35361cebb9e57be37e9db17c1da8b057b5696712eefac30b2e1cd6fd`), the OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v24i4p5`), and Crossref (`doi:10.37236/5446`):

- **Citation & dates:** Bernardo Llano and Mika Olsen, *"Disproof of a Conjecture of Neumann-Lara"*, *Electron. J. Combin.* **24**(4) (2017), `#P4.5`, 15 pp. Submitted Jul 25, 2015; Accepted Sep 21, 2017; Published Oct 6, 2017. Exact match.
- **OA & superseding status:** Diamond OA under E-JC's pre-2018 publication release agreement. Supersedes the 2008 *ENDM* extended abstract (`doi:10.1016/j.endm.2008.01.036`, no proofs, cited as [9] on p. 3); no paywalled journal extension found.
- **Exact statement, definitions, and cited preliminaries (F1)–(F5):**
  - Verbatim quotes of $B(s)$ (p. 12) and **Conjecture 24** ($B(s) \le 2b(s - 1) - 1$ for every $s \ge 3$, p. 14) match the compiled PDF word-for-word.
  - Definitions of $\operatorname{dc}$, $\vec{\omega}_3$, $\vec{\omega}$, tightness, $\vec{\omega}_3$-keenness, $\beta(D)$, $H_1(D)$, $\Lambda_{n,t}$, $T[U]$, $\overrightarrow{C}_{2m+1}(J)$, $D_n$, and $b(s) = D_{s-1}$ match pp. 2–6 verbatim.
  - All five cited facts (F1)–(F5) match Llano–Olsen (2017) directly: Proposition 4 (p. 4), Lemma 7 (p. 4), Proposition 12 (p. 7), Lemma 8 / Theorem 9 / Corollary 10 (pp. 5–6; `PROOF.md`'s parameterization $n = r - 1 \ge 2$ for $r \ge 3$ matches Lemma 8 / Theorem 9 accurately and cleanly avoids the minor index slip `r >= 3` for $\mathcal{F}_{r+1,2}$ in the paper's Corollary 10 proof), and Theorem 2 (p. 2).
  - `TARGET.md` transparently notes that the p. 12 definition omits "least" while the p. 14 table lists "exact values of $B(s)$"; proving $\mathcal{F}_{R,s}$ is infinite for all $R \ge 2b(s-1)-1$ establishes Conjecture 24 under both readings.
- **Front matter & hygiene:** `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly (`status: candidate`, `owner: scout-4`, `identifiers: ['doi:10.37236/5446']`, `contested: False`). Zero `## Literature Check`, zero `notes/` links, zero internal telemetry or raw-TeX leaks, balanced `$` / `$$`, no `CONTESTED.md`, accurate `## Scope and Non-Claims`.

---

## 2. Adversarial Mathematical Audit (`PASS`)

- **Lemma 1 (exact $\operatorname{dc}(T[U]) = \lceil rn / t \rceil$):** Lower bound via double-counting $(v, c)$ and upper bound via cyclic shifts $j_c = \lfloor cn/K \rfloor$ with $L = K(v-t+1)/n, R = K(v+1)/n$ (including wrap-around $q_i = -1$ when $v < t - 1$, where $v - q_i n = j_{c_i} + d$ still gives $v \equiv j_{c_i} + d \pmod n$ and distinct $c_i$ because $r < K$) are completely rigorous.
- **Lemma 2 (tightness $\vec{\omega}_3(T_{k,a}) = 2$ for $k \ge 2$, $0 \le a \le \lfloor k/2 \rfloor$):** Using (F2) ($\vec{\omega}_3$-keenness) and vertex-transitivity on an optimal surjective coloring $\phi$ onto $\ge 3$ colors with singleton class $\{0\}$, every linked pair $u \sim v$ satisfies $\phi(u) = \phi(v)$, and both $a = 0$ and Steps 1–5 for $1 \le a \le \lfloor k/2 \rfloor$ force all of $\mathbb{Z}_n \setminus \{0\} = A \cup C \cup B \cup D$ to be monochromatic, contradicting surjectivity onto $\ge 3$ colors. Completely rigorous after Pass 2 fix on line 74.
- **Lemma 3 ($\beta(T_{k,a}) = k + 1$ and $\Lambda_{n,k+1} \subseteq H_1(T_{k,a})$):** Lower bound via $\alpha_0 = \{0, \dots, k\}$, and upper bound via fixing source $0$, splitting $U' \subseteq A \cup B$ into $U' \cap B = \emptyset$, Subcase 1 ($U' \cap I_1 \neq \emptyset$, bound $2a \le k$), and Subcase 2 ($U' \cap I_1 = \emptyset$, excluding $I_1 \cup I_2 \subseteq A$ for $v_{\max} \ge v_{\min}$ and bounding by $k - a + 1 \le k$) are completely airtight.
- **Section 4 (Theorem / Conjecture 24):** Inductive existence of infinitely many pairwise distinct orders in $\mathcal{F}_{b(s),s}$, general composition identity $\operatorname{dc}(T_{2q-1,a}[\alpha]) = 2q + a$ for $q \ge 2, 0 \le a \le q - 1$, Base case $s = 3$, and Inductive step $s \ge 4$ (Case 1: $R = 2r - 1$ via $T_{r-1,0}$; Case 2: $2r \le R \le 3r - 1$ via $T_{2r-1, R-2r}$; Case 3: $R \ge 3r$ via $6q - 6(2b(s-2)-1) \ge r + 3 > 0$, $q \ge 4$) are completely airtight. Transfer to $\widetilde{\mathcal{F}}_{R,s}$ follows directly from (F5).
- **Remarks 1–2:** Remark 1 (after Pass 2 fix on line 161) accurately reconciles $B(7) \le 2b(6) - 1 = 23$ against the p. 14 table entry $B(7) = 25$; Remark 2 accurately relates $T_{k,1} = W_1$ and notes the Lemma 17 typo at $m = 2$ ($\overrightarrow{C}_5\langle 1 \rangle \cong \overrightarrow{C}_5\langle\emptyset\rangle$ via $x \mapsto 2x \bmod 5$, giving $\beta = 3 \neq 1$).

---

## 3. Code & Independent Verification (`PASS`)

- **Author verifier:** `.venv/bin/python -B -W error -u targets/llano-olsen-ejc5446-conj24/verify.py` exited `0` (`ALL_CHECKS_PASSED`), leaving `0` `__pycache__` / `.pyc` artifacts.
- **External AST audit:** Verified zero `float`/`complex`/`Decimal`/`Fraction`/`ast.Div`/`ast.FloorDiv`/`ast.Pow`/`pow`/`eval`/`exec`/`compile`/`__import__` and zero banned math modules (`imports=['ast', 'sys']`). Uses exact-integer `divmod` at lines `77, 82, 87, 101`.
- **Independent zero-shared-code check (`/tmp/audit_llano.py`):** Exited `0`:
  - `INDEP_TKA_OK`: independently verified exact $\beta(T_{k,a}) = k + 1$ and $\Lambda_{n,k+1} \subseteq H_1(T_{k,a})$ across 20 pairs $(k, a)$ up to $n = 19$ (exact branch-and-bound max acyclic set), and unrestricted exhaustive tightness $\vec{\omega}_3(T_{k,a}) = 2$ (without invoking $\vec{\omega}_3$-keenness) across 10 pairs up to $n = 13$.
  - `INDEP_LEMMA1_QR7_WRAPAROUND_OK`: independently constructed explicit Lemma 1 cyclic-shift colorings of $T_{k,a}[QR_7]$ (with $r = \operatorname{dc}(QR_7) = 3$) across 5 composed tournaments up to 91 vertices, verifying wrap-around $q_i = -1$ at $v < t - 1$ and verifying zero directed cycles in every color class by Kahn topological sort.
  - `INDEP_THEOREM_INDUCTION_OK`: verified the induction step inequalities, exact integer $\operatorname{dc}$ formulas, and strictly distinct orders across $s = 3 \dots 25$.
