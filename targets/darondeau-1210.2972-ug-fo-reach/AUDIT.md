# Blind Audit — `targets/darondeau-1210.2972-ug-fo-reach/`

- **Auditor:** `audit-2` (strictly blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, and the primary-source paper; `notes/` was never listed, opened, or read).
- **Verdict:** **`PASS`** (0 blockers, 0 nits).

## 1. Primary-Source Verification

Fetched `arXiv:1210.2972` (*LMCS* 8(4:9):1–28, 2012; Darondeau, Demri, Meyer, Morvan, *"Petri Net Reachability Graphs: Decidability Status of First-Order Properties"*) via `tools/arxiv_fetch.py eprint 1210.2972` and inspected `finalFull.tex`:

- **Open problem match (`finalFull.tex:2898–2900`, Open problem 4):** Verbatim — *"Decidability status of $\mathrm{MC}(\mathrm{FO}(\to^*), \mathrm{UG})$."* Matches `TARGET.md` and `PROOF.md` exactly.
- **Definitions match verbatim:**
  - General weighted Petri nets $F : (P \times T) \cup (T \times P) \to \mathbb{N}$ (`finalFull.tex:272–292`).
  - Universal reachability graph $\mathrm{UG}(N) = \langle \mathbb{N}^P, \mathrm{init}, \to, \to^*, \to^+, \Rightarrow \rangle$ (`finalFull.tex:351–354`); $\mathrm{FO}(\to^*)$ uses exclusively the binary reachability relation $\to^*$ (no `init`, no single-step $\to$, no $\to^+$, no $\Rightarrow$, and here strictly equality-free as well).
  - Undecidability prerequisites match `finalFull.tex:310–323`: reachability-set equality undecidability (Baker 1973 / Hack 1976, `Theorem theo-hack`) and Jančar (1995) 5-place undecidability, yielding the fixed-formula 21-place corollary ($5 + 16 = 21$).

## 2. Line-by-Line Mathematical Verification

- **Petri net construction $N = (P', T')$ from $N_1 = (P, T_1, M_1)$ and $N_2 = (P, T_2, M_2)$ ($|P|=k$):**
  - Verified exact place count $|P'| = k + 16$ ($k$ shared data places $P$, one parity/duplicate place $d$, 14 control places $K$, and $\mathrm{trap}_0$) and exact transition count $|T'| = |T_1| + |T_2| + 19k + 174$ across Groups 1–6:
    - Group 1 (trap saturation): $2k + 32$;
    - Group 2 (control-sum excess traps): $\binom{14}{2} + 14 = 105$;
    - Group 3 (excess-token / $d$-overflow traps): $k + 1$;
    - Group 4 ($q_0 \to \mathrm{trap}_0$ on any nonzero $P \cup \{d\}$ plus gadget wiring): $8k + 12$ (checked each subgroup);
    - Group 5 ($B$-chain & reset/trap transitions): $8k + 11$;
    - Group 6 (branching $q_0 \to q_{1s}, q_{2s}$, simulation of $T_1, T_2$, $d$-toggles, exit to $q_{\mathrm{out}}$, and $C$-chain): $|T_1| + |T_2| + 13$.
  - Verified edge cases: zero-pre-bag transitions ($t^- = 0$), zero-post-bag transitions ($t^+ = 0$), self-loops, empty $T_i$, and $M_i = 0$ are all handled without degenerating any invariant.
- **Lemma 1 (Partition of $\mathbb{N}^{P'}$ and reachability quotient):**
  - Monotonicity potential $\Phi(w) = 2w(\mathrm{trap}_0) + |w|_{K_0}$ satisfies $\Delta\Phi \ge 0$ for every transition in Groups 2–6; Group 1 transitions require $w(\mathrm{trap}_0) \ge 1$ (hence $\Phi \ge 2$) and keep $w(\mathrm{trap}_0) \ge 1$.
  - Partition classes verified exhaustively:
    - $T_0 = \{w : w(\mathrm{trap}_0) \ge 1\}$ forms a single forward-closed strongly connected component (Group 1 increments/decrements every place while preserving $w(\mathrm{trap}_0) \ge 1$).
    - $H = \{w : w(\mathrm{trap}_0) = 0,\ |w|_K \ge 2\}$ cannot escape $H \cup T_0$ (potential conservation) and every $w \in H$ fires a Group 2 transition strictly into $T_0$.
    - $Z = \{w : w(\mathrm{trap}_0) = 0,\ |w|_K = 0\}$ consists solely of isolated deadlock singletons (every transition requires at least one token in $K \cup \{\mathrm{trap}_0\}$).
    - For $|w|_K = 1, w(\mathrm{trap}_0) = 0$:
      - $G_B$: strict chain $G_{b_1} <_s G_{b_2} <_s G_{b_3} <_s G_{b_4} <_s T_0$ (with $G_{b_i}$ singletons or mutually unreachable except strictly up the chain into $T_0$).
      - $G_C$: forward-closed and disjoint from $T_0$, with strict 4-step chain $G_{c_4} <_s G_{c_3} <_s G_{c_2} <_s G_{c_1}$ where $G_{c_1}$ are deadlocks.
      - $G_{q_{\mathrm{out}}}$: deadlock singletons.
      - $G_{q_0} \setminus \{x_0\}$: strictly reaches $T_0$ via Group 4 (nonzero token on $P \cup \{d\}$).
- **Lemma 2 & fixed equality-free $\mathrm{FO}(\to^*)$ sentence $\varphi$:**
  - Verified syntactic cleanliness: uses strictly the binary predicate $\to^*$ (no `=`, no constants, no other relations).
  - Verified exact denotation of each subformula:
    - $\mathrm{dead}(x) \equiv \forall y\,(x \to^* y \Rightarrow y \to^* x)$ holds iff $x \in T_0 \cup Z \cup G_{c_1} \cup G_{q_{\mathrm{out}}}$.
    - $\mathrm{is\_chain}(x)$ holds on $T_0 \cup Z \cup G_{q_{\mathrm{out}}} \cup G_C \cup G_B$, and fails on every element of $G_{q_0} \cup G_{q_{1s}} \cup G_{q_{2s}} \cup G_{q_1} \cup G_{q_2}$ because each such marking reaches the incomparable deadlocks $(M, m_d, e_{q_{\mathrm{out}}})$ and $(M, m_d+1, e_{q_{\mathrm{out}}})$ (via the $d$-toggle and $q_{\mathrm{out}}$ exit).
    - $\mathrm{in\_T0}(w) \iff w \in T_0$: carefully checked the edge case where elements of $H$ satisfy $\mathrm{is\_chain}$ and form long strict chains inside $H$: because $H$ is forward-contained in $H \cup T_0$ and contains no deadlocks, any $w$ with $u_1 \to^* w$ and $\mathrm{dead}(w)$ still belongs to $T_0$; meanwhile $Z \cup G_{q_{\mathrm{out}}} \cup G_C$ has maximum strict chain length $\le 4 < 5$, so no non-$T_0$ deadlock is ever accepted.
    - $\mathrm{good}(x) \iff x \in \{x_0\} \cup G_{q_{1s}} \cup G_{q_{2s}} \cup G_{q_1} \cup G_{q_2}$ (neither $\mathrm{is\_chain}$ nor able to reach $T_0$).
    - $\mathrm{chain\_ge\_m} = \bigsqcup_{j=m}^4 G_{c_j}$ separates $c_4, c_3, c_2, c_1$ strictly by chain length.
    - $\mathrm{is\_x0}(x) \iff x = x_0$, $\mathrm{is\_q1s}(x) \iff x \in G_{q_{1s}}$, $\mathrm{is\_q2s}(x) \iff x \in G_{q_{2s}}$ (using reachability to the distinct $C$-chain levels and absence of predecessors/extra signatures).
    - $\mathrm{is\_out}(x_0, z) \iff z \in \{(M, m_d, e_{q_{\mathrm{out}}}) : M \in \mathrm{Reach}(N_1) \cup \mathrm{Reach}(N_2),\ m_d \in \{0, 1\}\}$.
- **Section 4 reduction correctness:**
  - Inside $\mathrm{good}$, $x_0 = (0, 0, e_{q_0})$ is uniquely pinned, and the unique reachable witnesses from $x_0$ satisfying $\mathrm{is\_q1s}$ and $\mathrm{is\_q2s}$ are $y_1 = (M_1, 0, e_{q_{1s}})$ and $y_2 = (M_2, 0, e_{q_{2s}})$ respectively.
  - For any $z = (M, m_d, e_{q_{\mathrm{out}}})$ with $m_d \in \{0, 1\}$, $y_i \to^* z \iff M \in \mathrm{Reach}(N_i)$ (the $d$-toggle lets either $m_d \in \{0, 1\}$ be realized once $M$ is reached).
  - Therefore $\mathrm{UG}(N) \models \varphi \iff \mathrm{Reach}(N_1) = \mathrm{Reach}(N_2)$, proving undecidability (indeed $\Pi_2^0$-hardness / undecidability via Baker–Hack and 21-place undecidability via Jančar 1995) of $\mathrm{MC}(\mathrm{FO}(\to^*), \mathrm{UG})$ for a single fixed equality-free sentence $\varphi$.

## 3. Computational & Independent Adversarial Checks

- Executed `.venv/bin/python -B -W error -u targets/darondeau-1210.2972-ug-fo-reach/verify.py`:
  - **`EXIT=0`**, output: 8 `QUOTIENT_OK` cases (4 equal, 4 unequal; quotient sizes 141–215 nodes), `CONCRETE_FIRING_OK pairs=3`, `AST_SKEL_OK neq=False eq=True` (evaluating the literal syntactic $\mathrm{FO}(\to^*)$ AST), `AST_CLEAN lines=1229`, `ALL_CHECKS_PASSED`.
- Independent AST inspection of `verify.py`: zero float literals, zero float divisions (`/`), zero `float()` calls.
- Independent adversarial stress tests (executed, `EXIT=0`):
  - `DARONDEAU_21PLACE_ZERO_PREBAG_OK`: 5-place Jančar-sized net containing a zero-pre-bag transition ($t^- = 0$) yielded exact $|P'|=21, |T'|=272$ passing all net invariants.
  - `DARONDEAU_SNEAKY_H_CHAIN_OK`: 24-node SCC skeleton augmenting $H$ with a 5-step strict chain $H_1 <_s H_2 <_s H_3 <_s H_4 <_s H_5 <_s T_0$ where $H_1, \dots, H_5$ all satisfy $\mathrm{is\_chain}$ confirmed literal syntactic $\mathrm{FO}(\to^*)$ AST evaluation still gives $\mathrm{in\_T0} = \{T_0\}$, $\varphi = \mathrm{False}$ (unequal), and $\varphi = \mathrm{True}$ (equal).

## 4. Conclusion

The construction, reachability quotient, and fixed equality-free $\mathrm{FO}(\to^*)$ sentence $\varphi$ are completely sound and match Open problem 4 of Darondeau et al. (2012) verbatim, with zero gaps and exact verification. **Verdict: `PASS`.**
