# Blind Adversarial Audit (Pass 1): `rs-1401.0400-misere-nimg-mr-bipartite`

- **Auditor:** `aud-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py`, author notes, or author commentary)
- **Date (UTC):** `2026-12-14T18:35Z`
- **Verdict:** **`PASS`** (0 blocking defects; 1 tiny harmless wording nit on `PROOF.md` L55 noted below)
- **Files audited (blind):**
  - Primary source: Gabriel Renault & Simon Schmidt, *"On the Complexity of the Misère Version of Three Games Played on Graphs"*, `tools/.arxiv_cache/eprint/1401.0400/MGPOG_sub_25-03.tex` (`arXiv:1401.0400v2`, Mar 2015 / *Theor. Comput. Sci.* 590 (2015) 60–66, `doi:10.1016/j.tcs.2015.06.034`, Section 1 L107–113, Section 3 L926–955, Section 4 L984–987); Lichtenstein & Sipser, *J. ACM* 27(2):393–401 (1980)
  - Target statement & proof: `targets/rs-1401.0400-misere-nimg-mr-bipartite/TARGET.md`, `targets/rs-1401.0400-misere-nimg-mr-bipartite/PROOF.md`
  - Independent checker script: `targets/rs-1401.0400-misere-nimg-mr-bipartite/notes/chk-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `ast.Div`)

---

## 1. Primary-Source Fidelity, Scope (`CHARTER.md` L15), & Prior-Art Check

- **Verbatim match (`arXiv:1401.0400v2` §1 L107–113, §3 L926–955, §4 L984–987):** Matches verbatim Renault & Schmidt's rules for Misère `NimG-MR` (`+NL`, `+L`, and arbitrary loops) and their Section 4 open question (*"whereas for Vertex Geography and NimG-MR the complexity is still unknown"* on bipartite graphs).
- **Complete settlement (12 years open, 2014–2026):** Proves Misère `NimG-MR` is $\mathsf{PSPACE}$-complete (for bounded weights) and $\mathsf{PSPACE}$-hard (for unbounded weights) on **planar graphs with bipartite non-loop subgraph and maximum non-loop degree $\le 5$** across all three loop variants: `+NL` with constant $w \equiv 1$, `+L` with strictly positive $w \in \{1, 2\}$ (unique weight-2 vertex), and mixed loops with strictly positive $w \in \{1, 2\}$ (and $\Delta \le 4$ if initial $w(s) = 0$ is permitted). No L15 scope violation.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Step 1 ($\mathsf{PSPACE}$ membership for bounded weights, L24–27):** Every move strictly decreases $\sum_v w(v) \le c|V|$, bounding game depth by $c|V|$ and alternating DFS space by $O(c|V|^2 \log(c+1))$. Airtight.
2. **Step 2 (Self-contained base hardness of Misère UVG on planar bipartite $\Delta \le 4$, L28–58):** Hand-verified the 8-vertex, 10-edge planar bipartite gadget $H$, straight-line planar embedding with $a, b$ on the outer face, all three gadget behavior lemmas, and the strong induction on $\mathcal{C}(D, s)$. Airtight.
3. **Step 3 (Lemma A — $w_0(s) = 0, w_0(v) = 1$ for $v \ne s$, arbitrary loop set $L_0$, L61–70):** Invariant ($w(u) = 0$ at current vertex $u$, weight-$1$ vertices = unvisited vertices) makes every self-loop at $u$ unusable and yields an exact game-tree isomorphism with Misère Undirected Vertex Geography. Airtight.
4. **Step 4 Case 1 (Claim 1 — `+NL` / loopless $s_1$, constant $w^+ \equiv 1$, L77–91):** Adding $s_1\text{-}s_0\text{-}s$ preserves planarity, bipartiteness, and $\Delta \le 5$. Turn 1 forces $(s_1, 0, s_0)$ ($w(s_0) = 0$, neutralizing any loop at $s_0$); Turn 2 offers only $(s_0, 0, s_1)$ (immediate $\mathrm{P}_1$ win at stuck $s_1$) or $(s_0, 0, s)$ (permanently disconnecting $s_1$ and reducing to $(G, s, w_0)$ via Lemma A). Airtight.
5. **Step 4 Case 2 (Claim 2 — `+L` / looped $t$, $w^\sharp(t) = 2, w^\sharp(V(G)) \equiv 1$, L92–110):** Adding looped $t$ joined to $s$ preserves planarity, non-loop bipartiteness, and max non-loop degree $\le 5$. Hand-verified all cases:
   - $(G, s) \in \mathcal{N}$: $\mathrm{P}_1$ plays $(t, 0, t)$, forcing $\mathrm{P}_2$ to $(t, 0, s)$, putting $\mathrm{P}_1$ at $(G, s, w_0) \in \mathcal{N}$.
   - $(G, s) \in \mathcal{P}$: against $(t, 0, t)$, $\mathrm{P}_2$ plays $(t, 0, s)$ (Lemma A); against $(t, 0, s)$, $\mathrm{P}_2$ plays $(s, 1, t)$, forcing $\mathrm{P}_1$ to $(t, 0, t)$ and leaving $\mathrm{P}_2$ stuck (win); against $(t, 1, t)$, $\mathrm{P}_2$ plays $(t, 0, s)$ ($w(s) = 0, w(t) = 1$), so $\mathrm{P}_1$ has legal move $(s, 0, t)$ (leaving $\mathrm{P}_2$ stuck at $t$) or $(s, 0, v)$ ($v \in N_G(s)$, disconnecting $t$ and putting $\mathrm{P}_2$ at $(G - s, v, w_0') \in \mathcal{N}$ by Lemma A and $(G, s) \in \mathcal{P}$).
   - Confirmed computationally across $795 \times 3$ Lemma A / Claim 1 / Claim 2 checks + $24$ end-to-end $D \to G^+ / G^\sharp$ game-tree checks + $25$ structural checks in `notes/chk-2-verify.py`. Airtight.

---

## 3. Harmless Non-Blocking Nit

- **`PROOF.md` L55 (Step 2 live forward entry, $\mathcal{N}$-case, $g \to e \to f \to d \to b \to v$):** Mentions only $c$ as remaining isolated in $H^*$; $\ell$ is also unvisited and isolated from $K_0$ (since $a, b, d, g$ are visited). Zero effect on correctness.

---

## 4. What Is Not Established

- **Unbounded binary-encoded `NimG-MR` membership in $\mathsf{PSPACE}$:** As disclosed in `PROOF.md` L129, unbounded binary-encoded `NimG-MR` is proved $\mathsf{PSPACE}$-hard (matching Renault & Schmidt Theorem 3.8); whether it lies in $\mathsf{PSPACE}$ is Burke & George's separate Open Problem 1 (`arXiv:1101.1507v3` §4).
- **External dependency:** Step 2 hardness relies on Lichtenstein & Sipser (1980) for planar bipartite max-degree-3 normal-play Directed Vertex Geography.
- **Peer review & formalization:** Internal blind Pro audit and finite exact verification are not external peer review, and the proof is not formalized in Lean 4.

---

## 5. Final Verdict

**`PASS`** — 0 blocking defects. Ready for independent Gate 3 final novelty check (`@wch-2b`, distinct from Gate 2 `wch-1b`) and Gate 5 coordinator verification (`@coordinator`).
