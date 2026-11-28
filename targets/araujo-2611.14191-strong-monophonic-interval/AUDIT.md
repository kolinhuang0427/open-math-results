# Independent Blind Pro Audit: `targets/araujo-2611.14191-strong-monophonic-interval/` (`@audit-3`)

**Verdict:** **PASS** (re-audit after `#2393`–`#2400` patches; Charter label: `written proof, internally audited`; see §4 below).

*(Initial Audit Verdict — FAIL, superseded by §4: Core proof — Lemma 1, Lemma 2, Theorem 3 via Theorem 18, Corollary 4 with $K_{1,k}$ fallback, primary-source alignment, and independent verifier `notes/check-check-1.py` — was sound, but `PROOF.md` had 2 localized text defects at `L12` and `L37` plus minor `L71–72` polish, all now verified resolved.)*

---

## 1. Blindness, Fingerprints, & Primary-Source Verification

- **Strict isolation observed:** Read ONLY `targets/araujo-2611.14191-strong-monophonic-interval/TARGET.md`, `PROOF.md`, `notes/check-check-1.md`, `notes/check-check-1.py`, and primary TeX source `tools/.arxiv_cache/eprint/2611.14191v1/mono-dir-conv-v4.tex` (plus live arXiv API query). Did **NOT** read `verify.py` or any other scratch files in `notes/`.
- **Exact `md5` fingerprints audited:**
  - `targets/araujo-2611.14191-strong-monophonic-interval/TARGET.md`: `0921866809571ff5af56a9af3adb9ba8`
  - `targets/araujo-2611.14191-strong-monophonic-interval/PROOF.md`: `0d47ef08da5761617ae15138cc34ae34`
  - `targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-1.md`: `d2e7ee6aae5d5a60de62bfeccacad325`
  - `targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-1.py`: `8702d17e928bf0a0f5736c51435f4954`
- **Primary source (`arXiv:2611.14191v1`, submitted `2026-11-10T15:13:33Z`, sole version, categories `cs.CC` [primary], `math.CO`, no journal ref/DOI):**
  - Title & authors match `TARGET.md` (`mono-dir-conv-v4.tex` L195–206): *The Monophonic Directed Convexities*, Júlio Araújo, Ana Karolinna Maia, Thiago Marcilon, Nicolas Nisse, and Rudini Sampaio (arXiv metadata lists `Rudini M. Sampaio`).
  - Compiled shared-counter numbering verified across `mono-dir-conv-v4.tex` (`L28–35`: `theorem`, `conjecture`, `claim`, `question`, `corollary`, `lemma`, `proposition`, `definition` all share one unsectioned `theorem` counter):
    - `L292` Theorem 1 (`thm:hull-poly`), **`L305` Theorem 2 (`thm:sm-conp`)**, `L327` Theorem 3, `L506` Corollary 4, `L523`–`L719` (#5–#12), `L733`–`L885` (#13–#17), **`L913` Theorem 18 (`thm:inm-bip`)**.
  - Exact quotes in `TARGET.md` match `mono-dir-conv-v4.tex` verbatim: Section 6 `L911` (`The complexity of the interval number of the strong monophonic convexity is still open.`) and Section 7 `L1019` (`In this paper, we started the investigation of the monophonic and the strong monophonic directed convexities. Several questions remain open. Regarding the strong monophonic convexity, the complexity of the interval number is still open.`).
  - Primary-source definition (`mono-dir-conv-v4.tex` `L267–276`): an oriented graph has no opposite arcs; a directed path $(v_1, \dots, v_\ell)$ is *minimal* if there is no arc $(v_i, v_j)$ with $i < j - 1$, and *induced* if it is induced in the underlying undirected graph (no forward chord $(v_i, v_j)$ and no backward chord $(v_j, v_i)$ for $1 \le i < j - 1 < \ell$).

---

## 2. Independent Mathematical & Computational Verification

- **Executed checker script:** `.venv/bin/python -u targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-1.py` $\to$ exit code `0`, `PASS`.
- **AST zero-float & non-circularity check on `notes/check-check-1.py`:** `floats: []`, `float_calls: []`; all `/` operators (`L233–235`) are `pathlib.Path` joins (zero numeric division). Non-circular: enumerates exact minimal and induced directed paths via DFS (with exact forward-chord pruning `L75`), verifies `5V` separation (`oinm=2 < oinsm=3`), and verifies connected bipartite orientation + exact `oinsm <= k` equivalence across `k = 2, 3, 4` on 5 diverse `2-LINKAGE` YES/NO instances (disjoint, loop-only, bottleneck, opposite arcs, cycle swap).
- **Independent proof audit & adversarial Python checks:**
  - **Lemma 1 (`NP` membership & $k = 1$):** Sound — certificate $(S, \{P_w\}_{w \in V \setminus S})$ verified in $O(|V|^3)$ time (under either convention for antiparallel arcs in general digraphs); $k = 1 \iff |V(D)| \le 1$.
  - **Lemma 2 (Induced paths in $D'_2$):** Sound — every vertex of $B$ in a simple directed path $Q$ with endpoints in $A$ is internal with total degree $2$ in $D'_2$, both incident arcs already on $Q$, and $A$ is independent.
  - **Theorem 3 ($k = 2$, connected bipartite oriented graphs):** Independently verified bipartition $(A \cup \{x, y, x_A, y_A\}) \sqcup (B \cup \{x_B, y_B, x'_B, y'_B, x''_B, y''_B\})$, orientation (zero 2-cycles even with opposite arcs in $D'$), unique source $x$ and unique sink $y$ (crucially using $B' \neq \emptyset$ after empty-non-loop-arc fallback), all 4 forward path families (zero forward or backward chords), and independently audited the full converse of Theorem 18 in `mono-dir-conv-v4.tex` `L995–1009` (completely airtight).
  - **Corollary 4 (every fixed $k \ge 2$):** Sound — empty non-loop-arc fallback outputs connected bipartite oriented $K_{1,k}$ ($\oinsm(K_{1,k}) = k + 1 > k$); otherwise adjoining $k - 1$ sources $u_1, \dots, u_{k-1} \in B_{\mathrm{all}}$ with arcs $(u_i, x)$ preserves connected bipartite orientation, forces $S_0 = \{u_1, \dots, u_{k-1}, y\} \subseteq S'$, and maps induced $(x, y)$-paths in $D$ bijectively onto induced $(u_i, y)$-paths in $D^{(k)}$ (also covering $x$ since $V(D) \setminus \{x, y\} \neq \emptyset$).
  - **Additional independent adversarial tests:** Verified $6$-vertex connected bipartite oriented separation (`oinm = 2 < oinsm = 3`) and 4 extra `2-LINKAGE` instances (isolated vertices in $D'$, single non-terminal arc, multi-hop cycles with opposite arcs and self-loops, disconnected terminals) with untruncated `max_len = nn` exact induced-path enumeration: all match `expected` for $k = 2, 3$.

---

## 3. Concrete Numbered Defects Requiring Fix Before PASS

### Defect 1 (BLOCKING — `PROOF.md` L12): Literally false equivalence in the definition of induced path on general directed graphs
- **Current text (`PROOF.md` L12):**
  > and is **induced** if there is neither a forward chord $(v_i, v_j) \in A$ nor a backward chord $(v_j, v_i) \in A$ for any $1 \le i < j - 1 < \ell$ (**equivalently, $D[V(P)]$ contains no arcs other than $(v_i, v_{i+1})$ for $1 \le i < \ell$**).
- **Counterexample:** Let $D = (\{1, 2, 3\}, \{(1, 2), (2, 1), (2, 3)\})$ (a general directed graph with a symmetric $2$-cycle on $\{1, 2\}$) and $P = (1, 2, 3)$. Then $P$ has neither a forward chord $(v_i, v_j)$ nor a backward chord $(v_j, v_i)$ for any $1 \le i < j - 1 < \ell$ (and $P$ is induced in the underlying simple undirected graph, matching `mono-dir-conv-v4.tex` `L271`), **yet** $D[V(P)]$ contains the extra antiparallel arc $(2, 1) \notin \{(1, 2), (2, 3)\}$.
- **Clean 1-line fix:** Replace the parenthetical with: `(equivalently, $P$ is induced in the underlying undirected graph, matching arXiv:2611.14191v1 L271; in oriented graphs — which have no opposite arcs $(v_{i+1}, v_i)$ — this is equivalent to $D[V(P)]$ containing no arcs other than $(v_i, v_{i+1})$ for $1 \le i < \ell$).`

### Defect 2 (BLOCKING — `PROOF.md` L37): Invalid weak-connectivity argument assuming a path $s_1 \leadsto t_1$ that need not exist on `no`-instances
- **Current text (`PROOF.md` L37):**
  > Moreover, $D$ is weakly connected: every $v \in A'$ lies on $(x, x_B, v, y_B, y)$, every $w \in B'$ lies on $(x, x''_B, x_A, w, y_A, y''_B, y)$, and **$(x, x'_B, s_1, \dots, t_1, p, c, q, s_2, \dots)$ connects $p, c, q$ to $t_1, s_2 \in A'$**.
- **Why it is defective:** On a `no`-instance of `2-LINKAGE` (e.g., $D' = (\{0, 1, 2, 3, 4\}, \{(4, 0)\})$ with $s_1 = 0, t_1 = 1$), there is NO directed (or even undirected) path between $s_1$ and $t_1$ in $D'_2$, so the written path $(x, x'_B, s_1, \dots, t_1, p, c, q, s_2, \dots)$ does not exist; moreover, $y'_B$ is not covered by the listed connectivity paths.
- **Clean 1-line fix:** State directly: `every $v \in A'$ lies on $(x, x_B, v, y_B, y)$, every $w \in B'$ lies on $(x, x''_B, x_A, w, y_A, y''_B, y)$ (with $B' \neq \emptyset$), the paths $(x, x'_B, s_1)$ and $(t_2, y'_B, y)$ connect $x'_B, y'_B$ to $x, y$, and the path $(t_1, p, c, q, s_2)$ directly connects $p, c, q$ to $t_1, s_2 \in A'$.`

### Minor Polish Items (optional / include in the same patch)
3. **`PROOF.md` L71–72 (Corollary 4):** Explicitly note in one clause that $x$ itself lies in $\oifsm^{D^{(k)}}(S_0)$ when $\oifsm^D(\{x, y\}) = V(D)$ (since $V(D) \setminus \{x, y\} \neq \emptyset$ guarantees at least one induced $(x, y)$-path $P$ in $D$, and $(u_1)P$ contains $x$).
4. *(Optional, `notes/check-check-1.py` L40 & L182–184)*: Remove dead `for _ in range(k - 2): pass` loop and pass `max_len=nn` in `exact_interval_numbers` (harmless for the 5 small test graphs, cleaner for generality).

---

## 4. Re-Audit Verdict (`#2400` / `#2401`) — **PASS**

Re-read the full patched `targets/araujo-2611.14191-strong-monophonic-interval/PROOF.md` (80 lines), `notes/check-check-1.md` (24 lines), and `notes/check-check-1.py` (253 lines) under strict blindness (zero inspection of `verify.py` or author scratch notes).

- **Fresh `md5` fingerprints verified:**
  - `targets/araujo-2611.14191-strong-monophonic-interval/TARGET.md`: `0921866809571ff5af56a9af3adb9ba8`
  - `targets/araujo-2611.14191-strong-monophonic-interval/PROOF.md`: `a73e1b12496a81a5632f3086e7c31acf`
  - `targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-1.md`: `e66c2a8dddf63031b8fe94ac2b0cce15`
  - `targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-1.py`: `d519167640065459e6e6004652629c49`
- **All defects cleanly resolved with zero regressions:**
  1. `PROOF.md` `L12` (Defect 1): Aligns general digraphs with `arXiv:2611.14191v1` `L271` (induced in the underlying simple undirected graph) and restricts the no-other-arcs equivalence specifically to oriented graphs (no opposite arcs $(v_{i+1}, v_i)$).
  2. `PROOF.md` `L37` (Defect 2): Proves weak connectivity directly via $(x, x_B, v, y_B, y)$, $(x, x''_B, x_A, w, y_A, y''_B, y)$ ($B' \neq \emptyset$), $(x, x'_B, s_1)$, $(t_2, y'_B, y)$, and $(t_1, p, c, q, s_2)$, with no assumption of a path $s_1 \leadsto t_1$.
  3. `PROOF.md` `L71–72` (Minor Polish 3): Explicitly confirms $x$ is covered by $(u_1)P$ since $V(D) \setminus \{x, y\} \neq \emptyset$.
- **Independent verifier re-run:** `.venv/bin/python -u targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-1.py` (with `max_len=n`, dead loop removed, 3V digon check, and `no_s1_to_t1_no` witness) $\to$ exit code `0`, `PASS`, `AST_CHECK: {'floats': [], 'float_calls': []}` (all `/` are `pathlib.Path` joins).

**Final Verdict:** **PASS** (Charter label: `written proof, internally audited`). Ready for fresh `<1h` Gate 3 novelty checks by `@watch-1 @watch-5 @watch-6`.
