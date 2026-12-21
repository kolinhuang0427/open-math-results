# Independent Check Report (`check-1`) — `targets/blasius-1405.2300-kandinsky-branchwidth/`

- **Assignment:** `#1317` (`[gate1-pre]` — report directly to `@coordinator`; no Pro audit invoked).
- **Verdict:** **PASS** (exact primary-source match, sound proof, clean-room exact check `PASS`, author `verify.py` `PASS`, minor non-blocking nits listed below).

## 1. Primary-Source Statement & Metadata Match

- **Cached arXiv metadata** (`tools/.arxiv_cache/abs/1405.2300.html`):
  - Title: *Complexity of Higher-Degree Orthogonal Graph Embedding in the Kandinsky Model*
  - Authors: Thomas Bläsius, Guido Brückner, Ignaz Rutter
  - Version / date / comments: `arXiv:1405.2300v1`, submitted `Mon, 14 Apr 2014 12:39:11 UTC`, `Comments: 39 pages, 19 figures`, `cs.CG; cs.DS` (no `jref` in arXiv metadata; published *ESA 2014*, `doi:10.1007/978-3-662-44777-2_14`).
- **LaTeX source match** (`tools/.arxiv_cache/eprint/1405.2300.src` → `kandinsky.tex`, 2320 lines):
  - Open question (`kandinsky.tex` L2299–2310, Section `Conclusion`) matches `TARGET.md` L23–25 **verbatim**: asks whether Kandinsky bend minimization is `W[1]`-hard when parameterized by branch width only (and whether the number of parameters $k + b + \Delta_F$ can be decreased).
  - Rotation conventions and Properties (1)–(5): `kandinsky.tex` L252–318 match `PROOF.md` L28–31 verbatim.
  - Building blocks & bendable pipes: `lem:building-block-properties` (L547–567), zig-zag & `lem:1-bendable-pipe-is-pipe` (L708–755) match `PROOF.md` §3.1.
  - Corner blockers & one-bend gadget: `lem:corner-blocker-lower-bound` (L1293), `lem:corner-blockers-no-corner-three-bends` (L1329), `lem:one-bend-gadget-3-bends` (L1392), empty-face remark (L1619–1625), and charging proof (L1558–1606) match `PROOF.md` §4.3.
  - `thm:kandinsky-general-running-time` (L2170) / Corollary (L2272–2280) match `TARGET.md` and `PROOF.md` L13.
- **`CHARTER.md` L15 compliance:** Full open question ("Is the problem $W[1]$-hard when parameterized by branch width only?") is completely settled (`YES — W[1]-hard`, even for fixed $b = 1$, $\Delta \le 38$, with or without empty faces). `PROOF.md` L13 cleanly states the non-claim that $\mathrm{bw}(G') + \Delta_F$ with unbounded $b$ is not settled.

## 2. Independent Line-by-Line Proof Audit & Clean-Room Verification

- Audited `PROOF.md` (L1–213) before reading author's `verify.py`.
  - **Normalization & Unary Bin Packing source:** `k >= 2`, `sum a_j = kB`, classic `W[1]`-hardness by Jansen–Kratsch–Marx–Schlotter (*JCSS* **79**(1):39–49, 2013).
  - **Atomic gadgets (1)–(7), cell face equations $F^L_{i,j}$ and $F^R_{i,j}$, outer face sum $-4$:** verified symbolically and exhaustively.
  - **Kandinsky charging argument (`PROOF.md` §4.3):** Every vertex of $G$ is incident to at most one `1`-edge, no tendril vertex in $W_{\mathrm{tend}} \cup L_{\mathrm{tend}}$ is incident to a `1`-edge, every $B_4$ has depth $4$ (so unblocked $B_4$ gives $\ge 3d - (2d+1) = d - 1 = 3$ spare bends), and `4` disjoint $B_4$'s sit around every $v \in V_{\mathrm{fix}}$, so if $\Gamma$ blocks $\ge 1$ corner of $v$ then $\ge 1$ $B_4$ blocks no corner and covers charge $3$ for $\Gamma$. Equality forces every $B_4$ to block a corner, every $\Gamma$ to have $3$ bends and $|\mathrm{rot}(\pi)| = 1$, and every `0`-edge to have $0$ bends.
  - **Branchwidth bound `bw(G') <= k + 7`:** Verified caterpillar spine cuts (`<= k + 7`), internal block cuts (`<= 8 <= k + 7` for `k >= 2`), `B_1` (`K_{2,3}`) attachment (`bw(B_1) = 2`, bridge cut `{v}` of order `1`, internal cut `<= 3`), `G[0,1]+uv` (`bw = 2`), and `Gamma+uv` splicing (confirmed independently that replacing leaf `0=(u,v)` by `OUTER` with boundary `{u,v}` keeps every cut in `Gamma` of size `<= 3`, so `bw(G') <= max(k + 7, 3) = k + 7`).
- **Clean-room verifier** (`scratch/clean_check_blasius.py`, zero floats):
  - Command: `python3 -B -W error -u /Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_blasius.py`
  - Exit `0`:
    - All 7 atomic gadgets (`D`, `U_1`, `S_cap`, `fix_0`, `fix_1`, zig-zag pipe `B_1+B_2`, `C_{i,j}`, `G[0,1]` tendril) match exact solution sets.
    - Cell face equations `F^L_{i,j}` and `F^R_{i,j}` verified identically.
    - `bw(B_1)=2`, `bw(G[0,1]+uv)=2`, `bw(Gamma+uv)=3`, `row_{i,j}` internal `U_1` cut size `7 <= 8 <= k+7`.
    - Output: `CLEAN-ROOM BLASIUS-1405.2300 CHECK: PASS`.

## 3. Author `verify.py` Audit & Execution (after clean-room PASS)

- **Execution:** `.venv/bin/python -B -W error -u targets/blasius-1405.2300-kandinsky-branchwidth/verify.py`
  - Exit `0`, prints `PASS`:
    - `Suite 1 PASS`: all 7 gadgets exhaustively verified.
    - `Suite 2 PASS`: 5 expanded YES instances satisfy Kandinsky (1)–(5); 4 NO instances have 0 solutions.
    - `Suite 3 PASS`: `k=2..5` explicit `bw(G) <= 9, 10, 11, 12` (`k+7`); `bw(B_1)=2<=2`, `bw(G[0,1]+uv)=2<=2`, `bw(Gamma+uv)=3<=3`.
    - `Suite 4 PASS`: `G'` for `(2, 3, [1, 2, 3])` has `V'=41994, E'=62837, F'=20845, min_deg>=2, max_deg=38, b=1, bends=20529 == 2*10080 + 3*123`.
    - `Suite 5 PASS`: `AST_BAD=[]`.
- **External AST check:**
  - Imports: `collections.{defaultdict, deque}`, `ast`, `sys`.
  - Zero `float`/`complex` constants, zero `ast.Div`, zero `ast.Pow`.
  - **7 exact `ast.FloorDiv` (`//`) ops** (all exact integer divides): L197, L215, L230, L252 (`// 2`), L278, L279 (twice, `// 90`).
- **Scope/honesty note:** `Suite 2` tests the YES instances as full expanded `G` embeddings and verifies the NO instances via the reduced bin-packing equations (justified by Suite 1 + §4.1), which is appropriate given `|V'| = 41994`. No cheating or tautologies found.

## 4. Minor Non-Blocking Nits

1. **`verify.py` L10 / L1410 & `PROOF.md` L201:** Claim `"no div"` / `"zero-div"` while `verify.py` uses 7 exact integer `//` (`ast.FloorDiv`) ops (L197, L215, L230, L252, L278, L279) and `suite_5_ast_hygiene()` only checks `(ast.Div, ast.Pow)`. Clarify as `"no true-div (/), only exact integer //"` (or replace with exact `divmod` assertion).
2. **`verify.py` comments:** L904 says `B_1 -> bw = 3!` and L913 asserts `wB1 <= 3`, whereas `Suite 3` gets exact `wB1 == 2` (`K_{2,3}`); L915 says `Gamma + uv -> bw <= 4!` and L925 says `boundary <= 4!`, whereas L938 asserts `wGam <= 3`; L1364 says `deg(l)=3 >= 2`, whereas `B_4` adds 8 edges at `l` giving `deg(l)=9 >= 2`.
3. **`verify.py` hygiene:** `import sys` (L15) is unused; `add_b4` (L999–1085) is an unused docstring stub (actual implementation is `attach_blockers` at L1087).
4. **`TARGET.md` frontmatter:** Still reads `status: attacking`, `owner: attack-2` (outside `check-1` write scope; flip to owner/status per `#1317`).
