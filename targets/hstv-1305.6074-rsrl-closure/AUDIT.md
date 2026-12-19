# Blind Adversarial Audit (Round 1 — Final) — `hstv-1305.6074-rsrl-closure`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, blind to author scratch notes)
- **Target:** `targets/hstv-1305.6074-rsrl-closure/`
- **Primary Source Inspected Directly:** `tools/.arxiv_cache/eprint/1305.6074.src` → `include/{introduction,closure,conclusion}.tex` (Andreas Holzer, Christian Schallhart, Michael Tautschnig, & Helmut Veith, *"On the Structure and Complexity of Rational Sets of Regular Languages"*, `arXiv:1305.6074v1`, May 2013; *FSTTCS 2013*, LIPIcs **24**:377–388, `doi:10.4230/LIPIcs.FSTTCS.2013.377`; journal version *TCS* **605**:62–79, 2015, `doi:10.1016/j.tcs.2015.08.035`).
- **Files Audited (Blind):** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-2.md`.
- **Verdict:** **`PASS`** (zero defects; spotless, completely self-contained 1-page proof settling all three open `?` entries in `Theorem \ref{thm:closure-properties}` simultaneously).

---

## 1. Exact Statement & `CHARTER.md` L15 Verification — **PASS**

Verified directly against `include/{introduction,closure,conclusion}.tex`:
- **Definition (`introduction.tex` L34–42, L65–77):** An RSRL over $\Sigma$ is $\mathcal{R} = (K, \varphi)$ with finite $\Delta$, regular $K \subseteq \Delta^+$, and regular language substitution $\varphi : \Delta \to 2^{\Sigma^*}$ extended multiplicatively ($\varphi(\delta \cdot w) = \varphi(\delta)\varphi(w)$), giving $\mathcal{R} = \{\varphi(w) \mid w \in K\}$. Exact match (and both $K_1 = \alpha^+ \beta^+$, $K_2 = \gamma^+ \delta^+$, and every pumped $u v^t z$ lie in $\Delta^+$).
- **Operations & Open Entries (`closure.tex` L43–49, L63–65, L105–151, L191–211, L630–823; `conclusion.tex` L36–39):** All three open `?` entries in the "General" column of `Theorem \ref{thm:closure-properties}` — Intersection (L139), Difference (L143), and Symmetric Difference (L146) — are settled simultaneously as **not closed (`-`)** by a single pair $(\mathcal{R}_1, \mathcal{R}_2)$ over $\Sigma = \{a, b, c\}$ (equivalently over a single unified alphabet $\Delta = \{\alpha, \beta, \gamma, \delta\}$ and shared substitution $\varphi_0$ per `closure.tex` L191–211). Separate decision problems (inclusion/equivalence) are cleanly marked out of scope. **`CHARTER.md` L15: PASS.**

---

## 2. Line-by-Line Mathematical Audit — **PASS**

- **Section 1 (Observation 1, Lemma 1, Lemma 2, L13–67):**
  - $I = \Sigma^* \setminus (\{a,b\}^* \cup \{c\}^*) = \{w : (|w|_a + |w|_b \ge 1) \land (|w|_c \ge 1)\}$ is a regular two-sided ideal.
  - **Lemma 1:** $(X_1 \cdots X_k) \setminus I = ((X_1 \setminus I)\cdots(X_k \setminus I)) \setminus I$ is exact, and $(P \cdot Q) \setminus I \subseteq a^* \cup c^*$ for $P, Q \subseteq a^* \cup c^*$ (handling $\varepsilon \in a^* \cap c^*$ cleanly).
  - **Lemma 2:** Verified induction for $A^m, B^n, C^m, D^n$ ($m, n \ge 1$), exact products $A^m B^n = L(m, n, m)$ and $C^m D^n = L(m, n, n)$, injectivity of $L(m, n, r)$ via $\max |x|_a, \max |x|_b, \max |x|_c$ on $L(m, n, r) \setminus I$, and exact set descriptions of $\mathcal{R}_1 \cap \mathcal{R}_2$, $\mathcal{R}_1 - \mathcal{R}_2$, and $\mathcal{R}_1 \Delta \mathcal{R}_2$.
- **Section 2 (Unified Non-Rationality Proof, L70–160):**
  - **Step 1 (L80–89):** Trimming $\Delta$ preserves regularity of $K \subseteq \Delta^+$ ($\Delta \ne \emptyset$ since $\mathcal{M} \ne \emptyset$); $\varepsilon \in \varphi(w_\tau)$ forces $\varepsilon \in \varphi(\tau')$ for all $\tau' \in \Delta$, giving $\varphi(\tau) \subseteq \varphi(w_\tau)$ and finite $M \ge 1$.
  - **Step 2 (L91–96):** Complete DFA $D$ with $p = |Q| \ge 1$, $S = (pM)! \ge 1$, $N_1 = (p+3)M \ge 4$, $N_2 \in \{N_1, N_1 + S\}$, $L(N_1, N_2, N_1) \in \mathcal{M}$, and minimal-length witness $w = \tau_1 \cdots \tau_\ell \in W$ (allowing any $r \ge 1$ in $W$ so $t = 0$ avoids tracking $r_t$).
  - **Step 3 (L98–128):** Factoring $a^{N_1} b^{N_2} = x_1 \cdots x_\ell$ ($|x_q| \le M$ by Lemma 1), minimal $s$ with $|x_1 \cdots x_s| > N_1$ has $s \ge 2$, $x_1, \dots, x_{s-1} \in a^*$, $|x_1 \cdots x_{s-1}| > (p+2)M$, hence $1 \le t_{\min} < t_{\max} \le s - 1 \le \ell - 1$ with $\sum_{q=t_{\min}+1}^{t_{\max}-1} |x_q| > pM \implies t_{\min} + p \le t_{\max} - 2 \le \ell - 3$.
    - **Claim A:** For $q \le t_{\max} - 1$, $y \in \varphi(\tau_q) \setminus I$ satisfies $y x_{t_{\max}} \in L(N_1, N_2, r_0)$ with $x_{t_{\max}} \in a^+$; if $y \in a^* b^+$ then $y x_{t_{\max}} \in \{a,b\}^* \setminus a^* b^*$ lies outside $I$, contradicting $L(N_1, N_2, r_0) \setminus I \subseteq a^* b^* \cup c^*$. Hence $\varphi(\tau_q) \setminus I \subseteq a^* \cup c^*$.
    - Pigeonhole on $k = t_{\min}, \dots, t_{\min} + p$ yields $w = u v z$ with $|u| \ge 1$, $1 \le |v| \le p$, $|z| \ge 3$, $u v^t z \in K \subseteq \Delta^+$ for all $t \ge 0$, $U, V \subseteq a^* \cup c^*$, $\varepsilon \in U, V, Z$, and $(U V^t Z) \setminus I = L(m_t, n_t, r_t) \setminus I$ for all $t \ge 0$ (including $t = 0$).
  - **Step 4 (Claim B, L129–145):** Exact constancy $n_t = z_b = N_2$ and exact linear growth $m_t = u_a + t d_a + z_a = N_1 + (t-1) d_a$ for all $t \ge 0$ (verified $a^{u_a} \in U$, $a^{d_a} \in V$, $x_Z = a^{z_a} b^{j'} \in Z \implies a^{u_a + t d_a + z_a} b^{j'} \notin I$).
  - **Step 5 (L147–160):** $d_a = 0 \implies u z \in W$ with $|uz| < |w|$, contradiction; hence $1 \le d_a \le |v| M \le pM \implies d_a \mid S = (pM)!$. Setting $t = 2$ (for $\cap$: $m_2 = N_1 + d_a > N_2 = n_2$) and $t = 1 + S / d_a \ge 2$ (for $-, \Delta$: $m_t = N_1 + S = N_2 = n_t$) contradicts Lemma 2(3) in all three cases.

---

## 3. Independent Verification of `verify.py` — **PASS**

- Re-ran `.venv/bin/python -B -W error -u targets/hstv-1305.6074-rsrl-closure/verify.py`: **exit `0`**, `ALL CHECKS PASSED`.
- External zero-float AST audit: `floats=[]`, `divs=[]`, `calls=[]`; `imps=[17]` (`import math` used solely for exact integer `math.factorial` at L203 and L252 — zero floating-point operations).

**Final Verdict: `PASS`.** Ready for Gate 3 independent novelty audit (by a watcher strictly distinct from Gate 2's `watch-2` — **HIGH PRIORITY for Gate 3:** check *TCS* **605**:62–79 (2015) `doi:10.1016/j.tcs.2015.08.035` via `schallhart.net`/`tautschnig.net`/TU Wien `repositum` + Afonin 2018 `doi:10.3233/FI-2018-1716` + OA's 2nd citer of `W1788765909`!).
