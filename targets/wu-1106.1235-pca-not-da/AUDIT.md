# Adversarial Audit Report: `wu-1106.1235-pca-not-da`

**Auditor:** `audit-3` (blind Pro audit)  
**Target:** `targets/wu-1106.1235-pca-not-da/`  
**Primary Source Checked:** Zhilin Wu, *"A Decidable Extension of Data Automata"*, *EPTCS* **54**:116–130 (GandALF 2011), `doi:10.4204/EPTCS.54.9`, `arXiv:1106.1235v1` (all 15 pages downloaded and read directly from arXiv).

## Verdict: `PASS`

The proof in `PROOF.md` is **completely rigorous**, elementary, and self-contained; it matches the exact primary-source problem statement and definitions in `arXiv:1106.1235v1` / *EPTCS* 54 verbatim, and passes both `verify.py` and an independent zero-shared-code verification suite.

---

## 1. Primary-Source Statement, Definitions & Hypotheses (`PASS`)

Verified directly against `/tmp/wu_1106_1235.pdf` (*EPTCS* 54:116–130):
- **Verbatim open problem (`TARGET.md` L17):** Matches Remark 17 (p. 121, PDF p. 6, immediately following Corollary 16) word-for-word:
  > *"From Corollary 16, we know that there is a data language recognized by PCAs, but not by data automata. It would be nice if we could prove for instance that the data language in Example 13, namely, “Between any two occurrences of the letter $a$ of the same data value, there is an occurrence of the letter $b$ with a different data value”, cannot be recognized by data automata. This is stated as an open problem in this paper."*
- **Definitions (`PROOF.md` L6–15 vs VoR pp. 116–118, 120–121):** Exact match for data words $(w, \pi)$, classes $X$, class strings $w'|_X$ and $w' \oplus X$, Data Automata (DA), Extended Data Automata (EDA), Priority Class Automata (PCA), and the 3-state 0-priority automaton of Figure 1(a) / Example 13.

---

## 2. Step-by-Step Mathematical Verification (`PASS`)

- **Lemma 1 (Sharp Monochromatic 2-Path Lemma, `PROOF.md` L17–26):** With $|C| = c \ge 1$ and $n = 2^c + 1$, the outgoing color sets $S(k) = \{\chi(k, s) : k < s \le n\} \subseteq C$ must repeat by pigeonhole: $S(r_1) = S(r_2)$ for some $1 \le r_1 < r_2 \le n$, whence $\gamma = \chi(r_1, r_2) \in S(r_1) = S(r_2)$ yields $r_3 > r_2$ with $\chi(r_2, r_3) = \gamma$. Completely airtight; sharpness at $n = 2^c$ verified for $c = 1, 2, 3$.
- **Theorem 1 ($L_{\mathrm{pca}} \notin \mathrm{DA}$, `PROOF.md` L28–66):**
  - Valid for every $g = |\Gamma| \ge 1$ (including $g = 1$, $n = 3$, length $8$), and in fact requires neither regularity of $\mathcal{A}$ nor regularity of $L(\mathcal{B})$.
  - Block structure $B_k = \prod_{s = k+1}^n (a, d_{k,s}) \cdot \prod_{r = 1}^{k-1} (a, d_{r,k})$ gives length $n^2 - 1$ for $(w, \pi) = B_1 (b, d_0) B_2 \cdots (b, d_0) B_n$, and ensures $(w, \pi) \in L_{\mathrm{pca}}$ since every $d_{r, s}$ ($r < s$) occurs once in $B_r$ and once in $B_s$, separated by $(b, d_0)$ with $d_0 \neq d_{r, s}$.
  - Applying Lemma 1 to $\chi(r, s) = (w'_{i_{r,s}}, w'_{j_{r,s}}) \in \Gamma^2$ produces $1 \le r_1 < r_2 < r_3 \le n$ with $(\alpha, \beta) = \chi(r_1, r_2) = \chi(r_2, r_3)$ and positions $p_1 = i_{r_1, r_2} \in B_{r_1}$, $p_3 = i_{r_2, r_3} \in B_{r_2}$, $p_2 = j_{r_1, r_2} \in B_{r_2}$, $p_4 = j_{r_2, r_3} \in B_{r_3}$ satisfying $p_1 < p_3 < p_2 < p_4$ strictly (because inside $B_{r_2}$ outgoing pairs $(r_2, s)$ precede incoming pairs $(r, r_2)$).
  - Swapping $d_1, d_2$ at $p_1, p_3$ preserves $w$, preserves $w'$, preserves **every** class string $w'|_X$ identically ($w'|_{\{p_3, p_2\}} = w'|_{\{p_1, p_4\}} = \alpha\beta \in L(\mathcal{B})$), and places both $(a, d_1)$ positions strictly inside the $b$-free block $B_{r_2}$, so $(w, \pi') \notin L_{\mathrm{pca}}$ yet is accepted by $\mathcal{D}$. Completely airtight.
- **Corollary 2 (Direct refutation of EDA, `PROOF.md` L68–86):**
  - For any complete $t$-state DFA ($t \ge 1$), $\delta^*(q, 0^u) = \delta^*(q, 0^v)$ whenever $u, v \ge t$ and $u \equiv v \pmod{t!}$.
  - Stride $P = 2 \cdot t!$ satisfies $P - 1 \ge t$ for all $t \ge 1$; prepending $P$ fresh singleton dummies $(a, f)$ and padding each symbol with $P - 1$ fresh singleton dummies places every non-dummy symbol at 1-based position $p = 1 + mP$ ($1 \le m \le n^2 - 1$), giving $p - 1 = mP \ge P > t$ with $p - 1 \equiv 0 \pmod{t!}$ and every inter-position gap $p' - p - 1 = (m' - m)P - 1 \ge P - 1 \ge t$ with $p' - p - 1 \equiv -1 \pmod{t!}$.
  - After swapping $d_1, d_2$ at $p_1, p_3$, both $w' \oplus \{p_3, p_2\}$ and $w' \oplus \{p_1, p_4\}$ drive $q_0$ to the exact same final DFA state as before the swap, while all other classes (including all fresh dummy singletons) are unchanged and no $b$ lies between $p_3$ and $p_2$. Completely airtight.

---

## 3. Verification Runs & Independent Zero-Shared-Code Audit

### 3.1. Target Verifier (`verify.py`)
Command:
```
.venv/bin/python -B -W error -u targets/wu-1106.1235-pca-not-da/verify.py
```
Result: exited with code `0`:
```
PASS lemma1=OK theorem1_tests=17 corollary2_eda_len=3468 pca_exm_checked=1954
```
Verified zero `float`, zero `complex`, zero `/`, and zero `float()` calls.

### 3.2. Independent Zero-Shared-Code Check (`/tmp/independent_pca_audit.py`)
Command:
```
.venv/bin/python -B -W error -u /tmp/independent_pca_audit.py
```
Result: exited with code `0`:
- `LEMMA1_OK`: Exhaustive check of $c = 1, n = 3$; all 64 2-colorings of $K_4$ (finding exactly 4 monochromatic-2-path-free colorings); all 1,024 2-colorings of $K_5$ (100% hit); explicit sharpness construction for $c = 3, n = 8$ (0 monochromatic 2-paths on $K_8$); plus 500 random 3-colorings at $n = 9$ and 200 random 4-colorings at $n = 17$ (100% hit).
- `THEOREM1_OK`: Exact class-string preservation and $L_{\mathrm{pca}}$ separation verified on $g = 1, 2$ across 20 random outputs.
- `COROLLARY2_EDA_OK`: Verified $0$-cycle congruence on 1,500 random maps for $t \in \{4, 5, 6\}$ and full EDA swap state preservation across 5 random 3-state complete DFAs (length 3,468).
- `FIG1A_ZERO_PRIORITY_OK`: Directly verified Definition 3 & Definition 5 of Wu (2011) on Figure 1(a), confirming the exact pattern set is $\{(a, b)\}$ (valid 0-priority under $a < b$).

---

## 4. Minor Non-Blocking Descriptive Notes

- **`PROOF.md` L90 & L92 (summary counts of `verify.py`):** L90 mentions checking all 64 colorings of $K_4$, 500 random 3-colorings ($n = 9$), and 200 random 4-colorings ($n = 17$), and L92 mentions random $t = 4, 5$ maps; `verify.py` itself checks the explicit $K_4$ counterexample, 300 random 3-colorings ($n = 9$), 150 random 4-colorings ($n = 17$), and exhaustive $t = 1..3$ maps (the broader counts were all independently confirmed in `/tmp/independent_pca_audit.py`). Also `verify.py` L203 uses integer floor-division `x //= t` (consistent with its stated `"zero '/'"` claim). None of these affect mathematical correctness.
