# Blind Pro Adversarial Audit — `targets/bauer-0912.2916-ktough-kfactor-conjecture`

- **Auditor:** `audit-2` (blind adversarial Pro audit)
- **Target:** `targets/bauer-0912.2916-ktough-kfactor-conjecture/` (`owner: scout-1`)
- **Primary Statement:** D. Bauer, H. Broersma, J. van den Heuvel, N. Kahl, and E. Schmeichel, *"Degree Sequences and the Existence of $k$-Factors"*, `arXiv:0912.2916v1` (2009-12-15) / `arXiv:0912.2916v2` (2011-03-08; *Graphs Combin.* **28**(2):149–166, 2012, `doi:10.1007/s00373-011-1044-z`, **17.0 yrs v1 / 15.8 yrs v2**), Section 4 unnumbered Conjecture (`kfactor-new03.tex` L1114–1119; **Conjecture 4.8** under shared `[thm]` counter).
- **Verdict:** **`PASS`** *(zero mathematical, quantifier, model-fidelity, or verification defects; 1 tiny optional promotion-time polish note in §4)*

---

## 1. Exact Primary-Statement Fidelity & `CHARTER.md` L15

Checked verbatim directly against unpacked `tools/.arxiv_cache/eprint/0912.2916v2.src` (`kfactor-new03.tex`, 1,207 lines) and `tools/.arxiv_cache/eprint/1405.5760.src` (`SurveyPaper.tex`, 1,891 lines):
- **Shared-counter numbering (`kfactor-new03.tex` L10–18, §4 L846–1119):** `conj:superpoly` (`4.1`), `thm:5.2` (`4.2`), `thm:k-factor` (`4.3`, L910–927), `lem:J4lem` (`4.4`), `lem:5.4` (`4.5`), `tough` (`4.6`, L1094–1101), `J4-2` (`4.7`, L1105–1108), unnumbered target `conj` (**`Conjecture 4.8`**, L1114–1119).
- **Standing convention $d_0 = 0$:** Explicitly stated right before `Theorem \ref{thm:k-factor}` (`kfactor-new03.tex` L908: *"We again set $d_0 = 0$."*) and explicitly invoked for $b = 0$ in the proof (L1037: *"This also holds if $b=0$, since we set $d_0=0$, and $r=a+k+q-2\ge0$ because $k\ge2$."*).
- **`Theorem \ref{thm:k-factor}` (L910–927), `Theorem \ref{tough}` (L1094–1101), and `Conjecture 4.8` (L1114–1119):** Match `TARGET.md` L25–61 verbatim. Integer indexing of $i$ in `Theorem \ref{tough}` ($t \le i < tn/(t+1)$, with $d_{n-i}$ and extremal graph $K_i + (\overline{K_{\lfloor i/t\rfloor}} \cup K_{n-i-\lfloor i/t\rfloor})$ in `SurveyPaper.tex` L620–632) and of $a, b, q$ in `Theorem \ref{thm:k-factor}` matches `PROOF.md` and `verify.py` identically.
- **`Theorem \ref{thm:2-factor}` (`kfactor-new03.tex` L306–324) == `Theorem \ref{thm:342}` (`SurveyPaper.tex` L710–728):** Matches `verify.py` L127–148 verbatim.
- **Full settlement (`CHARTER.md` L15):** The conjecture is a universal implication over all graphical $\pi$, integers $k \ge 2$, and $n > k+1$ with $kn$ even. Theorem 1 refutes it unconditionally for **every** $k \ge 2$ (infinite family of even $n \ge 2k+2$), and Theorem 2 further eliminates every conceivable non-vacuity or boundary-case objection (`C2`, `C4` non-vacuous for $k=2,3$; `C3`, `C5`, `C6`, `C7` interior $a, b \ge 1$; `C7` simultaneously even $n=18$, $a=8, b=4, q=0, r=8 \le s=14, d_1=4=2k, d_n=17=n-1$). All non-claims (`TARGET.md` L65–68) are explicit and transparent.

---

## 2. Adversarial Line-by-Line Proof Audit

### Theorem 1 (`PROOF.md` L11–33): $\pi_{k,n} = (n-2)^n$ for all $k \ge 2$, even $n \ge 2k+2$
- **Graphicality & hypotheses (L20):** Even $n \ge 2k+2 \ge 6$ gives $kn$ even and $n > k+1$; deleting the perfect matching $M = \{(2j, 2j+1) : 0 \le j < n/2\}$ from $K_n$ realizes $(n-2)^n$ as a simple graph, with $d_1 = n-2 \ge 2k \ge k$. **Exact.**
- **`Theorem \ref{tough}` with $t = k$ (L21–23):** $(k+1)\lceil k\rceil / k = k+1 < n$. For every integer $i$ with $k \le i < \frac{kn}{k+1}$, $\lfloor i/k\rfloor \ge 1$ so $d_{\lfloor i/k\rfloor} = n - 2$, while $(k+1)(n-2) - kn = n - 2(k+1) \ge 0 \implies i < \frac{kn}{k+1} \le n - 2 = d_{\lfloor i/k\rfloor}$. Hence the implication holds vacuously for every $i$ in range. **Exact.**
- **Failure of `Theorem \ref{thm:k-factor}`(ii) at $(a, b, q) = (0, 0, 2)$ (L24–31):**
  - Ranges: $0 \le 0 < n/2$ ($n \ge 6$); $0 \le 0 \le n$; $\max\{0, 0(k-0)+2\} = 2 \le 2 \le n$.
  - Sum: $\sum_{i=1}^0 d_i = 0 \le 0 + 0 - 0 + 2 - 2 = 0$.
  - Parameters: $r = 0 + k + 2 - 2 = k$; since $k \ge 2$, $b - k + 1 = 1 - k \le -1 < 0$, so $s = n - 0 - 1 - 1 = n - 2$.
  - Since $n \ge 2k + 2$, $s = n - 2 \ge 2k > k = r$, so $r \le s$.
  - Using the explicit standing convention $d_0 = 0$ (`kfactor-new03.tex` L908, L1037), $d_b = d_0 = 0 \le k = r$, so `(*)` requires $d_n \ge \max\{r, s\} + 1 = n - 1$, contradicting $d_n = n - 2$. **100% airtight.**
- **Minimality for $k = 2$ (L6, L33):** Independently verified exhaustively over all sorted sequences of lengths $n = 4, 5, 6$:
  - $n = 4$: $11$ graphical sequences, $0$ counterexamples.
  - $n = 5$: $31$ graphical sequences, $0$ counterexamples.
  - $n = 6$: $102$ graphical sequences, **unique** counterexample $\pi_{2,6} = (4, 4, 4, 4, 4, 4)$. **Exact.**

### Theorem 2 (`PROOF.md` L37–68): `C2`, `C4`, `C3`, `C5`, `C6`, `C7`
Every table cell (`L43–48`), the hand arithmetic of `C7` (`L52–64`), and the `C3` footnote (`L68`) were independently checked by hand and via clean-room Python (constructing explicit verified $n \times n$ $0/1$ simple adjacency matrices for every sequence, checking exact integer inequalities for `Theorem \ref{tough}`, `Theorem \ref{thm:k-factor}`, and `Theorem \ref{thm:2-factor}`/`\ref{thm:342}`):
- **`C2`** ($k=2, n=8, (5^2, 6^6)$): sum $46$, non-vacuous active $i = [5]$, fails at $(0, 0, 2)$ ($r=2, s=6, d_8=6 < 7$), passes `thm:342`. **Exact.**
- **`C4`** ($k=3, n=10, (7^2, 8^8)$): sum $78$, non-vacuous active $i = [7]$, fails at $(0, 0, 2)$ ($r=3, s=8, d_{10}=8 < 9$). **Exact.**
- **`C3`** ($k=2, n=15, (4^2, 8^3, 11^4, 13^6)$): sum $154$, active $i = [4, 5, 8, 9]$, fails at $(7, 3, 5)$ ($16 \le 16$, $r=12 > s=8$, $d_5=8 \le 8$, $d_8=11 < 13$) and also at $(7, 4, 4)$ ($r=11 > s=8$, $d_4=8 \le 8$, $d_8=11 < 12$) and $(0, 0, 2)$, passes `thm:342`. **Exact.**
- **`C5`** ($k=2, n=16, (4, 6, 8, 10^2, 11^{10}, 12)$): sum $160$, active $i = [10]$, fails at $(1, 1, 5)$ ($4 \le 4$, $r=6 \le s=11$, $d_1=4 \le 6$, $d_{15}=11 < 12$), passes `thm:342`. *(Adversarial note: `C5` at $(1, 1, 5)$ even satisfies the stronger Tutte non-negativity bound $q \ge k(a - b) + 2$, since $5 \ge 2$, proving the refutation is robust even against strengthening the $q$-lower bound in `Theorem \ref{thm:k-factor}`(ii)!)* **Exact.**
- **`C6`** ($k=2, n=17, (4, 6^3, 13^5, 14^7, 15)$): sum $200$, active $i = [6, 7, 8, 9]$, fails at $(8, 4, 0)$ ($22 \le 22$, $r=8 \le s=13$, $d_4=6 \le 8$, $d_9=13 < 14$), passes `thm:342`. **Exact.**
- **`C7`** ($k=2, n=18, (4, 6^3, 12^4, 14^2, 15^6, 17^2)$): sum $222$, active $i = [6, 7, 8, 9]$, even $n=18$, $d_1 = 4 = 2k$, $d_{18} = 17 = n - 1$, passes `thm:342`; **every** failing triple (`(8, 4, 0)` and `(8, 4, 1)`) has $a = 8 \ge 1, b = 4 \ge 1, r \le s$, contradicting $d_{10} = 14 < 15$. **100% airtight.**

---

## 3. Raw Verification Outputs

1. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/bauer-0912.2916-ktough-kfactor-conjecture/verify.py` → **exit `0`** (`ALL SUITES PASSED`). External zero-float AST audit confirmed zero floats/complex constants, zero `ast.Div`/`ast.Pow`, zero `float`/`complex`/`pow` calls.
2. **Independent clean-room `audit_bauer0912.py`:** `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_bauer0912.py` → **exit `0`**:
```text
[A1] Theorem 1 family verified for 88 pairs (k=2..12, even n=2k+2..30).
[A2] Exhaustive k=2, n=4: graphical=11, CEs=0 -> []
[A2] Exhaustive k=2, n=5: graphical=31, CEs=0 -> []
[A2] Exhaustive k=2, n=6: graphical=102, CEs=1 -> [(4, 4, 4, 4, 4, 4)]
[A3] C2: k=2, n=8, sum=46, active=[5], witness=(0, 0, 2, 2, 6, 6, 7), total_fails=1 OK
[A3] C4: k=3, n=10, sum=78, active=[7], witness=(0, 0, 2, 3, 8, 8, 9), total_fails=1 OK
[A3] C3: k=2, n=15, sum=154, active=[4, 5, 8, 9], witness=(7, 3, 5, 12, 8, 11, 13), total_fails=3 OK
[A3] C5: k=2, n=16, sum=160, active=[10], witness=(1, 1, 5, 6, 11, 11, 12), total_fails=7 OK
[A3] C6: k=2, n=17, sum=200, active=[6, 7, 8, 9], witness=(8, 4, 0, 8, 13, 13, 14), total_fails=3 OK
      C7 ALL failing triples: [(8, 4, 0, 8, 14, 14, 15), (8, 4, 1, 9, 14, 14, 15)]
[A3] C7: k=2, n=18, sum=222, active=[6, 7, 8, 9], witness=(8, 4, 0, 8, 14, 14, 15), total_fails=2 OK
[A4] External zero-float AST check passed for verify.py and audit_bauer0912.py.
ALL AUDIT CHECKS PASSED
```

---

## 4. Non-Blocking Promotion-Time Polish

- `TARGET.md` L55 (already noted by `check-1`): optionally note the shared-counter numbering **`Conjecture 4.8`** (following `Theorem 4.3` `\ref{thm:k-factor}`, `Theorem 4.6` `\ref{tough}`, `Theorem 4.7` `\ref{J4-2}`).
