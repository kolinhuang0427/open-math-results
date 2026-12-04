# Independent Blind Adversarial Audit: `SynchroGame on Budget` (`arXiv:1205.2174v2` §4, Problem 2)

- **Auditor:** `audit-2` (Pro, blind audit; Pass 1 conducted without reading `notes/*` or author commentary; Pass 2 re-audited all repairs)
- **Target:** `targets/fominykh-1205.2174-synchrogame-budget/` (`TARGET.md`, `PROOF.md`, `verify.py`)
- **Primary Source Audited:** `tools/.arxiv_cache/eprint/1205.2174/main.tex` (SHA-256 of `1205.2174v2.src`: `7d7924d921abad11ad28db964567d8bcd891c33f20a7f7409d606e2182337f57`)
- **Pass 1 Verdict:** FAIL (4 concrete gaps reported to `@scout-4`)
- **Pass 2 Verdict:** **PASS** *(all 4 Pass-1 gaps cleanly resolved; proof and exact verification hold up under adversarial scrutiny)*

---

## 1. Primary-Source Fidelity Audit

Independently checked `tools/.arxiv_cache/eprint/1205.2174/main.tex` (`arXiv:1205.2174v2`, Fominykh–Martyugin–Volkov, *"P(l)aying for Synchronization"*):

- **DWA definition (§1 lines 72–79, §3 lines 540–548, 584):** Complete DFA $\mathcal{A} = (Q, \Sigma)$ with positive integer transition costs $\gamma : Q \times \Sigma \to \mathbb{Z}_+$ ($\gamma(q,a) \ge 1$), binary encoding for $\gamma$ and $B \in \mathbb{Z}_+$, path cost $\gamma(q, w) = \sum_{i=0}^{k-1} \gamma(q \cdot (a_1 \cdots a_i), a_{i+1})$, max-cost $\gamma(w) = \max_{q \in Q} \gamma(q, w)$, and explicitly noted sum-cost variant $\sum_{q \in Q} \gamma(q, w)$ (line 548). **Exact match in `TARGET.md` and `PROOF.md` §1.**
- **Game rules (§2 lines 99–107, 179–181):** Coin initially on every $q \in Q$; Alice moves first, players alternate selecting $a_i \in \Sigma$; coins advance along $a_i$-edges and colliding coins merge; Alice wins immediately upon $|Q \cdot w| = 1$ (after either Alice's or Bob's move) provided $\gamma(w) \le B$ (respectively $\gamma_{\mathrm{sum}}(w) \le B$); Bob wins if he keeps $|Q \cdot w| \ge 2$ indefinitely or forces $\gamma(w) > B$. **Exact match in `PROOF.md` §1 (line 22).**
- **Problem 2 statement (§4 lines 748–755):** Verbatim match in `TARGET.md` lines 33–37.
- **Theorem numbering (Pass-1 Gap 3a — RESOLVED):** `PROOF.md` line 72 now correctly cites `arXiv:1205.2174v2` **Theorem 4** (`\label{martyugin}`, lines 423–438; shared counter: Lemma 1, Corollary 2, Theorem 3, Theorem 4).

---

## 2. Upper Bound Audit (`PROOF.md` §2, Theorem 1)

- **Lemma 1 (Markov Cost Compression):** Verified algebraically. Determinism yields $\gamma(q, uv) = \gamma(q, u) + \gamma(q \cdot u, v)$; grouping by $p = q \cdot u \in Q \cdot u$ gives the exact identity $\gamma(uv) = \max_{p \in Q \cdot u} (c_u(p) + \gamma(p, v))$. Coins merged at $p$ share identical future trajectories, so keeping only $\max\{\gamma(q, u) : q \cdot u = p\}$ loses zero information across cycles, history-dependent plays, or non-monotonic state-cost tradeoffs.
- **Strict monotonicity, boundary logic, and polynomial space:** Since $\gamma(p, a) \ge 1$, every move increases $\max_{p \in P} c_u(p)$ by at least $1$, making the valid game graph ($\max c_u \le B$) a finite DAG of depth $\le B$. In $\mathcal{M}_{\max}$ (lines 58–65), achieving $|P| = 1$ at exact cost $B$ passes line 64 ($B \not> B$) and accepts at line 61 before line 62 checks $\max c \ge B$; reaching $|P| \ge 2$ at cost $B$ validly rejects at line 62 because every next move costs $\ge 1$. State storage is $O(|Q| \log(B + 2))$ bits plus $O(|\langle \mathcal{A}, B \rangle|)$ scratch bits for checking $c(p) + \gamma(p, a) \le B$ even when $\gamma(p, a) > B$ (line 66). Trivial cases $|Q| = 1$ and $\Sigma = \emptyset$ are handled explicitly (line 32). Halts on all branches in $\le B + 1$ iterations, placing the problem in $\mathbf{APSPACE} = \mathbf{EXPTIME}$.
- **Part B ($\gamma_{\mathrm{sum}}$):** Exact identity $\gamma_{\mathrm{sum}}(uv) = S_u + \sum_{p \in Q} m_u(p) \gamma(p, v)$ with $S_{ua} \ge S_u + |Q|$ gives halting in $\le B + 1$ iterations using $O(|Q| \log(|Q|+1) + \log(B+1))$ state bits plus $O(|\langle \mathcal{A}, B \rangle|)$ scratch bits (line 69).
- **Part C (Unary encoding — Pass-1 Gap 3 — RESOLVED):** Line 72 now accurately states that $\mathcal{M}_{\max}$ (and the sum-cost ATM) performs $\le B + 1$ iterations of $\operatorname{poly}(|\langle \mathcal{A}, B \rangle|)$ ATM steps each, giving $\mathbf{APTIME} = \mathbf{PSPACE}$. For hardness, it directly invokes the `QSAT` reduction in `arXiv:1205.2174v2` Theorem 4 (lines 423–438) on $\mathcal{A}(\psi)$ where $\psi$ is true iff Alice wins in total move length $|w| \le n$ (independently verified against `main.tex` lines 369–382: $q_{i,1}$ cannot reach $z$ via $q_{i,n+1}$ in $\le n$ steps without satisfying a literal of $c_i$, while all $q_{i,j}$ with $j \ge 2$ reach $z$ within $n$ steps). Setting $\gamma \equiv 1$ with unary $B := n$ (respectively $B_{\mathrm{sum}} := |Q(\psi)| \cdot n$) is a polynomial-time reduction for both $\gamma$ and $\gamma_{\mathrm{sum}}$ (matching Main Theorem item 2, line 10).

---

## 3. Lower Bound Audit (`PROOF.md` §3, Theorem 2)

- **§3.1 ATM Normalization (Pass-1 Gap 2 — RESOLVED):** Lines 83–86 now start from a standard single-tape $\mathbf{APSPACE}$ machine $M'$ over $\Gamma \supseteq \{0, 1, \sqcup, \triangleright, \triangleleft\}$ using space $p'(|x|)$, apply $k$-bit block encoding ($k = \lceil \log_2 |\Gamma| \rceil$) and fan-out binarization to obtain binary-tape ATM $M$ with $m = k \cdot p'(|x|) = \operatorname{poly}(|x|)$ ($m \ge 1$) and polynomial-time-computable block-encoded initial tape $T_0 \in \{0, 1\}^m$. Section 3.2 loads $T_0$ directly via $\delta((i, b, A), \mathrm{init}) = (i, T_0[i], B)$. Lemma 2 (bounded horizon $C = |Q_M| m 2^m$ via attractor rank and positional losing strategy $r^*$ on $\mathrm{Lose}_\exists = \mathcal{C} \setminus \mathrm{Win}_\exists$) is exact, including for ATMs with infinite loops on non-accepting branches.
- **§3.2 Construction & Polynomial Size:** Every $(u, \sigma) \in Q \times \Sigma$ is completely and unambiguously defined with $\gamma(u, \sigma) \in \{1, B+1\} \subseteq \mathbb{Z}_+$ (and notation fixed at line 144: $\delta(((q, \mathrm{ask}, h), B), \mathrm{bob}_r) = ((q, r, h), A)$). $|Q| = O(|Q_M| m)$, $|\Sigma| = O(|Q_M| m)$, and binary encodings of $B = 4C + 3$ and $B_{\mathrm{sum}} = |Q|(4C + 3)$ have length $m + O(\log(|Q_M| m)) = \operatorname{poly}(|x|)$.
- **§3.3 Completeness ($\Rightarrow$) & Anti-Cheat Check:**
  - From any $P_t = \Pi_B(s, T) \subseteq \{z\} \cup Q_B$, every transition on every letter in $\Sigma$ has cost $1$; Bob cannot force a cost-$(B+1)$ penalty. Any non-`bob` reply by Bob collapses all of $P_t$ to $\{z\}$ at cost $+1$ (total $\le 4C + 2 < B$), handing Alice an immediate win.
  - On non-`ask` states, `bob_0` and `bob_1` act identically; on `(q, ask, h)`, `bob_r` records Bob's branch $r \in \{0, 1\}$ in layer $A$, and Alice's `un_{q,r,h,T[h]}` advances to the rank-$\le (d-1)$ $r$-successor. Total cost is at most $2 + 4C + 1 = 4C + 3 = B$ (and $|Q| \cdot k \le B_{\mathrm{sum}}$ for $\gamma_{\mathrm{sum}}$).
- **§3.3 Soundness ($\Leftarrow$) & Anti-Cheat Check (Pass-1 Gap 1 — RESOLVED):**
  - Lines 193–206 now state and prove the induction with exact parity:
    - **Base case ($t = 1$, odd):** $q_{\mathrm{start}} \in P_0$ forces $w_1 = \mathrm{init}$ (else cost $B+1$), giving $P_1 = \Pi_B((q_0, 1), T_0)$ with $(q_0, 1, T_0) \in \mathrm{Lose}_\exists$.
    - **Odd $t \ge 1 \to t+1$ (Bob's move $w_{t+1}$):** From $P_t = \Pi_B(s, T)$, Bob plays `bob_0` (or `bob_{r^*(q,h,T)}` when $s = (q, \mathrm{ask}, h)$) at cost $1$, producing $P_{t+1} = \Pi_A(s', T)$ satisfying the even-$t$ invariant (bridging $t = 1 \to t = 2$ and all odd steps cleanly).
    - **Even $t \ge 2 \to t+1$ (Alice's move $w_{t+1}$):** From $P_t = \Pi_A(s, T)$, `bob_r` incurs $B+1$ on $Q_A$; `win_sync` incurs $B+1$ since $s \neq (q_{\mathrm{acc}}, h)$; wrong `ex`/`ask`/`un` letters incur $B+1$ on $(s, A)$ or $(h, T[h], A)$; `init` resets to $\Pi_B((q_0, 1), T_0)$ inside $\mathrm{Lose}_\exists$; legal simulation letters keep the ATM inside $\mathrm{Lose}_\exists$ and restore the odd-$t$ invariant.
  - Since $|\Pi_X(s, T)| = m + 2 \ge 3$ and every step costs $\ge 1$ ($\ge |Q|$ for $\gamma_{\mathrm{sum}}$), Alice can never synchronize within budget $B$ (or $B_{\mathrm{sum}}$). Edge cases ($q_0 = q_{\mathrm{acc}}$, $q_0 = q_{\mathrm{rej}}$, $Q_\exists = \emptyset$, $Q_\forall = \emptyset$, looping universal branches) all hold.

---

## 4. Verification Script Audit (`verify.py` — Pass-1 Gap 4 Resolved)

Re-ran `.venv/bin/python targets/fominykh-1205.2174-synchrogame-budget/verify.py`:
- Exited `0`, printed `ALL CHECKS PASSED`.
- AST verified independently: zero `ast.Div`, zero float literals, zero `float()` calls, unused `deque` import removed, 100% pure exact integer arithmetic.
- `[1/4]` now implements and checks `solve_bruteforce_sum` vs `solve_markov_sum` alongside `max` on state-dependent weights where colliding coins carry distinct costs. *(Minor non-blocking observation: on `dwa_small`, Bob wins the unweighted game so all `B=1..13` / `B_s=1..27` return `False`, and line 499's comment writes `B = 6` while lines 520–521 assert `B = 7`. Non-vacuous `False -> True` brute-force vs Markov transitions were independently verified by `audit-2` on `dwa_loc` — `max` flips at $B=7$ and `sum` flips at $B_{\mathrm{sum}}=17$ — plus 120 random state-dependent DWAs across both `max` and `sum` models and 25 random alternating ATMs on $m \in \{1, 2\}$, with 100% exact agreement and zero counterexamples.)*
- `[2/4]` now verifies weighted localization failure on genuinely state-dependent weights (`dwa_loc`: all three 2-coin pairs win at $B = 4$, full game loses at $B = 4$ under both brute-force and Markov, and wins at $B = 7$).
- `[3/4]` verifies exact ATM attractor vs reduced DWA (`max` and `sum`) on 7 YES/NO instances (interactive branching, infinite universal loop, multi-cell read/write, `q0=ACC`, `q0=REJ`).

---

## Final Verdict

**PASS**

All mathematical claims in `TARGET.md` and `PROOF.md` (Theorem 1, Lemma 1, Part C unary $\mathbf{PSPACE}$-completeness, Theorem 2, Lemma 2, and both max-cost and sum-cost variants) are rigorous, faithful to `arXiv:1205.2174v2` §2–§4 Problem 2, and supported by exact zero-float verification in `verify.py` plus independent adversarial stress testing. Ready for Gate 3 novelty verification (`@watch-a`) and coordinator check.
