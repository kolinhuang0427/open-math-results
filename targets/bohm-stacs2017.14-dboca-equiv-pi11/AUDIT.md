# Blind Audit — `bohm-stacs2017.14-dboca-equiv-pi11`

- **Auditor:** `audit-5` (blind Pro audit; did **not** read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior scout/prover board messages)
- **Pass:** 2
- **Verdict:** **`PASS`** *(all Pass-1 `NEEDS_FIX` items verified resolved; compiled *LIPIcs* VoR checked directly; proof completely sound; `verify.py` (752 lines) and independent zero-shared-code verifier both exit `0` with zero AST or hygiene hits)*

---

## 1. Primary-Source VoR & Licensing Verification

Downloaded and inspected the compiled *LIPIcs* Version of Record directly via `https://doi.org/10.4230/LIPIcs.STACS.2017.14`:
- **Landing page:** `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2017.14`
- **Direct VoR PDF (`vor_url`):** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol066-stacs2017/LIPIcs.STACS.2017.14/LIPIcs.STACS.2017.14.pdf` (`578,941` bytes; SHA-256 `7af09b6beb2c77219a6a07390bb2f23ee684a6804764dc6cc9b8a047a58cf154`; 13 pages, pp. 14:1–14:13).
- **Exact OA license:** Creative Commons Attribution 3.0 Unported (`CC-BY 3.0`, `https://creativecommons.org/licenses/by/3.0/legalcode` in DROPS Dublin Core / JSON-LD metadata; `licensed under Creative Commons License CC-BY` on p. 14:1 footer).
- **Pure OA / no paywalled journal extension:** Confirmed — no full/journal version of *STACS 2017* Article 14 located.
- **Verbatim open-problem quote verified (Section 5, *Conclusion and outlook*, p. 14:12):**
  > *"First, we showed that the equivalence problem of deterministic Büchi 1-counter automata is undecidable (Theorem 2). Second, we have shown that the universality problem for Büchi 1-counter nets is undecidable (Theorem 3) by a sequence of reductions from the boundedness problem for incremental-error $k$-counter machines. The exact recursive complexity of both problems is yet unclear to us and is planned to be investigated in the full version of this paper."*
  Matches `TARGET.md` verbatim.
- **Definitions verified (Section 2, *Preliminaries*, pp. 14:3–14:4):**
  - $k$-counter automaton $A = (Q_A, \Sigma_A, \delta_A, q_0, F_A)$ with $\delta_A \subseteq Q_A \times \Sigma_A \times \{0,1\}^k \times \{-1,0,1\}^k \times Q_A$ and transition-based Büchi acceptance $F_A \subseteq \delta_A$ (p. 14:3 explicitly notes polynomial-time equivalence to state-based Büchi acceptance).
  - Determinism: for every $(q, a, \sigma) \in Q_A \times \Sigma_A \times \{0,1\}^k$, at most one transition $\tau = (p, b, \mu, u, p') \in \delta_A$ with $p = q$, $b = a$, $\mu = \sigma$.
  - `ω-Language Equivalence` (p. 14:4): Input $A$ and two configurations $p(m), q(n)$; Question $L^\omega(p(m)) = L^\omega(q(n))$?
  - Theorem 2 (p. 14:4): *$\omega$-Language Equivalence is undecidable for deterministic 1-counter automata.*
  - Scope discipline in `TARGET.md` and `PROOF.md` §9 accurately limits the claim to Problem 1 (`Equiv(DBOCA)`) and explicitly leaves Problem 2 (`ω-Universality` for Büchi 1-counter nets) unclaimed.
- **Status line check:** `- **status:** candidate` preserved in `TARGET.md` (no YAML frontmatter).

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

- **§1 Definitions & Statement:** Matches STACS 2017 §2 (pp. 14:3–14:4), including the explicit remark on syntactically permitted $(q, a, 0, -1, q') \in \delta_A$ transitions (which can never fire in $Q_A \times \mathbb{N}$ and are handled as stuck runs $c_t = \bot$ in §2, while constructed $B$ satisfies $\sigma = 0 \implies u \in \{0, 1\}$ and completeness).
- **§2 Upper bound (`Equiv(DBOCA)` $\in \Pi_1^1$):** Deterministic finite-prefix run computation $c_t, \rho_t$ (returning $\bot$ when stuck) is uniformly primitive recursive in $(A, s, k, f(0), \dots, f(t-1))$; acceptance $\operatorname{Acc}(A, s, k, f)$ is $\Pi_2^0$ relative to $f$; quantifying $\forall f \in \mathbb{N}^\omega$ over the arithmetical equivalence matrix places `Equiv(DBOCA)` in $\Pi_1^1$ (for single DBOCA, two DBOCAs, and both transition-based and state-based Büchi acceptance).
- **§3 Canonical $\Pi_1^1$-complete source problem:** Uniform primitive-recursive predicate $R(e, \sigma) \iff \neg T_1^1(\pi_1(e), \pi_2(e), \bar{\sigma})$ via primitive-recursive pairing $g(x) := \langle e_0, x \rangle$ yields prefix-closed primitive-recursive trees $T_e \subseteq \mathbb{N}^{<\omega}$ whose well-foundedness is $\Pi_1^1$-complete. Empty-root case ($\varepsilon \notin T_e$) cleanly outputs the trivial complete 2-state DBOCA with $Q = \{q_0^{(1)}, q_0^{(2)}\}$, $\Sigma = \{\#\}$, $u = 0$, $F = \emptyset$.
- **§4 Explicit bijection $\operatorname{code} : \mathbb{N}^{<\omega} \to \mathbb{N}_{\ge 1}$ (Lemma 2):** $\operatorname{code}(\varepsilon) = 1$, $\operatorname{code}(\sigma \cdot x) = 2^x(2\operatorname{code}(\sigma)-1)+1$. Every $m \ge 2$ factors uniquely as $m - 1 = 2^x(2p+1)$ with $m' = p+1 \le m-1 < m$, giving a computable strictly-increasing bijection.
- **§5 Nondeterministic 2-counter machine $M$ (Lemmas 3–4):**
  - Lemma 3 macros (`p_1..p_5 = 2, 3, 5, 7, 11`, $N_5 = 2310$) faithfully execute `INC(j)` and `DEC_OR_ZERO(j, L_dec, L_zero)` on $(c_1, c_2) = (p_1^{r_1}\cdots p_5^{r_5}\cdot k, 0)$ for any $m \ge 1$ while preserving $c_1 \ge 1$, $c_2 = 0$, and arbitrary coprime cofactor $k$ ($\gcd(k, 2310) = 1$).
  - Lemma 4 Branch 0 ($\sigma_1 = 0, \sigma_2 = 0$) maps $q_0(0,0) \to q_f(2,0)$ iff $\varepsilon \in T_e$. Branch 1 ($\sigma_1 = 1, \sigma_2 = 0$) clears $r_2..r_5$, checks $r_1 = v_2(m) \ge 1$, saves $r_1$ into $r_4$, decides $P_e(r_1)$ deterministically on $(r_1, r_2, r_3)$ leaving $r_4, r_5$ untouched, nondeterministically loads $x$ into $r_5$, computes $\operatorname{code}(\sigma \cdot x) = 2^x(2\operatorname{code}(\sigma) - 1) + 1$ into $r_1$, saves $r_1$ into $r_4$, decides $P_e(r_1)$ on $(r_1, r_2, r_3)$, restores $r_4 \to r_1$, and transitions to $q_f$ with $\sigma_1 = 1, \sigma_2 = 0, u_1 = u_2 = 0$. No edge enters $q_0$, no edge leaves $q_f$, and all edges into $q_f$ satisfy $\sigma_2 = u_2 = 0$.
- **§6–7 DBOCA $B$ & Correctness (Lemmas 5–7):**
  - Complete, deterministic, $\varepsilon$-free DBOCA over $\Sigma = \delta_M \uplus \{\#\}$ with $F = \{\tau_2, \tau_3^{(0)}, \tau_3^{(1)}\}$ equal to the exact set of transitions targeting $q_0^{(1)}$ (making transition-based and state-based `{q_0^{(1)}}` Büchi acceptance identical).
  - Copy 1 preserves $c_1$ on `#` at $q_f^{(1)}$ while Copy 2 requires $c_2 = 0$ on `#` at $q_f^{(2)}$.
  - **Lemma 5:** Rejecting runs on words with infinitely many `#`'s cannot hit $F$ after $k_0$, hence any excursion into $p^{(2)}$, $p^{(1)}$, or $Q^{(1)}$ either contradicts $k_0$ or drains and swaps into $Q^{(2)}$, forcing an eventually `2`-pure suffix with $c_t = q_0^{(2)}(0)$ at every `#`.
  - **Lemma 6:** On any distinguishing word $w$, the accepting run $\alpha$ forces $\infty$ `#`'s; $\beta$ is `2`-pure from $h_0$; if $\alpha$ ever hits $p^{(1)}$ at $s \ge h_0 - 1$, draining $c_1$ to $0$ and reading the next `#` puts $\alpha$ at $q_0^{(2)}(0) = c_{s+L}$, forcing deterministic tail collision with $\beta$ (contradiction). Thus $\alpha$ is `1`-pure from $h_1 = k_1 + 1 > h_0$. Starting from block $\ell = 1$ (handling any arbitrary pre-$h_1$ garbage counter $m_1 \in \mathbb{N}$ via Lemma 4(1)/(2), clearing dirty $r_2..r_5$ and preserving coprime cofactor $k_{m_1}$ without corrupting $v_2(m_\ell)$), an infinite strictly extending chain $\sigma_2 \subsetneq \sigma_3 \subsetneq \cdots$ in prefix-closed $T_e$ yields an infinite branch of $T_e$.
  - **Lemma 7:** Any infinite branch $(x_0, x_1, \dots)$ of $T_e$ yields valid blocks $w_\ell \in \delta_M^*$ with $q_0(m_\ell, 0) \xrightarrow{w_\ell}_M q_f(m_{\ell+1}, 0)$ ($m_0 = 0$, $m_\ell = 2^{\operatorname{code}(\sigma_{\ell-1})}$ for $\ell \ge 1$), so $w = w_0 \# w_1 \# \cdots \in L^\omega(B, q_0^{(1)}(0)) \setminus L^\omega(B, q_0^{(2)}(0))$.

### Pass-1 → Pass-2 Resolution Checklist (All Verified Directly)
1. `PROOF.md:49`: Fixed Kleene normal form parenthetical to use function-oracle $T_1^1$ and primitive-recursive pairing $R(e, \sigma) \iff \neg T_1^1(\pi_1(e), \pi_2(e), \bar{\sigma})$, $g(x) := \langle e_0, x \rangle$ — **verified**.
2. `PROOF.md:65`: Fixed `"1-state"` → `"2-state"` DBOCA with $Q = \{q_0^{(1)}, q_0^{(2)}\}$ — **verified**.
3. `TARGET.md:7`: Added verified direct DROPS PDF `vor_url` and exact `CC-BY 3.0` (`https://creativecommons.org/licenses/by/3.0/legalcode`) while preserving `- **status:** candidate` — **verified**.
4. Minor polish (`PROOF.md:15` syntactic `u=-1` dead-transition remark; `PROOF.md:138–140` `2\operatorname{code}(\sigma) - 1`; `verify.py:41–80` expanded `ast_audit` covering `Import`/`ImportFrom`/`Attribute` and `Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`) — **all verified**.

---

## 3. Verification, AST Purity, Hygiene, and Independent Zero-Shared-Code Check (Pass 2)

### Hygiene, `__pycache__`, & AST Purity
- Zero `__pycache__` directories under `targets/bohm-stacs2017.14-dboca-equiv-pi11/`.
- Zero `.tex` filenames, zero raw `\ref`/`\eqref`/`\cite`/`\label`/`\section` macros, zero `file://` or `/Users/`/`/tmp/` paths, zero `L\d+` line references, and zero swarm-agent names across `TARGET.md`, `PROOF.md`, and `verify.py`.
- Zero `float`, `complex`, `Decimal`, `Fraction`, `ast.Div`, `ast.FloorDiv`, `eval`, `exec`, `compile`, or `__import__` nodes in `verify.py` (752 lines; only `math.gcd` on line 124).

### Verbatim Output of Target `verify.py` (Pass 2)
Command: `.venv/bin/python -B -W error -u targets/bohm-stacs2017.14-dboca-equiv-pi11/verify.py` (exit code `0`):
```text
AST_CLEAN_OK
BIJECTION_OK range=1..249
MACROS_OK primes=5 cofactors=3
SIM_OK M0_T=0 M1_T=2074 M2_T=2164 B2_Q=1826 B2_Sigma=2165 B2_F=3
ALL_CHECKS_PASSED
```

### Verbatim Output of Independent Zero-Shared-Code Check (`/tmp/audit_bohm.py`, Pass 2)
Command: `.venv/bin/python -B -W error -u /tmp/audit_bohm.py` (exit code `0`):
- Verified `code`/`decode` bijection and monotonicity on `1..1000`.
- Independently implemented Lemma 3 unary 2-counter macros (`INC`, `DEC_OR_ZERO`) and the full 9-step Lemma 4 algorithm on two independent trees (`T_zero` clean 3-round branch `0 -> 2^1 -> 2^2 -> 2^4`; `T_alt` `0 -> 2^1 -> 2^3` plus adversarial dirty start `m = 2^1 * 3^2 * 5 * 7 * 11 * 13` clearing `r2..r5` and preserving coprime cofactor `k = 13` identically to `2^3 * 13`, and rejecting non-tree codes and odd `m`).
- Independently built a clean-room DBOCA $B$ simulator verifying exact draining from $p^{(1)}(9)$ and configuration collision at $q_0^{(2)}(0)$ against a `2`-pure run.

```text
AST_PURITY_HITS: count=0 hits=[] math_attrs=[(124, 'gcd')]
HYGIENE TARGET.md: count=0
HYGIENE PROOF.md: count=0
HYGIENE verify.py: count=0
[INDEP PASS] Bijection code/decode verified on 1..1000
[INDEP PASS] 5-reg->2CM alt-tree + dirty cofactor k=13 + DBOCA p^(1)(9) collision verified
INDEP_AUDIT_COMPLETE
```
