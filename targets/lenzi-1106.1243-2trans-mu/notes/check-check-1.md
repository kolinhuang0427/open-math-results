# Gate 1 Independent Verification — `lenzi-1106.1243-2trans-mu`

**Verdict: PASS** (both open questions for $2$-transitive graphs — non-collapse to modal logic on wellfounded $2$-transitive graphs and infinite fixpoint hierarchy $\Sigma_k \neq \Pi_k$ for all $k\ge 2$ — plus Bonus Theorem 3 linear model-checking reduction verified; 2 tiny non-blocking editorial nits)

## 1. Files, Duplicates, and Primary Source Check

- `TARGET.md` (27 lines), `PROOF.md` (181 lines), and `verify.py` (604 lines) are present; `CONTESTED.md` is absent; no local duplicates matching `1106.1243` or `lenzi` in `targets/`, `INDEX.md`, or `RESULTS.md` (the single `RESULTS.md` hit is for `belkhir-0710.2419-games-mucalc-strict`, unrelated).
- Primary source `tools/.arxiv_cache/eprint/1106.1243.src` was extracted into scratch without modifying the cache.
- Verbatim open questions confirmed at `17_5_final.tex:70–71` (and Section 3.3, `17_5_final.tex:169`):
  > *"First, the analogue of de Jongh-Sambin Theorem is false for wellfounded $P$-transitive graphs: on these graphs, the $\mu$-calculus does not collapse to modal logic. Hence the same happens for $3$-transitive graphs, in contrast with wellfounded transitive graphs (the case of $2$-transitive graphs is open). Second, we show the infinity of the fixpoint hierarchy over $P$-transitive graphs, hence over $3$-transitive graphs: this is again in contrast with transitive graphs, where the hierarchy collapses to alternation $2$ (and again we do not know what happens for $2$-transitive graphs)."*
- Definitions verified verbatim against `17_5_final.tex`: modal depth (`86–88`), $\mu$-calculus syntax & unique bindings (`104–112`), fixpoint hierarchy $\Sigma_n, \Pi_n, \Delta_n$ (`116–124`), wellfoundedness (`158`), $k$-transitivity (`167`).

## 2. Proof Audit (`PROOF.md`)

- **Theorem 1 (Failure of de Jongh–Sambin on finite wellfounded $2$-transitive graphs):** 100% sound.
  - $M_d$ has $3d+1$ vertices, is strictly acyclic under $\mathrm{rk}(u_i)=\mathrm{rk}(v_i)=2i, \mathrm{rk}(h_i)=2i-1$, and satisfies $R_d^+ = R_d^1 \cup R_d^2$ (hence $2$-transitive under both $R^3\subseteq R^{\le 2}$ and $R^+ = R^1\cup R^2$).
  - Kleene approximants yield $\llbracket \mu X.(Q\vee(P\wedge\langle\ \rangle X))\rrbracket_{M_d} = \{u_0,\dots,u_d\}$, separating $u_d$ from $v_d$.
  - Induction gives $M_d, u_k \leftrightarroweq_{k-1} M_d, v_k$ for $1\le k\le d$; setting $d=\max(2, md(\alpha)+1)$ refutes any modal equivalent $\alpha$.
- **Theorem 2 ($\Sigma_k \neq \Pi_k$ over $2$-transitive graphs for every $k\ge 2$):** 100% sound.
  - **Claim A:** Hubbed completion $T'$ has diameter $2$ (every ordered pair, including $(h,h)$ via $h\to\varepsilon\to h$, has a path of length $1$ or $2$), hence $2$-transitive.
  - **Claim B:** Relativized Walukiewicz formula $W_k^P$ uses $\sigma_i=\nu$ ($i$ even), $\mu$ ($i$ odd) with $\nu X_0$ innermost and $\sigma_{k-1} X_{k-1}$ outermost, so $W_k^P \in \Sigma_k$ for even $k$ and $W_k^P \in \Pi_k$ for odd $k$; because $h\models\neg P$ and all $u\in\{0,1\}^*$ satisfy $P$, $T',\varepsilon\models W_k^P \iff T,\varepsilon\models W_k \iff d$ wins $\mathcal{G}(T)$ from $\varepsilon$.
  - **Claim C & Remark:** Dependency-DAG priority assignment $\mathrm{prio}(X)$ satisfies $\mathrm{prio}(X)\equiv p_0(X)\pmod 2$, $\mathrm{prio}(X)\le r$ for $\Sigma_r/\Pi_r$, and $\le r-1$ for $\Sigma_{2m}$ and $\Pi_{2m+1}$, so every bound variable of $\phi\in\mathcal{C}_k$ has priority in $\{0,\dots,k-1\}$. The evaluation-game remark (unique outermost $X$ visited i.o. dominates all inner $Y$ visited i.o. via pigeonhole on free variables exiting $\sigma_Y Y.\chi_Y$) is completely rigorous.
  - **Claim D & Banach Fixpoint conclusion:** Every construction rule for $I(T,w,\psi)$ preserves winning conditions (hub spines carry losing priorities $(d,1)$ / $(c,0)$; padding sinks are losing; $\phi_0 = \phi\wedge(P\vee\neg P)$ fixes the depth-$0$ label $(c,0)$). The strong induction $m\le K-|w|+1 \implies I(T,w,\psi)=_m I(T',w,\psi)$ checks out in all 6 cases (with $n(v)=b(v)+1 \ge |v|+2$ injective on $\{0,1\}^*$), proving $G_\phi$ is a $\frac{1}{2}$-contraction on complete nonempty ultrametric space $M_k$. The fixpoint $T_0=G_\phi(T_0)$ yields $T_0',\varepsilon\models\neg W_k^P \iff T_0',\varepsilon\models W_k^P$, contradiction.
- **Bonus Theorem 3 (Linear-time model-checking reduction to $2$-transitive graphs):** 100% sound for every nonempty finite graph $G$ (including deadlock vertices, where $\mathrm{Succ}_{G'}(v)=\{h\}$ with $h\models\neg P$ preserves both $\langle\ \rangle$ and $[\ ]$ semantics; transfinite induction preserves $\mu$ and $\nu$).

## 3. Independent Clean-Room Check & Finder `verify.py` Audit

- **Clean-room script** (`scratch/check_lenzi11.py`, pure integer/set/string arithmetic, zero floats, written before reading `verify.py`):
  - `PASS Theorem 1: M_d (d=2..12) |V|=3d+1, acyclic, 2-transitive, phi={u0..ud}, u_k <->_{k-1} v_k (not k)`
  - `PASS Theorem 2 Claim C: prio exact for W_2^P, W_3^P, W_4^P & composition`
  - `PASS Theorem 2 Claim D: n(v) injective & >=|v|+2 (511 strings), finite-depth contraction verified for j=0..4`
  - `PASS Bonus Theorem 3: G' 2-transitive & exact equivalence on 4 graphs x 4 formulas (incl. deadlock, Sigma_3)`
  - `ALL CLEAN-ROOM CHECKS PASSED`
- **AST audit of `targets/lenzi-1106.1243-2trans-mu/verify.py`:** `lines=604 imports=['__future__', 'collections', 'typing'] floats=[] fnames=[] divs=[]`.
- **Runtime check** (`.venv/bin/python -B -W error -u targets/lenzi-1106.1243-2trans-mu/verify.py`, exit `0`):
  - `OK: lenzi-1106.1243-2trans-mu verified (zero floats, zero divisions)`
  - `Theorem 1: M_d checked for d=2..12 (acyclic, 2-transitive, sat={u0..ud}, u_k ~_{k-1} v_k)`
  - `Theorem 3: hub G' checked on 8 diverse graphs x 5 mu-formulas (Sigma_1..Sigma_3)`
  - `Theorem 2: prio(X) on 7 cases, n(v) on 511 nodes, contraction verified for j=0..4`

## 4. Minor Non-Blocking Nits

1. `PROOF.md:105` (Claim C composition case): when $Y$ occurs multiple times in $\psi$, each substituted copy of $\alpha$ should receive distinct fresh bound variables (standard $\alpha$-conversion preserving unique variable bindings).
2. `PROOF.md:159` cites `17_5_final.tex:529` and `17_5_final.tex:419`; in the extracted source, the corresponding lines are `17_5_final.tex:496` ($\neg(P\text{-}W_n) \leftrightarrow P\text{-}W_n$) and `17_5_final.tex:378, 400` ($\Sigma_n$ formula $W_n$ / $P\text{-}W_n$).
