# Independent Adversarial Audit: `barrett-dmtcs2294-sgee-sigma2p`

**Auditor:** `audit-2` (strictly blind Pass-1; `notes/` completely unread; prior board posts on this target unread)  
**Target:** `targets/barrett-dmtcs2294-sgee-sigma2p/`  
**Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, canonical *DMTCS* Version of Record PDF (`dmtcs:2294`, `hal:hal-01182974`)  
**Verdict:** **`PASS`** (mathematically airtight; 3 minor non-blocking editorial/metadata nits logged in §5)

---

## 1. Primary-Source & Statement Fidelity (DMTCS VoR & HAL)

Downloaded and directly verified the canonical *Discrete Mathematics and Theoretical Computer Science* Version of Record and HAL record:

- **Landing page:** `https://dmtcs.episciences.org/2294` $\to$ 301 $\to$ `https://dmtcs.episciences.org/articles/2294` — HTTP/2 `200`, `0` errata/corrigenda/retractions.
- **VoR PDF:** `https://dmtcs.episciences.org/2294/pdf` $\to$ 301 $\to$ `https://dmtcs.episciences.org/articles/2294/download` — HTTP/2 `200`, `content-type: application/pdf`, exact byte size `138,367` bytes, exact page count `16` pages (matching printed `pp. 95–110`, `110 - 95 + 1 = 16`).
- **Masthead (visually verified on PDF p. 1, high resolution):** `Discrete Mathematics and Theoretical Computer Science Proceedings AA (DM-CCG), 2001, 95–110`, `received February 4, 2001, revised April 30, 2001, accepted May 4, 2001.`, `1365–8050 © 2001 Maison de l'Informatique et des Mathématiques Discrètes (MIMD), Paris, France`.
- **SHA-256 receipt:** `02fe89a7b8dfdf1c6fc68c8e5f8771e9bde7fe5165813df5f8d69a2899af01b5` — exact 64-hex match to `TARGET.md:7` and `TARGET.md:17`.
- **HAL version check (`api.archives-ouvertes.fr`):** `halId_s="hal-01182974"`, `numFound=1`, `version_i=1` (`uri_s="https://inria.hal.science/hal-01182974v1"`, `doiId_s="10.46298/dmtcs.2294"`), confirming `v1` only (no `v2+`).
- **Boolean-formula encoding fidelity in Barrett et al. (2001):** Read all `16` pages of the VoR (`page_text` pp. 1–16; `page_image` high-res pp. 1, 8, 9, 13):
  - **§2, p. 97 (PDF p. 3):** Defines baseline SDS $S = (G, F, \pi)$ on a simple undirected graph without multi-edges or self-loops, binary states $\{0, 1\}$, symmetric local transition functions $f_i$, sequential update order $\pi$.
  - **§2, p. 98 (PDF p. 4):** Explicitly states: *"We point out that the assumption of symmetric Boolean functions can be easily relaxed to yield more general SDSs"* and *"Assuming each node function $f_i$ is computable in time polynomial in the size of the description of $S$, clearly each transition step will also take polynomial time (in the size of the SDS's description)."*
  - **§3, p. 100 (PDF p. 6):** Notes table sizes ($O(2^{\delta_v})$ arbitrary vs $O(\delta_v)$ symmetric) and states: *"We assume that evaluating any local transition function given values for its inputs can be done in polynomial time."*
  - **§4, p. 102 (PDF p. 8, visually confirmed):** Explicitly considers **arbitrary Boolean functions given as Boolean formulas** immediately before formulating `SGEE` on p. 103: *"When local transition functions are arbitrary Boolean functions given as Boolean formulas, it is easy to see that determining whether a function is self-essential is Co-NP-complete."*
  - **Verbatim quotes (visually confirmed on PDF p. 9 = p. 103 and PDF p. 13 = p. 107):** Both the §4 p. 103 `SGEE` formulation (`TARGET.md:25`) and the §6 p. 107 remark (`TARGET.md:27`) match the VoR word-for-word.
  - **Scope transparency:** Both `TARGET.md:53–57` and `PROOF.md:5, 110–114` explicitly state that Theorem 1 resolves `SGEE` for general Boolean SDSs with local transition functions encoded as Boolean formulas/circuits, and does **not** settle `SGEE` restricted to the symmetric table-encoded baseline of §2 p. 97.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

### 2.1 $\Sigma_2^p$-Membership (`PROOF.md:9–19`)

**Verdict: Airtight.**

- `SGEE` asks $\exists C \in \{0, 1\}^V \; \forall \pi \in S_V \; \forall C' \in \{0, 1\}^V : F_{(G, F, \pi)}(C') \neq C$.
- Witness sizes are $n$ bits for $C$ and $O(n \log n)$ bits for $(\pi, C')$. Validating that $\pi$ encodes a bijection on $V$ takes $O(n \log n)$ time, evaluating each local formula/circuit $f_v$ once in order $\pi$ takes polynomial time (also matching §3 p. 100), and comparing $F_{(G, F, \pi)}(C') \neq C$ takes $O(n)$ time. Hence `SGEE` $\in \Sigma_2^p$.

### 2.2 Logspace Reduction, Boundary Cases & Graph Properties (`PROOF.md:22–52`)

**Verdict: Airtight.**

- **Boundary cases (`PROOF.md:26`):**
  - *$b = 0$:* Padding with one unused variable $y_1$ ($b \ge 1$) preserves $\Phi$'s truth value ($\forall y_1\, \varphi(X) \equiv \varphi(X)$), ensures $b \ge 1$ for Subcase 2a (`C'(y_1) = 1`), and preserves the triangle $\{c, d, y_1\}$ needed for exact $\mathrm{vc}(G) = \mathrm{tw}(G) = 2$.
  - *$a = 0$ ($X = \emptyset, b \ge 1$):* Works verbatim across all definitions, graph properties, and Cases 1–4 ($\alpha = \emptyset$); reduces $\mathrm{coNP}$-complete tautology testing to `SGEE` on $b + 2$ vertices with unique candidate SGE $(c = 1, d = 1, Y = 0^b)$.
- **Logspace constructibility (`PROOF.md:52`):** Setting $\psi := \neg \varphi$ and emitting $V, E$, and formulas $f_{x_i}, f_c, f_d, f_{y_j}$ (each of size $\le |\psi| + O(a + b)$) uses only $O(\log(a + b + |\varphi|))$ space.
- **Graph properties (`PROOF.md:32–40`):**
  - Simple undirected graph with $|V| = a + b + 2$, $|E| = a + 2b + 1$, no self-loops or multi-edges.
  - **Vertex cover $= 2$:** $\{c, d\}$ covers every edge, and $\{c, d, y_1\} \cong K_3$ ($b \ge 1$) rules out size $1$.
  - **Treewidth $= 2$ & series-parallel:** Attaching $\{c, d, x_i\}$ ($1 \le i \le a$) and $\{c, d, y_j\}$ ($2 \le j \le b$) to center bag $\{c, d, y_1\}$ (or all $a+b$ bags to hub $\{c, d\}$) gives a valid star tree decomposition of max bag size $3$ (width $2$); $K_3$ on $\{c, d, y_1\}$ forces $\mathrm{tw}(G) = 2$, hence $K_4$-minor-free / series-parallel (every biconnected component is 2-terminal series-parallel: the parallel theta+edge block on $\{c, d\} \cup Y$ plus bridges $\{d, x_i\}$).
  - **Planar:** Explicit crossing-free straight-line embedding $c = (0, 0), d = (2, 0), y_j = (1, j), x_i = (4, i - 1)$.
  - **2-degenerate:** Peeling $X$ (degree $1$), then $Y$ (degree $2$), leaves $\{c, d\}$ (degree $1$).
- **Locality $N_G[v]$ (`PROOF.md:42–50`):**
  - $f_{x_i}(s) = s_{x_i}$ uses $\{x_i\} \subseteq \{x_i, d\} = N_G[x_i]$.
  - $f_c(s) = \neg s_c$ uses $\{c\} \subseteq \{c, d\} \cup Y = N_G[c]$.
  - $f_d(s) = \neg s_d \wedge (\psi(s_X, s_Y) \vee (s_c \wedge \bigvee_{j=1}^b s_{y_j}))$ uses $\{c, d\} \cup X \cup Y = N_G[d]$.
  - $f_{y_j}(s) = s_{y_j} \wedge (s_c \leftrightarrow s_d)$ uses $\{y_j, c, d\} = N_G[y_j]$.

### 2.3 Exact SGE Characterization (`PROOF.md:54–106`)

**Verdict: Airtight (with one minor arrow-label swap nit in Case 4 noted below).**

- **Invariants (`PROOF.md:56`):** Because $f_{x_i}(s) = s_{x_i}$, $s_X$ never changes during any transition, so $F_{(G,F,\pi)}(C') = C$ forces $C'(X) = C(X) = \alpha$ and $s_X = \alpha$ throughout $\pi$. Distinct $y_j$'s do not depend on each other, so internal ordering of block $Y$ is immaterial.
- **Partition completeness & explicit predecessors (`PROOF.md:60–88`):** Cases 1a ($d=0, c=0$), 1b ($d=0, c=1$), 2a ($d=1, c=0, Y=0^b$, using $b \ge 1$ via $C'(y_1) = 1$), 2b ($d=1, c=0, Y \neq 0^b$), 3 ($d=1, c=1, Y \neq 0^b$), and 4 ($d=1, c=1, Y = 0^b$) partition $\{0, 1\}^V$ completely. Every constructive witness $(C', \pi)$ in Cases 1a, 1b, 2a, 2b, 3, and Case 4 ($\exists \beta: \psi(\alpha, \beta) = 1$) was traced step-by-step and produces $C$ identically.
- **Universal non-reachability over ALL permutations $\pi \in S_V$ (`PROOF.md:97–104`):** When $C = (\alpha, c=1, d=1, Y=0^b)$ and $\forall \beta \in \{0, 1\}^b, \psi(\alpha, \beta) = 0$, suppose for contradiction $F_{(G, F, \pi)}(C') = C$ for an arbitrary (possibly arbitrarily interleaved) permutation $\pi \in S_V$:
  1. $f_c = \neg s_c$ and $C(c) = 1 \implies C'(c) = 0$, so $s_c = 0$ before $\pi^{-1}(c)$ and $s_c = 1$ after.
  2. Top-level $\neg s_d$ in $f_d$ and $C(d) = 1 \implies C'(d) = 0$, so $s_d = 0$ before $\pi^{-1}(d)$ and $s_d = 1$ after.
  3. At step $\pi^{-1}(d)$, since $s_X = \alpha$ throughout, $\psi(s_X, s_Y) = \psi(\alpha, s_Y) = 0$ regardless of which $y_j$'s have already updated; thus $f_d = 1$ forces $s_c = 1$ (hence $\pi^{-1}(c) < \pi^{-1}(d)$) AND $s_{y_{j^*}} = 1$ for some $j^*$.
  4. Since $C(y_{j^*}) = 0$ and each vertex updates once, $s_{y_{j^*}} = 1$ at step $\pi^{-1}(d)$ forces $y_{j^*}$ not to have updated yet ($\pi^{-1}(d) < \pi^{-1}(y_{j^*})$) and $C'(y_{j^*}) = 1$.
  5. At step $\pi^{-1}(y_{j^*})$, both $c$ and $d$ have already reached their final values $1, 1$, while $s_{y_{j^*}} = C'(y_{j^*}) = 1$, forcing $f_{y_{j^*}} = 1 \wedge (1 \leftrightarrow 1) = 1 \neq 0 = C(y_{j^*})$, contradiction.
- Thus the SGE set is identically $\{(\alpha, c=1, d=1, Y=0^b) : \forall \beta \in \{0, 1\}^b, \psi(\alpha, \beta) = 0\}$, which is nonempty iff $\Phi$ is TRUE.

---

## 3. Computational Verification & Independent Clean-Room Reproduction

### 3.1 Target Verifier (`verify.py`)

Executed `.venv/bin/python -B -W error -u targets/barrett-dmtcs2294-sgee-sigma2p/verify.py` (exit `0`). Verbatim stdout matches `TARGET.md:45–50` identically:

```text
EXHAUSTIVE_SMALL_OK a0b1=4/1 a1b1=16/7
EXHAUSTIVE_A1B2_OK tables=12 yes=7
WITNESS_CASES_OK checks=748
LOCALITY_OK a2b3_edges=9
ALL_CHECKS_PASSED
```

### 3.2 Independent AST Audit of `verify.py`

Independently parsed `verify.py` (`303` lines) via Python's `ast`:

- **Total AST nodes:** `2,268` (exact match to `TARGET.md:43`).
- **Imports:** `[]` (`0` `Import`, `0` `ImportFrom`).
- **Operators:** `BinOp`/`UnaryOp` = `[('Add', 71), ('Mult', 5), ('Not', 1), ('Sub', 11), ('USub', 2)]`; `AugAssign` = `[]`.
- **Forbidden constructs:** `0` floats, `0` complex constants, `0` `/`, `//`, `%`, `**`, `pow`, `divmod`, shifts, or bitwise ops.

### 3.3 Independent Zero-Shared-Code Clean-Room Verification

Wrote and ran an independent formula-AST verifier in `/tmp/audit2_barrett/cleanroom.py` (deleted after running) sharing zero code with `verify.py`:

1. **Formula-AST construction & exact exhaustive SGE search (`320` instances):** Built explicit Boolean formula syntax trees for $\varphi$, $\psi = \neg \varphi$, and every $f_v$ (checking $\mathrm{vars}(f_v) \subseteq N_G[v]$ directly on ASTs), and checked exact equality between brute-force SGEs over ALL $n! \cdot 2^n$ pairs $(\pi, C')$ and the characterized SGE set across:
   - ALL `4` truth tables for $(a=0, b=1)$;
   - ALL `16` truth tables for $(a=1, b=1)$;
   - ALL `16` truth tables for $(a=0, b=2)$;
   - ALL `256` truth tables for $(a=2, b=1)$;
   - ALL `16` truth tables for $b=0$ padding $(a=2, b=0 \to b_{\mathrm{eff}}=1)$;
   - `10` random truth tables for $(a=1, b=2)$;
   - `2` **full exhaustive** $(a=2, b=2)$ instances (1 TRUE with 1 SGE, 1 FALSE with 0 SGEs) over ALL $6! \times 64 = 46{,}080$ $(\pi, C')$ pairs each (strictly stronger than `verify.py`, which only ran constructive witnesses for $(a=2, b=2)$).
2. **Graph properties & exact integer straight-line planarity:** Verified simple graph, $|V| = a+b+2$, $|E| = a+2b+1$, exact $\mathrm{vc}(G) = 2$ (no size-1 cover; $\{c, d\}$ covers all edges), 2-degeneracy via greedy peeling, exact star tree decomposition of width $2$ (centered at $\{c, d, y_0\}$) + $K_3$ witness, and zero proper crossings in the explicit integer straight-line planar embedding for $(a, b) \in \{(0,1),(1,1),(0,2),(2,1),(2,0),(2,2),(3,4)\}$.

Verbatim clean-room stdout:
```text
CLEANROOM_BARRETT_OK exh_instances=320 a2b2_full=2 planar_vc_tw=OK
```

---

## 4. Packaging, Schema & Hygiene Check

- **`parse_target_md` (`tools/gen_index.py`):** Passed cleanly (`slug='barrett-dmtcs2294-sgee-sigma2p'`, `status='candidate'`, `owner='scout-4'`, `updated='2026-12-26T20:45:31Z'`, `identifiers=['doi:10.46298/dmtcs.2294', 'dmtcs:2294', 'hal:hal-01182974']`, `contested=False`).
- **Markdown / MathJax & leak hygiene:**
  - `TARGET.md` (`58` lines): raw `dd=0, sd=138`, stripped `dd=0, sd=138`, `0` odd lines, `## Scope and Non-Claims` present (`TARGET.md:52–58`), `0` body leaks.
  - `PROOF.md` (`114` lines): raw `dd=14, sd=618`, stripped `dd=14, sd=618`, `0` odd lines, `## 3. Scope and Non-Claims` present (`PROOF.md:110–114`), `0` body leaks.
- **Sibling / duplicate / contamination check:** `0` sibling targets (checked `tosic-tr05-051-sym-sds-deg3-fp`, unrelated `#P`-completeness of fixed points), `0` `CONTESTED.md`, `0` `__pycache__` or `.pyc` files, `/tmp/audit2_barrett` deleted, `TARGET.md`/`PROOF.md`/`verify.py` untouched.

---

## 5. Minor Non-Blocking Editorial / Metadata Nits

1. **`PROOF.md:91, 97` (swapped direction arrows in Case 4):** The biconditional on `PROOF.md:90` is "$C$ is an SGE $\iff \forall \beta, \psi(\alpha, \beta) = 0$." Line 91 proves the contrapositive of `$\Rightarrow$` ($\exists \beta, \psi(\alpha, \beta) = 1 \implies C$ is not an SGE) but labels it `*($\Leftarrow$ by contrapositive):*`, and line 97 proves `$\Leftarrow$` by contradiction ($\forall \beta, \psi(\alpha, \beta) = 0 \implies C$ is an SGE) but labels it `*($\Rightarrow$ by contrapositive):*`. Both directions are completely and rigorously proved; only the two arrow symbols are swapped.
2. **`TARGET.md:8` (license label):** Lists `CC-BY`; the Episciences landing page (`dmtcs.episciences.org/articles/2294`) displays `https://about.hal.science/hal-authorisation-v1`, and PDF p. 1 carries `1365–8050 © 2001 Maison de l'Informatique et des Mathématiques Discrètes (MIMD), Paris, France` (diamond OA proceedings article from 2001).
3. **`PROOF.md:38` (star tree decomposition hub):** Mentions bags $\{c, d, x_i\}$ and $\{c, d, y_j\}$ forming a star tree decomposition of width $2$; making the hub explicit (either centering the star at $\{c, d, y_1\}$ or adding hub bag $\{c, d\}$) makes the tree edges completely explicit. Also note `verify.py` has zero imports (hence no internal `ast_self_audit()` call; AST purity `2,268` nodes confirmed independently above).

---

## 6. Final Verdict

**`PASS`** — The $\Sigma_2^p$-completeness proof for general Boolean `SGEE` (with local transition functions given as Boolean formulas/circuits, matching §§2–4 of Barrett et al. 2001) on planar, series-parallel, 2-degenerate, treewidth-2, vertex-cover-2 graphs is completely rigorous, verified exhaustively across `320` clean-room formula-AST instances (including full `6! x 64` verification at `(a=2, b=2)`), and cleanly scoped and packaged.
