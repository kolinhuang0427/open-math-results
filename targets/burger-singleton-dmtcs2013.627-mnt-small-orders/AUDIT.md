# Pass-1 Independent Blind Audit: `burger-singleton-dmtcs2013.627-mnt-small-orders`

- **Verdict (Pass 1):** `PASS` (`blockers=0`, `nits=0`)
- **Audited File SHA-256 Prefixes (exact):**
  - `TARGET.md`: `91f8ec1e` (`91f8ec1edc466b3df433e34c32e6e8db2e51f2f1cc67779931a811deda02a881`, `31` lines)
  - `PROOF.md`: `1ece74e7` (`1ece74e7bbdd6b40c880a3bbab1ce184c763e031a4fa0a7309a892eed10b6b50`, `134` lines)
  - `verify.py`: `766ec2d7` (`766ec2d7e8951992333783f168cad72560ca8f54a42fe31c2be225e6a946af30`, `1406` lines, `121,103` B)
- **Primary Source:** Alewyn P. Burger and Joy E. Singleton, *Further results on Maximal Nontraceable graphs of smallest size*, *DMTCS* **15**:1 (2013), pp. `75–92` (`doi:10.46298/dmtcs.627`, VoR PDF `394,496` B, `18` pp., SHA-256 `29d1f20b5a4a6cfb96dbbcd215be02b581066337d1cc75d99e59e8317bd3c2fc`).

---

## 1. Primary-Source Alignment & Prior-Art Check

Independently downloaded the compiled *DMTCS* 2013 Version-of-Record PDF from Episciences, checked Crossref API metadata, and read all `18` pages (both text and rendered page images).

| Check | Claimed in `TARGET.md` / `PROOF.md` | Independently Verified Against VoR PDF & Crossref | Status |
| --- | --- | --- | --- |
| VoR PDF size, pages, SHA-256 | `394,496` B, `18` pp., `29d1f20b5a4a6cfb96dbbcd215be02b581066337d1cc75d99e59e8317bd3c2fc` | Exact match (`394,496` B, `18` pp., identical SHA-256) | PASS |
| Authors, order, affiliations, venue, dates, DOI | Alewyn P. Burger (Dept. of Logistics, Stellenbosch Univ.) and Joy E. Singleton (Dept. of Mathematical Sciences, Univ. of South Africa), *Further results on Maximal Nontraceable graphs of smallest size*, *DMTCS* 15:1 (2013), pp. `75–92`, received 16 Apr 2012, revised/accepted 28 Jan 2013, `10.46298/dmtcs.627` | Exact match against VoR PDF p. 1 (p. `75`) | PASS |
| License | PDF p. 1 footer prints `1365–8050 © 2013 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France` (no CC-BY badge on p. 1); Crossref license URL `https://about.hal.science/hal-authorisation-v1` | Exact match against VoR PDF p. 1 image and Crossref API `license` array | PASS |
| Verbatim open problem (Sec. 5, p. `92` & Thm. 4.6, p. `91`) | Quoted in `TARGET.md` | Character-for-character verbatim match with VoR PDF p. `92`; matches Theorem 4.6 (p. `91`) set $K = \{34, 35, 36, 37, 44, 45, 52, 53\}$ | PASS |
| Scope & non-claim | `6/8` open orders settled ($g(34)=50, g(35)=52, g(36)=53, g(37)=55, g(44)=65, g(45)=67$ via $n=32, 34, 42$); $\{52, 53\}$ and order $50$ explicitly left open | Completely accurate and transparent in both `TARGET.md` and `PROOF.md` | PASS |
| Cited theorems/lemmas/remarks | Thm. 2.3 (p. `76`, Frick–Singleton 2005); Lemma 3.1(a) (p. `79`); Construction 1 & Thm. 3.4 (p. `81`, verbatim); Remark 3.5(e) (p. `84`); Remark 3.6(b) (p. `85`) | Every single citation, page number, and verbatim quote matches VoR PDF exactly | PASS |
| Brief prior-art web check (`2013–2026`, zero OpenAlex queries) | Unresolved open values in $K$ | No published resolution of $K = \{34, 35, 36, 37, 44, 45, 52, 53\}$ found via web search (full Gate 3 to run separately) | PASS |

---

## 2. Adversarial Mathematical Audit of `PROOF.md` & VoR Theorem 3.4

### 2.1 Verification of VoR Theorem 3.4 (p. `81`) and Theorem 2.3 (p. `76`)
- **Lower bound (Theorem 2.3, p. `76`):** For any MNT graph $G$ of order $p \ge 10$, $e(G) \ge (3p - 2)/2$, hence $g(p) \ge \lceil (3p - 2)/2 \rceil$.
- **Theorem 3.4 (p. `81`) re-verified from first principles:** Suppose $F$ is a simple finite $xy$–MNT graph, neither $x$ nor $y$ is universal, and $N_F(x) \cap N_F(y) = \emptyset$. For $H_x \cong K_a$, $H_y \cong K_b$ ($a, b \ge 1$) on disjoint vertex sets, let $G = [F, H_x, H_y]$.
  - *Nontraceability:* $x$ and $y$ are cut-vertices separating $H_x$ and $H_y$ from $F$, so any Hamilton path of $G$ restricts to an $x$–$y$ Hamilton path of $F$, impossible.
  - *Maximality ($G + uv$ traceable for every non-edge $uv$):*
    - $u, v \in V(F)$: extend an $x$–$y$ Hamilton path of $F + uv$ through $H_x$ and $H_y$.
    - $u \in V(H_x) \cup \{x\}$, $v \in V(H_y)$ (and symmetric case): by Lemma 3.1(b) ($x$ non-universal), $F - x$ has a Hamilton path $z Q y$; traverse $H_x$ with $x$ ending at $u$, cross $uv$, traverse $H_y$ ending at a neighbor of $y$, then $y Q^{\mathrm{rev}} z$.
    - $u \in V(H_x)$, $v \in V(F) \setminus \{x, y\}$ (and symmetric case): since $N_F(x) \cap N_F(y) = \emptyset$, either $vx \notin E(F)$ (so $F + vx$ has Hamilton path $x v P y$, giving $x \to H_x(\text{ending } u) \xrightarrow{uv} v P y \to H_y$) or $vy \notin E(F)$ (so $F + vy$ has Hamilton path $x P v y$, giving $H_y \to y \xrightarrow{yx} x P v \xrightarrow{vu} u \to H_x \setminus \{u\}$, using $xy \in E(F)$ from Lemma 3.1(a)).
  - **Triangles in $F_{34}$ and $F_{42}$:** Confirmed that Theorem 3.4 imposes **no** triangle-free or girth restriction beyond $N_F(x) \cap N_F(y) = \emptyset$. Both triangles in $F_{34}$ (`(0, 3, 11)` and `(1, 2, 10)`) and both triangles in $F_{42}$ (`(0, 18, 22)` and `(1, 19, 23)`) avoid creating any common neighbor of $0$ and $1$, and $\deg(0) = \deg(1) = 3 < n - 1$, so every hypothesis of Theorem 3.4 holds.
- **Lifted parameters:** Verified exact order, size, and degree multisets for all 6 lifts:
  - $[F_{32}, K_1, K_1]$ ($34, 50$), $[F_{32}, K_1, K_2]$ ($35, 52$);
  - $[F_{34}, K_1, K_1]$ ($36, 53$), $[F_{34}, K_1, K_2]$ ($37, 55$);
  - $[F_{42}, K_1, K_1]$ ($44, 65$), $[F_{42}, K_1, K_2]$ ($45, 67$);
  all achieving $\lceil (3p - 2)/2 \rceil$ with degree multisets $(1, 1, 3^{n-2}, 4, 4)$ and $(1, 2, 2, 3^{n-2}, 4, 5)$.

### 2.2 Lemmas 1 and 2, Adjacency Tables, and Independent Nontraceability Verification
- **Lemma 1 ($\mathbb{Z}_2$-involution reduction):** Airtight. $\sigma(2k) = 2k + 1$, $\sigma(2k + 1) = 2k$ is a fixed-point-free involution swapping $0$ and $1$; reversing and applying $\sigma$ maps any $0$–$1$ Hamilton path in $F + uv$ to a $0$–$1$ Hamilton path in $F + \sigma(u)\sigma(v)$. Moreover, `verify.py` explicitly materializes and validates both $P$ and $P'$ for every non-edge.
- **Lemma 2 (DFS soundness and completeness):** Audited `exact_xy_ham_path(adj, x, y)` in `verify.py` line-by-line. Base case (`len(path) == n - 1`), invariant $y \notin \mathrm{path}$, degree-below-2 pruning for $v \in U \setminus \{y\}$, target-$y$ pruning (`deg == 0` or `deg == 1` with unique neighbor $u$ when `len(path) < n - 1`), unique forced-vertex rule (`deg == 2` containing $u$, pruning if two distinct such vertices exist), and bitmask BFS reachability in $U \cup \{u\}$ are all 100% sound and complete, with zero step limits or heuristics.
- **Independent cross-verification script (run in memory, zero repo changes):**
  1. Parsed all `32 + 34 + 42 = 108` rows directly from the Markdown adjacency tables in `PROOF.md` §§3.1–3.3 and verified **exact 1-to-1 equality** with `ADJ_32`, `ADJ_34`, `ADJ_42` in `verify.py`.
  2. Verified exact triangle lists (`[]`, `[(0, 3, 11), (1, 2, 10)]`, `[(0, 18, 22), (1, 19, 23)]`), exact $\sigma$-fixed non-edge counts (`10`, `16`, `20`), exact orbit counts (`229`, `263`, `409`), and exact non-edge totals (`448`, `510`, `798`).
  3. Wrote a completely separate exact $0$–$1$ Hamilton path solver **without** forced-vertex pruning, **without** BFS reachability pruning, and **without** the `y-u` degree-1 rule (using only the trivial internal-degree $\ge 2$ check and target-$1$ neighbor-in-$U \setminus \{1\}$ check): independently proved $0$–$1$-nontraceability of all three graphs ($F_{32}$: `6,527` nodes, `0.011 s`; $F_{34}$: `3,557` nodes, `0.006 s`; $F_{42}$: `19,313` nodes, `0.035 s`).
  4. Independently validated all `448`, `510`, and `798` non-edge Hamilton paths, confirming every single path uses the added non-edge, and explicitly verified Lemma 3.1(c) on $F_n - \{0, 1\}$ for every $v \in \{2, \dots, n-1\}$.

---

## 3. Mechanized Verification Audit (`verify.py`)

Independently inspected all code functions, verified top-level AST structure (confirming lines `345–1372` are purely the six integer tuple literals `ADJ_*` and `ORBITS_*`), parsed all `42,568` AST nodes, and executed `.venv/bin/python -u -B -W error targets/burger-singleton-dmtcs2013.627-mnt-small-orders/verify.py` under `PYTHONHASHSEED=1` and `2`.

- **SHA-256:** `766ec2d7e8951992333783f168cad72560ca8f54a42fe31c2be225e6a946af30` (`sha8=766ec2d7`), `1406` lines, `121,103` B, `42,568` AST nodes, `div=0`, `fdiv=0`, `pow=0`, `RC=[0, 0]`, `DET=BYTE_IDENTICAL`, `0` `__pycache__`.
- **Raw stdout (byte-identical to `PROOF.md` receipt):**
  - `AST_SELF_AUDIT=PASS imports=ast,signal,sys nodes=42568 div=0 fdiv=0 pow=0`
  - `SANITY_PETERSEN=PASS edges=15 all_xy_mnt=True`
  - `WITNESS_32=PASS e=48 tris=0 nontr_nodes=4202 orbits=229 nonedges=448 lifts=(34:50,35:52)`
  - `WITNESS_34=PASS e=51 tris=2 nontr_nodes=1891 orbits=263 nonedges=510 lifts=(36:53,37:55)`
  - `WITNESS_42=PASS e=63 tris=2 nontr_nodes=11353 orbits=409 nonedges=798 lifts=(44:65,45:67)`
  - `ALL_CHECKS_PASSED`
- **Rule compliance:** Imports strictly `{ast, signal, sys}`, zero `ImportFrom`, zero import aliases (`asname`), zero `/`, `//`, `**`, float/complex constants, `pow`, `random`, `eval`, `exec`, `input`, or `argv`; `signal.alarm(30)` active and AST-checked; single `open(__file__)` self-audit; negative controls (Petersen 15/15 edges + first 3 added non-edges per witness); zero tautological stubs.

---

## 4. Hygiene Lint Summary

- **Blockers:** `0`.
- **Nits:** `0`.
- **Synced SHAs & metrics:** `TARGET.md` and `PROOF.md` match `verify.py`'s exact SHA-256 (`766ec2d7...`), line count (`1406`), byte size (`121,103`), and AST node count (`42,568`).
- **Absolute host paths:** `0` across `TARGET.md`, `PROOF.md`, `verify.py`, and `AUDIT.md`.
- **Local file-URI links:** `0` across all four files.
- **Raw TeX/source references:** `0` across all four files.
- **Stray at-signs:** `0` across all four files.
- **Internal pipeline leaks:** `0` across all four files (exempt YAML frontmatter `status:`/`owner:` in `TARGET.md` untouched).
- **Math delimiters (`$` / `$$`):** Balanced across `TARGET.md` (`2` `$$`, `58` `$`), `PROOF.md` (`10` `$$`, `630` `$`), and `AUDIT.md`.
- **Bytecode cache (`__pycache__`):** `0`.

**Pass-1 Final Verdict:** `PASS` (`blockers=0`, `nits=0`).
