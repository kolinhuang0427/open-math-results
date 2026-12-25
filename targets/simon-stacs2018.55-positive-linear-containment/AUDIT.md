# Blind Adversarial Audit: `simon-stacs2018.55-positive-linear-containment`

- **Auditor:** `audit-2` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `LIPIcs.STACS.2018.55` VoR PDF)
- **Target:** `targets/simon-stacs2018.55-positive-linear-containment/`
- **Primary Source Checked:** Hans U. Simon, *On the Containment Problem for Linear Sets*, *STACS 2018*, *LIPIcs* **96**:55:1–55:12 (2018), `doi:10.4230/LIPIcs.STACS.2018.55` (12 pp., CC-BY)
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Statement & Definitions Verification

Verified verbatim against all 12 pages of `LIPIcs.STACS.2018.55`:
- **Section 5 ("Open Problems", p. 55:11):** Exact verbatim match with `TARGET.md`:
  > *"In the proof of our hardness results, we made essential use of the fact that $\langle P \rangle$ contains all linear combinations of the periods in $P$ with coefficient vectors from $\mathbb{N}_0^{|P|}$. We would be interested to know whether the computational complexity of the containment problem is still the same when we deal with coefficient vectors from $\mathbb{N}^{|P|}$ (thereby ruling out 0-coefficients)."*
- **Definitions & Baseline Theorems Verified:**
  - Definition 8 (p. 55:3): $L(c, P) = c + \langle P \rangle$ for $c \in \mathbb{N}_0^m$ and finite set $P \subset \mathbb{N}_0^m$.
  - Theorem 9 (p. 55:4, proved §4 pp. 55:9–11): containment for simple unary $(+, \cup)$-expressions is log-complete in $\Pi_2^p$.
  - Theorem 10 (pp. 55:5–6): multi-dim unary linear-set containment is log-hard in $\Pi_2^p$ under promise (1) (and note `PROOF.md:20` accurately catches the minor VoR typo printing $e_i^s$ instead of $e_s^s$ in $p'_{sj}$ on p. 55:5).
  - Lemma 11 (p. 55:7, Glover–Woolsey [3]) with choice (6) $t_1 = 1 + \max\{b_1, b_2\}$, $t_2 = 1 + t_1$, Lemma 12 (pp. 55:7–8, logspace aggregation), Theorem 13 (p. 55:8, 1-D binary $\Pi_2^p$-hardness), and Theorem 14 (pp. 55:8–9, 1-D unary in $\mathsf{P}$).
  - Scope disclosure (`TARGET.md:29`): accurately notes that the distinct homogeneous variant $\langle P \rangle^+ \subseteq \langle Q \rangle^+$ ($c = d = 0$) is not part of *STACS 2018*'s definition and is not claimed.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md`)

1. **Lemma 1 (Exact Shift Identity, `PROOF.md:25–34`):** $L^+(c, P) = L(c + s_P, P)$ via bijection $(b_p) \mapsto (b_p + 1)$, handling $P = \emptyset$ ($s_\emptyset = 0^m$) and $0^m \in P$ explicitly. **Airtight.**
2. **Lemma 2 (Logspace Iterated Addition, Subtraction & Deduplication, `PROOF.md:36–50`):**
   - Binary sum of $k \ge 1$ $b$-bit numbers: $0 \le S < 2^{b + \lceil \log_2 k \rceil}$; inductive carry bound $0 \le c_j \le k - 1$ checked ($c_j \le k - 1 \implies t_j \le 2k - 1 \implies \lfloor t_j / 2 \rfloor \le k - 1$); includes $k = 0, 1$ and MSB-to-LSB recomputation remark.
   - Binary subtraction ($x \ge y$, 1-bit borrow), unary sum, and deduplicated sum (skipping $i$ if $\exists i' < i$ with $y_{i'} = y_i$): all genuinely in $\mathsf{FL}$. **Airtight.**
3. **Theorem 1 & Corollary 1 (General $L^+(c, P) \subseteq L^+(d, Q)$, `PROOF.md:52–79`):**
   - Bidirectional $\mathsf{FL}$ reductions $L^+(c, P) \subseteq L^+(d, Q) \iff L(c + s_P, P) \subseteq L(d + s_Q, Q)$ and $L(c, P) \subseteq L(d, Q) \iff L^+(c + s_Q, P) \subseteq L^+(d + s_P, Q)$ require no subtraction, preserve dimension $m$ and unary/binary encoding (unary output stays linear in input size), and preserve $\Pi_2^p$-completeness across multi-dim unary/binary and 1-D binary.
   - Corollary 1(4) (1-D unary in $\mathsf{P}$) strips $0$ from $P, Q$, shifts via Theorem 1(1), and exhausts all 4 empty/nonempty cases cleanly before invoking *STACS 2018* Theorem 14. **Airtight.**
4. **Theorem 2(1) (Single-Constant $d = 0^m$, Multi-Dim Unary, `PROOF.md:83–108`):**
   - Refines Simon's Theorem 10 by setting $n = 2s + 1 \ge 3$ ($> s$, preserving Claims 1–2 and Promise (1) even when $B_{i1} = B_{i2}$ causes deduplication in $P$: for every $a \in \mathbb{N}_0^{|P|} \setminus K_s$, some control-1 coordinate $\neq 3$, so $x$ is inessential and lies in $\langle Q \rangle$).
   - Strict coordinatewise $s_Q > s_P$ checked across all 4 sections even after deduplication: base ($\ge n = 2s + 1 > 2s \ge s_P$), control-1 ($\ge 2 + 3 = 5 > 2 \ge s_P$), control-2 ($\ge s \ge 1 > 0$), control-3 ($\ge n \ge 3 > 0$).
   - Shift $c' = c + s_Q - s_P \in \mathbb{N}^d$ has coordinates $O(s^2)$ computable in $\mathsf{FL}$ in unary (binary intermediate value in $O(\log(m + s))$ workspace, emitted as tally marks), giving $L^+(c', P) \subseteq \langle Q \rangle^+ \iff c + \langle P \rangle \subseteq \langle Q \rangle \iff L(E) \subseteq L(E')$. **Airtight.**
5. **Theorem 2(2) (Single-Constant $d = 0$, 1-D Binary, `PROOF.md:109–152`):**
   - Applies Glover–Woolsey Lemma 11/12 aggregation with $u = 1$ ($b = c + s \cdot 1^d$, $1 \le b_j \le s + 2$); every row of $((uJ - A)\; \widetilde{A}')$ has a positive entry (since $s_Q[j] \ge 1$ for all $j$), and choice (6) ($t_1 = 1 + \max(b_1, b_2)$, $t_2 = 1 + t_1$) satisfies all 3 hypotheses of Lemma 11 independently of $\widetilde{A}'$, eliminating any circularity between $t_1^*, \dots, t_d^*$ and the padding vectors $w_k$.
   - Explicit upper bound checked: $B_0 = s + 2 \ge 3$, $B_\ell = 4 B_{\ell-1}^2$ bounds both paired merges $(2B_{\ell-1}+3)B_{\ell-1} \le 3B_{\ell-1}^2 < B_\ell$ and unpaired equations, giving $4 B_L = (4 B_0)^{2^L}$ and $1 \le t_j^* \le B_L < (4(s + 2))^{2d}$ (since $2^L < 2d$).
   - Appending $w_k = (2^k n e_1^m, 0^s, 0^s, 0^m)$ ($k = 0, \dots, K := d + (2d + 2)\lceil \log_2(4(s + 2)) \rceil$) preserves Claims 1–2 (since $2^k n \ge n > s$), adds $K + 1$ strictly increasing distinct images $2^k n t_1^* \in U'$ with $s_{U'} \ge (2^{K+1} - 1) n t_1^* > 2^K$, while $s_U \le 2s d B_L < 2^d (4(s + 2))^{2d+2} \le 2^K$.
   - Final shift $c'_0 = c_0 + s_{U'} - s_U \in \mathbb{N}$ gives $L^+(c'_0, U) \subseteq \langle U' \rangle^+ \iff L(E) \subseteq L(E')$ in $\mathsf{FL}$ (composing Lemma 12 with constant-depth $\mathsf{FL}$ bit shifts and Lemma 2(2),(4)). **Airtight.**

---

## 3. Executable & Independent Verification

- **Target `verify.py`:** `.venv/bin/python -B -W error -u targets/simon-stacs2018.55-positive-linear-containment/verify.py` → Exit `0`:
  `LEMMA_1_OK: 5`, `LEMMA_2_OK: 12`, `THM_1_COR_1_OK: 15`, `THM_2_OK: 9`, `ALL_CHECKS_PASSED`.
- **Independent zero-shared-code verifier (`/tmp/audit2_simon_check.py`):** Exit `0`:
  - `[AST CHECK] target verify.py clean (528 lines, 0 floats/complex/Div/FloorDiv)` — confirms exact integer arithmetic with zero floats, complex numbers, `/` or `//` divisions.
  - `[THEOREM 1 2-D EXACT CHECK] 4 YES/NO instances PASS`.
  - `[THEOREM 2 FRESH SUITE (incl. d=6 unpaired & d=8 s=3 & Promise (1))] 6 instances PASS` — independently verified non-power-of-two dimensions ($d = 6$ with unpaired equation in Glover–Woolsey tree), $d = 8$ ($s = 3, m = 1$), duplicate periods $B_{i1} = B_{i2}$, exhaustive Promise (1) over $a \in \{0, 1, 2\}^{|P|}$, and exact inequalities $B_{\mathrm{final}} < (4(s+2))^{2d}$ and $s_U < 2^K < s_{U'}$.

---

## 4. Verdict

**`PASS`** — Exact verbatim match with Simon (*STACS 2018*, §5, p. 55:11), completely rigorous, gap-free proofs of Theorems 1–2 and Corollary 1 covering all four regimes (for both general $L^+(c, P) \subseteq L^+(d, Q)$ and single-constant $d = 0^m$ variants), and clean division-free exact verification.
