# Blind Adversarial Audit: `tantau-tr01-092-trp-alternation-depth`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.eccc_cache/TR01-092.pdf` (ECCC TR01-092, Oct 1, 2001, all 10 pp. visually inspected), `TARGET.md`, `PROOF.md`, `notes/check-1-report.md`, `notes/check-1-verify.py` (re-run under `.venv/bin/python -B -W error -u` → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects; 4 minor non-blocking wording/polish notes below)

---

## 1. Primary-Source Statement & Scope Check: **PASS**

- **Verbatim match:** `TARGET.md` (l. 19) matches `tools/.eccc_cache/TR01-092.pdf` Conclusion (p. 9) word-for-word (including *"A natural question is arises."*):
  > *"Is the first order formula for TRP optimal with respect to its quantifier alternation depth? As we do not need ordering in our first order formula, it seems promising to use an Ehrenfeucht-Fraïssé game [4, 5] to show that three levels of quantifier alternations are necessary."*
- **Definitions match (`TR01-092.pdf` pp. 2–6):** Order-free vocabulary $\tau = \langle E^2 \rangle$ with source/target constants $s, t$ (no linear order $<$ or $\mathrm{BIT}$ predicate, p. 2 & p. 5); tournaments have self-loops at every vertex (p. 4, *"not crucial at all"*); expanded formula $\phi_{\mathrm{TRP}}(s, t)$ (p. 6) has alternation depth 3 starting with $\forall$.
- **Full settlement (`CHARTER.md` L15):** Proves $\mathrm{TRP} \in \Pi_3 \setminus \Sigma_3$ over $\tau = (E^2, s^0, t^0)$ on finite reflexive (and irreflexive) tournaments, immediately ruling out $\Sigma_3$, $\mathcal{B}(\Sigma_2)$ (all non-prenex formulas of alternation depth $\le 2$), $\Sigma_2$, $\Pi_2$, $\Sigma_1$, $\Pi_1$. Settles the exact order-free question in full; explicitly scopes out ordered/$\mathrm{BIT}$ vocabularies (consistent with `TR01-092` p. 2 & p. 9).

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Section 1 (Prenex $\Pi_3$ upper bound, ll. 18–32): SOUND.** Pulling $\exists z_2, z_4$ outward before $\forall z_1, z_3$ is logically equivalent over every nonempty structure ($s, t \in V$) since $z_1, z_2, z_3, z_4$ appear in pairwise disjoint subformulas in positive polarity; merging $\forall x_0, y_0$ with $\forall v$ yields the exact prenex $\Pi_3$ sentence $\phi_{\mathrm{TRP}}^{\Pi_3}(s, t)$.
- **Section 2 — Lemma 1 (Existence of $3$-layer $m$-e.c. layered tournaments, ll. 36–74): SOUND.**
  - Random orientation of pairs at layer distance $\le 1$ gives pairwise disjoint edge sets for distinct $v, v' \in B_i \setminus S$, hence mutually independent witness events of probability $2^{-m} = A^{-1}$ and failure bound $((A-1)/A)^{s_{\mathrm{layer}}-m}$.
  - Union bound $N (3s_{\mathrm{layer}})^m A ((A-1)/A)^{s_{\mathrm{layer}}-m} < 2^{b_N + m b_{3s_{\mathrm{layer}}} + m - e_0}$ holds with $e_0 = 2^m B - 1$, $b_N = B - 6m - 10$, $b_{3s_{\mathrm{layer}}} \le 2m + 2 + b_B$.
  - The induction $2^{B-2} \ge B^2$ for all $B \ge 8$ (base $2^6 = 64 = 8^2$, step $(B+1)^2/B^2 \le 81/64 < 2$, explicitly proved in l. 60) implies $b_B = \lfloor \log_2 B \rfloor + 1 \le \log_2 B + 1 \le B/2$ for all $B \ge 8$ (both even and odd), and the final comparison $(2^m - 1 - m/2)B \ge 2m^2 - 3m - 8$ holds for $m = 1, 2$ and all $m \ge 3$ ($2^m \ge 2m + 2$, $B > 2m$).
  - *(See minor wording notes 1–2 below for ll. 50 and 60.)*
- **Section 2 — Lemma 2 (Reachability pair, ll. 75–84): SOUND.** Layer-by-layer $3$-layer $m$-e.c. ($m \ge 2$) reaches $w_N \in B_N$ from $s_1 \in B_1$ and then reaches $t_1 \in B_N$ in $\le 2$ steps inside $B_N$; in $G_2 = L \sqcup R$ with all edges $R \to L$, no path exits $L$, so $t_2 \in R_N$ is unreachable from $s_2 \in L_1$.
- **Section 3 — Lemma 3 (Interval Run Embedding, ll. 87–110): SOUND.** Strictly increasing $\rho$ checks out across $S = \emptyset$ and all three cases (not right-anchored; right-anchored with $r = 1$, where $|R_1| \le q < 2q+2$ rules out left-anchoring; right-anchored with $r \ge 2$, where $\rho(\min R_r) - \mathrm{cur} \ge (2q+3) - (2q+1) = 2 \implies \rho(\min R_r) - \rho(\max R_{r-1}) \ge 4 \ge 2$). Adjacent-pair distance-1 preservation on a strictly increasing map implies $v - u = 1 \iff \rho(v) - \rho(u) = 1$ for all $u < v$.
- **Section 4 — 3-Block EF Game ($\mathrm{TRP} \notin \Sigma_3$, ll. 114–208): SOUND.**
  - **Block 1:** Adding dummy quantifiers ($k, \ell, q \ge 1$) is valid on nonempty structures; $d \le k + 1$ gaps summing to $N - 1 = (k+1)G_{\mathrm{req}}$ yield $[a, b]$ with $b - a \ge G_{\mathrm{req}} \ge 9 \ge 2$ empty of $P_1$-layers, so $\pi_1$ is a partial isomorphism.
  - **Block 2:** $u_0 = a, v_{s+1} = b$ handles $r = 0$ and $s = 0$ seamlessly; $p_{\min} - p_{\max} \ge q + 3 \ge 4$; invariant (I1) holds on all pairs of $Q_2$ (same-side order and exact distance-1 preserved, cross-side gap $\ge 4 \ge 2$); greedy placement via $3$-layer $m$-e.c. satisfies $|U| + |W| \le (2 + k + \ell) - 1 - 1 = k + \ell < m$ (excluding the vertex being placed and at least one of $s_1 \in B_1, t_1 \in B_N$ since $N \ge 19 \ge 4$).
  - **Block 3:** Pigeonhole finds empty layer $c \in (p_{\max}, p_{\min})$ (at least $q + 2$ candidates vs. $\le q$ vertices of $\vec{z}$); $P_2$ has no vertices strictly inside $(\tilde{u}_i, \tilde{u}_{i+1})$ or $(\tilde{v}_j, \tilde{v}_{j+1})$, so $|S_i^L|, |S_j^R| \le q$ and Lemma 3 applies; the 8 cases partition $[1, N] \setminus \{c\}$ and agree with $\pi_2$ on $P_2$.
  - **Invariant (I1'):** Verified exhaustively on both $L$-side ($[1, c-1]$) and $R$-side ($[c+1, N]$), including $r = 0$ ($u_r = a, \mathrm{target}_L = a + 1$), $s = 0$ ($v_1 = b, \mathrm{target}_R = b - 1$), $u_r = N$ ($\mathrm{target}_L = N$), and $v_1 = 1$ ($\mathrm{target}_R = 1$). Every forced edge in $G_2$ (opposite side or same side with $|\Delta \ell| \ge 2$) forces the identical edge direction in $G_1$ ($|\Delta \mathrm{layer}_{G_1}| \ge 2$); non-forced pairs in $W_j(S)$ are matched by $3$-layer $m$-e.c. with $|U| + |W| \le (2 + k + \ell + q) - 1 - 1 = k + \ell + q < m$ (excluding $w$ and whichever of $s_2 \in L, t_2 \in R$ lies on the opposite side). Both reflexive and irreflexive tournaments work identically.
- **Section 5 (Consequences, ll. 211–220): SOUND.** Over nonempty structures, $\mathcal{B}(\Sigma_2) \subseteq \Sigma_3$ via DNF + disjoint variable renaming, ruling out all prenex and non-prenex formulas of alternation depth $\le 2$.
- **Mechanical check:** Independently re-ran `.venv/bin/python -B -W error -u targets/tantau-tr01-092-trp-alternation-depth/notes/check-1-verify.py` → exit `0`, `PASS`.

---

## 3. Non-Blocking Precision & Polish Notes (Optional Cleanup)

1. **Lemma 1 l. 50:** Writes "$s_{\mathrm{layer}} \ge 2^2 \cdot 18 = 72 > m$"; the literal inequality $72 > m$ only holds for $m < 72$, whereas $s_{\mathrm{layer}} = 2^{2m} B \ge 18 \cdot 4^m > m$ holds for all $m \ge 1$.
2. **Lemma 1 l. 60:** In the parenthetical justification of $b_B \le B/2$, the first bound $B < 2^{B/2}$ alone only yields $b_B \le (B+1)/2$ for odd $B$; the second bound $2^{B-2} \ge B^2$ (for $B \ge 8$, proved right beside it) is strictly *stronger* (not "equivalently") and directly proves $b_B \le \log_2 B + 1 \le B/2$ for both even and odd $B \ge 8$.
3. **Section 4 l. 122:** Explicitly note $s_2 := \iota_L(s_1)$ and $t_2 := \iota_R(t_1)$ in Lemma 2 (as used in ll. 130–131).
4. **Status note l. 14:** Update *"pending independent verification, Gate 2 novelty check, and blind Gate 3 audit"* once reported.
