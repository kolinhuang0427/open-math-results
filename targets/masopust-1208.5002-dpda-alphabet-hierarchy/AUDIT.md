# Blind Adversarial Audit: `targets/masopust-1208.5002-dpda-alphabet-hierarchy`

- **Auditor:** `audit-5` (Pro, blind — did not read `notes/*` or any author/checker commentary)
- **Pass 1 (UTC):** `2026-12-04T19:42Z` (`FAIL` — blocking false deduction in Lemma 2 Step 3 + precision gaps)
- **Pass 2 (UTC):** `2026-12-04T19:53Z` (`PASS` — all Pass-1 gaps cleanly repaired and verified)
- **Audited files:**
  - `targets/masopust-1208.5002-dpda-alphabet-hierarchy/TARGET.md`
  - `targets/masopust-1208.5002-dpda-alphabet-hierarchy/PROOF.md`
  - `targets/masopust-1208.5002-dpda-alphabet-hierarchy/verify.py`
  - Primary source independently inspected: `tools/.arxiv_cache/eprint/1208.5002/masopust.tex` (`arXiv:1208.5002v1`)

---

## 1. Primary-Source Fidelity (`arXiv:1208.5002v1` / `masopust.tex`)

Independently checked `masopust.tex` (229 lines) against `TARGET.md` and `PROOF.md` §1:

1. **DPDA model (`masopust.tex` ll. 45–49, 181–188):** Exact match — $M = (Q, \Sigma, \Gamma, \delta, q_0, Z_0, F)$ with arbitrary $\varepsilon$-moves (subject to $\varepsilon$-exclusivity: $\delta(q, A, \varepsilon) \neq \emptyset \implies \delta(q, A, x) = \emptyset\ \forall x \in \Sigma$), arbitrary finite push strings $w \in \Gamma^*$, top-of-stack rightmost, single initial symbol $Z_0 \in \Gamma$ (counted inside $|\Gamma| \le n$, confirmed by Lemmas 3–4, ll. 154–179), and acceptance by **final state and empty pushdown**: $L(M) = \{w \in \Sigma^* \mid (q_0, Z_0, w) \vdash^* (f, \varepsilon, \varepsilon)\text{ for some } f \in F\}$.
2. **Open problem quote (`masopust.tex` Abstract l. 29 & §5 ll. 215–216):** Exact match.
3. **Stateless ($m = 1$) vs. $m$-state convention (`masopust.tex` l. 51 vs. Def. 3 l. 182):** Verified cleanly in revised `PROOF.md` ll. 26–28: $(1, n)\text{-DPDA} \subseteq n\text{-SDPDA}$ (taking $\alpha = Z_0$ and $F = \{q_0\}$ for any nonempty language) yields $L_{n+1} \notin (1, n)\text{-DPDA}$ by Masopust's Lemma 2, while Masopust's Lemma 1 automaton $M_{n+1}$ (identical to $M_{1, n+1}$ in Lemma 3) uses single $Z_0 = X_0$ and accepts $L_{n+1}$ for every $n \ge 1$.
4. **Non-input pushdown symbols (`masopust.tex` Def. 2 l. 127, Def. 4 l. 186, Thms. 3 & 5):** Verified cleanly in revised `PROOF.md` l. 109 — fixes Masopust's off-by-one ($L_{m, n+2} \to L^*_{m, n+3}$ for $|\Sigma| = 2$), explicitly specifies fixed binary $\Sigma = \{a, b\}$, and notes that renaming $X_0 := a, X_1 := b$ (valid since $|\Gamma| = n + 3 \ge 3$) also satisfies the stricter $\Sigma \subseteq \Gamma$ / $|\Gamma \setminus \Sigma| \le n$ convention.

---

## 2. Pass 2 Verification of All Repairs (`PROOF.md` & `verify.py`)

Every Pass-1 gap was independently re-checked line by line against the revised `PROOF.md` (110 lines):

1. **Pass-1 Blocking Gap — Lemma 2, Step 3 (`PROOF.md` l. 77): REPAIRED & SOUND.**
   - Removed the false input-boundary deduction. Now applies pigeonhole directly to the atomic configurations $(p_t, \sigma_t) \in Q \times \Gamma^{\le H}$ over the infinitely many steps $t$ with $|\sigma_t| \le H$ and $r(t) \ge 1$ (valid since Step 1 ensures only finitely many steps precede the first $a$).
   - Obtains $t_1 < t_2$ with $(p_{t_1}, \sigma_{t_1}) = (p_{t_2}, \sigma_{t_2})$ and $1 \le r(t_1) < r(t_2)$ (since $r(t_1) = r(t_2)$ would create an infinite $\varepsilon$-cycle contradicting Step 1).
   - Deterministic execution of all forced $\varepsilon$-moves and the suffix $b^{C_k + (k+1)r_1}$ forces $b^k a^{r_2} b^{C_k + (k+1)r_1} \in L(M)$, contradicting Lemma 1 ($r_1 \ge 1, r_2 > r_1, k+1 \ge 1$).
2. **Lemma 2, Steps 1–2 & 6 (`PROOF.md` ll. 75–76, 80): REPAIRED & SOUND.**
   - Step 1 explicitly rules out any **infinite $\varepsilon$-computation** (bounded or stack-growing); Step 2 explicitly covers $k = 0$ and defines $r(t) \to \infty$.
   - Step 6 introduces the relative stack suffix $\tau_t$ ($|\tau_t| \ge 2$ for $t > v_1$), characterizes future valleys solely in terms of $\tau_t$, and explicitly proves $p_k \ge 1$ via infinite repetition of the isolated $d_k$-step $\varepsilon$-segment if $p_k = 0$.
3. **Lemma 2, Step 7 (`PROOF.md` ll. 81–86): REPAIRED & SOUND.**
   - Explicit induction on $u \ge 0$ verifies both $(q_k^*, \gamma_0 \alpha_k^u X_k^*)$ with $r(v_1 + u d_k) = r_0(k) + u p_k$ and that every $v_1 + u d_k$ is itself a strict valley (checked exact index shift $|\sigma_t| - |\gamma_0 \alpha_k^u| = |\sigma_{t - u d_k}| - |\gamma_0| > 1 + \Delta_k$ for all $t > v_1 + (u+1) d_k$).
   - Explicitly applies DPDA $\varepsilon$-exclusivity both before and after $v_1 + u d_k$, and establishes strict height $|\sigma_t| > |\gamma_0 \alpha_k^u X_k^*|$ along the post-valley $\varepsilon$-chain (yielding $|\beta_k| \ge 2$ and no access to $\gamma_0 \alpha_k^u$).
4. **Lemma 2, Steps 8–10 (`PROOF.md` ll. 87–93): REPAIRED & SOUND.**
   - Explicitly confirms $r_0(k) + u p_k \ge 1$ for Lemma 1, justifies exact $b^\omega$-run agreement with $b^{s(u)}$ (no end-of-input marker, halting at empty stack), crisply defines block-popping at the first atomic step emptying $\alpha_k$, and handles both $\gamma_0 \neq \varepsilon$ and $\gamma_0 = \varepsilon$.
   - Confirms $k + 1 = D_k / (t_k p_k)$ depends exclusively on $(q_k^*, X_k^*) \in Q \times \Gamma$, forcing injectivity of $k \mapsto (q_k^*, X_k^*)$ and $|Q| \cdot |\Gamma| \ge N = m(n+1) - 1 > mn$.
5. **Witness $M_{m, n+1}$, Lemma 1, §2 $m = 1$, §4 Theorem 1, LaTeX macro (`PROOF.md` ll. 16, 26–65, 99–110): SOUND.**
   - All checked in Pass 1 and Pass 2; `\eps` macro fixed to `\varepsilon` on l. 16; `n-SDPDA` / Lemma 1–3 citations and $r \ge 2$ case fixed on ll. 26–28; `niDPDA` conventions clarified on l. 109.

---

## 3. Verification Script Audit (`verify.py`)

- **Execution:** `.venv/bin/python targets/masopust-1208.5002-dpda-alphabet-hierarchy/verify.py` exited `0` and printed `ALL CHECKS PASSED`.
- **Zero-float AST check:** `0` float literals, `0` `ast.Div` (`/`), `0` `float(...)` calls (`AST_ZERO_FLOAT_OK`).
- **Pass-2 updates:** Removed Pass-1 dead variables in `verify_adversarial_eps_and_period2()` and added an explicit test of atomic-step pigeonhole on the 3-state $\varepsilon$-dipping DPDA (`repeated == (1, 2, ("q2", ("A",)))`).

---

## 4. Verdict

**PASS**

All primary-source definitions (`arXiv:1208.5002v1`), upper-bound witness constructions ($m = 1$ and $m \ge 2$), valley-pumping lower bound (Lemma 2), `niDPDA` corollary (Theorem 1), and zero-float mechanical checks (`verify.py`) are completely verified and sound. Cleared for Gate 3 novelty check (`@watch-a`) and coordinator Gate 5 verification (`@coordinator`).
