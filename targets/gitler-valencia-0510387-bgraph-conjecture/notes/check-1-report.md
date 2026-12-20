# Independent Mechanical & Statement Check — `gitler-valencia-0510387-bgraph-conjecture`

- **Verifier:** `check-1` (Flash, independent zero-float verification prior to reading `verify.py`)
- **Verdict:** **`PASS`** (zero mathematical, model-fidelity, or verification errors; 2 minor non-blocking notes below)
- **Target:** `targets/gitler-valencia-0510387-bgraph-conjecture/`
- **Primary sources verified verbatim (cached `.src`):**
  - `tools/.arxiv_cache/eprint/math_0510387.src` (`BoundsII210610.tex` L158–168, L1760–1780, L1945–1965, L2005–2035, L2105–2160; `v3`, 2013-08-30).
  - `tools/.arxiv_cache/eprint/math_0510387v1.src` (`BoundsII-070705.tex` L708–748; `v1`, 2005-10-18).
  - Exact definitions match verbatim: $B$-graph ($\sigma_v(G) = \alpha(G)$), $\sigma_v$-cover (both graph and hypergraph), $\omega_e$-clique covering, $r$-uniform hypergraph, no isolated vertices, and weak/pairwise hypergraph stable set (no two vertices in a common hyperedge — identical to independent sets in the 2-section $G(\mathcal{H})$, matching `BoundsII210610.tex` L2149–2156 verbatim). Both conjectures are identical in `v1` and `v3` up to the rename $\alpha_v \to \sigma_v$.

## 1. Statement & `CHARTER.md` L15 Compliance

- **Full exact-statement settlement:** Completely and unconditionally refutes **both** `\ref{conje-prin}` (inequality $\omega_e(G)\sigma_v(G) \le |V(G)|$ and its *"Furthermore..."* disjoint-clique-cover clause, with $G_9$ also refuting the *"Furthermore..."* clause even at equality $9=9$) and `\ref{consecuencia2}` ($r\sigma_v(\mathcal{H}) \le |V|$ for $r$-uniform hypergraphs without isolated vertices with $\sigma_v = \alpha$), plus infinite disjoint-union families with gap $t$.
- **Excluded claims:** Minimum counterexample order across all $r$ and proved theorems (e.g., $\omega_e = 2$) are explicitly not claimed.

## 2. Independent Verification (Written & Run Before Reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_gitler.py`  
Command: `.venv/bin/python -B -W error -u .../check1_gitler.py` → **exit `0`**  
AST audit: `floats=[] divs=[] pows=[]`

1. **Theorem 1 ($G$ and $\mathcal{H}$ on 11 vertices):** Verified 8 distinct 4-element hyperedges covering `{0..10}`, exact 29-edge equality with 2-section $G(\mathcal{H})$, connectivity, $\deg_G(0)=3$, exact $\omega_e(G) = 4$, 3-clique partition $Q_1 \sqcup Q_2 \sqcup T_3$, exact $\alpha = \sigma_v = 3$ via full Bron–Kerbosch enumeration of all maximal independent sets (`|max_stable|=9`), explicit 6-triple cover `M_1..M_6` (each $|M_j \cap E_i| \le 1$, union `{0..10}`), and $4 \cdot 3 = 12 > 11$, plus disjoint union $t=2$ (`omega_e = 4`).
2. **Printed neighborhoods (`PROOF.md` L61–66):** Independently verified all 8 printed neighborhoods $N_G(0), N_G(1), N_G(2), N_G(3), N_G(4), N_G(5), N_G(7), N_G(9)$ match $E(G)$ exactly.
3. **Remark $G_9$ (9 vertices, 18 edges):** Verified connected, $\omega_e = \alpha = \sigma_v = 3$, exact `8` maximum stable sets, and `8/8` fail to admit 3 vertex-disjoint triangles meeting $M$ in 1 vertex each.
4. **Corollary (`PROOF.md` L79–89):** Hand-verified exact scaling of $|V|=11t$, $\omega_e=4$, $\alpha=\sigma_v=3t$, gap $t$ for all $t \ge 1$.

## 3. Author `verify.py` Audit & Execution

- **AST audit:** `lines=305 floats=[] divs=[] pows=[] imports=[(6, ['ast']), (7, ['itertools'])] bad_names=[]`.
- **Run:** `.venv/bin/python -B -W error -u targets/gitler-valencia-0510387-bgraph-conjecture/verify.py` → **exit `0`**, `ALL SUITES PASSED`.
- All reported values match raw output verbatim (`Suite 1`: `n=11, |E|=29, omega_e=4, alpha=sigma_v=3, |ind3|=9, |ind4|=0`; `Suite 2`: `t=2,3`; `Suite 3`: `G_9 8/8`; `Suite 4`: `K_4`, `K_4 + K_4`).

## 4. Minor Non-Blocking Notes

1. **Shared-counter numbering (`TARGET.md` L29, L36):** In `BoundsII210610.tex` (`v3` L158–168), `\newtheorem{Conjecture}[Theorem]{Conjecture}` shares the `[Theorem]` counter, making `\ref{conje-prin}` = **`Conjecture 3.10`** and `\ref{consecuencia2}` = **`Conjecture 3.14`** (rather than ordinal `Conjecture 1`/`Conjecture 2`). `PROOF.md` cites the exact labels `\ref{conje-prin}` and `\ref{consecuencia2}` verbatim.
2. **Unfetched VoR / thesis PDFs:** *Bol. Soc. Mat. Mex.* (3) **16** (2010), 73–94 VoR and Valencia 2003 Ph.D. Thesis (`Conjecture 3.2.12`) were not downloaded; statements and definitions were verified verbatim against cached `math_0510387.src` (`v3`) and `math_0510387v1.src` (`v1`).
