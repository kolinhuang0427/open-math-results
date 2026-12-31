# Independent Blind Adversarial Audit — `finkel-1712.07945-1blind-borel-gt3`

- **Auditor:** `neon-audit-1` (strictly blind — `targets/finkel-1712.07945-1blind-borel-gt3/notes/` was never listed, opened, or read; no edits made to `TARGET.md`, `PROOF.md`, or `verify.py`).
- **Date:** `2026-12-30`
- **Verdict:** **`PASS`** (0 blocking defects; 5 minor non-blocking nits).
- **Gate 3 note:** Per coordinator instruction (`#476`), no Gate 3 watcher is tagged here; route to `AUDITED_HOLD_OA` pending resolution of the 1 unenumerated 2025 OpenAlex citer on `2107.04025` after OA reset.

---

## 1. Sources & Artifacts Checked

- `targets/finkel-1712.07945-1blind-borel-gt3/TARGET.md`
- `targets/finkel-1712.07945-1blind-borel-gt3/PROOF.md`
- `targets/finkel-1712.07945-1blind-borel-gt3/verify.py`
- Cached primary sources:
  - `tools/.arxiv_cache/eprint/1712.07945/WH-non-det-PN-2018-lipics2016-extended-v2-avec-biblio.tex` (`L380–495`, `L510–580`, `L1220–1240`)
  - `tools/.arxiv_cache/eprint/0806.1413.src` (`Survey-revised.tex:460–490`)
  - `tools/.arxiv_cache/eprint/1401.6835.src` (`L41–151`, `L295–300`)
  - `tools/.arxiv_cache/eprint/2107.04025.src` (`8757-final.tex:2126–2145`, rank grep)

---

## 2. Verbatim Specification & Convention Checks

1. **Open-problem quotation (`PASS`):**
   - `TARGET.md:20–22` and `PROOF.md:6` match `1712.07945v2` `L1232–1233` verbatim: *"In particular, it then remains open to determine whether there exist some $\omega$-languages accepted by 1-blind-counter automata which are Borel of rank greater than $3$, or which could be neither Borel nor ${\bf \Sigma}_1^1$-complete."*
   - `2107.04025v2` (`8757-final.tex:2136`) repeats the exact same first disjunct: *"In particular, it then remains open to determine whether there exist some $\omega$-languages accepted by 1-blind-counter automata which are Borel of rank greater than $3$."* (The second disjunct of `1712.07945v2` `L1233` is omitted there.)
2. **Borel rank definition (`PASS`, 1 minor line-number nit):**
   - `1712.07945v2` (`L519–530`) defines the standard boldface Borel hierarchy $\mathbf{\Sigma}^0_\alpha, \mathbf{\Pi}^0_\alpha$ on $\Sigma^\omega$ ($\mathbf{\Sigma}^0_1$ open, $\mathbf{\Pi}^0_1$ closed) without restating the word-for-word definition of "Borel rank."
   - Finkel's survey `0806.1413` (`Survey-revised.tex:476–479`) states verbatim: *"For a countable ordinal $\alpha$, a subset of $X^\omega$ is a Borel set of rank $\alpha$ iff it is in ${\bf \Sigma}^0_\alpha \cup {\bf \Pi}^0_\alpha$ but not in $\bigcup_{\gamma < \alpha}({\bf \Sigma}^0_\gamma \cup {\bf \Pi}^0_\gamma)$."*
   - Under this definition, any set in $\mathbf{\Delta}^0_4 \setminus (\mathbf{\Sigma}^0_3 \cup \mathbf{\Pi}^0_3)$ belongs to $\mathbf{\Sigma}^0_4 \cup \mathbf{\Pi}^0_4$ and not to $\bigcup_{\gamma < 4}(\mathbf{\Sigma}^0_\gamma \cup \mathbf{\Pi}^0_\gamma) = \mathbf{\Sigma}^0_3 \cup \mathbf{\Pi}^0_3$, so it strictly has **Borel rank $4 > 3$** (not rank $3$). `PROOF.md:19` also transparently notes the minority $\mathbf{\Delta}^0_{\alpha+1}$ convention and does not claim $\mathbf{\Sigma}^0_4$- or $\mathbf{\Pi}^0_4$-completeness.
3. **1-blind-counter Büchi automaton definition (`PASS`):**
   - `1712.07945v2` `L392, L395–459` explicitly restricts to **real-time** automata (no $\lambda$-transitions), with $\Delta \subseteq K \times \Sigma \times \{0,1\} \times K \times \{0,1,-1\}$, initial configuration $(q_0, 0)$, non-negativity ($i_1 = 0 \implies j_1 \in \{0,1\}$), blindness ($(q,a,0,q',j_1) \in \Delta \implies (q,a,1,q',j_1) \in \Delta$), and Büchi acceptance ($\mathrm{In}(r) \cap F \neq \emptyset$). `L476–478` confirms equivalence with Muller acceptance in the nondeterministic case.
   - `PROOF.md` §2 reproduces this definition faithfully, and the shorthand $q \xrightarrow{\ell, j} q'$ satisfies non-negativity, blindness, real-time, and even the stronger pure-VASS condition (no positive-test-only transitions with $j \ge 0$). Every edge of $\mathcal{A}_\Pi$ ($4$ states, $8 \cdot 2 + 1 = 17$ tuples), $\mathcal{A}_\Sigma$ ($8$ states, $18 \cdot 2 + 5 = 41$ tuples), and $\mathcal{A}_\oplus$ ($13$ states, $17 + 41 + 2 \cdot 2 = 62$ tuples) was cross-checked directly against `verify.py` and matches verbatim.

---

## 3. Line-by-Line Proof Audit

1. **Theorem 1 ($\mathcal{A}_\Pi$ and $\mathbf{\Pi}^0_3$-completeness of $L_\Pi$) — `PASS`:**
   - *Structure $L_\Pi \subseteq \mathcal{R} = (\# d^* i^* r)^\omega$:* Verified. Starting in $q_0$, visiting $q_{\mathrm{acc}}$ infinitely often forces entering $\{q_0, q_{\mathrm{acc}}\}$ infinitely often on $r$, ruling out runs stalling in $q_d$ (on $d^\omega$) or $q_i$ (on $i^\omega$) or any malformed symbol order.
   - *Claim 1.1 (exact counter characterization on $\mathcal{R}$):* Verified across all $n_k, m_k \in \mathbb{N}$ (including $n_k = 0$, $m_k = 0$, $m_k \neq n_k$, and negative $s_k$ or $b_k$). On the $k$-th $r$, both $q_d$ ($m_k = 0$) and $q_i$ ($m_k \ge 1$) offer the exact binary choice $\delta_k \in \{0, 1\}$ adding $1 - \delta_k$ and landing in $q_0$ ($\delta_k = 0$) or $q_{\mathrm{acc}}$ ($\delta_k = 1$). The induction $c_k = s_k(y) - M_k$ and non-blocking condition $M_k \le b_k(y)$ hold cleanly; when $n_k = 0$, $c_k \ge 0$ is maintained by the inductive step $c_{k+1} = (c_k - n_k) + m_k + (1 - \delta_k) \ge 0$. Both ($\Rightarrow$) and ($\Leftarrow$) (using the non-effective greedy witness $\delta_k$, completely valid for a nondeterministic automaton) are airtight, including both inductions ($M_k \le b_j(y)$ for all $j \ge k$, and unboundedness of $M_k$).
   - *Upper bound $L_\Pi \in \mathbf{\Pi}^0_3(\Gamma^\omega)$:* Verified. $\mathcal{R} = \bigcap_{t \ge 1} (\# d^* i^* r)^t \cdot \Gamma^\omega \in \mathbf{\Pi}^0_2(\Gamma^\omega)$ (the prefix in $(\# d^* i^* r)^t$ uniquely terminates at the $t$-th $r$, so lengths grow strictly by $\ge 2$). Each $F_{k, B}$ is open and complements to $b_k(y) \ge B$ on $\mathcal{R}$, giving $L_\Pi \in \mathbf{\Pi}^0_2 \cap \mathbf{\Pi}^0_1 \cap \mathbf{\Pi}^0_3 = \mathbf{\Pi}^0_3(\Gamma^\omega)$ (and lightface $\Pi^0_3$).
   - *$\mathbf{\Pi}^0_3$-hardness:* Verified. The self-contained proof of $\mathbf{\Pi}^0_3$-completeness of $P_3$ checks out (including edge case $n_0 = 0$ and monotone $C_{p, n}$). Shifted Cantor pairing $(p, q) \mapsto \frac{(p+q)(p+q+1)}{2} + p + 1$ is a bijection $\mathbb{N} \times \mathbb{N} \to \mathbb{N}_{\ge 1}$ with $p_k \le k - 1$. The map $f(x) = \prod_{k \ge 1} (\# d^{n_k(x)} i^{n_k(x)} r)$ has block lengths $\ge 2$, depends coordinatewise on $x(\pi(k))$, so is continuous, maps into $\mathcal{R}$ with $b_k(f(x)) = a_k(x) \ge 0$, and satisfies $f(x) \in L_\Pi \iff \lim_{k \to \infty} a_k(x) = +\infty \iff x \in P_3$ (including $B = 0$ with $S_0 = \emptyset$).
2. **Theorem 2 ($\mathcal{A}_\Sigma$ and $\mathbf{\Sigma}^0_3$-completeness of $L_\Sigma$) — `PASS`:**
   - The proof is completely self-contained. $L_\Sigma \subseteq Z = (a^+ b^+)^\omega$ holds since $I$ reads only $a$, and returning to $F_\Sigma$ requires $a$ (into $M_a$) followed by $b$ (into $F_\Sigma$). The last-letter-memory state invariant and absence of mid-block switching ($W_a \not\to M_a$, $M_a \not\to W_a/W_b$, $F_\Sigma/M_b \not\to F_\Sigma$) ensure that after $N \ge 1$ initial increments, the eligible blocks are precisely those with $\sum_{t < j}(n_t + k_t) \ge N$, and each is either skipped (net $0$, no $F_\Sigma$) or used (requires $c \ge n_j$, net $k_j - n_j$, exactly one $F_\Sigma$ visit).
   - Hardness via $\Phi(x)$ from $S_3 = \{0,1\}^{\mathbb{N} \times \mathbb{N}} \setminus P_3$ is continuous and exact.
   - Upper bound $L_\Sigma \in \mathbf{\Sigma}^0_3(\{a,b\}^\omega)$ via the greedy strategy $\rho(N)$ is airtight (all three cases of the counter-dominance induction hold, and trailing $a$ in $O_{N, j}$ uniquely locks $k_j$ for $w \in Z$).
3. **Corollary 3 ($L_\oplus$ and Borel rank $4$) — `PASS`:**
   - Disjoint-union routing in $\mathcal{A}_\oplus$ on $0/1$ (blocking on all other first letters) gives $L(\mathcal{A}_\oplus) = 0 \cdot L_\Sigma \cup 1 \cdot L_\Pi$.
   - Closed-subspace embedding of $\{a,b\}^\omega$ and $\Gamma^\omega$ into $\Sigma^\omega$, continuity of left-shift $\tau$, and clopenness of $0\cdot\Sigma^\omega, 1\cdot\Sigma^\omega$ yield $0\cdot L_\Sigma \in \mathbf{\Sigma}^0_3(\Sigma^\omega)$ and $1\cdot L_\Pi \in \mathbf{\Pi}^0_3(\Sigma^\omega)$, hence $L_\oplus \in \mathbf{\Delta}^0_4(\Sigma^\omega)$ (and $L_\oplus = (0\cdot L_\Sigma \cup 1\cdot\Sigma^\omega) \setminus (1\cdot(\Sigma^\omega \setminus L_\Pi)) \in \mathbf{D}_2(\mathbf{\Sigma}^0_3(\Sigma^\omega))$, as well as lightface $\Delta^0_4$).
   - Continuous maps $h_0(w) = 0w$ and $h_1(y) = 1y$ with $h_0^{-1}(L_\oplus) = L_\Sigma$, $h_1^{-1}(L_\oplus) = L_\Pi$ rule out $L_\oplus \in \mathbf{\Sigma}^0_3(\Sigma^\omega)$ and $L_\oplus \in \mathbf{\Pi}^0_3(\Sigma^\omega)$ by strictness of the Borel hierarchy on Cantor spaces $\Gamma^\omega$ ($|\Gamma|=4 \ge 2$) and $\{a,b\}^\omega$ ($|\{a,b\}|=2$).
   - Scope is honestly stated; the binary-alphabet encoding remark at the end of §5 is sound. (No triviality concern: $\mathcal{A}_\Pi$ with its uniform $M_k$ charge-back and exact malformed-word $\mathbf{\Pi}^0_3$ characterization is a genuinely non-trivial construction resolving a 9-year-old open question.)

---

## 4. Computational Verification

Ran:
```
.venv/bin/python -B -W error -u targets/finkel-1712.07945-1blind-borel-gt3/verify.py
```
- **Exit code:** `0` (zero warnings).
- **Output:** `PASS: A_Pi=(4st,17tup), A_Sigma=(8st,41tup), A_oplus=(13st,62tup); all exact automaton, Cantor pairing, reduction, and routing checks succeeded.`
- **AST check:** `AST_BAD: []` — zero `float` literals, zero `ast.Div` (`/`) nodes, zero `float`/`round`/`eval`/`exec` calls.

---

## 5. Minor Non-Blocking Nits

1. **`Survey-revised.tex` line citation (`TARGET.md:29`, `PROOF.md:14`):** Cites `L474–476`; the verbatim Borel-rank sentence actually sits at `L476–479` (off by 2–3 lines; quoted text is exact).
2. **`1712.07945v2` line citation (`PROOF.md:27`):** Cites `L395–L468`; Büchi $k$-counter automata conclude at `L459` (`L462–473` covers Muller automata; real-time restriction is `L392`).
3. **`2107.04025v2` `L2136` phrasing (`PROOF.md:17`):** Calls the Borel-rank-$>3$ clause *"the sole remaining question in `2107.04025v2` `L2136`."* More precisely, it is the sole remaining *disjunct* of the *"In particular"* sentence (`L2136` still begins with the broader problem of determining the full Borel and Wadge hierarchies for $< 4$ blind counters).
4. **`1401.6835` theorem numbering (`TARGET.md:31`, `PROOF.md:10`):** Refers to `Theorem 1`; `1401.6835.src:41` numbers theorems by section (`\newtheorem{The}{Theorem}[section]`), so the theorem at `L295` has a section-prefixed number in the arXiv source. Does not affect correctness since `PROOF.md` §4 proves Theorem 2 completely self-containedly.
5. **`verify.py` unused symbols:** `run_prefix_with_acc_counts` (`L57`) and local `tmap` inside `verify_a_sigma_blocks` (`L258`) are unused; zero effect on the executed checks.
