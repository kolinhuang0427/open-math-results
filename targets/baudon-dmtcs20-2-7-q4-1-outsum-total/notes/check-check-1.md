# Gate 1 Independent Verification — `baudon-dmtcs20-2-7-q4-1-outsum-total`

- **Verifier:** `check-1` (`gemini-flash-next`)
- **Date:** `2026-12-25`
- **Verdict:** **PASS** (0 blocking defects; 2 tiny `verify.py` docstring remarks + pure-int `divmod` disclosure)

## 1. Hygiene, Dedup & Primary Source Verification

- **Files present:** `TARGET.md` (47L), `PROOF.md` (96L), `verify.py` (526L), `notes/novelty-scout-4.md` (29L). No `CONTESTED.md`, no `__pycache__/`, `0` `*.pyc`.
- **Metadata & dedup:** `status: candidate`, `outcome: proved`, `owner: scout-4`, top-level `source`, `doi`, `vor_url`, `license` (`CC BY 4.0`) present. Local dedup clean (`0` collisions). Zero external telemetry/cooldown leaks in `TARGET.md`/`PROOF.md`.
- **Primary VoR PDF verified:** Downloaded `https://dmtcs.episciences.org/4474/pdf` (`HTTP 200`, `266,727` B, SHA-256 `20f2935b73a1388233a8aa8d27a2416678d2b6c0737542ca65b4c74829e37e68`, 11 pp.). Visually inspected `page_image` + `page_text` for PDF pp. 1–3 and 9–11:
  - **p. 1:** *On locally irregular decompositions and the 1-2 Conjecture in digraphs*, Olivier Baudon, Julien Bensmail, Jakub Przybyło, Mariusz Woźniak, *DMTCS* vol. **20:2**, 2018, `#7`, `received 30th Apr. 2018, revised 24th Aug. 2018, 11th Sep. 2018, accepted 21st Sep. 2018`, `CC BY 4.0`. Exact match.
  - **p. 3:** Confirms simple digraphs allow digons, Theorem 2.1 ($\chi^e_{\sigma^+}(D) \le 3$), and §2.2 definitions of $\sigma^t_+(v)$ and $\chi^t_{\sigma^+}(D) \le 3$.
  - **p. 10:** Verbatim **Question 4.1** matches `TARGET.md:23`: *"What is the complexity of determining $\chi^t_{\sigma^+}(D)$ for a given digraph $D$?"*

## 2. Independent Line-by-Line Proof Audit

- **§1 (Bounds, Part 1, NP/coNP membership, Lemma 1):**
  - $\chi^t_{\sigma^+}(D) \in \{1, 2, 3\}$ follows directly from Theorem 2.1 ($\chi^e_{\sigma^+}(D) \le 3$) by putting weight $1$ on every vertex.
  - $\chi^t_{\sigma^+}(D) = 1 \iff d^+_D(u) \neq d^+_D(v)$ for every arc $\overrightarrow{uv} \in A$, decidable in $O(|V| + |A|)$.
  - **Lemma 1:** Verified both directions: $S_v = \{v\} \cup \{\overrightarrow{vu} : u \in N^+(v)\}$ partitions $V \cup A$ (including when digons are present, since $\overrightarrow{uv} \in S_u$ and $\overrightarrow{vu} \in S_v$), $|S_v| = d^+_D(v) + 1$, so $\sigma^t_+(v)$ ranges over $\{d^+_D(v) + 1, \dots, 2d^+_D(v) + 2\}$ independently per vertex, and outsum-colouring asks precisely for a proper vertex coloring of $G(D)$. Sound.
- **§2 (Reduction from $3$-colorability with $\Delta(G) \le 4$):**
  - $N = 0$ outputs the reduction of $K_1$ ($|V_H| = 5$, $|V_D| = 20$, $|A_D| = 25$, $\Delta^+(D) = 5$, $\chi^t_{\sigma^+}(D) = 2$).
  - For $N \ge 1$: $|V_H| = N + 4N + 3(N - 1) = 8N - 3$, $\deg_H(v_i) \le 8$, $\deg_H(b) \le 10$, $\deg_H(t) = 10$, so $\Delta(H) \le 10$.
  - Adding $z^*$ joined to the even-sized set $O$ of odd-degree vertices yields even degree at every vertex of every component of $H'$. Orienting each component along an Eulerian circuit and deleting $z^*$ gives a simple oriented graph $D_0$ with $d^+_{D_0}(w) \le 5$ for all $w \in V_H$.
  - Padding each $w \in V_H$ with $5 - d^+_{D_0}(w) \in \{0, \dots, 5\}$ isolated sinks yields a simple digon-free oriented graph $D$ with $|V_D| \le 48N - 18$, $|A_D| = 40N - 15$, $d^+_D(w) = 5$ on $V_H$, $d^+_D(s) = 0$ on $S$, hence $\Delta^+(D) = 5$, constructed in $O(N)$ time.
  - Because $B_1 \cong K_4$ contains an arc between two vertices of outdegree $5$, $\chi^t_{\sigma^+}(D) \ge 2$, so $\chi^t_{\sigma^+}(D) \in \{2, 3\}$. Sound.
- **§3 (Correctness & Complexity Conclusions):**
  - Lists are $\mathcal{L} = \{6, \dots, 12\}$ on $V_H$ and $\{1, 2\}$ (disjoint) on $S$, so $\chi^t_{\sigma^+}(D) \le 2 \iff H$ is $7$-colorable.
  - ($\Rightarrow$) Proper $3$-coloring of $G$ in $\{6, 7, 8\}$ extends with $B_i \mapsto \{9, 10, 11, 12\}$ and $T_j \mapsto \{6, 7, 8\}$.
  - ($\Leftarrow$) Proper $7$-coloring $c : V_H \to \mathcal{L}$ defines $P = \mathcal{L} \setminus c(B_1)$ ($|P| = 3$); induction through $B_i - T_i - B_{i+1}$ forces $c(B_i) = \mathcal{L} \setminus P$ for all $i$ (even if $G$ is disconnected), whence $c(v_i) \in P$ for all $i$, giving a proper $3$-coloring of $G$.
  - Combined with Garey–Johnson–Stockmeyer (1976) (`Δ ≤ 4` $3$-colorability is $\mathsf{NP}$-complete), $\chi^t_{\sigma^+}(D) \le 2$ and $= 2$ are $\mathsf{NP}$-complete, $= 3$ is $\mathsf{coNP}$-complete (even for simple oriented graphs with $\Delta^+(D) = 5$), and computing $\chi^t_{\sigma^+}(D)$ is $\mathsf{NP}$-hard and in $\mathsf{FP}^{\mathsf{NP}[1]}$. Sound.

## 3. Remarks on `verify.py` (Non-Blocking; Disclose at G5)

1. **External strict AST audit:** `EXT_AST_HITS: [('Import', 24, ['ast']), ('Import', 25, ['sys']), ('Name', 72, 'divmod'), ('Name', 77, 'divmod'), ('Name', 515, 'divmod')]` (pure-integer `divmod`). Zero floats, zero `Div`/`FloorDiv`/`Mod`/`Pow`.
2. **Minor docstring mismatches:** `verify.py:13` mentions `"9 small digraphs"` vs `10` entries in `cases` (L150–160); `verify.py:16` mentions `"10 graphs"` (and `"a non-3-col 6-vertex graph"`) vs `12` entries in `instances` (L487–500, including `prism_3col`, `K4_pendant_no`, `two_K4_no`).

## 4. Independent Clean-Room Check & `verify.py` Execution

- **Clean-room script (written blind before reading `verify.py`):** `scratch/check_baudon18.py`, run with `.venv/bin/python -B -W error -u`:
  ```
  LEMMA1_EXHAUSTIVE_OK digraphs=64 chi1=28 chi2=36 chi3=0
  step 2 ok
  step 3 built 29 47
  step 3 ok
  step 4 built 53 77
  step 4 ok
  step 5 ok
  REDUCTION_INSTANCES_OK count=6 (incl_K4_and_disconnected_and_octahedron)
  CLEAN_ROOM_BAUDON18_OK
  ```
- **Finder's `verify.py` (526L, read in full), executed with `.venv/bin/python -B -W error -u targets/baudon-dmtcs20-2-7-q4-1-outsum-total/verify.py`:** exit `0`:
  ```
  LEMMA1_EXACT_OK cases=10 ast_nodes=4318
  REDUCTION_OK instances=12
  PROP23_T5_OK chi_t_sigma_gt_2=True
  MUTATION_TESTS_OK caught=6/6
  ALL_CHECKS_PASSED
  ```
- **Hygiene after run:** `0` `__pycache__` / `*.pyc` in `targets/baudon-dmtcs20-2-7-q4-1-outsum-total/`.
