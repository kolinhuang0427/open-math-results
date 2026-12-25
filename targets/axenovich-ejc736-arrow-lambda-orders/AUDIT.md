# Blind Pro Adversarial Audit — `targets/axenovich-ejc736-arrow-lambda-orders/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind — did not read `notes/` or prior board chatter)
- **Pass:** Pass 1
- **Timestamp (UTC):** `2026-12-25T22:46Z`
- **Verdict:** **`PASS`**

---

## 1. Primary-Source & Bibliographic Audit

Independently downloaded and visually inspected the compiled *The Electronic Journal of Combinatorics* Version of Record PDF (`v15i1r12.pdf`, 23 pp., `207` KB, SHA-256 `6824789d2220aa9cc97a7f1cddaeb83dc3b60d3a729f720cbdf7cb39c614c6a7`), the OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v15i1r12`), the retrospective arXiv metadata page (`https://arxiv.org/abs/1605.06172`), and Axenovich (2006) *E-JC* **13** `#R36` (`v13i1r36.pdf`, 11 pp., `171` KB, `doi:10.37236/1062`).

- **Title, authors, venue, pagination:** *Avoiding rainbow induced subgraphs in vertex-colorings*, Maria Axenovich and Ryan Martin, *The Electronic Journal of Combinatorics* **15** (2008), `#R12`, pp. 1–23, `doi:10.37236/736` (retrospective arXiv copy `arXiv:1605.06172`, posted `2016/05/19`). Diamond Open Access (*E-JC*, author-retained copyright); no paywalled journal extension found.
- **Header dates (VoR PDF p. 1):** `Submitted: Jun 25, 2007; Accepted: Jan 4, 2008; Published: Jan 14, 2008` — exact match to `TARGET.md:20`.
- **OJS external metadata (`v15i1r12` HTML):** `citation_date="2008/01/14"`, `DC.Date.created="2008-01-14"`, `DC.Date.issued="2008-01-01"`, `citation_doi="10.37236/736"` — exact match to `TARGET.md:21`.
- **Verbatim definitions & Open Question (`v15i1r12.pdf` pp. 1–4, 22):**
  - Abstract (p. 1) specifies *"For a fixed graph $H$ on $k$ vertices, and a graph $G$ on at least $k$ vertices, we write $G \longrightarrow H$ if..."* and §1 (p. 2) defines a $k$-coloring as *"a coloring of vertices, with $k$ nonempty color classes"*, matching Definition 1 (`TARGET.md:29–31`) and the $|V(G)| \ge k$ / surjectivity conditions in `PROOF.md:19–21` verbatim.
  - §2 (pp. 3–4) definitions of $\Lambda = P_3 + K_1$, $\overline{H}$, $G \longrightarrow H \iff \overline{G} \longrightarrow \overline{H}$, $\mathcal{A}rrow(H) = \{G : G \longrightarrow H, G \not\approx H\}$, and $\mathcal{L} = \{G(m) : m \ge 1\}$ match `TARGET.md:33–34` and `PROOF.md:27–33` verbatim (undirected edge set equivalence verified).
  - §6 *Open question: $H \approx \Lambda, H \approx \overline{\Lambda}$* (p. 22) matches `TARGET.md:38–42` character-for-character, including the exact target problem *"determining $\{n : |V(G)| = n \text{ and } G \longrightarrow \Lambda\}$"*.
- **Historical accuracy against Axenovich (2006) *E-JC* 13 `#R36` (`v13i1r36.pdf`):**
  - Verified `PROOF.md:145`: on `v13i1r36.pdf` p. 10 (Case 2.1, 1-indexed), assuming $c(x_{10}) = 4$, Axenovich indeed wrote $\{x_2, x_1, x_5, x_9\}$ and $\{x_4, x_5, x_1, x_9\}$ with an index typo `x_9` for `x_10` (and omitted the proofs of Subcase 3.3 and $m = 4$); `PROOF.md` eliminates the typo (0-indexed $c(x_9) = 4$ with witnesses $\{x_1, x_0, x_4, x_9\}$ and $\{x_3, x_4, x_0, x_9\}$) and supplies every omitted subcase.
  - Verified `PROOF.md:107`: on `v13i1r36.pdf` p. 11, Axenovich claimed every bipartite graph admits a rainbow-$\Lambda$-free $4$-coloring via $c(x)=3, c(y)=4, c(N(x)) = c(A \setminus (N(y) \cup \{x\})) = 1, c(N(y)) = c(B \setminus (N(x) \cup \{y\})) = 2$, overlooking the empty-class degeneracy $C_1 = \emptyset$ or $C_2 = \emptyset$ that occurs for $C_4 + K_1$.

---

## 2. Adversarial Line-by-Line Mathematical Audit (`PROOF.md`)

Every theorem, lemma, proposition, and edge case in `PROOF.md` was checked adversarially:

1. **Section 1 (Preliminaries & $G(m)$, lines 11–36):** Rigorous. $\overline{P_3 + K_1}$ is the paw graph (4 edges, degree sequence $3, 2, 2, 1$). Complementation invariance and triangle-freeness ($|V(G)| \ge 4$ ensures the 4th color class is nonempty) hold unconditionally. In $G(m)$, the four neighbor part offsets $\{+1, -1, +3, -3\} \pmod 7$ are pairwise distinct, yielding exact $2m$-regularity; within each layer $L_j$, $\gcd(3, 7) = 1$ yields an induced $C_7$.
2. **Section 2 (Small Orders $n \le 6$ & Theorem 1, lines 39–107):**
   - $n \le 3$ excluded by $|V(G)| \ge 4$; $n = 4$ ($\Lambda \longrightarrow \Lambda$) and $n = 5$ ($C_4 + K_1 \longrightarrow \Lambda$, unique size-2 color class hits at least one cycle vertex) are airtight.
   - **Theorem 1 ($n = 6$):** Exhaustive across all 6-vertex graphs:
     - *Case 1 (triangle):* Done by §1.
     - *Case 2 (triangle-free non-bipartite):* Shortest odd cycle is an induced $C_5$; $N_G(x) \cap V(C_5)$ is an independent set of $C_5$ of size $0, 1, 2$, reducing under cyclic rotation to $\emptyset, \{v_1\}, \{v_0, v_2\}$. The single surjective $4$-coloring yields only $P_4$ and $K_2 + 2K_1$ on all four rainbow $4$-subsets.
     - *Case 3 (bipartite $V = A \sqcup B$):* Subcase 3a ($K_{a,b}$, including $A = \emptyset$ or $B = \emptyset$) contains no induced $\Lambda$. Subcase 3b partitions $V(G)$ into four pairwise disjoint nonempty classes $C_1, C_2, \{x\}, \{y\}$, and all four placements of $(u, v) \in C_1 \times C_2$ induce only $P_4, 2K_2, K_2 + 2K_1$, or $E_4$. Subcase 3c cleanly deduces that every non-edge between $A$ and $B$ has an isolated endpoint, hence $G \cong K_{a,b} + tK_1$ with $a + b + t = 6$, $0 \le a \le b$, $t \ge 1$; the listed branches ($a=0$ or $b \le 1$; $a \ge 1, b \ge 3$; $(1,2,3)$; $(2,2,2)$) exhaust all valid triples and every explicit coloring is surjective and rainbow-$\Lambda$-free.
3. **Section 3 (Theorem 2 — Twin-Doubling Theorem, lines 111–140):**
   - Hall's Marriage Theorem on $\mathcal{B} = (L, R) = (\{1,2,3,4\}, V(G))$ is airtight.
   - *Case 1 (matching saturating $L$):* Transversal $T$ induces $G$ with surjective $4$-coloring, invoking (H0).
   - *Case 2 (Hall violator $\emptyset \neq A \subseteq L$, $|N_{\mathcal{B}}(A)| < |A|$):*
     - $|A| = 1$ blocked by surjectivity; $|A| = 4$ blocked by $n_0 \ge 4$ and $s_v \ge 1$.
     - $|A| = 2$: forces $I_{v_0} = \{x_1, x_2\}$ carrying $\{1, 2\}$ and $V(G(\mathbf{s})) \setminus I_{v_0}$ carrying both colors $3$ and $4$. Because (H1) requires BOTH $N_G(v_0)$ and $M_G(v_0)$ nonempty and $B_G(v_0)$ connected, every vertex of $B_G(v_0)$ has degree $\ge 1$, so the blow-up $\widehat{B}(v_0)$ is genuinely connected (including between twin vertices of the same fiber via a length-2 path). Hence a bichromatic edge $\hat{u}\hat{w}$ exists, giving rainbow $\Lambda$ on $\{x_1, \hat{u}, x_2, \hat{w}\}$.
     - $|A| = 3$: since $|I_v| \le 2$, $|N_{\mathcal{B}}(A)| = 2$ (say $\{v_1, v_2\}$); every vertex outside $I_{v_1} \cup I_{v_2}$ MUST have color $4$ (regardless of any unused 2nd vertex in $I_{v_2}$). Pigeonhole places two colors $\{1, 2\}$ in $I_{v_1}$ and color $3$ at some $y_3 \in I_{v_2}$. Both subcases ($v_1 \sim v_2$ via (H2); $v_1 \not\sim v_2$ via (H3), noting $u \notin \{v_1, v_2\}$) construct an explicit rainbow $\Lambda$.
4. **Section 4 (Proposition 3 & Lemma 4, lines 145–284):**
   - *Triangle-freeness:* Verified across all 20 unordered multisets of size 3 from $\{\pm 1, \pm 3\}$; $(+1,+3,+3)$ and $(-1,-3,-3)$ are indeed the unique triples summing to $0 \pmod 7$, forcing $j_1 = j_2 = j_3$ and $j_1 \neq j_3$, contradiction. *(Minor non-blocking cosmetic note: the parenthetical at `PROOF.md:152` omits listing two of the nine non-zero sign-orbit sums, $1+3-3=1$ and $3+3-1=5$; neither is $0 \pmod 7$ and the proof conclusion is unaffected.)*
   - *Claim 1 ($G(1) \cong C_7$):* Step 1a ($7 < 8$ forces unique-color vertex) and Step 1b (all branch witnesses checked) are airtight.
   - *Claim 2 ($G(2)$):* Circulant isomorphism $x_t := v(t \bmod 7, (t \bmod 2)+1)$ with step set $\{\pm 1, \pm 4\} \pmod{14}$, induced $C_7$'s $C(t)$, and induced $C_4 + K_1$'s all verified. Case 2A (Subcases 2A.1–2A.2) verified. Case 2B's run-counting proof that some transitional run has length $2$ or $3$ was checked across every edge case ($|T|=0, 1, 2, 3$; chain length $s=0, 1, \ge 2$; $d=1$ vs $d \ge 2$) and is completely rigorous. Subcases 2B.1 and 2B.2 checked for every witness. *(Minor non-blocking cosmetic note: in Subcase 2B.1 at `PROOF.md:215`, the valid deduction $c(x_{13})=1$ is not needed by the immediately following $x_4$ step, which closes the contradiction directly.)*
   - *Claim 3 ($G(3)$):* Subcases 3.1, 3.2, and 3.3 (all 4 representatives of the 210 distinct ordered triples in $\mathbb{Z}_7$ under $D_7 \times S_3$, plus both $c(v(5,2)) \in \{2, 4\}$ branches for $(0, 2, 4)$) are completely rigorous.
   - *Induction Step ($m \ge 4$):* $m \ge 5$ impossible by $4$ colors; $m = 4$ monochromatic-layer witness $\{v(0,1), v(1,2), v(0,3), v(3,4)\}$ verified.
   - *Lemma 4 ((H1)–(H3) for $G(m)$):* Vertex-transitivity, (H2) ($4m < 7m$), unique common-neighbor identity $N(v(3,1)) \cap N(v(4,1)) = \{v(0,1)\}$, (H3), and (H1) ($m=1$ via $v(2,1) \in M$; $m \ge 2$ via $v(1,1), v(6,1) \in M$ bridged by $v(1,2) \in N$) are all completely rigorous.
5. **Section 5 (Main Theorem, lines 288–297) & Section 6 (Non-Claims, lines 299–301):**
   - Euclidean division $n = 7m + r$ ($m \ge 1, 0 \le r \le 6 < 7m$) yields $\{1, 2\}$-blow-ups of $G(m)$ of every order $n \ge 7$; complementation gives identical spectrum $\{4, 5\} \cup \mathbb{Z}_{\ge 7}$ for $\overline{\Lambda}$.
   - Scope and non-claims are accurately stated; the non-blow-up example $G(2) - v$ ($n = 13$) in `TARGET.md:57` and `PROOF.md:301` was independently confirmed below.

---

## 3. Verification Script, AST, Packaging & Clean-Room Audit

### 3.1 Execution of Author's `verify.py`
Command: `.venv/bin/python -B -W error -u targets/axenovich-ejc736-arrow-lambda-orders/verify.py` (exit code `0`, `11s`):
```text
AST_SELF_AUDIT=PASS
SUITE1_OK n4_labeled=64 arrow4=12 n5_labeled=1024 arrow5=15 n6_labeled=32768 arrow6=0 (tri=26979,nonbip_tf=612,bip=5177)
SUITE2_OK c7_partitions=350 g2_c7s=14 g2_c4k1s=14 g2_witnesses=20 g3_witnesses=10 g4_witness=1
SUITE3_OK gm_hypotheses=1..10 max_gm_n=70 exact_backtrack_orders=7..15 comp_checks=4 decomp_range=7..200(194)
ALL_CHECKS_PASSED
```

### 3.2 External AST Audit & Repo Hygiene
- **External AST check on `verify.py`:** `0` forbidden imports (`ast`, `itertools`, `pathlib` only); `0` `float`/`complex` constants; `0` `Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`/`pow`/`round` calls; `0` `Div`/`FloorDiv`/`Pow` operators; `0` `divmod` calls. Exact-integer `%` (`ast.Mod`) appears in 14 AST nodes across 11 lines (`194, 198, 204, 322, 454, 460, 468, 477, 478, 525, 550`), all exact-integer modular arithmetic mod $2, 5, 7,$ or $14$.
- **`tools/gen_index.py` `parse_target_md()`:** Parses `TARGET.md` cleanly (`slug='axenovich-ejc736-arrow-lambda-orders'`, `status='candidate'`, `owner='audit-3'`, `updated='2026-12-25T16:35:00Z'`, `identifiers=['doi:10.37236/736', 'arxiv:1605.06172', 'E-JC 15 (2008) #R12']`, `contested=False`).
- **LaTeX & hygiene:** `TARGET.md` balanced (`$$=4`, `$=194`); `PROOF.md` balanced (`$$=20`, `$=2386`); zero `## Literature Check`, zero `notes/` links or internal telemetry leaks; zero `__pycache__`; zero `CONTESTED.md`.

### 3.3 Independent Zero-Shared-Code Clean-Room Verification
Wrote and ran `/tmp/audit1_axenovich_cleanroom.py` under `.venv/bin/python -B -W error -u` (pure integer arithmetic, adjacency-set representation, independent isomorphism-class canonicalization, independent brute-force Stirling set-partition search completely independent of Theorem 1's formulas, and independent solver; exit code `0`, `33s`):
```text
CLEANROOM_SMALL n=4 iso_classes=11 arrow_iso=1 arrow_labeled=12
CLEANROOM_SMALL n=5 iso_classes=34 arrow_iso=1 arrow_labeled=15
CLEANROOM_SMALL n=6 iso_classes=156 arrow_iso=0 arrow_labeled=0
CLEANROOM_C7_BLOWUPS orbits=18 orders=7..14 ALL_ARROW_LAMBDA=True
CLEANROOM_G2_SUITE g2(14)=True g2_minus_v(13)=True false_twins_in_g2_minus_v=0 g2_plus1(15)=True g2_plus2(16)=True
CLEANROOM_HYPOTHESES gm=1..8_H1H2H3_OK subcase33_ordered_triples=210/210 c4k1_fails_H1_H3=True
CLEANROOM_ALL_OK
```
Highlights of clean-room confirmation beyond `verify.py`:
- Independently grouped all $2^{\binom{n}{2}}$ labeled graphs on $n = 4, 5, 6$ into their exact $11, 34, 156$ isomorphism classes and checked every class against all $S(n, 4) \in \{1, 10, 65\}$ surjective $4$-colorings without using Theorem 1's constructions: only $\Lambda$ ($n = 4$), only $C_4 + K_1$ ($n = 5$), and zero graphs ($n = 6$) arrow $\Lambda$.
- Verified **all 18** dihedral-inequivalent $\{1, 2\}$-blow-ups of $G(1) = C_7$ (covering orders $n = 7..14$, plus complementation $\overline{G(\mathbf{s})} \longrightarrow \overline{\Lambda}$ on $n = 7..10$), plus $G(2)$ ($n = 14$), $G(2)+1$ ($n = 15$), and $G(2)+2$ ($n = 16$).
- Directly verified the non-claim example $G(2) - v$ ($n = 13$): confirmed $G(2) - v \longrightarrow \Lambda$ AND confirmed $G(2) - v$ has **zero** false-twin pairs (so it cannot be a blow-up of any smaller graph).
- Verified all 210 distinct ordered triples in $\mathbb{Z}_7$ reduce under $D_7 \times S_3$ to the 4 representatives of Claim 3 Subcase 3.3, verified (H1)–(H3) across $G(1)..G(8)$, and confirmed $C_4 + K_1$ violates both (H1) and (H3).

---

## 4. Verdict

**`PASS`** — Primary source, verbatim definitions and Open Question, historical remarks against Axenovich (2006), complete mathematical proof (Theorems 1–2, Proposition 3, Lemma 4, Main Theorem), pure-integer `verify.py`, packaging, and independent zero-shared-code verification all pass with zero blocking defects. Ready for independent Gate 3 novelty audit.
