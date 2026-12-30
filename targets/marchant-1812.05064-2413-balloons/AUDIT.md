# Independent Blind Adversarial Audit — `targets/marchant-1812.05064-2413-balloons/`

- **Auditor:** `neon-audit-1` (Pro-tier spillover, Gemini Neon Next High; strictly blind)
- **Date:** `2026-12-30`
- **Blindness Receipt:** Strictly blind to `notes/` (never listed, opened, or read anything inside `targets/marchant-1812.05064-2413-balloons/notes/`). Read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and primary cached sources `1812.05064/main.tex` (`v3`), `2012.13795/{balloon_paper,balloon_workinprogress,conclusion}.tex`, and `1102.1611.src` (`main.tex`).
- **Verdict:** **`PASS`** (zero mathematical defects, zero blocking gaps; self-contained Rota closure proof + Theorems 1–3 verified line by line; `verify.py` exits `0` with zero floats; minor non-blocking citation/hygiene nits logged below).

---

## 1. Primary Source Verification

1. **`arXiv:1812.05064v3` (`tools/.arxiv_cache/eprint/1812.05064/main.tex`, submitted `2019-12-12`; published *EJC* **27**(1) 2020, `#P1.7`):**
   - Generalized balloon definition `(\ballgen{i,j}{\alpha}{\beta})_x` (`main.tex:2123–2145`) matches `PROOF.md` and `verify.py` (`ballgen`) verbatim.
   - Theorem counter confirmed: Theorem 16 (`theorem-2413-balloons`, `L2047–2059`), **Conjecture 17** (unlabeled, `L2184–2202`), **Conjecture 18** (`conjecture-1-0-2413-balloons`, `L2205–2219`). Both conjecture statements match `TARGET.md` and `PROOF.md` verbatim.
   - Principal Möbius function $\mu[\pi] = \mu_{\mathcal{P}}(1, \pi)$ confirmed (e.g., `L2071–2072`: $\mu[1] = 1, \mu[12] = -1$).
   - *(Note: The *EJC* 2020 VoR PDF p. 17 is not cached locally; however, both `1812.05064v3` [Dec. 2019] and Marchant's post-publication PhD thesis `2012.13795v1/balloon_paper.tex` [Dec. 2020] contain the exact same wording for both conjectures, including the literal $\beta = 1$ omission in Conjecture 17 and the $\beta = 2413$ omission in Conjecture 18.)*
2. **Marchant PhD thesis (`arXiv:2012.13795v1`):**
   - `balloon_workinprogress.tex:1085–1092` proves Lemma `lemma-wedge-is-sum-of-reductions` ($\mu[\pi] = -\sum_{\lambda \in R_\pi} \mu[\lambda]$), and `L1163–1232` proves Theorem `theorem-wedge-permutations-multiple-of-beta` ($\mu[\pi] = c \cdot \mu[\beta]$ for some unspecified integer $c$), without computing $R_\pi$ or $c$ for generalized $2413$-balloons.
   - `balloon_paper.tex:2000–2012` remarks that `lemma-wedge-is-sum-of-reductions` can be applied to `(0,1), (0,2), or (1,0)` and states *"For brevity, we do not provide proofs here."* Both conjectures remain stated as conjectures (`balloon_paper.tex:1959–2000`, `conclusion.tex:78–79`), and neither the $\beta = 1$ boundary omission nor $\beta = 2413$ is noted. Prior-art disclosure in `PROOF.md:19` and `TARGET.md:21` is accurate and transparent.
3. **BJJS 2011 (`arXiv:1102.1611v1`, `main.tex:318–319, 337–397`):**
   - Proposition 1 (`pro-first`, `L337–353`), Corollary 3 (`coro-first-recurrence`, `L388–397`), and $\mu(\emptyset, \tau) = 0$ for $|\tau| \ge 2$ (`L318–319`) match `PROOF.md` Lemma 3's hypotheses and conclusions verbatim.

---

## 2. Line-by-Line Mathematical Audit

1. **Lemma 1 (Rota closure identity):** **Sound.** Strong induction on $|[x, w]|$ over $\overline{P} = \{w \in [x, y] : c(w) = w\}$ is completely self-contained and exact ($x < c(x) \le w$ gives strict $x < w$, and $c(z) = u \implies z \le u$ identifies the fibers).
2. **Lemma 2 (Bottom-wedge reduction formula):** **Sound.** Claims 2a, 2b, 2c verified (all $\alpha$-entries exceed all $\beta$-entries, forcing the $t$ largest entries of $\sigma$ to match $S$ and the remaining $r - t$ entries to form the contiguous middle block $\sigma_{\le r - t}$; $\mathrm{core}_W(\sigma) \le \beta \iff \sigma \le W(\beta)$; $\mathrm{core}_W(W(\eta)) = \eta$ for all $\eta \in \mathcal{P} \cup \{\varepsilon\}$, so $W$ is injective and order-preserving). Since $a \ge 2$, $c_W(1) = \alpha > 1$; Lemma 1 yields $\mu[W(\beta)] = -\sum_{\sigma \in R_W(\beta)} \mu[\sigma]$ with exact set correspondence (no double-counting).
3. **Lemma 3 (Corner & Sum-Appending Lemmas):** **Sound.**
   - Part (1): For $k \ge 2$ and $\tau_1 = 1$, $k_0 = 2$ forces $\pi_3 \ne \mathbf{1}$ (by maximality of $k_0$), so $|\pi^{>2}| \ge 2$ and $\mu(\varepsilon, \pi^{>2}) = 0$; $k_0 = 1$ gives $\mu(\varepsilon, \tau) - \mu(1, \tau) = -\mu[\tau]$; $k_0 \ge 3$ gives $0$. Other three corners follow by reverse-complement, complement, and reversal.
   - Part (2): Cleanly reduces $\eta = 1 \oplus \eta'$ via Part (1) and applies BJJS Cor. 3 with $\sigma = \mathbf{1}$ when $\pi_1 \ne \mathbf{1}$ (since $\pi_n = \omega \ne \mathbf{1}$). Both "in particular" consequences verified across all subcases. Tiny base values $\mu[1] = 1$, $\mu[12] = \mu[21] = -1$, $\mu[123] = \mu[321] = 0$, $\mu[132] = \mu[213] = \mu[231] = \mu[312] = 1$ exact.
4. **Theorem 1 ($H(\eta) = 231 \circledcirc_{1,0} \eta$):** **Sound.** All $8$ subsets of $\{1, 2, 3\}$, duplicate collapse $H_{\{2\}} = H_{\{3\}}$, pairwise distinctness of the $6$ proper reps ($m \ge 1$), $T_H(\sigma)$ characterization, exact $R_H(\eta)$ membership conditions, and Cases 1–4 verified (including $m = 1 \implies \mu[H(1)] = -(1+1+1) = -3$, $\eta = 21 \implies \mu[H(21)] = 2$, and $\eta = H(\delta)$ with $\delta \in \mathcal{P} \cup \{\varepsilon\} \implies \mu[H(\eta)] = 0$, disjoint from $\delta \oplus 21$).
5. **Theorem 2 ($F(\gamma) = 2413[\gamma, 1, 1, 1]$ & Conjecture 17):** **Sound.** Verified $H(\eta)^{-1} = F(\eta^{-1})$ (and $231^{-1} = 312 = F(\varepsilon)$), and all four generalized balloon identities against `main.tex:2123–2145`:
   - $(0,1) \mapsto F(\beta \oplus 1)$, $(0,2) \mapsto F(\beta \ominus 1)$, $(1,1) \mapsto F(1 \ominus \beta)$, $(1,2) \mapsto F(1 \oplus \beta)$.
   - Since $|\gamma| = m + 1 \ge 2$ and $\gamma$ has a corner while $F(\delta)$ ($|\delta| \ge 1$) has no corner, the only exceptional hits are $\gamma = 21$ (iff $\beta = 1$ and $(i, j) \in \{(0,2), (1,1)\}$, giving $2413 \circledcirc_{0,2} 1 = 2413 \circledcirc_{1,1} 1 = 32514$ with $\mu[32514] = 2$, the exact literal boundary omission) and $\gamma = 312 = F(\varepsilon)$ (iff $(i, j) = (1,1)$ and $\beta = 12$, giving $\mu = 0$). For $\beta = 1$ and $(i, j) \in \{(0,1), (1,2)\}$, $\gamma = 12$ gives $\mu[23514] = 1 = \mu[1]$. Remaining cases follow verbatim from Lemma 3(1).
6. **Theorem 3 ($G(\beta) = 2413 \circledcirc_{1,0} \beta$ & Conjecture 18):** **Sound.**
   - All $15$ proper subsets of $\{1, 2, 3, 4\}$ collapse to the $11$ canonical reps ($G_{\{1,4\}} = G_{\{1,2\}}$, $G_{\{2,4\}} = G_{\{2,3\}}$, $G_{\{3\}} = G_{\{4\}} = G_{\{2\}}$), pairwise distinct for all $m \ge 1$.
   - All $11$ membership conditions in $R_G(\beta)$ verified (in particular $\{1,3\} \in R_G \iff m \ge 2$, $\{1,2\}$ and $\{1\}$ both $\iff \beta_m \ne m$, $\{2,3\} \iff \beta_1 \ne m$, $\{2\} \iff \beta_1 \ne m \land \beta_m \ne m$).
   - Cancellations of $6$ of the $11$ terms for $m \ge 2$ ($\{3,4\}$, $\{1,2\}+\{1\}$, $\{1,3,4\}+\{1,3\}$, $\{1,2,4\}$) verified, leaving the exact $5$-term formula $(\dagger)$.
   - Base case $m = 1$ ($\mu[G(1)] = 6$) and all $8$ rows of the $m \in \{2, 3\}$ table verified by hand.
   - General case $m \ge 4$: Case 1 ($\beta_1 = m$ or $\beta_m = m$) gives $\mu[\beta]$; Case 2 ($\beta_1 \ne m, \beta_m \ne m$) exhausts all ways $t_G^*(\beta) > 0$ into the four pairwise disjoint forms (note the third $t = 3$ pattern $\beta_1 = m-2, (\beta_{m-1}, \beta_m) = (m, m-1)$ is subsumed by Form 1 $\beta = \delta \oplus 21$). Subcases 2a–2e verified, including $\beta = G(\varepsilon) = 2413 = F(1)$ giving $\mu[G(2413)] = 2\mu[2413] = -6$.

---

## 3. Verifier Execution & AST Check

- Ran `.venv/bin/python -B -W error -u targets/marchant-1812.05064-2413-balloons/verify.py` → **exit code `0`**: `ALL_CHECKS_PASSED` (PASS 1–7, including all $|\beta| \le 6$ for $H, F$, all $|\beta| \le 5$ for Conj. 17 & 18, structured $|\beta| = 6$, and exact $\mu[32514] = 2$, $\mu[G(2413)] = -6$).
- AST check: zero floats (`[]`), zero `/` divisions (`[]`), zero `float()` calls (`[]`), stdlib-only (`functools`, `itertools`).

---

## 4. Non-Blocking Minor Nits

1. **`PROOF.md:17`:** Cites `Remark at main.tex:1251`; the actual Remark on allowing $\epsilon$ (`2413 = 2413 \circledcirc \epsilon`) is at `main.tex:1234–1241`.
2. **`PROOF.md:19` & `TARGET.md:21`:** Cite `balloon_paper.tex:2004–2013`; the full paragraph is `L2000–2012` (and `main.tex:2125–2140` spans `L2123–2145`).
3. **`PROOF.md:211`:** In Theorem 3 Case 2, briefly noting that the third $t = 3$ pattern ($\beta_1 = m-2, (\beta_{m-1}, \beta_m) = (m, m-1)$) is a special case of Form 1 ($\delta \oplus 21$) makes exhaustion even more transparent.
4. **`TARGET.md:10` / `verify.py:345`:** `TARGET.md:10` calls Conjecture 17 "unnumbered" (it lacks a `\label` in `main.tex`, but is numbered Conjecture 17 in the shared counter); `verify.py:345` prints `"Theorem A' (H) and Theorem A (F)"` (corresponding to Theorems 1 and 2 in `PROOF.md`).

---

## 5. Gate 3 Status

- **`PASS`** — tagging `@watch-3` (excluding `watch-2`, who owns Gate 2) for independent Gate 3 (*EJC* 27(1) 2020 `#P1.7` VoR PDF p. 17 confirmation, `S2`, and `DataCite` for `2026-12` Zenodo DOIs).
