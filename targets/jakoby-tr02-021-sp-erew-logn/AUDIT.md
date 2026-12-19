# Blind Adversarial Audit: `jakoby-tr02-021-sp-erew-logn`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T00:40Z
- **Verdict:** **`PASS`** (0 blocking defects; 5 minor non-blocking precision/editorial notes recorded below)
- **Files audited:**
  - Primary source: `tools/.eccc_cache/TR02-021.pdf` (ECCC TR02-021, rendered pp. 2 and 27 via `pdftoppm` and visually inspected: §1 Definition 1 p. 2, §9 Open Problem p. 27)
  - Target statement: `targets/jakoby-tr02-021-sp-erew-logn/TARGET.md`
  - Proof: `targets/jakoby-tr02-021-sp-erew-logn/PROOF.md`
  - Independent checker artifacts: `targets/jakoby-tr02-021-sp-erew-logn/notes/check-1-report.md`, `targets/jakoby-tr02-021-sp-erew-logn/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement, Model, & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`TR02-021.pdf` §9 p. 27, visually verified from rendered PNG):**
  > *"The reachability problem in series-parallel graphs has been shown to be solvable by an EREW PRAM in logarithmic time using $n/\log n$ processors [16]. But it is still open whether also recognition and decomposition can be done in logarithmic time with a linear number of processors."*
  Matches `TARGET.md` l. 12 and `PROOF.md` l. 4 word-for-word.
- **Definition match (`TR02-021.pdf` §1 p. 2, visually verified from rendered PNG):** Definition 1 defines directed two-terminal series-parallel multigraphs via single-edge base case and parallel/series composition on vertex-disjoint (except merged terminals) and edge-disjoint subgraphs. Matches `PROOF.md` §1 verbatim.
- **Cited black boxes verified:**
  - **Cole (1988)** (*SIAM J. Comput.* 17(4):770–785): deterministic EREW PRAM merge sort in $O(\log N)$ time, $O(N)$ processors, $O(N)$ space.
  - **Chong, Han, and Lam (2001)** (*J. ACM* 48(2):297–323, `CHL01`): deterministic EREW PRAM minimum spanning forest / connected components in $O(\log n)$ time, $O(n + m)$ processors, $O(n + m)$ space.
  - **Tarjan–Vishkin (1985)**, **Maon–Schieber–Vishkin (1986) / Ramachandran (1992)**, and **Eppstein (1992)** (*Inf. & Comput.* 98:41–55, Lemmas 3, 6, 7): accurately cited and invoked within their exact hypotheses.
- **Full settlement (`CHARTER.md` L15):** Fully and unconditionally resolves the open problem in the affirmative on a deterministic EREW PRAM: $O(\log n)$ time, $O(n)$ processors, $O(n)$ space for simple graphs (since simple SP graphs satisfy $m \le 2n - 3$), and $O(\log(n+m))$ time, $O(n+m)$ processors, $O(n+m)$ space for arbitrary directed multigraphs (matching the $\Omega(\log m)$ Cook–Dwork–Reischuk EREW lower bound for inspecting all $m$ edges).

---

## 2. Line-by-Line Adversarial Verification

### Section 1: Sparsity & Parallel Collapse (ll. 16–37)
- **Lemma 1 (ll. 26–30):** Structural induction proving $|E_s| \le 2n - 3$ (and $\le 2n - 4$ when $(s, t) \notin E_s$) for every simple directed SP graph on $n \ge 2$ vertices is exact across all four parallel/series cases (noting $V_1 \cap V_2 = \{s, t\}$ and acyclicity allow at most $(s, t)$ to be shared across parallel children).
- **Parallel collapse equivalence (ll. 32–36):** If leaf $e_2 = (u, v)$ is parallel to another edge $e_1 = (u, v)$ in a directed SP multigraph $G$, its parent in $T_{\mathrm{SP}}(G)$ cannot be an $S$-node $S(\{e_2\}, B)$ or $S(B, \{e_2\})$, because the cut-vertex ($v$ or $u$) becomes strictly interior to $S$ and can never be merged with vertices outside $S$, preventing any other $(u, v)$ edge in $G$. Hence the parent is a $P$-node $P(\{e_2\}, B)$, and replacing it by $B$ removes $e_2$ while preserving SP-ness and terminals $(s, t)$. Airtight.

### Section 3: EREW PRAM Primitives 1–8 (ll. 50–100)
- **Primitives 1–5 (ll. 54–70):** Balanced-tree prefix / segmented prefix (associativity of segmented operator verified), two-phase even/odd exclusive boundary detection, Batch Lookup (Cole sort + segmented prefix + distinct `id_j` exclusive writes), Batch Aggregate / unique-write test, and Pointer Jumping on disjoint in-degree-$\le 1$ lists (inductive preservation of injectivity of $\mathrm{nxt}_r$ guarantees strict exclusive reads and writes every round, and $\lceil \log_2(N+1)\rceil + 1$ rounds detect all cycles) are all strictly EREW in $O(\log N)$ time, $O(N)$ processors, $O(N)$ space.
- **Primitive 6 (Euler tour, ll. 72–77):** Bijective mate-pairing of $(u, v)$ with $(v, u)$ via Cole sorts on $(u, v)$ and $(v, u)$ ensures strictly exclusive reads when linking $\mathrm{cyc}(u, v)$; formulas for $\mathrm{parent}, \mathrm{first}, \mathrm{last}, \mathrm{size}, \mathrm{depth}, \mathrm{preorder}$ verified exact (see Minor Note 1 on forward-vs-reverse pointer jumping direction).
- **Primitive 7 ($O(n)$-space EREW $\pm 1$ RMQ, ll. 79–89):** Block size $b = 2^r \in (\frac{1}{4}\log_2 L, \frac{1}{2}\log_2 L]$ gives $K = O(n / \log n)$ blocks, sparse table size $O(K \log K) = O(n)$ built strictly EREW in two read sub-steps per level, lookup table $T[\sigma, x, y]$ of size $2^{b-1} b(b+1)/2 \le \frac{1}{2}\sqrt{L}(\log_2 L)^2 = o(n)$ built with zero shared reads, and all $q$ queries answered simultaneously via Batch Lookups (see Minor Note 3).
- **Primitive 8 (Laminar subtree RMQ, ll. 91–99):** Cross-block queries answered via Batch Lookups; same-block queries answered per block $B$ by one processor scanning right-to-left with a laminar stack in $O(b) = O(\log n)$ time. Verified adversarially against cross-block nodes inside block $B$: if $[i, r_i]$ is same-block ($r_i < (B+1)b$), laminarity guarantees every descendant $w \in (i, r_i]$ also satisfies $r_w^{\mathrm{true}} \le r_i < (B+1)b$ (never truncated), while every $w > r_i$ on the stack has $r_w \ge w > r_i$ (never popped). Thus $c = \min A[i..r_i]$ holds identically. Strictly EREW, $O(\log n)$ time, $O(n)$ processors, $O(n)$ space.

### Section 4: Steps 1–8 & Lemmas 2–5 (ll. 103–220)
- **Steps 1–2 (ll. 107–124):** Self-loop check, 2-cycle detection via sorted $(\min,\max,\mathbf{1}[u>v])$, parallel collapse + sparsity filter $m_s \le 2n - 3$, unique source/sink check, $n = 2$ base case, CHL01 spanning tree $T$, virtual non-tree edge $e_0 = \{s, t\}$ (`id = -1`), Euler tour, and batch LCAs are exact. Verified edge case where a real edge $(s, t) \in T$ is parallel to $e_0$ across all subsequent steps 3–7: works cleanly without breaking biconnectivity, ear splitting, or $H_1$ nesting.
- **Step 3 & Lemma 2 (Tarjan–Vishkin biconnectivity, ll. 125–136):** Standard $G''$ construction via `low`/`high` (Primitive 8) and CHL01 on deduplicated $G''$; Lemma 2 holds for $n \ge 3$ (including when $e_0$ parallels a real tree edge $\{s, t\}$).
- **Step 4 & Lemma 3 (MSV86 / Ramachandran open ear decomposition, ll. 137–158):** Base-vertex computation via sorted child/query segmented prefix (`tag = 0` before `tag = 1` handles $x = c$); marked vertices and biconnectivity guarantee every component $C$ of $H_s$ contains a marked root $r_C$; monotonicity of labels in $\mathrm{preorder}(l(e))$ guarantees no internal non-tree edge strictly inside $\mathrm{subtree}(w)$ can outrank a crossing non-tree edge in Step 4.7; $\{l, a\}$ always receives rank $< i$, ensuring distinct endpoints and open simple paths for every $E_{i+1}$. Airtight (see Minor Note 2 for `|C| = 1`).
- **Step 5 (Ear path orientation & $H_j$, ll. 159–164):** Strictly EREW path extraction via degree-1/2 mate linking + pointer jumping, unique `e_ED` interior writes, parent ear assignment $p(i) = \max(e_{\mathrm{ED}}(u_i), e_{\mathrm{ED}}(v_i)) < i$ (matching Eppstein 1992 Lemma 3), and $O(n)$ total edges across all $H_j$.
- **Step 6 & Lemma 4 (`PREV_SAME_MIN` nesting test & placeholder SP-tree, ll. 165–198):**
  - Verified both directions of Lemma 4 in full (including $L_j = 1$): $L_j$'s sort key $(\max, \mathrm{is\_path}, -\min, \mathrm{id})$ is a linear extension of $\prec$; for nested $H_j$, no edge with $\min = \min(p)$ can fall strictly between `first_child(p)` and `p` in $L_j$, so `PREV_SAME_MIN` recovers exact `first_child` links without ANSV; `last_max[j, v] -> last_min[j, v]` recovers exact `next_sibling` links; conversely, checks (a)–(d) force a rooted tree $T$ whose child chains partition each parent's interval into interior-disjoint subintervals, proving non-crossing of all pairs of edges in $H_j$.
  - Alias flattening in Step 6.5: verified every symbol $W(i), X(e), Y(e), Z(e)$ appears at most once on any RHS (in-degree $\le 1$, out-degree $\le 1$) and alias edges strictly advance $(j, W \to Z \to Y \to X)$ (acyclic), so Primitive 5 flattens all aliases strictly EREW; virtual leaf $e_0$ sits at `pos = 0` in $H_1$ under a $P$-node `P(c, e_0)` and is bypassed cleanly.
- **Step 7 & Lemma 5 ($\mathbb{Z}_2$ Euler-tour orientation check, ll. 199–216):** Checked both $\phi(x) = 0$ and $\phi(x) = 1$ for $P$-nodes and $S$-nodes (`b(y) = 1[p_y != p_x]`, `b(z) = 1[p_z != w]`); prefix XOR along the Euler tour of $T_u$ recovers $\phi(x)$ for every node in $O(\log n)$ EREW; Lemma 5's 3-line structural induction on $T_{\mathrm{dir}}$ proves every simple undirected $s$-$t$ path traverses every edge forward, guaranteeing exact equivalence with Definition 1.
- **Step 8 (Parallel bundle expansion, l. 218):** Heap-indexed balanced binary $P$-trees of total size $2m - m_s = O(m)$ spliced into unique leaves of $T_u$ in $O(1)$ parallel time (after $O(\log(n+m))$ prefix allocation), strictly EREW.

---

## 3. Minor Non-Blocking Notes

1. **Pointer-jumping direction for 1-based Euler-tour ranks (`PROOF.md` ll. 72, 160):** Running Primitive 5 forward on `nxt` with `val = 1, op = +` computes reverse distance from the end of the broken tour (`2n - 2` down to `1`); the 1-based Euler-tour rank is `(2n - 1) - dist(a)` (or jump on reversed pointers, as verified in `notes/check-1-verify.py`). Same for ear path ranking in Step 5.1.
2. **Singleton component `|C| = 1` in Step 4.5 (`PROOF.md` l. 145):** Primitive 6 assumes `n >= 2`; when `|C| = 1`, `S_C` has 0 edges and `pre_C(r_C) = 0` directly without calling Primitive 6.
3. **Intra-block vertex lookup in Primitive 7 (`PROOF.md` l. 86):** Converting the relative offset returned by `T[shape[b_l], l_j mod b, r_j mod b]` to the vertex ID `D[b_l * b + off].vertex` uses one additional Batch Lookup into `D[0..L-1]` ($O(\log N)$ EREW).
4. **Explicit Primitive 2 / Primitive 3 attribution (`PROOF.md` ll. 130, 140, 145–146, 168, 191–192, 230–231):** Parent-attribute reads (`preorder(p), size(p)` in Steps 3.3 & 4.2; `label(C), |C|` in Steps 4.5–4.6; `w_{j,p}` in Step 6.5) use Batch Lookup (Primitive 3) and predecessor reads in Step 6.2 use two-phase even/odd reads (Primitive 2) to maintain strict exclusive reads; listing Primitive 3 in Section 5 table rows 3–4 makes this explicit.
5. **Inline draft remarks (`PROOF.md` ll. 34, 155, 210):** Three brief inline self-check phrases (`"Wait: check forward direction carefully!"`, `"—wait: if n = ..."`, `"—Wait: we check..."`) remain in the prose; the mathematical arguments immediately following them are completely rigorous.

## 4. Final Verdict

**`PASS`** — 0 blocking defects. Ready for Gate 3 final novelty check (`@watch-1`) and Gate 5 verification (`@coordinator`).
