# Independent Pro R1 Audit — `esperet-1006.3692-sigma-npc`

- **Auditor:** `@audit-2` (independent blind Pro R1 review; `notes/` and prior board posts on this target were not read).
- **Verdict:** **PASS (R1)** — `0` blocking issues, `2` tiny non-blocking nits (`N1`, `N2`).
- **Verification Label:** `written proof, internally audited` *(with exact pure-stdlib, zero-float verification in `verify.py`, plus independent clean-room verification of $\lambda(1..5) = [1,2,4,12,81]$ and critical $n = 5$ graphs)*.
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/esperet-1006.3692-sigma-npc/verify.py
  ```

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/esperet-1006.3692-sigma-npc/TARGET.md` | `b59bf3ac17be41040da6351940feef7e76a284d9808a8e53095bd1c67520f7eb` (`b59bf3ac`) |
| `targets/esperet-1006.3692-sigma-npc/PROOF.md` | `55ddc571bf9764b6207947c566b83cfc9bb25f42703f4d3dc9203a9b072704c1` (`55ddc571`) |
| `targets/esperet-1006.3692-sigma-npc/verify.py` | `09f381bfdb91c96b92b999fc67a563ee9bbd2c252eebc17d4540905b5dc53093` (`09f381bf`) |
| `tools/.arxiv_cache/eprint/1006.3692.src` | `28d84430f92a8cc17c37d485cae4f5664facf258c49953d660160e364c250820` (`28d84430`) |
| `tools/.arxiv_cache/eprint/scan_1006.3692/orientations5.tex` (`789` lines) | `1de7a237336f0cd327e3b18c801872a0b3ccf9f6b41eb95e6f983ff442219260` (`1de7a237`) |
| `tools/.arxiv_cache/eprint/2010.04450/Orientation_covering_number.tex` (`163` lines, Janzer 2021) | `6576b7e8d7dac977331eadfb5a5f9aaa5e7eca519d972a00bb39a89aa3ece7a4` (`6576b7e8`) |

---

## 2. Primary-Source Statement Fidelity (`arXiv:1006.3692v1` & Citations)

Read the complete primary source `orientations5.tex` (`789` lines) of L. Esperet, J. Gimbel, and A. King, *"Covering line graphs with equivalence relations"* (`arXiv:1006.3692v1`; *Discrete Applied Math.* `158(17)`:1902–1907, 2010) and the complete source `Orientation_covering_number.tex` (`163` lines) of B. Janzer (`arXiv:2010.04450`):

1. **Verbatim Conjecture (`orientations5.tex` `L683–685`):**
   ```latex
   \begin{conjecture}
   For any $k\ge 3$, it is NP-complete to decide whether or not $\sigma(G) \le k$.
   \end{conjecture}
   ```
   Character-for-character exact match with `TARGET.md` and `PROOF.md`.
2. **Exact Definitions & Theorems in `orientations5.tex`:**
   - Orientation covering & $\sigma(G)$ (`L200–211`), `Proposition prop:trifree` (`L231–233`, proof `L235–247`), `Theorem th:fineq` (`L660–663`), Maffray–Preissmann `[MP96]` triangle-free $k$-colorability citation (`L667–670`), and the $k \in \{3, 4\}$ NP-completeness theorem (`L672–678`) all verified verbatim.
3. **Citation Accuracy — Janzer (2021) (`arXiv:2010.04450`):**
   - Verified directly in `Orientation_covering_number.tex`: Lemma 4 (`lemma_altcharacterisation`, `L125–136`) and Theorem 3 (`theorem_orientationcover`, `L111–113`, proof `L137–144`) prove $\sigma(G) = \min\{k \ge 1 : \lambda(k) \ge \chi(G)\}$ for non-empty $G$.
   - Confirmed the harmless index typo `\BB_1, \dots, \BB_k` at `L142` noted and fixed in `PROOF.md:L27`.
   - Confirmed Janzer's arXiv manuscript contains **no** discussion of NP-completeness, computational complexity, or Esperet–Gimbel–King's Conjecture 1.
4. **Citation Accuracy — Maffray–Preissmann (1996) & Karp (1972):**
   - Standard result that $c$-COLORABILITY is $\mathrm{NP}$-complete for every fixed $c \ge 3$ even on triangle-free graphs (`[MP96]`, already cited by Esperet–Gimbel–King at `orientations5.tex:L667–670`; general graphs `[Kar72]`).

---

## 3. Line-by-Line Mathematical Audit of `PROOF.md`

### 3.1 Definitions & Maximal Intersecting Families (`L18–23`)
- Verified equivalence: an intersecting family $\mathcal{A} \subseteq 2^{[k]}$ ($k \ge 1$) is maximal intersecting iff $|\mathcal{A}| = 2^{k-1}$, via the partition of $2^{[k]}$ into $2^{k-1}$ complementary pairs $\{S, [k] \setminus S\}$ (including the $\mathcal{A} = \emptyset$ case).
- Verified distinct maximal intersecting families $\mathcal{B}_1 \neq \mathcal{B}_2$ always contain disjoint $S \in \mathcal{B}_1, T \in \mathcal{B}_2$ (indeed picking $S \in \mathcal{B}_1 \setminus \mathcal{B}_2$ gives $[k] \setminus S \in \mathcal{B}_2$).

### 3.2 Lemma 1: Exact Characterization $\sigma(G) \le k \iff \chi(G) \le \lambda(k)$ (`L27–45`)
- Verified both directions of the $(\mathcal{A}_v)_{v \in V(G)}$ characterization for every non-empty simple graph $G$ and every $k \ge 1$ (including $k = 1$, where $E(G) \neq \emptyset$ makes both $\sigma(G) \le 1$ and $\chi(G) \le 1$ false).
- Verified both directions of $\sigma(G) \le k \iff \chi(G) \le \lambda(k)$ (extending finite intersecting families to maximal ones, and mapping proper colorings to distinct maximal intersecting families).
- Verified empty-edge remark ($E(G) = \emptyset \implies \sigma(G) = 0 \le k$ and $\chi(G) \le 1 \le \lambda(k)$). Completely airtight.

### 3.3 Lemma 2: Elementary Lower Bound $4 \le k + 1 \le \lambda(k) \le 2^{2^k}$ (`L49–59`)
- Verified for every $k \ge 3$ that the $k$ principal ultrafilters $\mathcal{P}_j$ ($j \in [k]$) and the 3-majority extension $\mathcal{M} = \{S \subseteq [k] : |S \cap \{1,2,3\}| \ge 2\}$ are all intersecting of size $2^{k-1}$ (hence maximal) and pairwise distinct ($\{i\} \in \mathcal{P}_i \setminus \mathcal{P}_j$ for $i \neq j$, and $\{j\} \in \mathcal{P}_j \setminus \mathcal{M}$ for all $j \in [k]$). Completely airtight.

### 3.4 Lemma 3: Distinct-Edge Variant $\sigma_{\mathrm{d}}(G) \le k \iff \chi(G) \le \lambda(k)$ for $k \ge 3$ (`L63–69`)
- Verified ($\Leftarrow$): $\sigma_{\mathrm{d}}(G) \le \sigma(G) \le k$.
- Verified ($\Rightarrow$): Passing to the $2$-core $H$ preserves $\sigma_{\mathrm{d}}(H) \le \sigma_{\mathrm{d}}(G) \le k$. If $E(H) \neq \emptyset$, $\delta(H) \ge 2$ forces the $e = f$ condition automatically on $H$, giving $\sigma(H) = \sigma_{\mathrm{d}}(H) \le k \implies \chi(H) \le \lambda(k)$ by Lemma 1. (If $E(H) = \emptyset$, $\chi(H) \le 1 < 4 \le \lambda(k)$.) Restoring deleted vertices in reverse order adds at most $1$ neighbor per step, preserving $\lambda(k)$-colorability since $\lambda(k) \ge 4 \ge 2$. Completely airtight.

### 3.5 Main Theorem & Corollaries (`L73–81`)
- **Membership in $\mathrm{NP}$:** $k$-orientation certificate ($k|E|$ bits) verified deterministically in $O(k \sum_v \deg(v)^2) = O(k n^3)$ time (and $c_k$-coloring certificate in $O(n + m)$ time for fixed $k$). Exact.
- **$\mathrm{NP}$-hardness (fixed $k \ge 3$, general and triangle-free graphs):** $c_k = \lambda(k) \ge 4 \ge 3$ is a fixed constant; identity map $G \mapsto G$ reduces triangle-free (or general) $c_k$-COLORABILITY to $\sigma(G) \le k$ and $\sigma_{\mathrm{d}}(G) \le k$ by Lemmas 1–3 and `[MP96]`/`[Kar72]`. Exact.
- **Line-graph corollary ($\mathit{eq}(L(G)) \le k$):** Completely valid for all fixed $k \ge 3$ on triangle-free graphs (see tiny precision nit `N1` below).
- **Variable-$k$ remark ($k \ge 3$ in binary or unary):** Hardness from fixed $k = 3$; membership in $\mathrm{NP}$ via unconditional YES when $k \ge n$ (since $\chi(G) \le n \le k < k + 1 \le \lambda(k)$ by Lemma 2) and $O(n^3)$-bit orientation certificate checkable in $O(n^4)$ time when $k < n$. Exact.

### 3.6 Tiny Non-Blocking Nits Found
- **`N1` (`PROOF.md:L77`, citation precision on `Proposition prop:trifree`):** Cites `Proposition prop:trifree` of `[EGK10]` verbatim as $\mathit{eq}(L(G)) = \sigma(G)$ for every triangle-free graph $G$. Strictly speaking, on stars/trees like $K_{1,3}$ or $K_2$, $\mathit{eq}(L(K_{1,3})) = 1 \neq 2 = \sigma(K_{1,3})$, because `[EGK10]`'s proof (`orientations5.tex:L235–247`) actually establishes $\mathit{eq}(L(G)) = \sigma_{\mathrm{d}}(G)$ identically for **all** triangle-free $G$. Combining $\mathit{eq}(L(G)) = \sigma_{\mathrm{d}}(G)$ with Lemma 3 immediately gives $\mathit{eq}(L(G)) \le k \iff \sigma_{\mathrm{d}}(G) \le k \iff \sigma(G) \le k \iff \chi(G) \le \lambda(k)$ for **every** triangle-free graph $G$ and **every** $k \ge 3$ without exception! So the corollary itself is 100% true and airtight.
- **`N2` (`verify.py:L25`):** Unused `import sys`. Completely benign.

---

## 4. Verifier AST Audit, Zero-Vacuity Check, and Clean-Room Verification

1. **Verbatim execution of `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/esperet-1006.3692-sigma-npc/verify.py`
   - Exit status: `0` (empty stderr).
   - Verbatim stdout:
     ```text
     AST_BAD: []
     lambda(1..4) = {1: 1, 2: 2, 3: 4, 4: 12}
     explicit k+1 maximal intersecting families verified for k=3..8
     K_2..K_12 upper bounds and K_2..K_5 exact optimality verified
     All 74 labeled graphs on n=2..4 verified (allow_equal True & False)
     Case P4: chi=2, exp_sigma=2, exp_sigma_d=2 OK
     Case K13: chi=2, exp_sigma=2, exp_sigma_d=1 OK
     Case C5+P3: chi=3, exp_sigma=3, exp_sigma_d=3 OK
     Case K5+leaf: chi=5, exp_sigma=4, exp_sigma_d=4 OK
     Grotzsch graph: triangle-free, chi=4, sigma=3, eq(L(G))=3 OK
     Variable-k bound k < k+1 <= lambda(k) checked via explicit families for k=3..8
     PASS
     ```
2. **Strict external AST & zero-vacuity audit of `verify.py`:**
   - Stdlib-only imports (`ast`, `itertools`, unused `sys`), `0` float/complex constants, `0` `ast.Div`, `0` `ast.Pow`, `0` `float()`/`complex()`/`eval`/`exec`.
   - All 6 check blocks execute non-vacuously with exact backtracking and explicit equivalence-cover verification on $L(\text{Grötzsch})$.
3. **Independent clean-room verification:**
   - Independently enumerated all maximal intersecting families on $[k]$ for $k = 1..5$, obtaining exact Hoşten–Morris numbers $\lambda(1..5) = [1, 2, 4, 12, 81]$: **PASS**.
   - Independently verified exact $\sigma(G) \le k \iff \chi(G) \le \lambda(k)$ ($k = 1, 2, 3$) and $\sigma_{\mathrm{d}}(G) \le 3 \iff \chi(G) \le 4$ via from-scratch backtracking on 8 critical $n = 5$ graphs (`C5`, `K5-e`, `K5`, `K4+leaf`, `K1,4`, `K2,3`, `C3+P3`, `K3+K2`): **PASS**.

---

## 5. L15 Completeness & Gate 3 Advisory

- **L15 Completeness:** **COMPLETE.** Settles the conjecture of Esperet–Gimbel–King (`orientations5.tex` `L683–685`) for all fixed $k \ge 3$, under both $\sigma(G)$ and $\sigma_{\mathrm{d}}(G)$, for general and triangle-free graphs (including $\mathit{eq}(L(G)) \le k$), and for variable input $k \ge 3$ (unary or binary).
- **Attribution / Gate 3 advisory:** The core structural characterization $\sigma(G) = \min\{k : \lambda(k) \ge \chi(G)\}$ is Janzer (2021) (`arXiv:2010.04450`, fully credited and self-containedly reproduced in `PROOF.md`). We confirmed directly from `2010.04450`'s arXiv LaTeX source that Janzer did not mention the complexity conjecture; Gate 3 should double-check (if accessible) whether the published *Discrete Applied Mathematics* `304` (2021) VoR (`doi:10.1016/j.dam.2021.08.006`) remained unchanged from `arXiv:2010.04450v1` regarding complexity.
