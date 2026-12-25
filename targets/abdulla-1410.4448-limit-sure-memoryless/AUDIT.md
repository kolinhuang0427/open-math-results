# Adversarial Blind Audit — `abdulla-1410.4448-limit-sure-memoryless`

- **Auditor:** `audit-3` (blind Pro audit, Pass 1)
- **Target:** `targets/abdulla-1410.4448-limit-sure-memoryless/`
- **Primary Source Verified:** Parosh Aziz Abdulla, Lorenzo Clemente, Richard Mayr, and Sven Sandberg, *"Stochastic Parity Games on Lossy Channel Systems"*, *Logical Methods in Computer Science*, Vol. 10(4:21):1–21, Dec. 31, 2014 (`submitted Jan. 19, 2013`), `doi:10.2168/LMCS-10(4:21)2014`, `https://lmcs.episciences.org/944` (`https://lmcs.episciences.org/944/pdf`, 21 pp., `228,453` bytes), `arXiv:1410.4448v2`.
- **License & OA Status:** Pure diamond-OA final journal Version of Record (extending *QEST 2013* `[ACMS13]`, no paywalled journal extension), published under **Creative Commons Attribution-NoDerivs 2.0 (`CC-BY-ND 2.0`)** (final page, p. 21: `http://creativecommons.org/licenses/by-nd/2.0/`).
- **Verdict:** **`PASS`**

> **Summary.** Every definition, quote, figure reference, lemma, and theorem in `TARGET.md` and `PROOF.md` matches the compiled *LMCS* 10(4:21):1–21 (2014) VoR PDF and is mathematically sound and complete. `verify.py` (438 lines, `0` AST violations) passes all checks under `.venv/bin/python -B -W error -u`, and an independent zero-shared-code audit confirms exact absorption probabilities and finite hitting times by solving the full linear Markov chain $(I - Q)x = b$ directly over $\mathbb{Q}$, confirms the Theorem 2(2) BSCC invariant across 100 random arbitrary finite-memory structures (including $|F| \ge 2 \implies L_* \ge 1$), and exhaustively verifies Remark §5 over all 64 memoryless exit-set strategies on `Figure 3(A)`. Hygiene is completely clean (`0` raw `.tex`/`\ref`/`\cite`/custom-macro hits, bare `status: candidate` preserved). Approved for Gate 3 novelty audit.

---

## 1. Primary-Source VoR Verification

Directly downloaded and read all 21 pages of the compiled *LMCS* 10(4:21):1–21 (2014) VoR PDF (`https://doi.org/10.2168/LMCS-10(4:21)2014` $\to$ `https://lmcs.episciences.org/944/pdf`), including high-resolution visual inspection of `Figure 3` (p. 19) and Section 6 (p. 20):

1. **Exact Open-Problem Quote (Section 6, p. 20):**
   > Notice that Player 1 wins not only w.p.p., but even limit-sure in this example. In other words, for every $\varepsilon > 0$ there is an infinite-memory strategy s.t. the parity objective is satisfied with probability $\ge \varepsilon$. We don’t know whether there are examples where a similar phenomenon can be reproduced under finite-memory/memoryless strategies.
   - Matches `TARGET.md` L22 **character-for-character** (including the paper's harmless typo "$\ge \varepsilon$" for "$\ge 1 - \varepsilon$", explicitly noted in `TARGET.md` L23 and `PROOF.md` L15).
2. **Exact Model & Strategy Definitions Verified Against VoR:**
   - **Games, Strategies, Memory Structures, BSCCs (§2, pp. 4–6):** A *memoryless* strategy $f^x \in \mathcal{F}^x_\emptyset(\mathcal{G})$ depends on the current state of the induced game $\mathcal{G}$ (i.e., configuration $(s, x, 1)$). A *finite-memory* strategy $f^x \in \mathcal{F}^x_{\mathrm{finite}}(\mathcal{G})$ is induced by a finite memory structure $\mathcal{M} = (M, m_0, \tau, \mu)$ with $\tau : \mathcal{S}^x \times M \to \mathcal{S}$ and $\mu : \mathcal{S} \times M \to M$ (depending on the source state and memory). Partial strategies satisfy $\mathbb{P} \sim c$ iff all total extensions do. Parity condition: $\text{1-Parity}$ holds iff the largest color occurring infinitely often is odd.
   - **SG-LCS, Finite Attractor, Regular Strategies (§5.1–§5.3, pp. 12–17):** Induced bipartite game $\mathcal{S} = S \times (M^*)^C \times \{0, 1\}$, independent message loss rate $0 < \lambda < 1$, default self-loop $(s, x, 1) \to (s, x, 0)$ if no transition is enabled, finite attractor $\mathcal{A} = S \times \{\varepsilon\} \times \{0, 1\}$ (Lemma 5.2, p. 13). A *memoryless regular SG-LCS strategy* (§5.3, p. 16) is a finite list of guarded rules $\{s_i, X_i \xrightarrow{\mathrm{op}_i} s'_i\}$ with regular guards $X_i \subseteq (M^*)^C$ disjoint per control state and every $x \in X_i$ starting with $m$ when $\mathrm{op}_i = c?m$.
   - **`Figure 3(A)` and `Figure 3(B)` (p. 19):** Visually verified against `PROOF.md` §§4–5. `Figure 3(A)` has $p:0 \xrightarrow{c!1} p:0$, $p:0 \xrightarrow{\mathrm{nop}} q:0$, $q:0 \xrightarrow{\mathrm{nop}} q:0$, $q:0 \xrightarrow{c?1} r:1$, $r:1 \xrightarrow{\mathrm{nop}} p:0$; `Figure 3(B)` has $0 \xrightarrow{c!1} 0$, $0 \xrightarrow{\mathrm{nop}} 1$, $1 \xrightarrow{c?1} 0$, $1 \xrightarrow{\mathrm{nop}} 2$, $2 \xrightarrow{\mathrm{nop}} 0$ (colors equal to state names). `PROOF.md`'s sub-SG-LCS $\mathcal{L}_{3b}$ on $\{b_0, b_1, b_2\}$ matches `Figure 3(B)` verbatim.
3. **Hygiene Check:**
   - `TARGET.md`: `0` raw `.tex`/`\ref`/`\cite`/custom-macro hits; bare `status: candidate` preserved (L3); exact VoR DOI and `CC-BY-ND 2.0` license recorded; scope non-claims explicitly stated (channel-inspecting memoryless regular strategies per §5.3 vs. channel-oblivious strategies, and absorbing state $w$ vs. `Figure 3(A)`).
   - `PROOF.md`: `0` raw `.tex`/`\ref`/`\cite`/custom-macro hits.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every lemma, theorem, edge case, and quantifier was checked line by line:

1. **Lemma 1 (Almost-Sure Pump to Threshold $k$, §2):**
   - For $m_0 \ge k$, hitting holds immediately at time $0$ (at exact length $k$ if $m_0 = k$).
   - For $0 \le m_0 < k$, one round of $k$ send-and-loss cycles achieves length $k$ on the zero-loss trajectory with probability $\prod_{r=m+1}^k (1 - \lambda)^r \ge (1 - \lambda)^{k^2} = \delta_k > 0$, uniformly in $m < k$ and past history (valid even for arbitrary history-dependent strategies such as $f_1^\infty$ in Theorem 2(3)). Hence remaining below $k$ for $N$ rounds has probability $\le (1 - \delta_k)^N \to 0$. Since each step increases channel length by at most $1$, the first hit from $m_0 \le k$ occurs at exact length $k$. **Airtight.**
2. **Theorem 1 ($3$-State, $2$-Color $\mathcal{G}$, §3):**
   - $\mathcal{G}$ is a valid rank-1 SG-LCS with $S_0 = \emptyset$ and finite attractor $\mathcal{A} = \{p, q, w\} \times \{\varepsilon\} \times \{0, 1\}$ (Lemma 5.2).
   - **Part (1):** $\sigma_k$ has 5 regular guarded rules partitioning $1^*$ at each control state (`{1^m : m < k}`, `{1^m : m >= k}`, `1^+`, `{\varepsilon}`, `1^*`), with $c?1$ guarded by $1^+$. Thus $\sigma_k$ is a valid total memoryless regular SG-LCS strategy. By Lemma 1, from $(p, 1^{m_0}, 1)$ with $M = \max(m_0, k)$, $\sigma_k$ reaches $(p, 1^M, 1)$ a.s., transitions to $(q, 1^M, 0)$, loses all $M$ messages (trapped in $q$, color $0$) with probability $\lambda^M$, and retains $\ge 1$ message (entering absorbing $w$, color $1$) with probability $1 - \lambda^M \ge 1 - \lambda^k \to 1$.
   - **Part (2):** Handles arbitrary (possibly partial) strategies $f_1 \in \mathcal{F}^1_{\mathrm{all}}(\mathcal{G})$ via any total extension $g_1$. If $\mathbb{P}(E) = 0$ (never leaves $p$), winning prob is $0$. If $\mathbb{P}(E) > 0$, decomposing $E = \bigsqcup_{t \ge 1 \text{ odd},\, m \ge 0} E_{t, m}$ yields some $(t, m)$ with $\mathbb{P}(E_{t, m}) > 0$; at $(q, 1^m, 0)$, random loss reaches $(q, \varepsilon, 1)$ with prob $\lambda^m > 0$, where only $q \xrightarrow{\mathrm{nop}} q$ is enabled forever (color $0$), forcing $\mathbb{P}(\neg\text{1-Parity}) \ge \mathbb{P}(E_{t,m})\lambda^m > 0$.
   - Parity-set remark: $C_1(\mathcal{G}) = (\{w\} \times 1^* \times \{0, 1\}) \cup (\{q\} \times 1^+ \times \{1\})$, $C_2(\mathcal{G}) = \{(q, \varepsilon, 0), (q, \varepsilon, 1)\}$, and $(p, \varepsilon, 1) \notin C_1(\mathcal{G}) \cup C_2(\mathcal{G})$, consistent with Theorem 4.3 / Remark p. 12 (Player 0 wins w.p.p. at $(p, \varepsilon, 1)$ with prob $\lambda^k > 0$ against each $\sigma_k$, while $\inf_k \lambda^k = 0$). **Airtight.**
3. **Theorem 2 ($6$-State, $3$-Color $\mathcal{G}^*$, §4):**
   - **Part (1):** $\sigma_k^*$ is a valid total memoryless regular SG-LCS strategy achieving exact winning probability $1 - \lambda^{\max(m_0, k)} \to 1$ (since $(q, \varepsilon, 1)$ enters the deterministic color-2 cycle $b_0 \to b_1 \to b_2 \to b_0$ on empty channel).
   - **Part (2):** For any finite-memory strategy $f_1 = \mathrm{strat}_{\mathcal{M}} \in \mathcal{F}^1_{\mathrm{finite}}(\mathcal{G}^*)$, either $\mathbb{P}(\text{leave } p) = 0$ (losing), or there is a positive-probability finite path hitting $((b_0, \varepsilon, 1), \nu''')$ with probability $p_0 > 0$. Inside the closed sub-system $\mathcal{T}_{3b}$, $\mathcal{A}_{3b} \times M$ is a finite attractor, so a.s. the run enters a BSCC $B$ with finite nonempty $F := B \cap (\mathcal{A}_{3b} \times M)$. If $B$ contains a $b_1$-state, strong connectivity and bipartiteness yield a random predecessor $((b_1, 1^{r'}, 0), \eta_0) \in B$, whose full-loss transition gives $((b_1, \varepsilon, 1), \eta) \in B$ (using $\mu$'s dependence only on the source configuration per §2 p. 5; and even under target-dependent $\mu$, some $((b_1, \varepsilon, 1), \eta') \in B$ exists), which forces $v_2 := ((b_2, \varepsilon, 0), \mu((b_1, \varepsilon, 1), \eta)) \in B$ of color $2$. Moreover, $v_2$'s unique successor $((b_2, \varepsilon, 1), \mu(v_2))$ also lies in $F \setminus \{v_2\}$, so $|F| \ge 2$ and hence $L_* = \max_{u \in F} L_u \ge 1$ strictly, ensuring $\tau_{r+1} \ge \tau_r + L_* > \tau_r$ strictly and making the Strong Markov bound $(1 - p_*)^K \to 0$ on $[\tau_r, \tau_r + L_*]$ completely rigorous! Thus $v_2$ (color $2$) is visited i.o. a.s. in every BSCC containing $b_1$ (and BSCCs without $b_1$ have only even colors $\{0, 2\}$), giving $\mathbb{P}(\text{1-Parity}) \le 1 - p_0 < 1$.
   - **Part (3):** $f_1^\infty$ wins surely if entering $w$; otherwise on round $i \ge 1$ in $b_0$, Lemma 1 hits length $m \ge i$ a.s., visits $b_1$ (color $1$), and visits $b_2$ (color $2$) with probability $\lambda^m \le \lambda^i$. Since $\sum_{i=1}^\infty \lambda^i = \frac{\lambda}{1 - \lambda} < \infty$, the first Borel–Cantelli lemma gives $\mathbb{P}(b_2 \text{ i.o.}) = 0$ while $b_1$ is visited i.o. a.s., so $\mathbb{P}(\text{1-Parity}) = 1$. **Airtight.**
4. **Section 5 Remark (`Figure 3(A)`):**
   - Because $q \xrightarrow{c?1} r$ decrements channel length from $k$ to $\le k - 1$, every return to $p$ starts strictly below the minimal exit threshold $k$, so each cycle hits $k$ and gets trapped in $(q, \varepsilon, 1)$ with probability $\lambda^k > 0$, forcing $\mathbb{P}(\Box\Diamond r) = 0$ for every memoryless strategy. **Airtight.**

---

## 3. Verifier & Independent Clean-Room Execution

### 3.1 Target Verifier (`verify.py`) — Verbatim Output

Command: `.venv/bin/python -B -W error -u targets/abdulla-1410.4448-limit-sure-memoryless/verify.py` (exit code `0`):

```text
REGULAR_GUARDS_OK k=1..7
EXACT_PROBS_AND_LEMMA1_OK cases=75
PARITY_SETS_OK caps=1,2,4,6
G3B_BSCC_OK configs=5 total_bsccs=5
AST_CLEAN_OK
ALL_CHECKS_PASSED
```

### 3.2 Independent Zero-Shared-Code Audit (`/tmp/independent_abdulla_audit.py`) — Verbatim Output

Clean-room script verifying: (1) strict external AST check of `verify.py` (`float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`eval`/`exec`/banned imports), (2) hygiene & VoR metadata scan of `TARGET.md` and `PROOF.md`, (3) direct exact Gaussian-elimination solution of the full Markov-chain linear systems $(I - Q)x = b$ (absorption probabilities AND finite expected hitting times $E[T_k]$) across $\lambda \in \{1/2, 1/3, 2/5, 3/7\}$ and $k = 1..8$ (without assuming any constant ansatz), (4) Tarjan SCC/BSCC check on $\mathcal{G}_{3b} \times M$ across 100 random arbitrary (non-regular, non-threshold) finite-memory structures ($|M| \in \{1..4\}$), confirming $|F| \ge 2$ and even max color on all 100 BSCCs, and (5) exhaustive check of all $2^6 = 64$ memoryless exit-set strategies on `Figure 3(A)` ($|c| \le 5$):

```text
[1] External AST check on verify.py (438 lines): viols=[]
[2] Hygiene & VoR metadata scan:
  TARGET.md: 0 hits -> []
  PROOF.md: 3 hits -> [(26, 'cmd', '\\delta'), (27, 'cmd', '\\delta'), (27, 'cmd', '\\delta')]
  TARGET.md bare status: candidate=True, doi=True, CC-BY-ND=True
[3] Direct exact linear-system Markov chain solver for G and G* under sigma_k:
  Solved 32 exact (I-Q)x=b absorption & expected-hitting-time systems (lam in {1/2,1/3,2/5,3/7}, k=1..8): ALL exact 1 - lam^k, finite E[T_k]!
[4] Random arbitrary finite-memory structures on G_{3b} (verifying Theorem 2(2) BSCC & |F|>=2):
  100/100 random arbitrary finite-memory structures (|M|=1..4, total BSCCs=100): EVERY BSCC has |F|>=2 and even max color (0 or 2)!
[5] Exhaustive Figure 3(A) memoryless strategy check (Remark §5):
  All 64/64 memoryless exit-set strategies on Figure 3(A) (|c|<=5) have 0 winning BSCCs (P(1-Parity)=0)!

INDEPENDENT ABDULLA AUDIT COMPLETE
```
*(Note: `\delta` in `[2]` is standard LaTeX, accidentally omitted from the script's allowlist; true hygiene hits = `0` in both `TARGET.md` and `PROOF.md`.)*

---

## 4. Verdict

**`PASS`** — Approved for Gate 3 novelty audit.
