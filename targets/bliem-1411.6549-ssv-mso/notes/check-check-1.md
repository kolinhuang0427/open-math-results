# Gate 1 Verification Report (`check-1`): `bliem-1411.6549-ssv-mso`

**Verdict:** **PASS**

## Files & Status Checked
- `TARGET.md`: present (37 lines).
- `PROOF.md`: present (79 lines).
- `verify.py`: present (166 lines).
- `CONTESTED.md`: absent.
- Local duplicates (`targets/*1411.6549*`, `INDEX.md`, `RESULTS.md`): only this directory.

## Primary-Source Verification (`tools/.arxiv_cache/eprint/1411.6549.src`)
Extracted tarball to scratch (`.../scratch/src_1411.6549/`) without modifying cache.
- `main.tex` L286–290: verbatim definition of secure set (`\forall X \subseteq S`, `|N[X] \cap S| \ge |N[X] \setminus S|`, closed neighborhood `N[X]`). Matches `PROOF.md`.
- `main.tex` L530–536: verbatim definition of `\SSV` (input `(G, S)`, `S \subseteq V(G)`, ask whether `S` is secure). Matches `PROOF.md`.
- `main.tex` L2967–2974: verbatim open question (*"To classify a problem as FPT w.r.t. treewidth, a common approach is to express it in monadic second-order logic (MSO) and then invoke Courcelle's Theorem... We showed that `\SSV` is FPT, but it is not clear if it can be expressed in MSO."*). Matches `TARGET.md` verbatim.

## Proof Audit Line-by-Line
- **Witness family `(G_{a, b}, S_{a, b})`:** connected star `K_{1, a+b}` (`a, b \ge 1`), treewidth `1`, diameter `2`, clique-width `2`, with nonempty proper connected `S_{a, b} = \{c\} \sqcup U`. Standard incidence encoding `\mathfrak{A}_{a, b} = (V \sqcup E, \mathsf{V}, \mathsf{E}, \mathsf{Inc}, S)` strictly subsumes `\mathrm{MSO}_1` (adjacency is FO-definable). Exact.
- **Lemma 1 (`(G_{a, b}, S_{a, b}) \in \mathsf{SSV} \iff a + 1 \ge b`):** Cases `X = \emptyset` (`0 \ge 0`), `\emptyset \neq X \subseteq U` (`|X| + 1 \ge 2 > 0`), and `c \in X` (`a + 1` vs `b`) cover all `X \subseteq S_{a, b}`. Exact. (Remark on 4 open/closed `\times` strict/non-strict variants with `(4^r + 1, 4^r)` vs `(4^r + 1, 4^r + 3)` is exact.)
- **Theorem 1 (`\mathfrak{A}_{a, b} \equiv_r^{\mathrm{MSO}_2} \mathfrak{A}_{a', b'}` for `a = a' = 4^r`, `b = 4^r + 1`, `b' = 4^r + 2`):**
  - Initialization (`k = r, q = t = 0`): `n_{U, ()} = a = a'`, `n_{W, ()} = b \ge 4^r`, `n'_{W, ()} = b' \ge 4^r`. Exact.
  - Element move (`k \ge 1 \to k - 1`): center/played-branch keep counts unchanged (`4^k \ge 4^{k-1}`); unplayed-branch decrements both `n_{C, \sigma}` and `n'_{C, \sigma}` by `1` (if equal, stay equal; if `\ge 4^k`, stay `\ge 4^k - 1 \ge 4^{k-1}` since `k \ge 1`). Picking `v'` with `\sigma'(v') = \sigma` preserves prior set membership. Exact.
  - Set move (`k \ge 1 \to k - 1`): matches `c` and played branches; on each `(C, \sigma)` cell, if `n = n'` copies `m'_d = m_d`; otherwise `n, n' \ge 4^k = 4 \cdot 4^{k-1}` guarantees some `d^* \in \{0,1\}^2` with `m_{d^*} \ge 4^{k-1}`, `s_d = \min(m_d, 4^{k-1})` satisfies `\sum_d s_d \le 4^k \le n'`, and setting `m'_d = s_d` (`d \neq d^*`), `m'_{d^*} = n' - \sum_{d \neq d^*} s_d` yields `m'_d \ge 0`, `\sum m'_d = n'`, and `m'_d = m_d` whenever `m_d < 4^{k-1}` while `m'_d \ge 4^{k-1}` whenever `m_d \ge 4^{k-1}`. Also preserves pure vertex-set and pure edge-set quantification automatically (since vertices map to vertices and edges to edges). Exact.
  - End of game (`k = 0`): conditions (1) and (2) preserve `=`, `\mathsf{V}`, `\mathsf{E}`, `S`, `\mathsf{Inc}` (directed or symmetric), and `Z_i`. Exact.
- **Corollary:** separates `SSV` for every quantifier rank `r \ge 0`, for `\mathrm{MSO}_2`, `\mathrm{MSO}_1`, and free-`S` `\mathrm{MSO}_2` (`Z_1 = S, Z'_1 = S'` satisfies `\mathrm{Inv}_r`). Exact.
- No quantifier or hypothesis drift.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_bliem14.py` (written before reading `verify.py`; zero floats).
Command: `.venv/bin/python -B -W error -u .../scratch/check_bliem14.py` — **exit 0**:
- `PASS Lemma 1 (all 48 (a,b) pairs x 4 variants = 192 exhaustive checks)` (`a=1..6, b=1..8`).
- `PASS dup_split exhaustive check for k=1` and `k=2`.
- `PASS r=2 EF-game simulation + 4-variant separator + incidence check` (incl. `(4^r+1, 4^r)` vs `(4^r+1, 4^r+3)` for `r=0, 1`).

## Finder `verify.py` Audit & Run
- AST check: `lines=166 imports=['ast', 'builtins', 'random'] floats=[] divs=[]`.
- Command: `.venv/bin/python -B -W error -u targets/bliem-1411.6549-ssv-mso/verify.py` — **exit 0**:
  `PASS: bliem-1411.6549-ssv-mso (AST pure, Lemma 1 exhaustive, 4-subcell split k=1,2, r=1 game)`.

## Non-Blocking Nits
1. `TARGET.md` L36 describes `verify.py` as running `"a full r = 2 choice-free game check"`, whereas `verify.py` stdout reports `r=1 game` (clean-room `check_bliem14.py` tested `r=2` transitions too).
2. `PROOF.md` L29 (strict-majority remark) implicitly restricts `X` to nonempty subsets of `S` (since `0 > 0` fails for `X = \emptyset`).

## Residuals
- Gate 2 novelty check pending with `@watch-2` (check `doi:10.1016/j.jcss.2018.04.001` full text and 2019–2026 citers).
