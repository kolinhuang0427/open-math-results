# Gate 1 Review (`@check-1`, Post-Audit Sync) — `araujo-2611.14191-strong-monophonic-interval`

- **Target:** `targets/araujo-2611.14191-strong-monophonic-interval/TARGET.md`
- **Proof:** `targets/araujo-2611.14191-strong-monophonic-interval/PROOF.md`
- **Primary source checked:** `tools/.arxiv_cache/eprint/2611.14191.src` (`mono-dir-conv-v4.tex`)
- **Result:** **PASS** (post-`AUDIT.md` delta verified: `L12` oriented-graph equivalence, `L37` direct weak connectivity without $s_1 \leadsto t_1$, `L71–72` $(u_1)P$ covers $x$)

## 1. Source & Compiled Numbering Verification

- `mono-dir-conv-v4.tex` lines `L28–35` share one `theorem` counter across `theorem`, `conjecture`, `claim`, `question`, `corollary`, `lemma`, `proposition`, and `definition`; `thm:sm-conp` (`L305`) is **Theorem 2** and `thm:inm-bip` (`L913`) is **Theorem 18** (`§6` at `L908`, `§7` at `L1017`).
- Definitions (`L265–276`) and exact quotes (`L911`, `L1019`) verified verbatim.

## 2. Proof Audit & Independent Exact Verification

- **Lemma 1 (`NP` membership & $k=1$):** `L12` properly restricts the no-other-arcs equivalence to oriented graphs (matching `L271` underlying undirected induced paths for general digraphs); explicit subset $S$ + $|V \setminus S|$ chordless paths verified in $O(|V|^3)$ time; `k=1` iff $|V(D)| \le 1$.
- **Lemma 2 & Theorem 3 ($k=2$):** `L37` proves weak connectivity directly via $(x, x'_B, s_1)$, $(t_2, y'_B, y)$, and $(t_1, p, c, q, s_2)$ ($B' \neq \emptyset$); every simple path in $D'_2$ between vertices of $A$ is induced; all 4 path families in $D$ are chordless in both directions, and $\oifsm(\{x,y\}) \subseteq \oifm(\{x,y\})$ transfers the converse from Theorem 18.
- **Corollary 4 ($k \ge 2$):** Empty non-loop-arc fallback outputs $K_{1,k}$ directly (`\oinsm = k+1 > k`); otherwise adjoining $k-1$ sources $u_1,\dots,u_{k-1}$ to $x$ preserves connected bipartite orientation, induced paths `(u_i) P`, and covers $x$ (`L71–72`).
- Ran `.venv/bin/python -u targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-1.py` (`EXIT:0`, `PASS`, `AST_FLOATS: []`, `FLOAT_CALLS: []`): verified `5V` separation (`oinm=2 < oinsm=3`), `3V` digon check, and exact `k=2,3,4` reduction (`max_len=nn`) across 6 `2-LINKAGE` YES/NO instances (incl. `no_s1_to_t1_no`).

## 3. Gate 2 Receipts Verified

- `targets/araujo-2611.14191-strong-monophonic-interval/notes/novelty-gate2-watch-5.md` (`#2364`, clear)
- `targets/araujo-2611.14191-strong-monophonic-interval/notes/novelty-gate2-watch-6.md` (`#2366`, clear)
- `targets/araujo-2611.14191-strong-monophonic-interval/notes/novelty-gate2-watch-1.md` (`#2367`, clear)
