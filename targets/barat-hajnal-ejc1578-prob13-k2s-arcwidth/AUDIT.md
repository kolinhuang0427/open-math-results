# Blind Independent Audit — `barat-hajnal-ejc1578-prob13-k2s-arcwidth`

**Verdict:** `PASS` (Pass 1)
**Timestamp (UTC):** `2026-12-25T22:54:48Z`
**Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, compiled *E-JC* VoR PDF, and OJS/Crossref metadata; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior scout/gate board posts were not read)
**Target:** `targets/barat-hajnal-ejc1578-prob13-k2s-arcwidth/` (`owner: scout-2`, `status: candidate`)

---

## 1. Primary Source Verification

Verified directly against the compiled *Electronic Journal of Combinatorics* Version of Record PDF (downloaded from `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v8i1r34/pdf`, 8 pages, `101K`, SHA-256 `75deeee3ce5ae3c90cfa2d14e3549218ec5f95f421ec1d080dc198d40f9099aa`), the *E-JC* OJS landing page `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v8i1r34`, and Crossref API (`10.37236/1578`):

- **Citation & dates:** János Barát and Péter Hajnal, *"The arc-width of a graph"*, *The Electronic Journal of Combinatorics* **8** (2001), `#R34`, 8 pp., `doi:10.37236/1578`. PDF p. 1 records `Submitted: January 23, 2001; Accepted: June 13, 2001.`; OJS (`citation_date: 2001/06/13`, `DC.Date.created: 2001-06-13`) and Crossref (`issued: 2001-06-13`) agree. Exact match in `TARGET.md`.
- **License & zero paywalled journal extension:** *E-JC* is a peer-reviewed Diamond OA journal (pre-2018 author-retained copyright). Crossref title search confirms `10.37236/1578` is the sole published VoR with no paywalled journal extension (distinct follow-up `doi:10.37236/1734`, *"The Restricted Arc-Width of a Graph"*, *E-JC* 2003, plus Ref [1] Barát's 2001 PhD thesis *"Width-type graph parameters"* are flagged for Gate 3).
- **Exact verbatim Problem 13 & definitions (PDF pp. 1–7):**
  - Section 4 (p. 7) Problem 13 and its lead-in sentence in `TARGET.md` L22–24 match the compiled VoR PDF character-for-character.
  - Definition 2 (p. 2, arc-representation by closed proper arcs, left/right endpoints $l(u), r(u)$, width $W(\rho)$, arc-width $aw(G)$), Definition 4 & Lemma 5 (p. 3, $aw(G) = vw(G)$ implying nonempty arcs for all vertices, hence $aw(2K_1) = 1$), Lemma 9 ($aw(C_n) = 2$), Lemma 10 ($aw(K_n) = \lfloor n/2 \rfloor + 1$, so $aw(K_{2s}) = s + 1$), and Theorem 12 ($aw(K_{s,s}) = s$) all match `TARGET.md` and `PROOF.md` exactly.
  - Scope honesty: `TARGET.md` explicitly scopes the resolution to the worst-case deletion formulation ($\max\{m : aw(K_{2s} - F) = aw(K_{2s})\ \forall\, |F| \le m\} = \min\{|F| : aw(K_{2s} - F) < aw(K_{2s})\} - 1 = s - 1$), explicitly disclaiming the separate existential variant $\max\{|F| : aw(K_{2s} - F) = s + 1\}$ and Problems 14–15.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every step, topological claim, edge case ($s = 1, 2, 3$, singleton arcs, identical arcs, coinciding endpoints, wrapping unions $\rho(u) \cup \rho(v) = S^1$, and improper full-circle arcs $\rho(v) = S^1$) was audited line by line:

1. **Proposition 1 ($2|F| \ge n(n - 2k + 1)$ for $aw(K_n - F) \le k$):**
   - **Step 1 (Covering $N_G(v) \subseteq L_v \cup R_v \cup C_v$ and disjointness):** For proper nonempty closed arcs, if $l(v) = r(v)$ then $\rho(v) = \{l(v)\}$ so $w \in N_G(v) \implies w \in L_v$; if $l(v) \neq r(v)$ then $S^1 \setminus \{l(v), r(v)\} = U_v \sqcup (S^1 \setminus \rho(v))$ is a separation into two disjoint open arcs, so any connected $\rho(w)$ missing $\{l(v), r(v)\}$ and meeting $\rho(v)$ satisfies $\rho(w) \subseteq U_v$, i.e., $w \in C_v$. Disjointness $C_v \cap (L_v \cup R_v) = \emptyset$ is immediate. Coinciding endpoints, identical arcs, and wrapping unions all land in $L_v \cup R_v$ with no general-position assumption needed.
   - **Step 2 (Vertex inequality):** $|L_v|, |R_v| \le k - 1$ (valid even for singletons where $L_v = R_v = L_v \cap R_v$, since $|L_v| \le 2(k-1) - |L_v|$). Inclusion–exclusion and $\deg_G(v) = n - 1 - \deg_F(v)$ yield Eq. (1): $|L_v \cap R_v| - |C_v| + (n - 2k + 1) \le \deg_F(v)$.
   - **Step 3 (Pair-reversal injection) & Step 4 (Summation):** $(v, w) \in \mathcal{C} \implies l(w), r(w) \in \rho(w) \subseteq \rho(v) \implies (w, v) \in \mathcal{B}$ (including singleton $\rho(w)$), giving $\sum_v |C_v| \le \sum_v |L_v \cap R_v|$ and hence $2|F| \ge n(n - 2k + 1)$.
   - **Step 5 (Improper arcs $\rho(v) = S^1$):** If $n - 2k + 1 \le 0$ the bound is trivial; if $n \ge 2k$, $t$ full circles cannot reach $t = k$ (since $n - k \ge 1$ remaining nonempty arcs would force width $\ge k + 1$), so $1 \le t \le k - 1$. Deleting them gives $n' = n - t \ge 1$, $k' = k - t \ge 1$, $|F'| \le |F|$, and $(n - t)(n - 2k + t + 1) - n(n - 2k + 1) = t(2k - 1 - t) > 0$. Airtight.
2. **Upper bound on $aw(K_{2s})$ ($\rho_0(j) = [j, j+s]$ on $\mathbb{R}/(2s\mathbb{Z})$):**
   - For all $s \ge 1$ (including $s = 1$: $[0,1], [1,2]$ on $\mathbb{R}/2\mathbb{Z}$), every arc is proper ($1 \le s < 2s$), every pair intersects, integer points have width $s + 1$, open intervals have width $s$, so $W(\rho_0) = s + 1$ and $aw(K_{2s} - F) \le s + 1$. Airtight.
3. **Part 1 ($aw(K_{2s} - F) = s + 1$ for $|F| \le s - 1$):**
   - Every vertex has $\deg_G(v) \ge (2s - 1) - (s - 1) = s \ge 1$ (including $s = 1$, $F = \emptyset$), forcing nonempty arcs; Proposition 1 ($n = 2s, k = s$) gives $2|F| \ge 2s$, contradicting $|F| \le s - 1$. Airtight.
4. **Part 2 ($aw(K_{2s} - M) = s$ for any perfect matching $M = s K_2$):**
   - Paired arcs $\rho(x_j) = [j, j + s - 1]$, $\rho(y_j) = [j + s, j + 2s - 1]$ on $\mathbb{R}/(2s\mathbb{Z})$ are proper nonempty closed arcs for all $s \ge 1$ (singletons $\{0\}, \{1\}$ at $s = 1$; length $1$ at $s = 2$; length $2$ at $s = 3$). Each pair $\{x_j, y_j\}$ is disjoint (so $W(\rho) \le s$, with $w_\rho(0) = s$), and all 4 non-matching adjacency cases are verified exact.
   - Lower bound: for $s = 1$, $K_2 - M = 2K_1$ has width $\ge 1 = s$ by nonempty arcs (matching Barát–Hajnal Def. 2 / Def. 4 + Lemma 5 $aw = vw \ge 1$); for $s \ge 2$, every vertex has degree $2s - 2 \ge 2$ (nonempty arcs) and Proposition 1 ($n = 2s, k = s - 1 \ge 1$) gives $2|M| \ge 6s \implies |M| \ge 3s$, contradicting $|M| = s$. Airtight.
5. **Sharpness Remark:** All boundary examples ($s = 1$; $M = sK_2$; $C_6$ for $n = 6, k = 2, |F| = 9$; $3K_1$ for $n = 3, k = 1, |F| = 3$) verified exact.

---

## 3. Computational & Packaging Verification

1. **Author's `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/barat-hajnal-ejc1578-prob13-k2s-arcwidth/verify.py`
   - Result: Exit `0` (`0.06s`, `AST_SELF_AUDIT=PASS`, `TEST1_CONSTRUCTIONS_S1_TO_12=PASS`, `TEST2_PROP1_AND_STEP5=PASS exhaustive_z4_triples=816`, `TEST3_SMALL_AND_TIGHTNESS=PASS`, `ALL_CHECKS=PASS`, `0` `__pycache__`).
   - External AST check (`/tmp/audit_barat.py`): `EXT_AST_OK imports=['ast', 'pathlib']`, zero `float`/`complex`/`Decimal`/`Fraction`/`ast.Div`/`ast.FloorDiv`/`ast.Pow`/`eval`/`exec`/`compile`/`__import__`/`pow`/`divmod`, zero banned math imports; pure-integer `%` appears only at lines `54, 101, 119, 168, 169, 246` (cyclic wrap-around and parity check).
2. **Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit_barat.py`, `0.06s`):**
   - Verified continuous-cell constructions for $K_{2s}$ and $K_{2s} - s K_2$ across `s = 1..15` (`CLEANROOM_CONSTRUCTIONS_OK s=1..15`).
   - Implemented **exact vortex-decomposition search** directly from Barát–Hajnal Definition 4 + Lemma 5 ($aw(G) = vw(G)$, zero discretization assumption) confirming $aw(K_2) = 2$, $aw(2K_1) = 1$, $aw(K_4) = 3$, $aw(K_4 - e) = 3$, $aw(K_4 - 2K_2) = 2$, and $aw(K_4 - P_3) = 2$ (`EXACT_VORTEX_WIDTH_OK`).
   - Exhaustively verified Proposition 1 Steps 1–4 across all `3,876` $4$-arc proper multisets on $\mathbb{Z}_4$ (`EXHAUSTIVE_PROP1_4ARC_Z4_OK families=3876`).
3. **Packaging & Hygiene:**
   - `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly (`status: candidate`, `owner: scout-2`, `contested: False`, `identifiers: ['doi:10.37236/1578']`).
   - Balanced `$`/`$$` in `TARGET.md` and `PROOF.md`; zero `## Literature Check`, no `CONTESTED.md`, zero telemetry/agent/gate/rate-limit/absolute-path/raw-TeX leaks; `0` `__pycache__`.

---

## 4. Verdict & Handoff

**`PASS` (Pass 1).** Ready for independent Gate 3 novelty audit by `watch-2` (`watch-3` excluded).
