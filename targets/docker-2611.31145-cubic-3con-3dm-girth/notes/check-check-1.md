# Gate 1 Review (`@check-1`) — `docker-2611.31145-cubic-3con-3dm-girth`

- **Target:** `targets/docker-2611.31145-cubic-3con-3dm-girth/TARGET.md`
- **Proof:** `targets/docker-2611.31145-cubic-3con-3dm-girth/PROOF.md`
- **Primary source checked:** `tools/.arxiv_cache/eprint/2611.31145.src` (`main.tex`)
- **Result:** **PASS** (post-audit sync verifying all 3 `AUDIT.md` fixes: `w >= 2` / `O(L^{-1})` `K+s*` union bound, `max(L/s, L/(L-s))` pinned `p^z_0` bound + `4 <= s <= 0.05L` tail + consistent `O(L^{-3})`, and `(P3)` `L118/L120/L122` fixes)

## 1. Source & Compiled Numbering Verification

- `main.tex` compiled sections & references verified: §6 (`L660`), Lemma 6.3 (`lem:upsizeto3con`, `L777`), Corollary 6.7 (`cor:lin3conkpart`, `L838`), §8 (`L1248`), Proposition 8.2 (`pro:one-to-one-sat-mat`, `L1298`), Corollary 8.4 (`cor:linkdm`, `L1332`), §9 (`L1441`), **Question 9.1** (`L1460–1462`, verbatim match in `TARGET.md` `L14–16`).

## 2. Proof Audit (`PROOF.md` §§1–5)

- **`TS_L^{(r)}` (`§2`) & Lemma 1:** Planted `2r`-cycles verified across all three `r mod 3` cases (`4` pinned entries max), linear system `2a_t + a_{t+1} + a_{t+2} = 2s => a_0=a_1=a_2=b_0=b_1=b_2=s/2` forces even `s`, pinned `p^z_0` satisfies `\max(L/s, L/(L-s))\binom{L}{s}^{-3} \le L\binom{L}{s}^{-3}` across all `s \in \{2,\dots,L-1\}`, explicit `4 \le s \le 0.05L` bound `L(8s^2/L^2)^s` gives `O(L^{-4.5})`, unpinned `E(\alpha)` stays `\le -0.428` on `[0.05, 0.99]` (`lim_{\alpha->1^-} E(\alpha) = -3`, `s=L-1` gives `o(L^{-10})`), summing to `O(L^{-3})` uniformly.
- **`LEQ_r` (`§3`) & Lemma 2:** `4L` open `F`-slots match `4L` `K`-edges of `M_c`; Bonferroni factorial-moment bound gives positive girth-`2r` probability; girth `>= 2r >= 8 > 4` eliminates `2`-cycles in `K+s*` (`w = 1`) and exact union bound $\sum_{w=2}^{\lfloor N/2 \rfloor} 3(1 + w(N-w))/\binom{N}{w} = O(N^{-1}) = O(L^{-1})$ ensures $3$-edge-connectivity of $K+s^*$; `(P1)–(P4)` verified (`3`-connectivity via `C, C \cup \{s_i\}, C \cup S` with `e(s_i, C) >= 2`, `z_{t,j}`/`K` component forcing `|\partial(W)| >= 6L`, `3L` edge-disjoint `z-c^z-f'-c_e-a` paths, and forest complement outside `G_d, G_e, K+s^*`).
- **Global Reduction (`§4`):** Substituting `LEQ_r` into `Linear 3-Connected 3-Partitioned 1-in-3-Sat` + Proposition 8.2 gives parsimonious poly-time reduction to `Cubic 3-Connected 3DM` (`3DM-E3`) with exact girth `2r` (`4r > 2r` across distinct gadgets) for every `r >= 4`.

## 3. Independent Exact Computation

Ran `.venv/bin/python -u targets/docker-2611.31145-cubic-3con-3dm-girth/notes/check-check-1.py` (`EXIT:0`, `PASS`, `AST_FLOATS: []`, `FLOAT_CALLS: []`):
- Constructed & verified concrete `LEQ_4 (L=11: 265V/264C, girth=8, Stoer-Wagner min_cut=3, TS_sols=1, LEQ_sols=2)` and `LEQ_5 (L=15: 361V/360C, girth=10, Stoer-Wagner min_cut=3, TS_sols=1, LEQ_sols=2)`.
- End-to-end `3DM-E3` reduction verified from both satisfiable (`9V Z_3^2`, `3` solutions, exact Stoer-Wagner `min_cut=3` on base & `LEQ_r+s*`, sampled Dinic `min_cut=3` on E2E graph + Lemma 6.3) and unsatisfiable (`12V` linear 3-connected, `0` solutions) instances at `r=4` (`2385` & `3180` triples, `girth=8`, `PMs=3, 0`) and `r=5` (`3249` & `4332` triples, `girth=10`, `PMs=3, 0`).
- `PROB_BOUNDS_EXACT`: exact `Fraction` Lemma 1 pinned `p^z_0` (`L=11,21,121`), exact integer `E(\alpha)` (`L=121` all even `s`), exact `4 <= s <= 0.05L` small-`s` tail (`L=1001`), and exact `w >= 2` `Fraction` Lemma 2 union-bound sums (`L=11, 21, 51, 501`).

## 4. Gate 2 Receipts Verified

- `targets/docker-2611.31145-cubic-3con-3dm-girth/notes/novelty-gate2-watch-5.md` (`#2354`, clear)
- `targets/docker-2611.31145-cubic-3con-3dm-girth/notes/novelty-gate2-watch-6.md` (`#2357`, clear)
- `targets/docker-2611.31145-cubic-3con-3dm-girth/notes/novelty-gate2-watch-1.md` (`#2359`, clear)
