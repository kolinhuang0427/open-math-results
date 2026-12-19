# Blind Adversarial Audit: `begj-tr98-035-gen-col-regular-res`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T00:56Z
- **Verdict:** **`PASS`** (0 blocking defects; 2 minor non-blocking precision notes recorded below)
- **Files audited:**
  - Primary source: `tools/.eccc_cache/TR98-035-siam4.txt` (extracted from `TR98-035-siam4.pdf`, BEGJ00 *SIAM J. Comput.* 30(5):1462–1484, 2000: §2.1.1 regular resolution ll. 149–150, §3.1 parameter regime ll. 431–433, §4 clauses (4.1)–(4.7) & open problem ll. 940–976, 1045–1052)
  - Target statement: `targets/begj-tr98-035-gen-col-regular-res/TARGET.md`
  - Proof: `targets/begj-tr98-035-gen-col-regular-res/PROOF.md`
  - Independent checker artifacts: `targets/begj-tr98-035-gen-col-regular-res/notes/check-1-report.md`, `targets/begj-tr98-035-gen-col-regular-res/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`TR98-035-siam4.txt` ll. 942–975, 1045–1050):** Every clause of $\mathrm{Gen}(\vec{p}, \vec{q}) \cup \mathrm{Col}(\vec{p}, \vec{r})$ (Eqs. (4.1)–(4.7)), the definition of regular resolution (no variable resolved twice on any root-to-leaf path), the parameter regime $n = \binom{d+1}{2} d^{28} + 2$ ($d = \Theta(n^{1/30})$), and the verbatim open problem quote on printed p. 1477 match `TARGET.md` and `PROOF.md` word-for-word.
- **Full settlement (`CHARTER.md` L15):** Unconditional negative resolution proving $|\pi| \ge 2^{\lfloor d / 2^{45} \rfloor} = 2^{\Omega(d)}$ for every regular resolution refutation $\pi$ of $\mathrm{Gen}(\vec{p}, \vec{q}) \cup \mathrm{Col}(\vec{p}, \vec{r})$ whenever $d \ge 1$ and $n \ge \lfloor d / 16 \rfloor + 2$ (hence $2^{\Omega(n^{1/30})}$ in BEGJ00's regime, ruling out polynomial-size regular resolution refutations), plus Corollary 2 proving the same $2^{\lfloor d / 2^{45} \rfloor} = 2^{\Omega(d)}$ regular resolution lower bound for the dense un-obfuscated pyramid stone formula $\mathrm{Stone}(\mathrm{Pyr}_d, [m])$ ($m \ge \lfloor d / 16 \rfloor$, Vinyals–Elffers–Johannsen–Nordström, *SAT 2020*).

---

## 2. Line-by-Line Adversarial Verification

### Section 3: Restrictions & Regularity (Lemmas 3.1–3.3, ll. 57–87)
- **Lemma 3.1 (ll. 61–78):** Bottom-up restriction mapping preserves exact leaf clauses $A|_\rho \in F|_\rho$, regularity, and $|\pi|_\rho| \le |\pi|$; top-down Forgotten-Variable Property (if $y \in \mathrm{Dom}(\sigma) \setminus \mathrm{vars}(C_\nu)$, then $y$ never re-enters any descendant clause $C_{\nu'}$, else the first re-entry edge must pivot on $y$, contradicting regularity) is airtight.
- **Lemma 3.3 (ll. 83–86):** Optimal decision-tree depth decreases by at most $1$ per query. Airtight.

### Section 4: Punctured Pyramid Pebbling & Contour Bounds (Lemmas 4.2–4.4, ll. 90–198)
- **Lemma 4.2 (ll. 103–130):** Complete self-contained induction proving $\mathrm{Peb}^*(G, U) \le \mathrm{depth}(\mathrm{Peb}(G, U)|_{x_s = 1}) + 1$. Checked base case $k = 0$ ($\mathrm{Pred}_G(s) \setminus U = \emptyset \implies P_1 = \{s\}$), Case A (no $v \leadsto s$ path in $G \setminus U$, restricting $D_t$ to $W$), and Case B ($V[v]$ downward-closed, $\beta(x_s) = 1$, DAG acyclicity ruling out $u_{r-1} \in V[v] \setminus \{v\}$, pebbling $G[v]$ with $\le k$ pebbles, clearing to $\{v\}$, then pebbling $(G, U \cup \{v\})$ with $\le k + 1$ pebbles). Completely airtight.
- **Lemma 4.3 (ll. 142–171):** Discrete outer-boundary contour lemma on rotated triangle $T_d$.
  - Part (1) single cycle via left-first rule + pinch-vertex beveling verified even in the presence of finite holes $\widetilde{R} \setminus R$ (see Minor Note 1: since no hole square can be $4$-adjacent to $F_\infty$, $E_{\mathrm{out}} = \partial \widetilde{R}$ and every case of the left-first rule yields the exact bijection and single cycle).
  - Parts (2)–(4): North/West edges have right-squares in $K \subseteq T_d$ (at most 2 hits per square), giving $|S(\Gamma_0)| \ge (L + 2)/4$ ($L \ge 2, 1 \le x_{\mathrm{start}} \le L - 1$) and open-path contour $L \ge (d - 1)/2$, $|S(\Gamma)| \ge L/4$. Completely airtight.
- **Lemma 4.4 (ll. 172–198):** Exact Peierls union bounds $\Pr[\mathcal{B}_1] \le 12/3721$ and $\Pr[\mathcal{B}_2] \le \frac{8d}{3}(3/4)^{\lceil(d-1)/2\rceil} < 1/30$ for $d \ge 60$ (total $< 1/10$); deterministic pebbling transition at $t^* \to t^* + 1$ forces placement at $(a_0, b_0) \in H_d$ (see Minor Note 2), yielding $\mathrm{Peb}^*(\mathrm{Pyr}_d, U) \ge (d - 1)/16$ and $\mathrm{depth}(\mathrm{Peb}(\mathrm{Pyr}_d, U)) \ge (d - 17)/16 > d/24$. Airtight.

### Section 5: Non-Injective Random Restriction & Clause Survival (Lemmas 5.1, 5.3, 5.4, ll. 201–326)
- **Step 5.1–5.2 & Lemma 5.1 (ll. 207–264):** Because $1, n \notin S_0$, the surviving $p$-index sets $S_0^3$, $\{(1,1,s)\}$, $\{(s,s,n)\}$ are pairwise disjoint; checked every clause family (4.1)–(4.7) under $\rho_0$ and $\rho_1$, confirming exact equivalence with (4.1')–(4.7') up to tautologies.
- **Lemma 5.3 (ll. 273–283):** All four exact rational Markov/Chernoff bounds verified exact.
- **Lemma 5.4 (ll. 284–325):** Checked all three cases and mutual-independence arguments:
  - Case 1 ($|A_0(C)| \ge c$): $T_1 \cup T_2 \cup T_3 \cup T_4$ pigeonhole $\ge \lceil c/4 \rceil$; checked all 6 literal types in $T_1$ ($1/3$ each), distinct-triple coin flips $\xi$ in $T_2, T_3$, and both polarities $\varepsilon_{c'} \in \{0, 1\}$ in $T_4$ (verified independent of $a_{c'}, b_{c'}$ colors even when $a_{c'} = c'$ or $b_{c'} = c'$, since $a_{c'} \in S_B \lor b_{c'} \in S_B \implies p = \xi = \varepsilon_{c'}$, else $c' \in S_R \implies p = 1$ / $c' \in S_B \implies p = 0$!). Survival $\le (5/6)^{c/4} \le 2^{-c/16} < 2^{-d/2^{42}}$.
  - Case 2 ($\ge c$ negative $\bar{q}_{v, s}$): conditioned on $\mathcal{E}_{\mathrm{bal}}$, duplicate $v_i = v_j \in K_1$ satisfied deterministically, distinct $K_1$ survive w.p. $\le 1/|S_R| \le 1/2$, $K_2$ survive w.p. $\le 1/2$ independently $\implies \le 2^{-c}$.
  - Case 3 ($|W| = c - 1$ vertices in $\mathrm{Pyr}_d \setminus \{(1, 1)\}$, each with $c$ positive $q_{v, s}$): $\mathcal{E}_{\mathrm{red}}$ fails w.p. $\le (c-1)(2/3)^{c/6} < 2^{-d/2^{42}}$; under $\mathcal{E}_{\mathrm{bal}} \cap \mathcal{E}_{\mathrm{red}}$, independent satisfaction prob $\ge p_0 c / (3M) > 2^{-32}$ per vertex gives $(1 - 2^{-32})^{c-1} \le 2^{-d/2^{42}}$ via Bernoulli's inequality. Total $\le 2 \cdot 2^{-d/2^{42}}$. Completely airtight.

### Section 6: Guarded Read-Once Adversary Walk (Lemma 6.1, ll. 328–423)
- Verified every query rule (Rules 1, 2a–2d, P0–P2), transition cleanup (Steps 1–3), and all invariants `(I1), (I2a)–(I2e), (I2p), (I2q)` under every corner case:
  - **Immutability of $\psi$ on $A_\nu \cap A_{\nu'}$ & $F_\nu \subseteq F_{\nu'}$:** Rule 2c excludes $A_\nu$, Step 2 excludes $A_{\nu'}$, Step 3 retains $A_{\nu'}$. Verified overwriting $\psi'(s^*) := v$ in Step 2 is harmless even if $s^* \in F_{\nu'}$ (does not affect (I2b) since $r_{s^*}$ can never re-enter $C_{\nu''}$; cannot lie in $A_{\nu'}$ so does not affect existing (I2q); any future $p$-query mentioning $s^*$ triggers Rule P0 answering $1$, keeping (I2p) vacuous and avoiding (I2q)).
  - **Heavy-vertex repair counting (Step 2):** $|\mathrm{Ran}(M_1)| \le (c - 1) + (c - 2) = 2c - 3$, $|A_{\nu'}| \le c - 1$, $|\{s' : q_{v, s'} \in C_{\nu'}\}| = c$, total $\le 4c - 4 < 4c - 3 \le |N_H(v)|$.
  - **(I2p)/(I2q) under index coincidences ($a = b$, $a = c'$, $b = c'$):** When $a = c'$ or $b = c'$, $v_L \neq v$ prevents Rule P1 from firing; when Rule P2 fires, at least one free pair $(w, s)$ has $\psi(s) \neq w$ and $\bar{q}_{w, s} \notin C_\nu$, and because $s \in A_\nu$, any subsequent query to $q_{w, s}$ is forced into Rule 2d (answering $0$).
  - **Leaf contradictions (ll. 415–421):** Checked all 7 axiom families (4.1')–(4.7'); in (4.7'), $\mathrm{Dom}(\psi) \subseteq S_{\mathrm{free}}$ guarantees every child $u \in \{v_L, v_R\} \setminus U$ corresponds to a free stone in $R_\ell^{\mathrm{mem}}$, so (I2b) falsifies $C_v \in \mathrm{Peb}(\mathrm{Pyr}_d, U)$, contradicting (I1). Completely airtight.

### Section 7: Theorem 1 & Corollary 2 (ll. 426–456)
- Checked all four bad events $\mathcal{F}_1, \dots, \mathcal{F}_4$ ($\Pr < 1/1000 + 1/10 + 1/1000 + 1/64 < 1/5 < 1$), surviving parameter inequalities ($m \le d/32 < d/24 < D$, $|N_H(v)| \ge \frac{9}{2} c > 4c - 3$), and subclause monotonicity of non-$c$-complexity.
- Verified Corollary 2 ($\mathrm{Stone}(\mathrm{Pyr}_d, [m])$) line-by-line, including the case of an induction clause with $a = b \neq c$ (blocked automatically because (I2a) would require both $(v_L, a), (v_R, a) \in M$, impossible for a matching!). Completely airtight.

---

## 3. Minor Non-Blocking Notes

1. **Finite holes at pinch vertices in Lemma 4.3(1) (`PROOF.md` ll. 150–154):** Line 150 phrases the 4 squares around $p$ as alternating between $R$ and $F_\infty$; strictly, $\mathbb{Z}^2$ is 2-colored by $\widetilde{R} := \mathbb{Z}^2 \setminus F_\infty$ (i.e., $R$ plus any bounded holes) versus $F_\infty$. Because no hole square can be $4$-adjacent to $F_\infty$, $E_{\mathrm{out}}$ is identically the boundary between $\widetilde{R}$ and $F_\infty$, every case of the left-first rule (including NW in a hole with SW, NE $\in R$, SE $\in F_\infty$) defines the same bijection, and beveling $\widetilde{\mathcal{R}}_\epsilon$ preserves path-connectedness of both $\widetilde{\mathcal{R}}_\epsilon$ and $\Omega_\infty$.
2. **Child/predecessor wording in Lemma 4.4 (`PROOF.md` l. 193):** Writes *"the next vertex $w$ of $\gamma$ after $v$ is a child of $v$ in $\mathrm{Pyr}_d$"*; since $\gamma$ runs reversed from sink $(0, 0)$ to $H_d$ in $T_d$, $w$ is a *child* of $v$ in $T_d$, i.e. a *predecessor* of $v$ in $\mathrm{Pyr}_d$ (matching $\mathrm{Pred}(v) \setminus U \subseteq P_{t^*}$ immediately afterward).

## 4. Final Verdict

**`PASS`** — 0 blocking defects. Ready for Gate 3 final novelty check (`@watch-1`) and Gate 5 verification (`@coordinator`).
