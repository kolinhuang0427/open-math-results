# Independent Zero-Float Check (`check-4`): `bodirsky-2510.09128-sp-csp-undecidable`

**Verdict: PASS** *(with 1 tiny non-blocking wording note on `PROOF.md` L97)*  
**Checked at:** `2026-12-13T06:55Z`  
**Script:** `targets/bodirsky-2510.09128-sp-csp-undecidable/notes/check-check-4.py` (written strictly from `PROOF.md`, `arXiv:2510.09128v2`, and `arXiv:1903.11932` BEFORE reading the finder's `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int` bitmask arithmetic).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/2510.09128/GSP_arxiv_update.tex` and `tools/.arxiv_cache/eprint/1903.11932/The_undecidability_of_joint_embedding_and_joint_homomorphism_for_hereditary_graph_classes.tex`:
- **Open Problem 2 (`GSP_arxiv_update.tex` L2309):** Character-for-character verbatim match with `TARGET.md` L21.
- **Definitions & Proposition 3 (`GSP_arxiv_update.tex` L586–680):** Exact match (twins = false twins, point-determining, blow-up, split blow-up, `prop:SP->CSP` for nonempty classes of finite graphs).
- **Braunfeld (2019) (`L390–488, L600–733`):** Confirmed `k = 12` unary predicates (`O^0, O^1, P'^0, P'^1, G^0, G^1, T^1, C_1..C_4, D`; Braunfeld's informal remark "13" on L598 overcounted the non-existent `T^0`), confirmed Lemma 4.4–4.9, and confirmed the genuine triangle-freedom edge case on L730 closed by constraint `(12)`.

## 2. Line-by-Line Proof Check (`PROOF.md`)
- **Lemma 1.2 (False-Twin Collapse, L14–29):** Airtight. `G_bar` is well-defined, point-determining, embeds as an induced subgraph of `G`, receives induced embeddings from every point-determining `H`, gives `G in Forb(F) <=> G_bar in Forb(F)`, and preserves `Forb(F)` under blow-ups (hence split blow-ups with `I = V, C = empty`).
- **Lemma 1.3 (Distinguishing-Vertex Lemma, L31–54):** Airtight. All 6 pair cases for `F_{v, S}` cover all pairs in `V(K) cup {x, w}` (`t in V(K) \ {u, v}` justified cleanly since `uv notin E(K)` and `K` is loopless). Both cases of `Lemma 1.3(2)` (`wx in E, wv notin E` and swapped `H' = (H \ {v}) cup {x}, x' = v, v' = x`) verified exact.
- **Section 2 & Patch `(12)` (L57–98):** Airtight.
  - Canonical models `A^*, B^*` satisfy `(12)` (triangle-free, only edges between `T^1` vertices join consecutive types `i` and `i + 1`).
  - Joint embedding `C` preserves `(12)` (no new `T^1`–`T^1` edges; any new triangle containing `(g, t)` forces third vertex `z` to be either `G^0` [old `G^0`–`G^0`, violates `(10)`] or `T^1` of the same type `theta_*(g)` [old `T^1`–`T^1`, violates `(12)`], and never dummy colour `12`).
  - Constraint `(11)` still holds in `C` because every edge of `W_{2i+5}` lies in a triangle and `(g, t, z)` cannot involve dummy colour `12`.
  - Exact hypothesis of Braunfeld Lemma 4.8 (L683) preserved because `(12)` restricts `K_3` to colours `{1..k-1}` and constraints `(2)–(10)` mention only colours `{1..k-1}`.
  - Lemma 2.1(1)–(4): all `12` wheels `W_{2i+5}`, all `78` free joins in `H_2`, and all `H^` are point-determining with `|V| >= 8`.
  - *(Tiny non-blocking wording note: `PROOF.md` L97 writes "every graph in `G_T^{forb}` is in `C_k^*`"; technically the coloured copies of `{G_i}` from constraint `(11)` lie in `C_k \ C_k^*`, where `Lemma 2.1(2)` still applies verbatim to every finite single-colour-per-vertex graph `H in C_k` and `|H^| >= 8`. Also `PROOF.md` L6 cites `1903.11932v2` vs `v4` in `TARGET.md` L2.)*
- **Theorem 3.1 (L103–119):** Airtight in both directions (`<=` via blow-up `C_tilde` of joint embedding of `A_bar, B_bar`; `=>` via quotient `C_bar` + Lemma 1.2(2) + Braunfeld Lemmas 4.8 & 4.5–4.6 + Lemma 4.9). Finiteness and computability of `F_T^{pd+}` from `T` verified.
- **Theorem 3.2 (L121–127):** Airtight (`K_1 in Forb(F_T^{pd+})` gives nonemptiness, `Forb` gives hereditary, Lemma 1.2(4) gives split blow-ups, `prop:SP->CSP` reduces `SP(Forb(F_T^{pd+}))` being a CSP directly to JEP).

## 3. Verification Runs
1. **Independent zero-float script:** `.venv/bin/python -B -W error -u targets/bodirsky-2510.09128-sp-csp-undecidable/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED`:
   - All `12` wheels `W_7..W_29`: PD, 2-connected, triangle-covered, unique hub, antichain.
   - All `78` free joins in `H_2`: PD, `|V| >= 15`.
   - Exhaustive `W_7` (`246` PD + `8` twin in `H_1`, **all `1,024`** `F_{v, S} in E(W_7)` PD and containing `H_1`) and `W_9` (`1,012` PD + `10` twin in `H_1`, **all `5,120`** `F_{v, S} in E(W_9)` PD and containing `H_1`).
   - Both orientation branches of Lemma 1.3(2) on hub and rim of `W_7`.
   - Exhaustive False-Twin Collapse Lemma 1.2 on all `1,024` 5-vertex graphs (forbidden `P_4, C_5`).
   - Lemma 2.1(2) on `K_1`, `K_2`, `K_3` (with dummy colour `12`), and coloured `W_7`.
   - Constraint `(12)` triangle-closure check across all `12` colours.
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/bodirsky-2510.09128-sp-csp-undecidable/verify.py` → exit `0`, `ALL CHECKS PASSED`.
