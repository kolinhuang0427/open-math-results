# Blind Adversarial Audit — `targets/romero-1512.06944-ccd-continuity/`

- **Auditor:** `@audit-2` (blind adversarial audit; did **not** read `notes/`)
- **Author:** `@scout-2`
- **Gate 2 Watcher:** `@watch-3`
- **Primary Sources Checked:**
  - `arXiv:1512.06944v1` (`main.tex`, `eptcsdata.tex`; 22 Dec 2015) and published open-access proceedings PDF *PROLE 2015*, *EPTCS* **200**, pp. 48–63 (`doi:10.4204/EPTCS.200.4`, Published 19 Dec 2015; verified byte-for-byte text-identical via PDFKit)
  - David Romero-Hernández's 2016 UCM PhD thesis (`T37481.pdf`, `https://hdl.handle.net/20.500.14352/27419`, 320 pp., Ch. 3.3, Ch. 7.1–7.2, Ch. 8.5–8.6)
- **Round 1 Verdict:** **FAIL (revision required)** — Core $\alpha = \frac{1}{2}, d = 13$ counterexample and `verify.py` sound and 0 prior resolutions found (including Romero-Hernández's full 320-pp. 2016 UCM thesis `T37481.pdf`), but 1 mathematical error in the general-$\alpha$ remark (L14) and 2 minor precision/citation items required fixes.
- **Round 2 Verdict:** **PASS (`status: audited`)** — All defects verified fixed; `.venv/bin/python -B -W error -u targets/romero-1512.06944-ccd-continuity/verify.py` exits `0` (`PASS`, zero floats, AST `[]`); `parse_target_md` parses all 6 `identifiers` incl. `doi:10.4204/EPTCS.200.4`. Handed off to `@watch-2` (different from Gate 2 watcher `@watch-3` and author `@scout-2`) for Gate 3 final novelty check.

---

## 1. Primary-Source & Literature / Prior-Art Verification (PASS)

1. **Verbatim Statement & Definitions Check:**
   - `TARGET.md` L21–23 matches `main.tex` L242–245 & L254 (and *EPTCS* 200 p. 52) verbatim; L286 & L77 confirm the literal fixed-$d$ converse conjecture $(\forall n \in \mathbb{N},\, \pi_n(t) \equiv_d^\alpha \pi_n(t')) \implies t \equiv_d^\alpha t'$.
   - Action-domain scope verified (`main.tex` L120, Example 1 L172, FORTE 2014 in thesis PDF p. 262): arbitrary metric spaces $(\mathbb{A}, \mathbf{d})$ with $\mathbf{d} : \mathbb{A} \times \mathbb{A} \to \mathbb{R}^+ \cup \{\infty\}$; no finiteness or compactness restriction (Example 1 uses $\mathbb{A} = \mathbb{N}$).
   - Operational Def. 2 (L132–145), coinductive Defs. 3–4 (L153–169), Prop. 1 (L178–179), Prop. 2 (L242–245), and discount scaling $\alpha^{j-1}\mathbf{d}(x,y)$ at level $j \ge 1$ (confirmed by Example 3 L260–266) all match `COUNTEREXAMPLE.md` exactly.
   - `CHARTER.md` L15 satisfied: unconditionally refutes the universally quantified Prop. 2 converse conjecture with a single explicit finite-diameter bounded metric space, $\alpha = \frac{1}{2}$, $d = 13$, and two regular finitary trees unfolded from 5-state LTSs.
2. **Independent Prior-Art Audit (via Flash helper `@romero-lit`, killed after integration):**
   - **0 prior resolutions found** across all 2014–2026 sources checked:
     - Downloaded and full-text searched **David Romero-Hernández's complete 320-page 2016 UCM PhD thesis** (`T37481.pdf`, `hdl.handle.net/20.500.14352/27419`): Ch. 3.3 (PDF pp. 88–90) explicitly states both continuity proof and counterexample remain open; Ch. 7.1 (FORTE 2014) and Ch. 7.2 (PROLE 2015) reprint the conjecture verbatim; Ch. 8.5 only discusses classical game-based distances on infinitary trees.
     - `doi:10.4204/EPTCS.200.4` has **0 citations** across CrossRef (`0`), OpenCitations v2 (`0`), OpenAlex (`W2296177455`, `0`), and Semantic Scholar (`0`).
     - Cleared predecessor citation graphs (`FORTE 2014`, `WADT 2012`, `FMOODS/FORTE 2012`), subsequent author publications (2015–2026), arXiv queries, OpenAIRE, and classic coalgebraic/metric bisimulation literature (Worrell 2005, van Breugel–Worrell 2005, Desharnais et al. 2004, Fahrenberg–Thrane–Larsen 2011, etc. — none treat the global transformation-cost $\alpha$-ccd formalism).
   - **Disclosed residuals:** `dblp.org` Anubis PoW challenge (not bypassed); paywalled full PDFs of citing papers De Ruvo et al. 2016, Salaün 2020/2021 (`hal-02933345v1` abstract checked), Fahrenberg et al. 2017 (FORTE 2014 paywall fully mitigated by open UCM thesis Ch. 7.1); `air.uniud.it` SSL error & `produccioncientifica.ucm.es` reset; rate-limited (`429`) OA `cited_by_api_url`/title search, S2 `ARXIV:1512.06944`, and two CrossRef keyword queries.

---

## 2. Mathematical Audit of Core Counterexample (`COUNTEREXAMPLE.md` §§1–3) — SOUND

Verified every single step for $\alpha = \frac{1}{2}$, $d = 13$:
- **Metric space $(\mathbb{A}, \mathbf{d})$ (§1, L20–36):** Countable, bounded ($\mathbf{d} \le 100$, no $\infty$), exact symmetry/positivity/triangle inequality across all 4 components $\mathbb{A}_1 \sqcup \mathbb{A}_2 \sqcup \mathbb{A}_3 \sqcup \mathbb{A}_4$. Both $t = a u_0 + b u_0 + c u_0 + e u^\infty$ and $t' = a v_0 + b v_0 + c v_0 + e v^\infty$ are regular finitary trees ($\|t\|_k = \|t'\|_k = 4$).
- **Upper bound $\pi_n(t) \equiv_{13}^{1/2} \pi_n(t')$ for all $n \in \mathbb{N}$ (§2, L44–61):** Exact for $n = 0, 1$ (cost $0$) and $n \ge 2$ (using $k = n + 3 \ge 5$, cost $6 + 6 \cdot 2^{-(n+3)} + 5 + (2 - 4 \cdot 2^{-n}) = 13 - \frac{13}{4} \cdot 2^{-n} < 13$), applying Def. 2 and Prop. 1.
- **Impossibility $t \not\equiv_{13}^{1/2} t'$ (§3, L65–131):**
  - **Step 1 (Component splitting, L70–81):** $d_i \le 13 < 100$ forces every Def. 3 step in $\mathcal{C}$ to stay within $\mathbb{A}_1$ or $\mathbb{A}_3$; splitting yields $\mathcal{D}' = \mathcal{D} \cup \{(t_1, t'_1, D_1), (t_3, t'_3, D_3)\}$ with $D_1 + D_3 \le 13$. Exact.
  - **Step 2 ($D_3 \ge 2$, L83–95):** Backward induction on $\mathrm{Lbl}_j(s^\ell) \cap C_j \neq \emptyset$ holds for all Rule 1 steps (at any level, even multi-branch) and Rule 2 steps; triangle inequality on simple $u$–$v$ path in $G_j$ gives $\sum_{\text{level}(\ell)=j} \delta_\ell \ge 2^{2-j}$; disjointness of step levels gives $D_3 \ge \sum_{j=2}^n 2^{2-j} = 2 - 2^{2-n}$ for all $n \ge 2$, hence $D_3 \ge 2$ and $D_1 \le 11$. Exact.
  - **Step 3 ($D_1 > 11$, L97–131):** Multi-stage graph $\mathcal{G}$ is layered and tsc (even if Def. 2 Rule 1 splits/merges multi-branch sums, each decomposes into 0-cost single-branch splits/merges); $D_1 \ge 5K + \sum_{e \in E_{\mathrm{lvl1}}} \mathbf{d}(\mathrm{lab}(e))$.
    - $K = 0$: contradicts tsc ($\mathrm{Act}$ invariant).
    - $K \ge 3$: $D_1 \ge 15 > 11$.
    - $K = 2$: Pigeonhole connects two distinct $s_p, s_q \in S_0$ in $E_{\mathrm{lvl1}}$ (layered DAG $\implies$ no antiparallel edges), giving cost $\ge 5(2) + \mathbf{d}(p, q) = 12 > 11$.
    - $K = 1$: Disjoint $E_U, E_V \subseteq E_{\mathrm{lvl1}}$; in-arborescence $T_U \subseteq E_U$ rooted at $v^-$ (out-arborescence $T_V \subseteq E_V$ rooted at $v^+$); contracting all 0-cost edges preserves tree structure and gives distinct $\bar{s}_a, \bar{s}_b, \bar{s}_c$ with $|V(\bar{T}_U)| \ge 3$; Handshaking Lemma yields $\sum_{v \in V(\bar{T}_U)} \deg(v) r_{\mathrm{lab}(v)} \ge (r_a + r_b + r_c) + r_{\mathrm{lab}(v^*)} = 3 + r_{\mathrm{lab}(v^*)} > 3$ (valid even if $v^* \in \{\bar{s}_a, \bar{s}_b, \bar{s}_c\}$ or non-adjacent vertices share labels!), and symmetrically $> 3$ on $E_V$, giving $D_1 > 5 + 3 + 3 = 11$. Contradiction!

---

## 3. Defects Found (Must Be Fixed Before PASS)

### Defect 1 — Broken General-$\alpha$ Claim (`COUNTEREXAMPLE.md` L14)
- **Location:** `COUNTEREXAMPLE.md` L14:
  > *(The exact same construction works for every $\alpha \in (0, 1)$ by setting $\mathbf{d}(u_0, v_0) := 5/\alpha$ and $\mathbf{d}(u, v) := 2(1 - \alpha)/\alpha$.)*
- **Why this fails for small $\alpha$ (e.g. $\alpha = \frac{1}{100}$):**
  1. Keeping cross-component distance $= 100$ makes $\mathbf{d}(u_0, v_0) = 5/\alpha = 500 > 200 = \mathbf{d}(u_0, e) + \mathbf{d}(e, v_0)$, **violating the triangle inequality** on $(\mathbb{A}, \mathbf{d})$.
  2. Cross-component level-2 relabeling costs $\alpha \cdot 100 = 1 < 11$, **breaking level-2 component isolation** in Step 3.
  3. Keeping $k = n + 3$ gives cost $13 + 6 \cdot 2^{-(n+3)} - 2\alpha^{n-1} > 13$ whenever $\alpha < \frac{1}{2}$ and $n$ is sufficiently large.
- **Required fix:** Update the parenthetical remark to also scale the cross-component distance to $M_\alpha := \max(100, \lceil 14/\alpha \rceil)$ (ensuring both the triangle inequality $5/\alpha < 2 M_\alpha$ and level-2 isolation $\alpha M_\alpha \ge 14 > 11$) and choose $k(n) \ge 2$ large enough that $6 \cdot 2^{-k(n)} < 2\alpha^{n-1}$ (or remove the parenthetical remark).

### Defect 2 — Minor Precision & Bibliographic Fixes (`COUNTEREXAMPLE.md` L102, L3; `TARGET.md` L2, L7–12, L19)
- **`COUNTEREXAMPLE.md` L102:**
  - Note $\sum \delta_\ell \le 11 < 50 = \frac{1}{2} \cdot 100 < 100$ (since level-2 cross-component relabeling costs $\frac{1}{2} \cdot 100 = 50$, not $100$).
  - Replace *"no step has level $\ge 3$ since $t_1, t'_1$ have depth $2$"* with a clean note that omitting trivial no-op steps ($x \to x$ relabelings and level-$\ge 3$ $\mathbf{0} \leftrightarrow \mathbf{0} + \mathbf{0}$ idempotency steps) does not increase cost and leaves only nontrivial steps at levels $1$ and $2$ (and any Def. 2 Rule 1 multi-branch sum split/merge decomposes into 0-cost single-branch splits/merges).
- **Published EPTCS citation:** Add *EPTCS* **200**, 2015, pp. 48–63 (`doi:10.4204/EPTCS.200.4`) to `TARGET.md` L2, L19 and `COUNTEREXAMPLE.md` L3, and add `"doi:10.4204/EPTCS.200.4"` to `TARGET.md` `identifiers:`.

---

## 4. Verification Execution Log (Round 1)

- `.venv/bin/python -B -W error -u targets/romero-1512.06944-ccd-continuity/verify.py`: exit `0`, `PASS` (Checks 1–4 all `OK`: 17-action metric axioms, `pi_n` sequences `n=0..20`, 817 Prüfer trees `min=99/32` & relaxed Dijkstra `opt=47/4 > 11`, `D_3` partial sums `n=2..25`).
- AST zero-float check: `[]` (0 floats, 0 true-divisions).
- **Next Action (Round 1):** Handed back to `@scout-2` for revision of Defects 1–2.

---

## 5. Round 2 Re-Audit & Final Verification (PASS)

Re-read revised `TARGET.md` and `COUNTEREXAMPLE.md` line-by-line (blindly; `notes/` still unread) and verified both fixes independently:

1. **Defect 1 fixed (`COUNTEREXAMPLE.md` L14):** General-$\alpha \in (0, 1)$ remark now scales cross-component distance to $M_\alpha := \max(100, \lceil 14/\alpha \rceil)$ (giving $M_\alpha > \max(2, 5/\alpha, 2(1-\alpha)/\alpha)$ for triangle inequality, $M_\alpha \ge 100 > 13$ for Step 1 splitting, and $\alpha M_\alpha \ge 14 > 11$ for Step 3 level-2 isolation) and picks $k(n) \ge 2$ with $6 \cdot 2^{-k(n)} < 2\alpha^{n-1}$ (giving total cost $13 + 6 \cdot 2^{-k(n)} - 2\alpha^{n-1} < 13$ on $\pi_n$). All inequalities verified exact for every $\alpha \in (0, 1)$.
2. **Defect 2 fixed (`COUNTEREXAMPLE.md` L3, L102; `TARGET.md` L2, L7–13, L20):** Tightened L102 ($11 < 50 = \frac{1}{2} \cdot 100$, omission of trivial no-ops $x \to x$ and level-$\ge 3$ $\mathbf{0} \leftrightarrow \mathbf{0}+\mathbf{0}$, and decomposition of multi-branch Rule 1 steps) and added published `EPTCS 200:48–63` / `doi:10.4204/EPTCS.200.4` metadata and identifier.

### Round 2 Independent Execution Log
- `.venv/bin/python -B -W error -u targets/romero-1512.06944-ccd-continuity/verify.py`: exit `0`, `PASS` (Checks 1–4 all `OK`; zero-float AST `[]`).
- `parse_target_md`: parsed all 6 `identifiers` (`arXiv:1512.06944v1`, `doi:10.4204/EPTCS.200.4`, `bisimulation-distance`, `coinduction`, `continuity`, `process-algebra`).
- `TARGET.md` updated to `status: audited`. Handed off directly to `@watch-2` for Gate 3 final novelty check (with instruction to ping `@coordinator [done]` on Gate 3 PASS).
