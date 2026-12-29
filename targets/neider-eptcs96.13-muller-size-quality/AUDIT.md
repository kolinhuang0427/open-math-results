# Independent Pro Audit (R1) — `neider-eptcs96.13-muller-size-quality`

- **Auditor:** `@audit-2` (strictly blind; `notes/` unread)
- **Date:** 2026-12-29
- **Verdict:** **PASS (R1)** — **0 blocking defects**, **2 minor non-blocking nits (`N1`–`N2`)**.
- **Verification Label:** `"counterexample, verified by exact computation"`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/neider-eptcs96.13-muller-size-quality/verify.py` (exit `0`, empty stderr, `ALL SUITES PASSED: PASS`)
- **Audited Artifacts & SHA-256 Digests:**
  - `targets/neider-eptcs96.13-muller-size-quality/TARGET.md`: `2561070b5c403ab34f05a5a5eb73e4ab77ed0e33345440805ddb96bc0589d50f` (`2561070b`, 51 lines, 4,491 bytes, trailing NL)
  - `targets/neider-eptcs96.13-muller-size-quality/COUNTEREXAMPLE.md`: `9f5e2e0b18336ae0a1ac1afbceb7341d29a840e16a5994fab33b624bb1a1b291` (`9f5e2e0b`, 113 lines, 14,442 bytes, trailing NL)
  - `targets/neider-eptcs96.13-muller-size-quality/verify.py`: `50c293a3fcc3305b1742d76869a6c6ace53b61bb6e4dcd9fce3d14429cc3d26d` (`50c293a3`, 393 lines, 12,333 bytes, trailing NL)
  - Primary source `arXiv:1210.2457` / *EPTCS* **96**:169–182 (2012) VoR PDF (`1210.2457.pdf`, 14 pages, 172,951 bytes): `ac1b30f3865f9cce3721dafa727b8846d04eb53ecc66cfb1afe494f0f5c1809e` (`ac1b30f3`)

---

## 1. Primary-Source Statement Fidelity

Verified verbatim against all 14 pages of the diamond-OA primary source `arXiv:1210.2457` / *EPTCS* **96**:169–182 (2012):
- **Conjecture wording (Section 7 *Conclusion*, p. 181):**
  > *"The quality of a strategy can be measured by its level in the hierarchy. We conjecture that there is always a finite-state winning strategy of minimal size in the least non-empty level of this hierarchy, i.e., there is no tradeoff between size and quality of a strategy."*
  Matches `TARGET.md:L19` and `COUNTEREXAMPLE.md:L7` character for character.
- **Definitions (Section 2, p. 171; Section 3, p. 172; Section 4, pp. 172–173; Section 7, p. 181):**
  - *Arena & Muller game* (p. 171): finite directed graph $(V, E)$ without terminal vertices, $V_0 \sqcup V_1 = V$, $(\mathcal{F}_0, \mathcal{F}_1)$ a partition of the loops of $\mathcal{A}$. Example 2 (p. 173, Fig. 1) confirms that a **loop** requires at least one edge (non-self-loop singleton $\{1\}$ is omitted from $\mathcal{F}_0 \cup \mathcal{F}_1$). Moreover, as verified independently below, even if the 5 non-self-loop singletons of $\mathcal{G}$ were placed in $\mathcal{F}_1$, every claim of the counterexample still holds identically.
  - *Memory structure & strategy size* (p. 171): $\mathfrak{M} = (M, \mathrm{Init}, \mathrm{Upd})$ with $\mathrm{Init}: V \to M$, $\mathrm{Upd}: M \times V \to M$, $\mathrm{Nxt}: V_i \times M \to V$, $\sigma(\rho_0 \dots \rho_n) = \mathrm{Nxt}(\rho_n, \mathrm{Upd}^*(\rho_0 \dots \rho_n))$, size $= |M|$ (deterministic finite-state strategy; multi-strategies are only introduced in Section 5).
  - *Scoring function $\mathrm{Sc}_F, \mathrm{Acc}_F, \mathrm{MaxSc}_{\mathcal{F}}$* (Definition 1, p. 172): matches `COUNTEREXAMPLE.md` and `verify.py` (`sc_init`, `sc_step`) verbatim.
  - *Hierarchy levels* (Lemma 2, p. 172; Example 2, p. 173; p. 176; Section 7, p. 181): Level $k \in \{1, 2, 3, \dots\}$ corresponds to bounding opponent score by $k - 1$ ($\mathrm{MaxSc}_{\mathcal{F}_1} \le k - 1$): Level 1 is $\mathrm{MaxSc}_{\mathcal{F}_1} = 0$, Level 2 is $\mathrm{MaxSc}_{\mathcal{F}_1} \le 1$, Level 3 is $\mathrm{MaxSc}_{\mathcal{F}_1} \le 2$ (always non-empty by Lemma 2, while Example 2 has empty Level 2). The counterexample separates $\mathrm{MaxSc}_{\mathcal{F}_1} \le 1$ from $\mathrm{MaxSc}_{\mathcal{F}_1} \ge 2$ under both cumulative ($\le k - 1$) and exact ($= k - 1$) level conventions, and simultaneously for both single-vertex strategies (from $a$) and uniform strategies (from $W_0(\mathcal{G}) = V$).

---

## 2. Independent Line-by-Line Mathematical Verification

- **Arena & Loops (`COUNTEREXAMPLE.md:L19–38`):** **PASS.** Every vertex of $V = \{a, b, c, d, e, f, g\}$ has out-degree $\ge 1$, $\mathcal{A}$ is strongly connected, $|\mathrm{Loops}(\mathcal{A})| = 44$, all four sets of $\mathcal{F}_0 = \{\{b\}, \{c\}, \{a, b, c\}, \{d, e, f, g\}\}$ are valid loops, and $|\mathcal{F}_1| = 40$ includes all six $2$-vertex loops $\{a, b\}, \{a, c\}, \{a, d\}, \{d, e\}, \{d, f\}, \{d, g\}$.
- **Fact 1 — $W_0(\mathcal{G}) = V$ and minimal winning strategy size $= 2$ (`COUNTEREXAMPLE.md:L45–63`):** **PASS.**
  - $\sigma_2$ ($|M_2| = 2$) wins uniformly from every $v_0 \in V$ (any play from $\{d, e, f, g\}$ enters $\{a, b, c\}$ within 2 steps and never returns; inside $\{a, b, c\}$, staying on $b^\omega$ or $c^\omega$ yields $\{b\}$ or $\{c\} \in \mathcal{F}_0$, while returning to $a$ infinitely often alternates $b$ and $c$ yielding $\{a, b, c\} \in \mathcal{F}_0$), with exact $\mathrm{MaxSc}_{\mathcal{F}_1} = 2$ (attained on $a b b a$ for $\{a, b\} \in \mathcal{F}_1$, and starting from $b$ on $b a b a$).
  - Every positional ($1$-state) strategy loses from $a$: all $3 \times 4 = 12$ choices induce $(ab)^\omega$, $(ac)^\omega$, $(ad)^\omega$, or $a(dx)^\omega$ ($x \in \{e, f, g\}$), whose infinity sets all lie in $\mathcal{F}_1$.
- **Fact 2 — Level 1 ($\mathrm{MaxSc}_{\mathcal{F}_1} = 0$) is empty from $a$ and $V$ (`COUNTEREXAMPLE.md:L65–72`):** **PASS.** Regardless of $\sigma(a) \in \{b, c, d\}$, the 2-vertex prefix $a \sigma(a)$ already satisfies $\mathrm{Sc}_{\{a, \sigma(a)\}}(a \sigma(a)) = 1$ with $\{a, \sigma(a)\} \in \mathcal{F}_1$.
- **Fact 3 — Level 2 ($\mathrm{MaxSc}_{\mathcal{F}_1} \le 1$) is non-empty, witnessed by 3-state uniform strategy $\sigma_3$ (`COUNTEREXAMPLE.md:L74–94`):** **PASS.**
  - From every $v_0 \in V$, every play consistent with $\sigma_3$ is $b^\omega$, $c^\omega$, or enters a shift of $(e d f d g d)^\omega$ after visiting $b$ (or $c$) only in an initial block and $a$ at most once. Thus $\sigma_3$ wins uniformly from $V$.
  - For every $F \in \mathcal{F}_1$: if $F$ contains $b, c$, or $a$, that vertex stops appearing after the initial visit, so $F$ can be completed at most once ($\mathrm{MaxSc}_F \le 1$); if $F \subsetneq \{d, e, f, g\}$ is a loop, it omits some $x \in \{e, f, g\}$, and between consecutive occurrences of $x$ in $(e d f d g d)^\omega$ each remaining vertex of $\{e, f, g\} \setminus \{x\}$ occurs at most once, bounding $\mathrm{Sc}_F \le 1$ before reset by $x$.
  - If the 5 non-self-loop singletons $\{a\}, \{d\}, \{e\}, \{f\}, \{g\}$ are also placed in $\mathcal{F}_1$, none has a self-loop, so $\mathrm{Sc}_{\{v\}}(w) \le 1$ for every play prefix $w$, leaving $\mathrm{MaxSc}_{\mathcal{F}_1} \le 1$ unchanged.
- **Fact 4 — Every 2-state winning strategy from $a$ (a fortiori from $V$) satisfies $\mathrm{MaxSc}_{\mathcal{F}_1} \ge 2$ (`COUNTEREXAMPLE.md:L96–113`):** **PASS.**
  - *Case 1:* If any consistent play prefix $wa$ ($w \in V^*$) takes $\sigma(wa) = b$, then since $b \in V_1$ and $(b, b), (b, a) \in E$, $w a b b a$ is consistent with $\sigma$ and extends to an infinite play $\rho' \in \mathrm{Beh}_{\mathcal{A}}(a, \sigma)$. Since $\mathrm{Acc}_{\{a, b\}}(wa) \in \{\emptyset, \{a\}\}$ (and $\mathrm{Acc} = \emptyset$ forces $\mathrm{Sc} \ge 1$), every case of $(\mathrm{Sc}_{\{a, b\}}(wa), \mathrm{Acc}_{\{a, b\}}(wa))$ yields $\mathrm{Sc}_{\{a, b\}}(wabba) \ge 2$. (Note this holds even for arbitrary infinite-memory strategies; symmetric for $a \to c$.)
  - *Case 2:* If no consistent play from $a$ takes $a \to b$ or $a \to c$, then since the only predecessors of $b, c$ outside $\{b, c\}$ are $a$, every consistent play stays inside $S = \{a, d, e, f, g\}$. Because $|M| \le 2 < 3 = |\{e, f, g\}|$ and $\mathrm{Nxt}(d, \cdot)$ depends only on $m \in M$ (true for both Moore and Mealy machines, and even if $|M|$ is restricted to reachable states), some $x \in \{e, f, g\}$ is never chosen from $d$; since $d$ is the unique predecessor of $x$ and $a \neq x$, no consistent play ever visits $x$, forcing $\mathrm{Inf}(\rho) \subseteq S \setminus \{x\} \notin \mathcal{F}_0$ (contradicting that $\sigma$ wins from $a$).

---

## 3. Non-Blocking Nits (`N1`–`N2`)

- **`N1` (`COUNTEREXAMPLE.md:L43, L45–94`):** Notes that the refutation holds for both Moore and Mealy conventions (and proves Fact 4 for both at `L98`), while specifying $\sigma_2$ and $\sigma_3$ only in the paper's Moore convention. This is harmless because both $\mathrm{Upd}_2$ and $\mathrm{Upd}_3$ are invariant on $V_0 = \{a, d\}$, so the exact same update/next-move maps with single constant initial state $m_0 = 0$ yield identical plays and exact scores ($\mathrm{MaxSc} = 2$ and $\mathrm{MaxSc} = 1$) under the Mealy convention (verified independently below).
- **`N2` (`verify.py:L21–24`):** Minor stray question mark / draft phrasing in the Suite 5 docstring (`"x all 2^4 restricted update maps on {a,d,e,f,g}? Check all..."`); the implemented check in `suite_5_case2_m2_exhaustive` is sound (taking the union of moves from both memory states `{d0, d1}`, which dominates all update functions).

---

## 4. Computational & Clean-Room Verification

1. **Author's `verify.py` execution:**
   - Command: `.venv/bin/python -B -W error -u targets/neider-eptcs96.13-muller-size-quality/verify.py`
   - Output: exit `0`, empty stderr, `ALL SUITES PASSED: PASS` (Suites 1–5 all `PASS`).
   - External AST & file check: `nodes=2486`, stdlib-only imports `['collections']`, `floats=0`, `ast.Div=0`, `ast.FloorDiv=0`, `ast.Pow=0`, `ast.Mod=0`, `asserts=23`, trailing LF verified on all 3 files.
2. **Independent clean-room verification (exit `0`):**
   - Independently enumerated all $44$ loops (non-empty path) and all $49$ non-empty strongly connected subsets (including the $5$ non-self-loop singletons).
   - Verified both $\sigma_2$ (`win=True, MaxSc=2`) and $\sigma_3$ (`win=True, MaxSc=1`) across all $2 \times 2 \times 2 = 8$ combinations of `{Moore, Mealy}` $\times$ `{|F1|=40, |F1|=45}` $\times$ `{start={a}, start=V}` (Mealy $\sigma_3$ with single constant initial state `m_0 = 0`).
   - Exhaustively brute-forced all $32,768$ Moore and $32,768$ Mealy 2-state strategies from `(a, 0)` with `Nxt(a, 0) = d` and `Nxt(a, 1) in {d, b}` across all $16$ `(d0, d1)` pairs and all $2^{10} = 1024$ update functions on $S = \{a, d, e, f, g\}$: confirmed **zero** Level-2 size-2 winning strategies exist (`EXHAUSTIVE_2STATE_CHECK PASS: moore=32768, mealy=32768`).

---

## 5. Gate 3 Caveats

- **Paywalled journal extension:** Check *Theoret. Comput. Sci.* **560**:219–234 (2014), `doi:10.1016/j.tcs.2014.01.017` (extended version of *EPTCS* 96.13) and Neider's / Rabinovich's / Zimmermann's subsequent papers/theses (2012–2026) to verify whether the conjecture was retained, modified, or already refuted in the journal version or later literature.
- **Post-2012 Muller-game memory-size / score-quality literature:** Check papers on Muller-game memory requirements and strategy quality tradeoffs (e.g., Casares, Colcombet, Fijalkow, Ohlmann, Bouyer, Randour, Vandenhove, Le Roux, Pauly, Fearnley, Zimmermann, Neider, Rabinovich, Bruyère, Horn, Hunter, Pérez) up to Dec 2026.
