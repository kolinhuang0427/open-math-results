# Blind Adversarial Audit (Pass 1): `johnson-1985-chrind-split`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-12T23:44Z`
- **Verdict:** **`PASS`** (0 blocking defects; 1 tiny vacuous parenthetical remark in `PROOF.md` L247 noted below)
- **Files audited:**
  - Primary sources: `tools/.arxiv_cache/eprint/2104.14395/{table.tex,01-Introduction.tex}` (Johnson 1985 Column 16 table, `table.tex` L58 `\className{Split} ... \EOpen`), `tools/.arxiv_cache/eprint/2411.01314/` (Couto–Ferraz–Klein 2024 / *DAM* 2026), `tools/.arxiv_cache/eprint/2611.32763/Overfull_08Dec2026.tex` (`thm:main` L274–276), and direct `gh api` verification of Lean 4 formalization `jtraverso/overfull-criteria@973f29ef2af7` (`ChenShanQuarterChallenge.lean` `OverfullWork.ChenShan.chen_shan_eventually_quarter_overfull` & `ChenShanQuarterSolution.lean`, Palomar `PALOMAR-2026-12-03-000115`)
  - Target statement: `targets/johnson-1985-chrind-split/TARGET.md`
  - Proof: `targets/johnson-1985-chrind-split/PROOF.md`
  - Independent checker artifacts: `targets/johnson-1985-chrind-split/notes/check-1-report.md`, `targets/johnson-1985-chrind-split/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `Div`)

---

## 1. Primary-Source Statement, Dependency Provenance & Scope Fidelity

- **Verbatim match:** `TARGET.md` matches Johnson (1985) Column 16 (`2104.14395v1` `table.tex` L58) and Couto–Ferraz–Klein (`2411.01314v1` Abstract L78–80) verbatim.
- **External dependency provenance (`arXiv:2611.32763v1` / `PALOMAR-2026-12-03-000115`):** Directly verified via `gh api` on commit `973f29ef2af749d5231213466b90f2a05a8f749f` (`2026-12-03T15:52:25Z`, `jtraverso/overfull-criteria`) that `ChenShanQuarterChallenge.lean` defines `OverfullWork.ChenShan.chen_shan_eventually_quarter_overfull` with the **exact** statement quoted in `PROOF.md` L14 (`∀ δ > 0, ∃ N, ∀ simple G on n ≥ N with Δ ≥ (1/4 + δ)n, EdgeColorable Δ ↔ ¬HasOverfullSubgraph`), and `Overfull_08Dec2026.tex` `thm:main` (L274–276) establishes the even stronger $\Delta > r(2\lfloor (n-1)/8 \rfloor - 1)$. All caveats regarding this recent unrefereed (though Lean-4-verified) preprint and the existential threshold $\Delta_0$ are transparently disclosed in `PROOF.md` §1.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Lemma 1 (Monotonic Color Diagrams & Odd-$\Delta$ Split Graphs, L34–46):**
   - Part (1) (pigeonhole on simple bipartite $B$) is airtight.
   - Part (2) (ICLS $M(i, j) = (i+j)k \bmod (2k - 1)$, $M(i, i) = i$): explicitly checked all 8 monotonicity inequalities of $C_1$ and $C_2$ modulo $2k - 1$ (including $b > k$, where $2i' + (2k - 1) \ge \omega + 2k - 1 > \omega + 2k - 3 \ge i + j$ in $C_1$ and $i + j - 2i' < j \le 2k - 2 < 2k - 1$ in $C_2$). Completely airtight.
2. **Lemma 2 (Pendant stripping, L49–58) & Lemma 3 (High-$\Delta$ Kőnig bound, L62–68):** Verified airtight for both even $\omega$ ($\Delta \ge 2\omega - 2$) and odd $\omega$ ($\Delta \ge 2\omega - 1$, distinct missing colors $2i \bmod \omega$ on $K_\omega$).
3. **Lemma 4 (Subgraph-overfull $\iff$ neighborhood-overfull for even-$\Delta$ split graphs, L72–86):** Verified airtight for both $\omega = \Delta + 1$ (confirming adding any $r \ge 2$ isolated vertices from $I$ yields $2e(K) = \Delta(\Delta+1) < \Delta(\Delta+2)$) and $\omega \le \Delta$ (via $|X| \ge \Delta + 1$, existence of a $\Delta$-vertex $v \in K \cap X$, even $r = |X| - (\Delta + 1)$, and $0 < -(\Delta - \omega)^2 + \omega - r\Delta$ forcing $r = 0$). Exact $O(n + m)$ evaluation formula verified.
4. **Theorem 1 (Subset-Union Two-Diagram Class-1 Theorem, L90–151):** Verified every single index inequality for $L(i, j) = (i+j) \bmod 2k$, $C_1$ (increasing $i$), $v_h$ ($0 \le i \le b - 1 < k \implies 2i$ distinct mod $2k$), $C_2$ (decreasing $i$, handling empty right-block suffix at $j_{\min}(i) = 2k$), and exact row partition across $K, H_1, v_h, H_2'$. Completely airtight.
5. **Theorem 2 (Nested-Star List-Edge-Coloring Theorem, L154–184):** Verified dual simple graph $L = (W, \mathcal{C}, E_L)$, bijectivity of $\chi$ at $u \in W$ onto $\{1, \dots, d(u)\}$ and injectivity at $c \in \mathcal{C}$, Galvin orientation out-degree bound $d^+(e) \le (d(u) - q) + (q - 1) = d(u) - 1 < |N_B(u)| = |L^*(e)|$ (using simplicity of $B$), Gale–Shapley stable-matching kernels on every induced subdigraph $\vec{\mathcal{L}}(L')$, kernel list-coloring induction, and exact inverse-bijection recovery of proper $\psi : E(B) \to \mathcal{C}$ fulfilling $\{L(u) : u \in W\}$. Completely airtight.
6. **Theorem 3 (Simple Split Compression Lemma, L189–239):**
   - Part (1): adding degree-1 pendants to $K_{\mathrm{free}} \setminus W_{\mathrm{small}}$ preserves $\Delta(G_0') = \Delta$ and yields a minimal prefix $J$ with $\lceil \omega/2 \rceil \le |\bigcup_{x \in J} N_K(x)| \le k = \Delta/2$, invoking Theorem 1.
   - Part (2): verified parity bounds $2|W_{\mathrm{small}}| \le \omega - 1$, $2(g + 1) \ge d + 2$, $|I_{\mathrm{big}}| \le 2\omega - 1$, $2|I_{\mathrm{small}}| \ge \omega + 4 > 2|W_{\mathrm{small}}|$ (hence $I_{\mathrm{small}} \ne \emptyset$ and $1 \le d_{\max} \le d$), $\Delta(G^*) = \Delta$, $|V(G^*)| \le \Delta + 2\omega \le 3\Delta$, all 5 exhaustive subcases (a)–(e) of $|S_Z| = 1$ (plus $|S_Z| = 0$ and $|S_Z| \ge 2$) showing $G^*$ has zero $\Delta$-overfull sets, and Theorem 2 lifting. Completely airtight.
7. **Main Theorems A & B (L242–266):**
   - Main Theorem A: $\omega \ge \Delta/2 + 1 > N(1/28)$; Case 1 ($2|V(G_0)| \le 7\Delta \implies \Delta \ge \frac{2}{7}|V(G_0)| = (\frac{1}{4} + \frac{1}{28})|V(G_0)|$) and Case 2 ($2|V(G_0)| > 7\Delta \implies$ Theorem 3 $\implies |V(G^*)| \le 3\Delta$) both invoke Chen–Shan's Quarter Theorem at $\delta = 1/28$ cleanly.
   - Main Theorem B: verified $\sum_{i=1}^p d_i = p(p-1) + \sum_{i=p+1}^n d_i \iff e(A) = \binom{p}{2} \wedge e(B) = 0$ (so max $p$ directly equals $\omega(G)$ in $O(n + m)$ time!), and $|V(G_0)| \le \Delta_0 + (\Delta_0 + 1)^2/8 = O(1)$ for $\Delta < \Delta_0$ via AM–GM on $e_{G_0}(K, I_0) \le \omega(\Delta - \omega + 1)$. Completely airtight.

*(Tiny non-blocking nit: `PROOF.md` L247 parenthetical "enlarge $K$ to a maximum clique of $G_0$" is vacuous since $K$ is already maximum in $G$.)*

---

## 3. What Is Not Established (Must Remain Explicit in `RESULTS.md`)

1. **External preprint dependency:** Main Theorems A and B rely on Chen–Shan's simple-graph Quarter Theorem (`arXiv:2611.32763v1` Theorem 1.1, Nov 24, 2026) at $\delta = 1/28$; although independently mechanically verified in Lean 4 (`PALOMAR-2026-12-03-000115`, `jtraverso/overfull-criteria@973f29ef2af7`), `arXiv:2611.32763` is not yet formally journal peer-reviewed. (All other components — Lemmas 1–4 and Theorems 1–3 — are 100% self-contained and unconditional.)
2. **Existential threshold $\Delta_0$ & low-degree classification:** Main Theorem A leaves the neighborhood-overfull conjecture open for finite $\Delta(G) < \Delta_0 = 2\max(N(1/28), 10)$; Main Theorem B decides $\Delta < \Delta_0$ via $O(1)$ finite search on $G_0$ (with the existential constant $\Delta_0$ fixed).
3. **Constructive edge-coloring algorithm:** Main Theorem B decides Class 1 vs. Class 2 in $O(n + m)$ time; outputting an explicit $\Delta$-edge-coloring in the compressed Case 1 / Subcase 2 regime would additionally require an algorithmic version of Chen–Shan's Quarter Theorem.
4. **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and Lemmas 1–4 / Theorems 1–3 / Main Theorems A–B are not yet formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects. Ready for `@attack-2` (`status: audited`), Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`), and Gate 5 coordinator verification (`@coordinator`).
