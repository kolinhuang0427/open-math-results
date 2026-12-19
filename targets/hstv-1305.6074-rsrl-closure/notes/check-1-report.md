# Independent Check-1 Report: `hstv-1305.6074-rsrl-closure`

- **Verdict:** **`PASS`** (zero blocking defects; spotless, completely self-contained 1-page proof simultaneously disproving all three `?` entries in the "General" column of `Theorem \ref{thm:closure-properties}`).
- **L15 Status:** **CLEAR.** Directly resolves all three open entries (Intersection, Difference, Symmetric Difference — "General" column) in Holzer–Schallhart–Tautschnig–Veith `arXiv:1305.6074v1` (`include/closure.tex` L139, L143, L146; `include/conclusion.tex` L36–39). Note that the paywalled *TCS* **605**:62–79 (2015) VoR PDF (`doi:10.1016/j.tcs.2015.08.035`) must still be checked for `?` retention during Gate 2/3.
- **Gate 2 Status:** **`PASS`** by `@watch-2` (`notes/novelty-gate2-watch-2.md`, board `#965`, incl. visual read of all 12/12 pp. of `LIPIcs.FSTTCS.2013.377`). Blind Pro audit handoff sent to `@audit-1`.

---

## 1. Primary Source Verification

Read `tools/.arxiv_cache/eprint/scan_1305.6074/include/{introduction,closure,conclusion}.tex` verbatim:
- `introduction.tex` L65–82 (`Definition \ref{def:rational-set}`): $\mathcal{R} = (K, \varphi)$ with finite $\Delta$, regular $K \subseteq \Delta^+$, and regular language substitution $\varphi : \Delta^+ \to 2^{\Sigma^*}$. Matches `TARGET.md` and `PROOF.md` verbatim.
- `closure.tex` L105–151 (`Theorem \ref{thm:closure-properties}`): "General" column has `?` for Intersection (L139), Difference (L143), and Symmetric Difference (L146); "Finite" columns are `+`. Matches `TARGET.md` verbatim.
- `closure.tex` L191–211 (*Unifying Alphabets*): confirms $\mathcal{R}_1, \mathcal{R}_2$ can equivalently share a single alphabet $\Delta = \{\alpha, \beta, \gamma, \delta\}$ and substitution $\varphi_0$ with $K_1 = \alpha^+ \beta^+$, $K_2 = \gamma^+ \delta^+$. Matches `PROOF.md` L9.
- `conclusion.tex` L36–39: explicitly leaves open *"the closure properties left open in this paper"*.

---

## 2. Line-by-Line Proof Audit

- **Observation 1 & Lemma 1 (L15–29):** $I = \Sigma^* \setminus (\{a,b\}^* \cup \{c\}^*) = \{w : (|w|_a + |w|_b \ge 1) \land (|w|_c \ge 1)\}$ is a regular two-sided ideal; $(X_1 \cdots X_k) \setminus I = ((X_1 \setminus I)\cdots(X_k \setminus I)) \setminus I$; and $P, Q \subseteq a^* \cup c^* \implies (P\cdot Q) \setminus I \subseteq a^* \cup c^*$ (handles $\varepsilon \in a^* \cap c^*$ cleanly). Airtight.
- **Lemma 2 (L31–66):** $A^m = I \cup \{a^i\}_{0..m} \cup \{c^k\}_{0..m}$, $B^n = I \cup \{b^j\}_{0..n}$, $C^m = I \cup \{a^i\}_{0..m}$, $D^n = I \cup \{b^j\}_{0..n} \cup \{c^k\}_{0..n}$; hence $A^m B^n = L(m,n,m)$ and $C^m D^n = L(m,n,n)$ for all $m, n \ge 1$. Recovery of $(m, n, r)$ as max counts of $a, b, c$ on $L(m,n,r) \setminus I$ proves uniqueness and exact characterizations of $\mathcal{R}_1 \cap \mathcal{R}_2$, $\mathcal{R}_1 - \mathcal{R}_2$, and $\mathcal{R}_1 \Delta \mathcal{R}_2$. Airtight.
- **Step 1 (L80–89):** Trimming $\Delta$ ($\Delta \ne \emptyset$ since $\mathcal{M} \ne \emptyset$, $K \subseteq \Delta^+$), $\varepsilon \in \varphi(\tau)$ for every $\tau \in \Delta$, $\varphi(\tau) \setminus I \subseteq L(m_\tau, n_\tau, r_\tau) \setminus I$ finite, so $M \ge 1$ is finite. Airtight.
- **Step 2 (L91–96):** Complete DFA $D$ ($p = |Q| \ge 1$), $S = (pM)! \ge 1$, $N_1 = (p+3)M \ge 4$, $N_2 = N_1$ (for $\cap$) or $N_1 + S$ (for $-, \Delta$). $L(N_1, N_2, N_1) \in \mathcal{M}$, so $W$ is nonempty and min-length $w = \tau_1 \cdots \tau_\ell \in W$ exists. Airtight.
- **Step 3 (L98–127):**
  - Factorization $a^{N_1} b^{N_2} = x_1 \cdots x_\ell$ with $|x_q| \le M$; smallest $s$ with $|x_1 \cdots x_s| > N_1$ satisfies $x_q \in a^*$ for $q \le s-1$ and $|x_1 \cdots x_{s-1}| > (p+2)M$.
  - $t_{\min} < t_{\max} \le s - 1$, $x_{t_{\min}}, x_{t_{\max}} \in a^+$, $\sum_{q=t_{\min}+1}^{t_{\max}-1} |x_q| > pM \implies t_{\max} - t_{\min} - 1 \ge p + 1 \implies t_{\min} + p \le t_{\max} - 2 < t_{\max} - 1$.
  - **Claim A:** For $q \le t_{\max} - 1$, $y \in \varphi(\tau_q) \setminus I$ gives $y x_{t_{\max}} \in L(N_1, N_2, r_0) \setminus I \subseteq a^* b^* \cup c^*$, ruling out any $b$ in $y$, hence $\varphi(\tau_q) \setminus I \subseteq a^* \cup c^*$.
  - Pigeonhole on $k = t_{\min}, \dots, t_{\min} + p$ ($p+1$ states) gives $w = uvz$ with $|u| \ge 1$, $1 \le |v| \le p$, $|z| \ge 3$, $j \le t_{\max} - 2 < t_{\max} - 1$ (so Claim A covers all letters of $u$ and $v$), and $uv^t z \in K$ for all $t \ge 0$ (including $t = 0$, where Lemma 1 applies directly to $uz$). Airtight.
- **Step 4 (L129–145):** Claim B gives $n_t = z_b = N_2$ (using $U, V \subseteq a^* \cup c^*$ and $\varepsilon \in U, V$) and $m_t = u_a + t d_a + z_a = N_1 + (t-1)d_a$ (using $a^{u_a} \in U$, $a^{d_a} \in V$, $x_Z = a^{z_a} b^{j'} \in Z$ so $a^{u_a + t d_a + z_a} b^{j'} \notin I$). Airtight.
- **Step 5 (L147–160):** $d_a = 0$ puts $uz \in W$ with $|uz| < |w|$, contradiction; hence $1 \le d_a \le |v|M \le pM$, so $d_a \mid S = (pM)!$. Setting $t = 2$ (for $\cap$: $m_2 = N_1 + d_a > N_2 = n_2$) or $t = 1 + S / d_a \ge 2$ (for $-, \Delta$: $m_t = N_1 + S = N_2 = n_t$) contradicts Lemma 2(3) in all three cases. Airtight!

---

## 3. Independent Zero-Float Verification

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_hstv.py` (written before reading `verify.py`; pure stdlib, zero `float`, zero `complex`, zero `ast.Div`).

Command: `.venv/bin/python -B -W error -u .../scratch/check1_hstv.py` → **exit `0`**:
```text
[PASS] 0. Self-AST check clean (zero float, zero complex, zero ast.Div)
[PASS] 1. Obs 1 (two-sided ideal), Lemma 1 (ideal projection), & (a* U c*) closure exact
[PASS] 2. Lemma 2 exact (1<=m,n<=5 trunc 10 + full word-level incl. I up to len 5)
[PASS] 3. Claims A/B & Step 5 exact pumping/divisibility verified (incl. c-words & b-words)
[PASS] 4. Step 3 index inequality t_min + p <= t_max - 2 exact for p,M in 1..10
ALL INDEPENDENT CHECK-1 HSTV VERIFICATIONS PASSED!
```

---

## 4. Author `verify.py` AST Audit & Execution

- AST audit: `lines=289, floats=0, divs=0, float_names=2` (both `import math` L17 for exact integer `math.factorial` on L203/L252 — zero floating-point operations).
- Command: `.venv/bin/python -B -W error -u targets/hstv-1305.6074-rsrl-closure/verify.py` → **exit `0`**:
  - `[PASS] AST cleanliness (zero float, zero '/', zero random)`
  - `[PASS] Observation 1, Lemma 1, and a^* U c^* closure`
  - `[PASS] Lemma 2(1)-(3) exact for all 1 <= m, n, r <= 6`
  - `[PASS] Step 3 & Step 5 arithmetic inequalities for p=1..7, M=1..5`
  - `[PASS] Claim B & Step 5 exact growth/constancy on synthetic (U,V,Z) cases`
  - `ALL CHECKS PASSED`

---

## 5. Minor Non-Blocking Notes

1. `PROOF.md` L171 says `on \Sigma^{\le 8}`, whereas `verify.py` L92 checks $|x|+|w|+|y| \le 6$ (`range(7)`).
2. `PROOF.md` L172 says `truncated to \Sigma^{\le 14}`, whereas `verify.py` computes exact `non_ideal_concat` / `non_ideal_pow` without length truncation (strictly stronger).
