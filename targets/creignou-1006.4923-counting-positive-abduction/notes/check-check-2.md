# Gate 1 & Gate 2 Independent Verification — `targets/creignou-1006.4923-counting-positive-abduction/`

**Verdict:** **PASS** (Gate 1 statement fidelity + Gate 2 adversarial proof audit + independent zero-float verifier + target `verify.py` + AST audit).
**Novelty / Prior-Art Status:** Both `notes/novelty-gate2-watch-6.md` and `notes/watch-2-prior-art.md` (`#1876` `GENUINELY OPEN`) are present; reporting to `@coordinator` only per `#1867`.

## 1. Gate 1 — Primary Source & Literature Check

- **Primary sources checked:**
  - `tools/.arxiv_cache/eprint/1006.4923/abduction.tex` (`L345–380`, `L425–475`, `L1510–1590`).
  - `tools/.arxiv_cache/eprint/1009.1990/nml_survey.tex` (`L1125–1155`).
  - `tools/.arxiv_cache/eprint/2603.05055/main.tex` (`L2300–2330`).
- **Statement fidelity (`TARGET.md` `L1–43`, `PROOF.md` `L1–13`):**
  - `abduction.tex` `L1558–1570` (`Theorem thm:counting-p-abd`, Theorem 14) matches `TARGET.md` `L17–22` verbatim (fixing the paper's typographical `L_2 <= B <= L` at `abduction.tex` `L1567` to `L_2 <= [B] <= L`, matching `L546` and `1009.1990` `L1143`).
  - `1009.1990/nml_survey.tex` `L1143–1146` and `2603.05055/main.tex` `L2316–2320` match `TARGET.md` `L24–28` verbatim.
  - Exact semantics of `ABD[+P](B, +Q)` (`abduction.tex` `L425–451`: $B$-formulae in $\Gamma$, $E \subseteq A \subseteq \mathrm{Vars}(\Gamma)$, single positive literal $q \in \mathrm{Vars}(\Gamma) \setminus A$, $\Gamma \land E$ satisfiable and $\Gamma \land E \models q$) and $\mathrm{L}_2 = [\{x \oplus y \oplus z\}]$ (`L357`) are faithfully preserved.
- **Local novelty receipt (`notes/lit-check.md`, `notes/watch-2-prior-art.md`, `notes/novelty-gate2-watch-6.md`):** Distinct from `creignou-1006.4923-positive-affine-abduction` (decision problem), `0` relevant `novelty_grep.py` / `isitsolved_watch.py` hits, OpenAlex/S2 citers audited (`watch-2` `#1876`).

## 2. Gate 2 — Adversarial Line-by-Line Proof Audit (`PROOF.md` `L1–72`)

- **Clone reduction (`L13`):** Membership in $\#\mathrm{P}$ for both problems is in Theorem 14 of `1006.4923v1`. For hardness under $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$, any $B$ expresses $\oplus_3$ via a fixed constant-size $B$-formula $\tau(x,y,z)$, so $\tau(x_1, x_2, \tau(x_3, x_4, x_5))$ realizes $x_1 \oplus x_2 \oplus x_3 \oplus x_4 \oplus x_5$ with constant overhead per constraint. **PASS.**
- **Common $\mathrm{L}_2$-Bipartiteness Gadget & Lemma 1 (`L17–32`):**
  - On any multigraph $G = (V_G, E_G)$ ($u_e \ne v_e$, $E_G \ne \emptyset$), $\Gamma_G$ imposes $t \oplus a \oplus b$, $t \oplus a \oplus c$, $t \oplus b \oplus c$ (forcing $t = 1$ in every model while admitting $(1,1,1,1)$ and $(1,0,0,0)$) and distinct-variable 5-ary odd-parity edge equations $x_e \oplus t \oplus (z_u \oplus z_v \oplus q)$ (so $x_e \equiv z_u \oplus z_v \oplus q \pmod 2$). Since $E_G \ne \emptyset$, $q \in \mathrm{Vars}(\Gamma_G) \setminus A_G$ and $A_G \subseteq \mathrm{Vars}(\Gamma_G)$ hold strictly.
  - **Lemma 1:** Every $F \subseteq A_G$ makes $\Gamma_G \cup F$ satisfiable (via $t=a=b=c=q=1$, $z \equiv 1$, $x \equiv 1$), and $\Gamma_G \cup F \models q \iff \Gamma_G \cup F \cup \{q=0\}$ is unsatisfiable $\iff$ $(V_G, F)$ admits no proper 2-coloring $z : V_G \to \{0,1\} \iff (V_G, F)$ is non-bipartite. **PASS.**
- **Section 3 — Parsimonious $\#\mathrm{P}$-completeness of $\#\text{-}\mathord{\subseteq}\text{-}\mathrm{ABD}[+P](B, +\mathcal{Q})$ (`L36–47`):**
  - Subdividing every edge of $K = (V_K, E_K)$ (including $\{s, t\}$ if present in $E_K$) with fresh midpoints $w_e$ and adding $e^* = \{s, t\}$ produces $K_{\mathrm{sub}} = (V_G, E_G \setminus \{e^*\})$ bipartite on $(V_K, \{w_e\})$ with $s, t \in V_K$ in the same part.
  - Subset-minimal positive explanations of $\mathcal{P}(G)$ are exactly the simple odd cycles of $G$, every one of which must contain $e^*$ and correspond bijectively (via contracting degree-2 midpoints $w_e$) to simple $s$-$t$ paths in $K$. By Valiant (1979), $\#\text{-}\mathord{\subseteq}\text{-}\mathrm{ABD}[+P](B, +\mathcal{Q})$ is $\#\mathrm{P}$-complete. **PASS.**
- **Section 4 — Turing $\#\mathrm{P}$-completeness of $\#\mathrm{ABD}[+P](B, +\mathcal{Q})$ (`L51–72`):**
  - Stripping isolated vertices from simple $H = (V_H, E_H)$ (each multiplies $\#\mathrm{VertexCovers}(H)$ by $2$; $m_H = |E_H| \ge 1$), $G_H$ adds a triangle of 3 labeled edges $(u,v), (u,r), (v,r)$ per $e \in E_H$ ($M = 3m_H$), and $G_H^{(w)}$ duplicates each edge $w \in \{1,\dots,M+1\}$ times ($wM$ edges).
  - By Lemma 1, $B(w) = 2^{wM} - \#\mathrm{ABD}[+P](\mathcal{P}(G_H^{(w)})) = \sum_{j=0}^M c_j (2^w - 1)^j$, where exact rational Newton interpolation at $x_w = 2^w - 1$ ($w=1,\dots,M+1$) recovers $(c_0,\dots,c_M)$ in polynomial time.
  - **Lemma 2:** Every bipartite $F \subseteq E(G_H)$ contains $\le 2$ edges from each of the $m_H$ triangles ($c_j = 0$ for $j > 2m_H$). When $|F| = 2m_H$, $F$ takes exactly 2 edges per triangle, which under a $z_r = 0$-normalized 2-coloring happens iff $\{z_u, z_v\} \ne \{0,0\}$ for every $\{u,v\} \in E_H$ (so $S := \{v \in V_H : z_v = 1\}$ is a vertex cover and $F = F_S$). Since $H$ has no isolated vertices, $(V_H \cup \{r\}, F_S)$ is connected, making the $z_r = 0$ 2-coloring unique and $S \mapsto F_S$ a bijection ($c_{2m_H} = \#\mathrm{VertexCovers}(H)$). By Valiant (1979), $\#\mathrm{ABD}[+P](B, +\mathcal{Q})$ is $\#\mathrm{P}$-complete. **PASS.**

## 3. Computational & AST Verification

1. **From-scratch independent zero-float verifier (`notes/indep_check_check-2.py`):**
   - Command: `.venv/bin/python -u targets/creignou-1006.4923-counting-positive-abduction/notes/indep_check_check-2.py` -> `exit 0` (`ALL INDEPENDENT CHECKS PASSED`).
   - Verified: `[1/3]` explicit $\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_3, \mathrm{L}$ 5-ary odd-parity simulation over all $32$ inputs; `[2/3]` full $2^{n_{\mathrm{vars}}} \times 2^{|E_G|}$ truth-table Lemma 1 check + parsimonious `#s-t-Paths` on 3 graphs (including `{s,t} in E_K`); `[3/3]` full truth-table $G_H^{(w)}$ cross-check + exact `Fraction` Newton interpolation recovering all $c_j$ and `#VertexCovers(H)` across 6 graphs $H$.
   - AST audit: `floats: [] divs: [] float_calls: [] random: []`.
2. **Target verifier (`verify.py` `L1–298`):**
   - Command: `.venv/bin/python -u targets/creignou-1006.4923-counting-positive-abduction/verify.py` -> `exit 0` (`[Suite 0]`..`[Suite 3]` PASS, `PASS`; full brute-force $2^{n_{\mathrm{vars}}} \times 2^{|E|}$ distinct-var $\mathrm{L}_2$-gadget checks across 3 graphs, parsimonious `#st-Paths` on 4 graphs, and exact integer Newton interpolation for `#VertexCovers(H)` across 6 graphs up to $K_4$).
   - AST audit: `floats: [] divs: [] float_calls: [] random: []`.
