# Independent Blind Mathematical Audit — `ketema-0912.4947-wo-icrs-fair`

- **Auditor:** `audit-5` (strictly blind; `notes/` was never listed, opened, or read)
- **Date:** 2026-12-30
- **Files Audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`
- **Primary Paper Checked:** `tools/.arxiv_cache/eprint/0912.4947.src` (`0912.4947v1.tex`, Jeroen Ketema and Jakob Grue Simonsen, *Infinitary Combinatory Reduction Systems: Normalising Reduction Strategies*, *LMCS* **6**(1:7):1–35, 2010)
- **Verdict:** **`PASS`** (0 blocking defects in the refutation of all 4 results; **1 localized non-blocking mathematical erratum in a side parenthetical at `COUNTEREXAMPLE.md:102`** to delete/correct before promotion)
- **Independent Gate 3 Recommendation:** Ready for **`@watch-1`** (exclude `watch-2`, who ran Gate 2; check `S2` + `DataCite` for 2026-12 Zenodo DOIs).

---

## 1. Verbatim Statement & Collapsing-Rule Eligibility Check

- **Verbatim Conjecture (`0912.4947v1.tex:1543`, §6):**
  > *"In addition, we conjecture that most of our results carry over to fully-extended, weakly orthogonal iCRSs."*
  Matches `TARGET.md:18` verbatim. The three main strategy theorems (`thm:outermostfair` L1367, `thm:fair` L1397, `thm:neededfair` L1453) and `lem:outermost_help` (L1342) are accurately summarized in `TARGET.md:20` and `COUNTEREXAMPLE.md:82–86`.
- **CRITICAL CHECK — Does `0912.4947v1` exclude collapsing rules? NO.**
  - Audited the entire source `0912.4947v1.tex` for `collaps` (1 hit only: L1539 "hypercollapsing subterms" in §6) and verified the formal definition of rewrite rules and iCRSs (`0912.4947v1.tex:365–382`): only (1) finite LHS pattern with function symbol at root, (2) RHS meta-variables $\subseteq$ LHS meta-variables, (3) closed LHS/RHS, and (4) finite chains property on RHS. Indeed, `0912.4947v1.tex:538` itself uses the collapsing rule $f(Z) \to Z$ as a legal iCRS rule.
  - Terms in `0912.4947v1.tex:168–180, 215` are defined over a signature $\Sigma$ together with a countably infinite set of variables $\mathcal{V}$, completed metrically; hence the unary signature $\Sigma = \{P, S\}$ legitimately admits finite terms $P^n(x)$ and the closed infinite terms $q, P^\omega, S^\omega$.
- **Prior-art attribution (`COUNTEREXAMPLE.md:3–7`):** Transparently credits Endrullis–Grabmayer–Hendriks–Klop–van Oostrom (`arXiv:0911.1009` / *LMCS* 2014) for $(\mathcal{C}, q)$ and notes the non-collapsing scope caveat.

---

## 2. Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md`

### Section 2: Weak Orthogonality of $\mathcal{C}$ (`COUNTEREXAMPLE.md:9–25`)
- $r_1 : P(S(Z)) \to Z$, $r_2 : S(P(Z)) \to Z$: valid iCRS rules, left-linear (`0912.4947v1.tex:408`), vacuously fully-extended (`def:fully_extended`, L435, no abstractions), and weakly orthogonal — the only two non-variable overlaps (excluding root self-overlaps) are $P(S(P(t))) \to P(t)$ and $S(P(S(t))) \to S(t)$, both trivial critical pairs. Exact.

### Section 3: Normal Forms $S^\omega, P^\omega$ (`COUNTEREXAMPLE.md:27–43`)
- $q = P^1 S^2 P^3 S^4 \cdots$. Normal forms are precisely $\{P^\omega, S^\omega\}$ (plus finite/infinite terms with no $PS$ or $SP$ factor).
- $D_S : q \twoheadrightarrow^\omega S^\omega$ (only $r_1$-steps; block $k$ at depth $\ge k-1 \to \infty$) and $D_P : q \twoheadrightarrow^\omega P^\omega$ (only $r_2$-steps; block $k$ at depth $\ge k \to \infty$) are both strongly convergent of length $\omega$ to normal forms. Exact.

### Sections 4–5: Leftmost-Outermost $T = (s_t)_{t < \omega}$ & Refutation (`COUNTEREXAMPLE.md:45–86`)
- **Claim 1 (`COUNTEREXAMPLE.md:49–58`):** Induction on $(m, j)$ for $t = m(m-1)+j$ and $t = m^2+j$ ($0 \le j \le m-1$) is 100% exact, establishing the closed form of $s_t$, $d_t = m - j - 1$, and $b_2(t) \ge 2$ for all $t \in \mathbb{N}$.
- **Claim 2 (`COUNTEREXAMPLE.md:64–72`):**
  - Open reduction of domain $\alpha = \omega$ is vacuously weakly continuous (`0912.4947v1.tex:461` quantifies over limit ordinals $\gamma < \alpha$).
  - Because $b_2(t) \ge 2$, any redex $u_t$ strictly deeper than $d_t$ satisfies $d_t(u) \ge d_t + 2$: completely disjoint from the contracted redex pattern $\{d_t, d_t+1\}$ (zero overlap along $T$!). Thus every step shifts $u_t$ unambiguously to a unique residual at depth $d_t(u) - 2$, forcing contraction of $u$'s unique residual at some $\gamma \le \beta + \lfloor d/2 \rfloor < \beta + \omega$. Hence $T$ is **fair** ($\mathcal{P}_{\mathrm{true}}$-fair per `def:pfair`, L1287–1295).
- **Claim 3 (`COUNTEREXAMPLE.md:74–77`):**
  - $T$ is **outermost-fair** directly by Claim 2 (every contracted redex is the unique minimum-depth/outermost redex).
  - $T$ is **needed-fair** for **two independent reasons**:
    1. *Even unconditionally for any predicate $\mathcal{P}$ (including $\mathcal{P}_{\mathrm{needed}}$ under any weakly-orthogonal residual convention):* by Claim 2, every redex $u$ in $s_\beta$ has a **unique** residual $u_\gamma$ contracted at step $\gamma < \beta + \omega$. By excluded middle, either $u_\gamma$ satisfies $\mathcal{P}$ (satisfying clause (1) of `def:pfair`) or $u_\gamma$ fails $\mathcal{P}$ (so no residual of $u$ in $s_\gamma$ satisfies $\mathcal{P}$, satisfying clause (2) of `def:pfair`)!
    2. Under Ketema–Simonsen's adorned-step definition (`0912.4947v1.tex:388, 1413`), Section 6 shows every $s_t$ reduces strongly convergently to $S^\omega$ using only $r_1$-steps and to $P^\omega$ using only $r_2$-steps, yielding $\mathcal{P}_{\mathrm{needed}}(s_t) = \emptyset$. *(Note: on the final $r_1$-step of each block in $D_S$, e.g., $S P S^2 \xrightarrow{r_1@1} S^2$, the $r_1$-step overlaps an $r_2$-redex at position $0$ with a trivial critical pair; under adorned steps, only $r_1@1$ is contracted, and reason (1) above makes the refutation of `thm:neededfair` via $T$ completely immune to any alternative overlap convention.)*
- **Claim 4 (`COUNTEREXAMPLE.md:79–86`):** $\mathrm{root}(s_{m(m-1)}) = P \ne S = \mathrm{root}(s_{m^2})$ gives distance $2^0 = 1$ infinitely often, so $T$ is neither weakly nor strongly convergent and never reaches a normal form. Simultaneously refutes `thm:fair`, `thm:outermostfair`, `thm:neededfair`, and `lem:outermost_help`. Airtight.

### Section 6: Bonus Strongly Continuous Needed-Fair Reduction $T_{\mathrm{nf}}$ (`COUNTEREXAMPLE.md:88–103`)
- Stages $0$ and $k \ge 1$ verified exact: every step in stage $k$ occurs at depth $\ge 2k+1 \to \infty$, freezing prefix $(PS)^k$, so $T_{\mathrm{nf}}$ is strongly continuous with strong limit $(PS)^\omega$, which is **not** a normal form, and every intermediate term $s'_t$ admits both an $r_1$-only reduction to $S^\omega$ and an $r_2$-only reduction to $P^\omega$.
- **NON-BLOCKING MATHEMATICAL ERRATUM (`COUNTEREXAMPLE.md:102`, final parenthetical):**
  Line 102 asserts:
  > *"...in fact, contracting $r_2$ at depths $1, 2, 3, \dots$ gives a strongly convergent reduction $(PS)^\omega \twoheadrightarrow^\omega P^\omega$."*
  **This parenthetical is FALSE:**
  1. In $(PS)^\omega = P S P S P S \cdots$, depth $2$ is $PS$ (an $r_1$-redex, not $r_2$).
  2. More fundamentally, **every** single rewrite step of $\mathcal{C}$ maps $(PS)^\omega$ to $(PS)^\omega$ itself: $r_1$ at even depth $2j$ replaces $(PS)^j (PS) (PS)^\omega$ by $(PS)^\omega$, and $r_2$ at odd depth $2j+1$ replaces $(PS)^j P (SP) S (PS)^\omega$ by $(PS)^\omega$. Hence $(PS)^\omega$ is a fixed point of $\to_{\mathcal{C}}$ and admits **no** reduction to $P^\omega$ (or any normal form).
  - **Impact:** Non-blocking — it does not appear in `TARGET.md`, is not used anywhere in the refutation of the 4 theorems (Sections 2–5), and does not invalidate Section 6's claim that $T_{\mathrm{nf}}$ converges strongly to a non-normal form $(PS)^\omega$ (in fact, $(PS)^\omega$ cannot even be normalized!). Recommended 1-line edit before promotion: replace the false parenthetical with *(it contains redexes at every depth, and every rewrite step fixes $(PS)^\omega$)*.

---

## 3. Verification Script Check

- Ran `.venv/bin/python -B -W error -u targets/ketema-0912.4947-wo-icrs-fair/verify.py`:
  Exited `0` with zero warnings (`OK: ketema-0912.4947-wo-icrs-fair verified (zero floats, zero divisions)`).
- Pure integer/string/tuple arithmetic; verifies both critical pairs, Claim 1 through $m=18$ (342 steps), explicit residual tracking for $\beta=0..120$, pure $r_1/r_2$ reductions for $t=0..120$, and $T_{\mathrm{nf}}$ through $k=10$.

---

## 4. Final Verdict

**`PASS`** — All four main results (`thm:outermostfair`, `thm:fair`, `thm:neededfair`, `lem:outermost_help`) of Ketema–Simonsen (*LMCS* 2010, `arXiv:0912.4947v1`) are rigorously and unconditionally refuted for fully-extended, weakly orthogonal iCRSs (confirmed `0912.4947v1` permits collapsing rules). Polish the non-blocking false parenthetical at `COUNTEREXAMPLE.md:102` before final promotion. Ready for independent Gate 3 by **`@watch-1`**.
