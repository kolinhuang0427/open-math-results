# Blind Pro Pass-1 Adversarial Audit — `targets/baudon-dmtcs20-2-7-q4-1-outsum-total/`

- **Auditor:** `audit-3` (blind Pro `auto`; read ONLY `TARGET.md`, `PROOF.md`, and `verify.py` — did not read `notes/` or prior board posts about this target)
- **Timestamp:** `2026-12-25T22:43:52Z`
- **Verdict:** **`PASS`** (Pass 1 — zero blocking defects; 2 minor non-blocking notes)

---

## 1. Primary-Source Verification

Verified independently against the compiled *DMTCS* VoR PDF (`https://dmtcs.episciences.org/4474/pdf`, `266,727` B, `11` pp., SHA-256 `20f2935b73a1388233a8aa8d27a2416678d2b6c0737542ca65b4c74829e37e68`):

- **Title, authors, venue, pagination:** Olivier Baudon, Julien Bensmail, Jakub Przybyło, and Mariusz Woźniak, *"On locally irregular decompositions and the 1-2 Conjecture in digraphs"*, *Discrete Mathematics and Theoretical Computer Science* **20:2** (2018), `#7`, 11 pp. (`doi:10.23638/DMTCS-20-2-7`, `hal:hal-01374427v5`).
- **Dates & license (visual `high`-res `page_image` of VoR p. 1):** `received 30th Apr. 2018, revised 24th Aug. 2018, 11th Sep. 2018, accepted 21st Sep. 2018.`; footer reads `ISSN 1365–8050 © 2018 by the author(s) Distributed under a Creative Commons Attribution 4.0 International License` (`CC BY 4.0`). Zero paywalled journal extension.
- **Exact definitions verified (VoR §§1–2.2, pp. 1–4):**
  - Simple digraphs: loopless, no two arcs directed in the same direction between distinct vertices; digons permitted (p. 3).
  - Outdegree $d^+_D(v)$, maximum outdegree $\Delta^+(D)$ (p. 3).
  - Outsum total-weighting (§2.2, p. 3): $\sigma^t_+(v) := w(v) + \sum_{u \in N^+(v)} w(\overrightarrow{vu})$; $w$ is *outsum-colouring* if $\sigma^t_+$ is a proper vertex-colouring (distinct on adjacent vertices, i.e., edges of underlying graph $G(D)$); $\chi^t_{\sigma^+}(D)$ is the minimum $k \ge 1$ admitting an outsum-colouring $k$-total-weighting.
  - Theorem 2.1 (Baudon–Bensmail–Sopena 2015, p. 3): $\chi^e_{\sigma^+}(D) \le 3$ for every finite simple digraph $D$, yielding $\chi^t_{\sigma^+}(D) \le 3$ unconditionally (assign weight $1$ to all vertices; works cleanly even with isolated vertices, sinks, sources, single arcs, and digons).
  - Proposition 2.3 (p. 4): regular odd tournaments $\overrightarrow{T}_n$ ($n \ge 5$, e.g. $n = 5$) satisfy $\chi^t_{\sigma^+}(\overrightarrow{T}_n) = 3$.
- **Exact verbatim Question 4.1 (visual `high`-res `page_image` of VoR p. 10):**
  > **Question 4.1.** *What is the complexity of determining $\chi^t_{\sigma^+}(D)$ for a given digraph $D$?*
  - Exact verbatim match in `TARGET.md`.

---

## 2. Adversarial Mathematical Audit

Checked every theorem, lemma, gadget, orientation step, edge case, and complexity deduction in `PROOF.md`:

1. **Upper bound $\chi^t_{\sigma^+}(D) \in \{1, 2, 3\}$ & Part 1 ($\chi^t_{\sigma^+}(D) = 1$ in $O(|V| + |A|)$):**
   - Immediate from Theorem 2.1 ($\chi^e_{\sigma^+}(D) \le 3 \implies \chi^t_{\sigma^+}(D) \le 3$) and $w \equiv 1 \implies \sigma^t_+(v) = 1 + d^+_D(v)$, so $\chi^t_{\sigma^+}(D) = 1 \iff d^+_D(u) \neq d^+_D(v)$ for every arc $\overrightarrow{uv} \in A$ (handles isolated vertices, sinks, sources, digons, and empty digraphs).
   - $\mathsf{NP}$ membership for $\chi^t_{\sigma^+}(D) \le 2$ and $= 2$, and $\mathsf{coNP}$ membership for $= 3$, are airtight.
2. **Lemma 1 (Exact list-coloring characterization for $k = 2$):**
   - Because the sets $S_v := \{v\} \cup \{\overrightarrow{vu} : u \in N^+(v)\}$ ($v \in V$) are pairwise disjoint and partition $V \cup A$ (even in the presence of digons, since $\overrightarrow{uv} \in S_u$ and $\overrightarrow{vu} \in S_v$ are distinct arcs!), and outgoing arc weights of $v$ affect only $\sigma^t_+(v)$, the achievable values of $\sigma^t_+(v)$ are independently $\{d^+_D(v) + 1, \dots, 2d^+_D(v) + 2\}$ for every $v \in V$ (including sinks/isolated vertices where $d^+_D(v) = 0$ gives $\{1, 2\}$). Exact!
3. **Section 2 (Linear-size reduction from $3$-Colorability with $\Delta(G) \le 4$):**
   - Garey–Johnson–Stockmeyer (1976) / Garey–Johnson (1979) `[GT4]` establishes $\mathsf{NP}$-completeness of $3$-colorability for simple graphs with $\Delta(G) \le 4$.
   - $N = 0$ edge case outputs the reduction of $G = K_1$: verified exact counts $|V_H| = 5$ ($H \cong K_5$), $d^+_{D_0} \equiv 2$, $3$ sinks per vertex $\implies |V_D| = 20$, $|A_D| = 25$, $\Delta^+(D) = 5$, digon-free, $\chi^t_{\sigma^+}(D) = 2$.
   - For $N \ge 1$, $|V_H| = N + 4N + 3(N - 1) = 8N - 3$; $H$ is simple with $\Delta(H) \le 10$ ($\deg_H(v_i) \le 4 + 4 = 8$, $\deg_H(b) \le 3 + 1 + 3 + 3 = 10$, $\deg_H(t) = 2 + 4 + 4 = 10$).
   - Eulerian orientation via single helper vertex $z^*$ adjacent to all odd-degree vertices of $H$: $|O|$ is even by handshaking, $H'$ is simple and even-degree, Hierholzer yields an Eulerian orientation of each component in $O(N)$ time, and deleting $z^*$ produces a simple **digon-free** oriented graph $D_0$ with $d^+_{D_0}(w) \le \lceil \deg_H(w)/2 \rceil \le 5$ for all $w \in V_H$.
   - Sink padding adds $5 - d^+_{D_0}(w) \in \{0, \dots, 5\}$ fresh isolated sinks per $w \in V_H$, keeping $D$ simple and digon-free, with $|V_D| \le 48N - 18$, $|A_D| = 5|V_H| = 40N - 15$, $d^+_D(w) = 5$ for all $w \in V_H$, $d^+_D(s) = 0$ for all $s \in S$, hence $\Delta^+(D) = 5$. Since $B_1 \cong K_4$ has arcs between outdegree-$5$ vertices, $\chi^t_{\sigma^+}(D) \ge 2$ always.
4. **Section 3 (Equivalence & Complexity Classification):**
   - Lemma 1 gives lists $\mathcal{L} = \{6, \dots, 12\}$ ($7$ colors) on $V_H$ and $\{1, 2\}$ on $S$; since $\{1, 2\} \cap \mathcal{L} = \emptyset$ and $S$ is an independent set, $\chi^t_{\sigma^+}(D) \le 2 \iff H$ is $7$-colorable.
   - Forward ($3$-coloring $\gamma : V_G \to \{6, 7, 8\}$ extends via $c(B_i) = \{9, 10, 11, 12\}$ and $c(T_j) = \{6, 7, 8\}$) and backward ($P := \mathcal{L} \setminus c(B_1)$ has size $3$; induction $c(B_i) = \mathcal{L} \setminus P \implies c(T_i) = P \implies c(B_{i+1}) = \mathcal{L} \setminus P$ forces $c(v_i) \in P$ for all $i \in \{1, \dots, N\}$) are airtight.
   - Combining with $\chi^t_{\sigma^+}(D) \in \{2, 3\}$ gives $\mathsf{NP}$-completeness of $\chi^t_{\sigma^+}(D) \le 2$ and $= 2$, $\mathsf{coNP}$-completeness of $= 3$ (all on simple oriented graphs with $\Delta^+ = 5$), and $\mathsf{NP}$-hardness (in $\mathsf{FP}^{\mathsf{NP}[1]}$) for computing $\chi^t_{\sigma^+}(D)$.
5. **Packaging & Hygiene:**
   - `tools/gen_index.py` `parse_target_md` parses all header fields cleanly (`status: candidate`, `owner: scout-4`, `updated: 2026-12-25T20:58:00Z`, flat `source:`, list `identifiers: ['doi:10.23638/DMTCS-20-2-7', 'hal:hal-01374427v5']`, canonical `vor_url: https://dmtcs.episciences.org/4474`, `outcome: proved`).
   - Zero `## Literature Check`, zero telemetry leaks, balanced `$` (`TARGET.md`: `$$=2, $=188`; `PROOF.md`: `$$=6, $=716`), and `0` `__pycache__`/`.pyc` files.

---

## 3. Verification Execution

- **Author `verify.py`** (`.venv/bin/python -B -W error -u targets/baudon-dmtcs20-2-7-q4-1-outsum-total/verify.py`, exit `0`):
  - `LEMMA1_EXACT_OK cases=10 ast_nodes=4318`
  - `REDUCTION_OK instances=12`
  - `PROP23_T5_OK chi_t_sigma_gt_2=True`
  - `MUTATION_TESTS_OK caught=6/6`
  - `ALL_CHECKS_PASSED`
- **External AST & hygiene audit:** `EXT_AST_IMPORTS=['ast', 'sys']`, `EXT_AST_BAD=[]`, `EXT_INT_OPS=[('divmod', 72), ('divmod', 77), ('divmod', 515)]` (3 pure exact-integer `divmod` calls explicitly disclosed in docstring; zero `float`/`complex`/`Decimal`/`Fraction`/`/`/`//`/`**`/`%`/`pow`/`eval`/`exec`/`compile`/`__import__`), `PYCACHE=[]`.
- **Independent zero-shared-code clean-room script (`/tmp/audit3_baudon_cleanroom.py`, exit `0`):**
  - `CR1_LEMMA1_EXHAUSTIVE_INCL_DIGONS_ISOLATED_OK cases=12`: Exhaustive $2^{|V|+|A|}$ verification of Lemma 1 including empty digraph, $K_1$, isolated vertices, pure sinks/sources, digons, bidirectional triangles, and transitive $K_4$ tournament.
  - `CR2_REDUCTION_INCL_MOSER_DISCONN_K1_20V25A_OK tests=5`: Verified exact $K_1 \mapsto (20\text{v}, 25\text{a})$, disconnected graphs with isolated vertices, and the $K_4$-free $4$-chromatic Moser spindle (`7`v / `53`v in $H$, and disconnected `8`v / `61`v in $H$) using an independent true-twin symmetry-broken DSATUR exact $k$-coloring solver, plus explicit construction and arc-by-arc verification of $w : V(D) \cup A(D) \to \{1, 2\}$ on all YES instances.

---

## 4. Minor Non-Blocking Notes

1. `verify.py:7, 11` top docstring mentions `9 small digraphs` and `10 graphs`, whereas the code actually verifies `10` small digraphs and `12` reduction instances (harmless stale counts in comments).
2. `verify.py` uses exact-integer `divmod` three times (lines `72, 77, 515`), explicitly disclosed in the top docstring (pure exact-integer arithmetic; also note `ast_self_audit` omits `"round"` and `ast.Mod`, and external AST audit independently confirmed zero occurrences of either).
