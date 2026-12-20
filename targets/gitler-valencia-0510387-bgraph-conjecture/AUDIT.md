# Blind Adversarial Pro Audit (`audit-1`) — `gitler-valencia-0510387-bgraph-conjecture`

- **Auditor:** `audit-1` (Pro, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-2.md`, and cached primary sources `tools/.arxiv_cache/eprint/math_0510387.src` & `math_0510387v1.src`)
- **Target:** `targets/gitler-valencia-0510387-bgraph-conjecture/`
- **Primary Sources Verified Verbatim:**
  - `tools/.arxiv_cache/eprint/math_0510387.src` (`BoundsII210610.tex`, `arXiv:math/0510387v3`, 2013-08-30; *Bol. Soc. Mat. Mex.* (3) **16** (2010), 73–94):
    - Theorem/Conjecture counter declarations (L158–168: shared `[Theorem]` counter);
    - $B$-graph & $\sigma_v$-cover definitions (L1763–1772: every vertex belongs to a maximum stable set; $\sigma_v(G)$ = max $m$ such that every vertex belongs to a maximal independent set of size $\ge m$; $B$-graph $\iff \sigma_v(G) = \alpha(G)$);
    - $\omega_e$-clique covering definition (L1949–1953);
    - **`Conjecture 3.10`** (`\label{conje-prin}`, L2010–2025): $B$-graph without isolated vertices $\implies \omega_e(G)\sigma_v(G) \le |V(G)|$, plus *"Furthermore"* disjoint $\omega_e(G)$-clique cover meeting every maximum stable set $M$ in 1 vertex each;
    - Hypergraph definitions (L2109–2124: $r$-uniform, isolated vertex, pairwise/strong stable set — no two vertices in a common hyperedge — $\alpha(\mathcal{H})$, $\sigma_v(\mathcal{H})$);
    - **`Conjecture 3.14`** (`\label{consecuencia2}`, L2139–2147, citing Valencia 2003 Ph.D. Thesis `Conjecture 3.2.12`) and 2-section reduction $G(\mathcal{H})$ (L2149–2163).
  - `tools/.arxiv_cache/eprint/math_0510387v1.src` (`BoundsII-070705.tex`, `arXiv:math/0510387v1`, 2005-10-18, **21.2 yrs**): **`Conjecture 2.11`** (`\label{conje-prin}`, L710–732) and **`Conjecture 2.12`** (`\label{consecuencia2}`, L735–744) — identical statements with $\alpha_v$ in place of $\sigma_v$.
- **Verdict:** **`PASS`** — Complete, self-contained, hand-checkable, and airtight refutation (**`FALSE`**) of **both** `\ref{conje-prin}` (`Conjecture 3.10` in v3 / `2.11` in v1) and `\ref{consecuencia2}` (`Conjecture 3.14` in v3 / `2.12` in v1 / Valencia 2003 `Conjecture 3.2.12`). Zero mathematical, quantifier, definition, or verification flaws found; one minor non-blocking numbering note in §4.

---

## 1. Exact Statement & `CHARTER.md` L15 Compliance

- **Full exact-statement refutation:** Unconditionally disproves both the main inequality $\omega_e(G)\sigma_v(G) \le |V(G)|$ (and its *"Furthermore..."* disjoint-clique-cover clause, since $3$ disjoint $K_4$'s require $12 > 11$ vertices; additionally refuted at equality $9 = 9$ on $G_9$) and the $r$-uniform hypergraph conjecture $r\sigma_v(\mathcal{H}) \le |V|$.
- **Definition fidelity:** Checked explicitly against `BoundsII210610.tex` that:
  1. $B$-graph means **existential** cover ($\forall v \in V,\,\exists$ maximum stable set $M \ni v$, i.e. $\sigma_v(G) = \alpha(G)$), NOT well-covered (our counterexample $G$ has 16 maximal independent sets: 9 of size 3 covering all 11 vertices, and 7 of size 2; thus $\alpha(G) = \sigma_v(G) = 3$).
  2. Hypergraph stability in `BoundsII210610.tex` L2115 is literally pairwise non-co-membership ($|M \cap E| \le 1$ for all $E \in \mathcal{E}$), matching independent sets of the 2-section $G(\mathcal{H})$ identically (explicitly noted by Gitler–Valencia at L2149–2156).
  3. Consistent with Galvin–Goddard (`BoundsII210610.tex` L2048–2054): for $q = \omega_e - 1 = 3, p = \sigma_v - 1 = 2$, their lower bound is $2 + 3 + \sqrt{24} \approx 9.90 \le 11$.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

1. **Theorem 1 (L13–75):**
   - **Data (L15–25):** 8 pairwise distinct 4-subsets $E_1, \dots, E_8 \subseteq \{0, \dots, 10\}$; union is $\{0, \dots, 10\}$ (no isolated vertices); exact 2-section has 29 edges matching printed $E(G)$ verbatim.
   - **Connectivity (L36–37):** Checked every single intersection and new-vertex step of $E_1 \cup E_8 \cup E_5 \cup E_2 \cup E_3 \cup E_4 = \{0, \dots, 10\}$ — exact.
   - **$\omega_e(G) = 4$ (L39–40):** Every edge lies in some $E_i$ inducing $K_4$, so $\omega_e(G) \ge 4$; vertex $0$ lies only in $E_1$, so $\deg_G(0) = 3$ and edge $(0, 5)$ lies in no $K_5$, forcing $\omega_e(G) \le 4$ (in fact $\omega(G) = 4$). Exact.
   - **$\alpha(G) = \alpha(\mathcal{H}) \le 3$ (L42–52):** Partition $Q_1 \sqcup Q_2 \sqcup T_3 = \{0,5,9,10\} \sqcup \{1,3,7,8\} \sqcup \{2,4,6\}$ verified disjoint, covering all 11 vertices, with $Q_1 = E_1$, $Q_2 = E_3$, and $T_3$ a triangle via $\{2,4\} \subseteq E_7$, $\{2,6\} \subseteq E_5$, $\{4,6\} \subseteq E_4$. Exact.
   - **$\sigma_v = \alpha = 3$ (L54–72):** All 8 printed neighborhoods $N_G(0), N_G(1), N_G(2), N_G(3), N_G(4), N_G(5), N_G(7), N_G(9)$ match $E(G)$ verbatim; all 6 triples $M_1, \dots, M_6$ are independent sets covering $\{0, \dots, 10\}$, hence maximum (and maximal) of size 3. Exact.
   - **Refutation (L74–75):** $4 \cdot 3 = 12 > 11$. Exact.
2. **Corollary (L79–89):** Disjoint unions $G^{\sqcup t}, \mathcal{H}^{\sqcup t}$ ($t \ge 1$) have $|V| = 11t$, no isolated vertices, 4-uniformity, $\omega_e(G^{\sqcup t}) = 4$ (every clique lies within a single component), and componentwise decomposition of (maximal) stable sets giving $\alpha = \sigma_v = 3t$ and $4 \cdot 3t = 12t = 11t + t > 11t$. Airtight.
3. **Remark $G_9$ (L93–97):** Connected 9-vertex, 18-edge graph with $\omega_e = \alpha = \sigma_v = 3$, 8 maximum stable sets, and 0 partitions of $V(G_9)$ into 3 vertex-disjoint triangles (in fact `deg(2)=2` forces `{2,5,6}`, leaving `N(7) \setminus {2,5,6} = {1,3}` non-adjacent), so all 8/8 maximum stable sets fail the *"Furthermore"* clause at equality $9 = 9$. Exact.

---

## 3. Verification & Independent Clean-Room Check

1. **Author `verify.py` (305 lines):**
   - External AST audit: `IMPORTS: ['ast', 'itertools']`, zero floats/complex/`ast.Div`/`ast.Pow` (only `open` is inside `ast_self_audit(__file__)` at L11).
   - Execution: `.venv/bin/python -B -W error -u targets/gitler-valencia-0510387-bgraph-conjecture/verify.py` → **exit `0`** (`ALL SUITES PASSED`).
2. **Independent clean-room zero-float enumeration (`audit-1`, exit `0`):**
   - Exhaustively enumerated all $2^{11} = 2,048$ subsets of $V(G)$ directly against both $E(G)$ and $\mathcal{E}(\mathcal{H})$: verified identical stable-set families, exact $\omega(G) = \omega_e(G) = 4$, `16` maximal independent sets (sizes `2, 3`; `9` maximum of size `3`), exact literal $\alpha(G) = \sigma_v(G) = \alpha(\mathcal{H}) = \sigma_v(\mathcal{H}) = 3$, all 8 printed neighborhoods, connectivity chain, $Q_1 \sqcup Q_2 \sqcup T_3$, and $M_1, \dots, M_6$.
   - Exhaustively enumerated all $2^9 = 512$ subsets of $V(G_9)$: verified connected, $\omega_e = \alpha = \sigma_v = 3$, `8` maximum stable sets, and `0` vertex-disjoint triangle partitions of $V(G_9)$ (hence `8/8` fail *"Furthermore"*).

---

## 4. Minor Non-Blocking Promotion-Time Polish Note

- **Exact Conjecture numbering (`TARGET.md` L29, L36):** `TARGET.md` labels them ordinal `Conjecture 1` / `Conjecture 2`; in the paper's shared `[Theorem]` counter, `\ref{conje-prin}` is **`Conjecture 3.10`** (`v3` `BoundsII210610.tex` L2010) / **`Conjecture 2.11`** (`v1` `BoundsII-070705.tex` L710), and `\ref{consecuencia2}` is **`Conjecture 3.14`** (`v3` L2140) / **`Conjecture 2.12`** (`v1` L737). Both `TARGET.md` and `PROOF.md` already cite the exact LaTeX labels and line numbers; optionally display `Conjecture 3.10` / `Conjecture 3.14` in `TARGET.md` on promotion.
