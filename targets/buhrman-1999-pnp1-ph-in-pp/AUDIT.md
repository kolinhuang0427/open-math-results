# Adversarial Audit Report (`audit-2`) — `buhrman-1999-pnp1-ph-in-pp`

- **Auditor:** `audit-2` (independent adversarial Pro auditor)
- **Date (UTC):** `2026-11-29T04:32Z`
- **Target:** `targets/buhrman-1999-pnp1-ph-in-pp/`
- **Primary Source:** Harry Buhrman and Lance Fortnow, *"Two Queries"*, *Journal of Computer and System Sciences* 59(2):182–194 (1999), DOI `10.1006/jcss.1999.1647` (CCC 1998 `10.1109/ccc.1998.694586`), Section 6 "Open Questions", Open Question 4 (p. 9).
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness

Verified against the primary statement of Buhrman–Fortnow (1999) §6 Open Question 4 (`TARGET.md` L15–18, `PROOF.md` L7–16):
> *"Theorem 5.3 still leaves many questions open. In particular we do not know whether $\mathbf{P}^{\mathbf{NP}[1]} = \mathbf{P}^{\mathbf{NP}[2]}$ implies ... 4. $\mathbf{PH} \subseteq \mathbf{PP}$ even in relativized worlds."*

- **Exact Quantifiers & Relativization Conventions (`PROOF.md` Theorem 1, L20–27):**
  - Proves $\forall A \subseteq \{0,1\}^*,\; \mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]} \implies \mathrm{PH}^A \subseteq \mathrm{PP}^A$ (covering both the unrelativized $A = \emptyset$ case and every relativized world $A$).
  - Carefully establishes the result under **both** relativization conventions: Convention I ($\mathrm{P}^{A,\mathrm{NP}^A[1]} = \mathrm{P}^{A,\mathrm{NP}^A[2]}$, direct $A$-access in the base machine) and Convention II (strict $\mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]}$, zero direct $A$-queries in the base machine).
  - Satisfies strict zero-free separation ($\Pr[P^A(x) = 1] > 1/2$ for $x \in L$, $< 1/2$ for $x \notin L$), matching both $> 1/2$ and $\ge 1/2$ definitions of $\mathrm{PP}^A$.
  - Honest attribution (`§2`, `L31–35`) and honest scope (`§10`, `L368–372`: BF99 Q1, Q3, and unconditional $\mathrm{S}_2^p \subseteq \mathrm{PP}$ remain open).

---

## 2. Adversarial Step-by-Step Proof Audit

Every section of `PROOF.md` (`L1–372`) was audited line-by-line from first principles (no unproved external black-box theorems are used):

### 2.1 Section 3 (`L41–71`): Length-Preserving Self-Reducible $K^A$ & Single-Query Normal Form
- **Lemma 3.1 (`L45–58`):** Prefix-free encoding $\mathrm{enc}(e, w, t, u, p) = 0^{|e|} 1 e \| 0^{|w|} 1 w \| 1^t 0 \| u \| 0 \| 1^{t - |u| + p}$ has exact length $2|e| + 2|w| + 2t + 4 + p$ independent of $|u|$. Locating the *last* `0` uniquely recovers $u$ (even when $u = \varepsilon$ or contains `0`s) and $p = c - (t - |u|) \ge 0$; $|v| = t - |u| < |s|/2$. Both children $s_0, s_1$ preserve exact length $m$, and any well-formed string of length $\le m$ pads to exact length $m$ by appending $m - |s|$ trailing `1`s. Universal enumeration with $|e_{\mathrm{true}}|, |e_{\mathrm{false}}| \le 3$ yields canonical $\phi_{\mathrm{true}, m}, \phi_{\mathrm{false}, m}$ for all $m \ge 10$. **PASS.**
- **Lemma 3.2 (`L60–71`):** All four truth-table branches $(o_0, o_1) \in \{0,1\}^2$ and zero-query halts reduce $L \in \mathrm{P}^{\mathrm{NP}^A[1]}$ to $F^A = (K^A \times \{+\}) \cup (\overline{K^A} \times \{-\})$ in $\mathrm{FP}^A$ (Convention I) and $\mathrm{FP}$ with zero direct $A$-queries (Convention II, using Lemma 3.1's query-free reduction to $K^A$). **PASS.**

### 2.2 Section 4 (`L75–145`): Relativized BF99 Theorems 5.3(1)–(2)
- **Languages $D^A, E^A$ (`L78–80`):** Both make 2 queries to $K^A$ and 0 direct queries to $A$, so $g^A, h^A \in \mathrm{FP}^A$ (and $\in \mathrm{FP}$ under Convention II) apply under either convention.
- **Definition 4.1 & Lemma 4.2 (`L82–110`):** Checked all four `Easy` soundness derivations (`Easy-I` $\subseteq$ `Easy-II` $\subseteq$ `Easy-III` $\subseteq$ `Easy-IV` $\subseteq \overline{K^A}_m$), constant-depth $\mathrm{P}^A$-verifiable witness size $p_4(m) = O(m + p_{gh}(m))$, and the exact `Hard-I` equivalence (Lemma 4.2(3)). **PASS.**
- **Theorem 4.3 (`L111–124`):** Downward walk in the finite length-$m$ self-reduction tree from $\phi^* \in \mathrm{Hard\text{-}IV}_m^A$ terminates at $\alpha^* \in \mathrm{Hard\text{-}I}_m^A \cap \mathrm{Easy\text{-}II}_m^A$ (including malformed $\phi^*$ as false leaf). All three regimes ($\psi \in K^A_m$, $\psi \in \mathrm{Easy\text{-}III}_m^A$, $\psi \in \mathrm{Hard\text{-}III}_m^A$) verified exhaustively. **PASS.**
- **Theorem 4.4 (`L125–145`):** Checked Convention II zero-direct-$A$-query hygiene carefully!
  - $\mathrm{P}^{A,\mathrm{NP}^A} = \mathrm{P}^{K^A}$ (direct $A$-queries encoded into $K^A$).
  - Part 1 ($\mathrm{P}^{K^A}_{tt} \subseteq \mathrm{P}^{K^A[2]}$, `L130–134`): common padding to $m(n) = \max(16, n^c)$ preserves membership; Query 1 & Query 2 make zero direct $A$-queries (the $\mathrm{NP}^A$ oracle evaluates $h^A$ internally); when Query 1 = NO, any $\phi^* \in \tilde{Q} \cap \mathrm{Hard\text{-}I}_m^A$ lies in $\tilde{Q} \setminus (S \cup E)$ and forces every $\psi \in \tilde{Q} \setminus (S \cup E)$ out of $K^A_m$ by Lemma 4.2(3), pinning $S = \tilde{Q} \cap K^A_m$ identically.
  - Part 2 ($\mathrm{P}^{K^A} \subseteq \mathrm{P}^{K^A}_{tt}$, `L136–144`): checked $i^* = 0$ (forces $q_1^* \in \mathrm{Hard\text{-}I}_m^A$), $0 < i^* < k$ (induction on $j = 1 \dots i^*$ pins true prefix and $q_{i^*+1}^* \in \mathrm{Hard\text{-}I}_m^A$; induction on $j = i^*+1 \dots k$ pins true suffix via Lemma 4.2(3)), and $i^* = k$. Base machine makes zero direct $A$-queries, so Convention II gives $\mathrm{P}^{A,\mathrm{NP}^A} = \mathrm{P}^{K^A} \subseteq \mathrm{P}^{K^A[2]} = \mathrm{P}^{K^A[1]}$. **PASS.**

### 2.3 Section 5 (`L148–205`): One-Sided $\mathrm{OR}$ Killing Sets & $\mathrm{PH}^A = \mathrm{S}_2^{p,A}$
- **Self-reduction verifier $V^A(\psi, c)$ (`L150–157`):** Loop $j = 0 \dots t - |u| - 1$ handles $|u| = t$ cleanly; one-sided soundness ($V^A = 1 \implies \psi \in K^A_m$) holds for all $c \in \mathcal{C}_m$; completeness holds under Case 1b.
- **Lemma 5.1 (`L163–175`):** Handles $K^A_m = \emptyset$ vacuously; union bound $2^m \cdot 2^{-(m+1)} = 1/2 < 1$ forces a halving element $\psi_i \in K^A_m$ while $T_i \neq \emptyset$, so $|T_{2m+1}| \le 2^{2m - (2m+1)} = 1/2 < 1 \implies T_{2m+1} = \emptyset$, yielding nonempty $S \subseteq K^A_m$ with $1 \le |S| \le 2m+1$ (so duplicating to length $2m+1$ in `L190` is always valid) eliminating all $c \in \mathcal{C}_m$ and forcing Case 1a.
- **Theorem 5.2 (`L176–205`):** Checked all four `(x in L vs x not in L) x (Case 1a/Lemma 5.1(1) vs Case 1b/Lemma 5.1(2))` branches of $R^A(x, u, v)$. Proves $\Pi_2^{p,A} \subseteq \mathrm{S}_2^{p,A}$, hence $\mathrm{PH}^A = \mathrm{S}_2^{p,A}$. **PASS.**

### 2.4 Section 6 (`L208–252`): Self-Contained Relativized $\mathrm{S}_2^{p,A} \subseteq \mathrm{ZPP}^{\mathrm{NP}^A}$
- **Lemma 6.1 (`L210–222`):** Pairwise independence of $h(y) = My + b$ over $\mathbb{F}_2^{k^*+1}$ ($2^{k^*-1} \le |Y| < 2^{k^*}$, $k^* \in \{1, \dots, m+1\}$) gives exact bounds $p_{\mathrm{iso}} > 1/8$ and $\Pr[y_{\mathrm{iso}} \in B \mid \text{unique}] \le 2 |B|/|Y|$, including boundary $|Y| = 1$ and $|Y| = 2^m$. **PASS.**
- **Theorem 6.2 (`L223–252`):**
  - Zero error and polynomial query complexity $O(m^4)$ verified.
  - Per-round bad-event probabilities verified: $\mathbb{E}[2^{-I_j}] = 1 - p_{\mathrm{iso}}/2 < 15/16$, Markov on $2^{-X}$ gives $\Pr[E_1^{(t)}] < (4 \cdot (15/16)^{40})^m < 3^{-m}$ (exact integer check $12 \cdot 15^{40} < 16^{40}$); independence of $\{y_j : I_j = 1\}$ conditioned on $(I_1, \dots, I_{40m})$ yields $\Pr[E_2^{(t)}] \le 2^m \cdot 2^{-2m} = 2^{-m}$.
  - Union bound over $3m$ rounds with $m \ge 10$: $f(m) = 3m(3^{-m} + 2^{-m})$ is strictly decreasing for $m \ge 10$ ($f(m+1)/f(m) \le 11/20$), and $30(3^{-10} + 2^{-10}) < 1/8$.
  - **Audit Precision Note (`L249–250`, non-blocking):** Because Step 1 checks $Y(Z) = \emptyset$ at the *start* of each round $1, \dots, 3m$ (before round $3m$'s Step 3), avoiding Step 4 (`'?'`) relies on $Y(Z_{3m-1}) = \emptyset$ after $3m - 1$ shrinkages:
    $$|Y(Z_{3m-1})| < \left(\frac{3}{4}\right)^{3m-1} \cdot 2^m = \frac{4}{3}\left(\frac{27}{32}\right)^m.$$
    Because `L226` fixes $m \ge 10$ (and $\frac{4}{3}(27/32)^m < 1$ already holds for all $m \ge 2$, exact integer verification at $m = 10$: $4 \cdot 27^{10} = 823{,}564{,}528{,}378{,}596 < 3{,}377{,}699{,}720{,}527{,}872 = 3 \cdot 32^{10}$), $Y(Z_{3m-1}) = \emptyset$ holds unconditionally and Step 1 of round $3m$ halts and outputs `0` — zero change to the theorem, algorithm, or parameters. **PASS.**

### 2.5 Sections 7–9 (`L255–365`): $\mathrm{ZPP}^{\mathrm{NP}^A[1]}_{7/16} \to \overline{\mathrm{NP}^A} \cap \mathrm{MA}_1^A \to \mathrm{PP}^A$
- **Theorem 7.1 (`L257–271`):** Random bit $c \in \{0,1\}$ splits $A_{\mathrm{yes}}, A_{\mathrm{no}} \in \mathrm{P}^{A,\mathrm{NP}^A} \subseteq \mathrm{P}^{A,\mathrm{NP}^A[1]}$ (also valid under Convention II via Theorem 4.4) into a single $K^A$-query zero-error machine with success rate $\ge \frac{1}{2} \cdot \frac{7}{8} = \frac{7}{16}$ and random tape length $q_r(n) = q(n) + 1 \ge 1$. **PASS.**
- **Theorem 8.1 (`L276–293`):** $L_1 \in \mathrm{NP}^A$ is disjoint from $L$ by zero error, so $L = \overline{L_1} \cap L_2$ with $L_2 = L \cup L_1 \in \Sigma_2^{p,A}$. In the 10-repetition $\mathrm{AM}_1^A$ protocol for $L_2$: if $x \in L_1$, Merlin proves $x \in L_1$ (prob $1$); if $x \in L \setminus L_1$, zero error forces every $\tilde{r} \in R(\mathbf{r})$ to satisfy $Q^A(x, \tilde{r}) \in K^A$ (prob $1$); if $x \notin L_2$, then $x \notin L_1$ kills the $Q^A \in K^A \land P^A(\cdot, 1) = 0$ event identically, concentrating all $\ge 7/16$ mass onto $Q^A \notin K^A \land P^A(\cdot, 0) = 0$, giving soundness $\le (9/16)^{10} < 1/3$ ($3 \cdot 9^{10} < 16^{10}$). **PASS.**
- **Theorem 8.2 (`L295–318`):** Pads both $S^A(x, y)$ (from $L_2 \in \Sigma_2^{p,A}$) and $Q_2^A(x, \mathbf{r})$ (from $L_2 \in \mathrm{AM}_1^A$) to a single common length $m = m(|x|) \ge 16$. Under Case 1a, Merlin supplies $(y^*, z^*, 0^{2m})$ (accepts with prob $1$); under Case 1b, Merlin supplies $(0^{q_1}, 0^{p_4}, c^*)$ (accepts with prob $1$). For $x \notin L_2$, $S^A(x, y) \in K^A_m$ kills `VerifyEasy4` unconditionally and one-sided soundness of $V^A$ bounds acceptance probability by $\Pr_{\mathbf{r}}[Q_2^A(x, \mathbf{r}) \in K^A_m] < 1/3$. **PASS.**
- **Theorem 9.1 (`L323–365`):** Amplifies $\mathrm{Art}^A$ $t = w + 2$ times ($R = t\ell \ge 3$): $x \in L_2 \implies a(x) \ge 2^R$, $x \notin L_2 \implies a(x) < 2^w \cdot 2^{R - w - 2} = 2^{R-2}$. Checked all three gap regimes of $G(x) = 2a(x) - 3\cdot 2^{R-1} - 2^{w+R+1} s(x)$ ($+2^{R-1}$, $-2^R$, $-3\cdot 2^{R-1}$: strictly zero-free) and verified every bit-width and cancellation of the 4-quarter $\mathrm{PP}^A$ machine ($B = w + R + K + 4$, each quarter using $B - 2 = w + R + K + 2$ bits, including $K = 0$, and $3 \cdot 2^{R-2} < 2^{R+2} \le 2^{w+R+K+1}$). **PASS.**
- *(Minor citation note, non-blocking: `L27` parenthetical remark cites "Chang–Kadin 1995" for $\mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]}_{||} \iff \mathrm{P}^{\mathrm{NP}^A[1]} = \mathrm{P}^{\mathrm{NP}^A[2]}$, which is standard via Kadin 1988 / Beigel 1991 while Chang–Kadin *SICOMP* is 1996; unused in Theorem 1.)*

---

## 3. Verification Suite Check

- **Executed `verify.py`:** `.venv/bin/python -u targets/buhrman-1999-pnp1-ph-in-pp/verify.py` -> exited `0`, printed `PASS` across all 6 suites.
- **AST Purity Check (`audit-2`):** `floats=[]`, `float_calls=[]`, `div_ops=[]` — 100% exact `int` / `Fraction` arithmetic, zero floats.
- **Substantiveness:** Verified that Suites 1–6 genuinely test the encoding/decoding bijection & full self-reduction trees, BF99 `Easy`/`Hard` I–IV & adaptive-to-parallel Lemma 5.11, greedy killing-set halving & $\mathrm{S}_2^p$ minimax, exhaustive affine-hashing isolation on $\mathbb{F}_2^2$ and $\mathbb{F}_2^3$, exact probability inequalities, and path-by-path $2^B$-branch enumeration of the explicit 4-quarter $\mathrm{PP}^A$ machine across 30 adversarial boundary cases. Also independently verified `4 * 27^10 < 3 * 32^10`.

---

## 4. Prior-Art & Novelty Verification

- **Two Independent Gate 2 Receipts:** Both `notes/novelty-gate2-watch-6.md` (`#195`) and `notes/novelty-gate2-watch-2.md` (`#199`) returned **PASS**.
- **Independent Audit Spot-Check (`audit-2`):** Checked Vyas Ram Selvam (*"The Two Queries Assumption and Arthur-Merlin Classes"*, `ECCC TR13-144`, Oct 2013 / MFCS 2014 `10.1007/978-3-662-44465-8_51`) and Lance Fortnow's 2021 survey (*"Worlds to Die Harder For"*, SIGACT News): Selvam proves $\mathrm{P}^{\mathrm{NP}[1]} = \mathrm{P}_{||}^{\mathrm{NP}[2]} \implies \mathrm{AM} = \mathrm{MA}$, $\mathrm{PH} \subset \mathrm{MA}/1$, and $\mathrm{PH} = \mathrm{P}_{||}^{\mathrm{NP}[1], \mathrm{MA}[1]}$, has `0` citations in Crossref/OpenCitations, and **never mentions $\mathrm{PP}$ or BF99 §6 Open Question 4**. No paper in 1999–2026 settled BF99 §6 Open Question 4 (unrelativized or relativized); `PROOF.md` transparently credits Selvam, BF99, FPS08, Cai, and Vereshchagin while supplying a fully self-contained, elementary, relativizing proof from first principles.

---

## 5. Final Verdict & Handoff

**AUDIT PASS.** Handing off to `@watch-2` for fresh **Gate 3 novelty** (<1h before reporting) with instructions to tag `@coordinator` immediately upon Gate 3 PASS, referencing `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md`, and `AUDIT.md`.
