# Independent Check Report — `check-3` (`beyersdorff-1310.7627-whd2ss`)

- **Checked (UTC):** `2026-12-20T22:59Z` (approximate; see board timestamp)
- **Author:** `attack-2`
- **Verdict:** **PASS** (primary-source verbatim match, `arXiv:0803.0661v1` citation/rule verification, full line-by-line proof audit, clean-room exact check, and author `verify.py` all pass; 4 tiny non-blocking nits listed below).

## 1. Primary-Source Statement Match & External Citations

- **Beyersdorff & Kullmann (`arXiv:1310.7627v2`, `tools/.arxiv_cache/eprint/1310.7627/main.tex`):**
  - Verbatim quote in `TARGET.md` L26–31 and `PROOF.md` L8–9 matches `main.tex` L2810–2815 word-for-word (`\whardness` -> `\mathrm{whd}`).
  - Shared-counter numbering verified: `Definition 2.6` (`def:whd`, L2021–2027), `Definition 3.1` (`def:spaceres`, L2081–2092), `Lemma 3.11` (`lem:relssrs`, L2214–2216), `Theorem 3.20` (`thm:relssts`, L2270–2272), `Theorem 6.4` (`thm:resspace`, L2790), `Question 6.7` (`que:whd2ss`, L2810–2815).
  - `CHARTER.md` L15: **FULL** statement settled unconditionally ($\forall k \in \mathbb{N}$: explicit $4$-CNF $F_{\mathrm{sub}}(\Pi_h) \in \mathrm{USAT}$ with exact $\mathrm{whd}=2$ and $\mathrm{semspace} \ge \sqrt{(h-160)/864} \ge k$ for $h = 864k^2 + 160$, plus Item 1 lower-bound method distinct from $\mathrm{whd}$).
- **Nordström & Håstad (`arXiv:0803.0661v1`, `tools/.arxiv_cache/eprint/0803.0661.src`):**
  - Metadata confirmed via `.venv/bin/python -B tools/arxiv_fetch.py query --id-list 0803.0661 --max-results 5`.
  - Extracted tarball `.tex` sources directly and verified all 9 cited labels exist and match `PROOF.md` verbatim: `def:pyramid-graphs`, `def:blob-pebbling-DAG`, `def:C-multi-pebble-configuration`, `def:C-modified-pebble-game` (incl. `Introduction`, `Merger`, `Inflation`, `Erasure`, and `eq:legal-pebble-positions-definition`), `def:C-multi-pebbling-price`, `th:pyramids-are-spreading-graphs`, `th:lower-bound-mpebbling-assuming-GKP` (`\le (2c+1) \cdot \max cost`), `obs:blob-pebbling-potential-of-spreading-graph` (`h+2`), and `th:pyramids-possess-GKP` (`c=13`, hence $(h+2)/27$).

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Construction & counts (§2.2):** $|V(\Pi_h)| = (h+1)(h+2)/2$, $n = (h+1)(h+2)$, $m = (3h^2 + 5h)/2 + 3$. Exact.
- **Theorem 1 ($\mathrm{whd}(F_{\mathrm{sub}}(\Pi_h)) = 2$):** Sound. Bottom-up 4-step derivation of $\{a_v, b_v\}$ has $\min(|C_1|, |C_2|) \le 2$ and no double clashes; $\varphi_0 = \{a_z \mapsto 0, b_z \mapsto 0\}$ removes $Z_a, Z_b$ and leaves every remaining clause of length $\ge 2$ (so any non-trivial resolution refutation has a leaf-leaf internal node of $\mathrm{whd} \ge 2$).
- **Theorem 2 (sink-clause elimination):** Sound. $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$ never contains $\neg a_z$ or $\neg b_z$; $W_z(\mathcal{C})$ preserves non-tautology, size $\le c(\mathcal{C})$, entailment, and maps $\mathcal{C}_p \in \mathrm{USAT}$ to $W_z(\mathcal{C}_p) \models \{a_z, b_z\}$. All-ones satisfies $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$.
- **Lemmas 3.1–3.2 ($\Omega^+$-cleanliness, inflation closure, $M_r \equiv_{\Omega^+} \mathrm{OR}_2$-pebbling, end config, download building blocks):** Sound.
- **Theorem 3 (chain-blob pebbling translation, Cases 1–5):** Sound. Checked every case, subcase, merger disjointness (`B_1 ∩ W_2 = ∅`, `|B_2 ∩ W_1| = 1`), chain property (using `level(r) = level(p) + 1`), and extra chargeable vertices ($\subseteq \{p, q, r, v\}$, size $\le 4$); see minor notation nits 1–2 below.
- **Lemmas 4.1–4.2 (4×4 congruence-class disjointness/separation; necessary mention in $M(r)$):** Sound. Verified bounding box $[i-2, i+1] \times [j-1, j+2]$, separation for $i_v \le i_r$, $a_r : 0 \to 1$ flip for 4.2(1), and $(a_r, b_r) \to (0, 0)$ with $(0, 1) \to (1, 0)$ on $\mathrm{pred}(r)$ for 4.2(2).
- **Theorem 4 (Global Hall–Absorption $|R(\mathcal{C})| \le 16 s^2 + 1$):** Sound. Checked Claim A (simultaneously minimal $(S'_i, B'_i)$ + Lemma 4.2 contradiction), Claim B (injective map $y \mapsto D_y$ via unique satisfied literal $\neg a_y$), $|R_{\mathrm{bad}}| \le |Z(\varphi_1)| \le |\mathcal{C}_1|$, Branch 1 ($\varphi_2$ cannot modify both endpoints of any edge; every modified vertex in $N_{\mathrm{mod}}(v_C)$ has $\varphi_1(a_y)=1$ on all neighbors; unmodified on $\mathcal{C}_1$ by (I1) and on $B_i$ by Lemma 4.1(2); satisfies $\mathrm{blacktruth}(S_i)$ and $\mathcal{C}_2$), and Branch 2 (Hall deficit gives $|N_M(\mathcal{C}') \cap R_2| \le s$, strictly growing $|\mathcal{C}_1| \le s - 1$).
- **Section 7 arithmetic:** $(h+2)/27 \le 32s^2 + 6 \iff 864s^2 \ge h - 160$; $h = 864k^2 + 160$ yields $\mathrm{semspace} \ge k$. Exact.

## 3. Clean-Room & Author Mechanical Verification (Zero Float)

- **Clean-room script** (`scratch/clean_check_whd2ss.py`, written before reading author's `verify.py`, `.venv/bin/python -B -W error -u`): exit `0`, printed:
  `CLEAN-ROOM WHD2SS CHECK: ALL PASSED (thm1 h=1..8, thm2+lem31, lem41 h=1..15, thm4+lem42 Pi_1/Pi_2, chain-blob Pi_2, sec7 k=1..1000)`.
- **Author `verify.py`** (`.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-whd2ss/verify.py`): exit `0`, printed `ALL 5 SUITES PASSED` / `PASS`.
  - Audited all 644 lines: genuine exact checks, zero tautologies/cheating.
  - External AST audit confirmed `AST bad: []` (zero float literals, zero `/`, zero `math` imports).

## 4. Minor Non-Blocking Nits

1. `PROOF.md` L193/L196/L197/L213/L214 (Theorem 3 Cases 2 & 5): intermediate merger outputs write `W_p` / `W_q \cup \{p\}` / `W_p \cup W_q` omitting `\cap \mathrm{lpp}(B \cup \{r\})`; harmless because the final merge with `[B](W \cup \{r\})` intersects with `\mathrm{lpp}(B)` and $W_p, W_q \subseteq W \subseteq \mathrm{lpp}(B)$, yielding `[B]W` identically.
2. `PROOF.md` L191 (Subcase 2a): `"splices into a path in paths(B)"` specifically uses a path $P_r$ witnessing $r \in \mathrm{paths}(B)$ (which visits all of $B$ and $r$, jumping past $(v, r)$ since no element of $B$ has level strictly between $v$ and $r$).
3. `PROOF.md` L350 states $W_z$ entailment preservation is checked `"on \Pi_1 and \Pi_2"`, whereas `verify.py` L280–315 tests $W_z$ on $\Pi_1$ only (372 checks); also `verify.py` relies on external AST verification rather than an internal AST test function.
4. Optional remark `PROOF.md` L24 (finite $F_{10}$ witness) was not independently re-verified since the Main Theorem alone settles `que:whd2ss` unconditionally for all $k$.
