# Adversarial Blind Pro Audit — Pass 2 (`hefetz-mfcs2018.35-simple-greedy-5-3`)

- **Auditor:** `audit-1` (`auto`, strictly blind; read only `TARGET.md`, `PROOF.md`, `verify.py`, compiled *LIPIcs* VoR PDF, DROPS landing HTTP status, DataCite API, Crossref API, zbMATH Open API, and web search; did not inspect `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts about this target)
- **Pass 1 (UTC):** `2026-12-26T02:07:17Z` to `2026-12-26T02:13:13Z` — `NEEDS_FIX` (false equality at `PROOF.md:79`)
- **Pass 2 (UTC):** `2026-12-26T02:24:54Z` to `2026-12-26T02:24:55Z` — **`PASS`**
- **Final Verdict:** **`PASS`**

---

## Pass 2 Delta Verification (`2026-12-26T02:24:54Z` – `2026-12-26T02:24:55Z`)

- **`PROOF.md:79` fix confirmed:** Now reads `Here $|B_k| \le |E' \setminus E_{\mathrm{even}}| = (2 s_k - 1) - |E' \cap E_{\mathrm{even}}|$.` (exact inequality, mathematically valid for $w : E \to [0, \infty)$).
- **`PROOF.md:129` polish confirmed:** Multigraph remark now explicitly notes `and noting $|B_k| \le |E'| = 3 = U_k$ directly in Subcase 2b`.
- **File SHA-256 & re-verification (exit `0`):**
  - `TARGET.md`: `4cace414d9a1a8323cc06f8ee35e836bef49220115422e2944331344e756955a` (`tools/gen_index.parse_target_md()` clean, `$$=4`, `$=112`, zero prose leaks)
  - `PROOF.md`: `100742eea569e4f386360e66f06b61047d3ff97e3244933ddc2146d0a6071574` (`$$=50`, `$=756`, both even, zero leaks)
  - `verify.py`: `9bf9ad146121ac8bc66576486fee39dab62d2aae1d8ebf30b5b1e6304793f533` (`.venv/bin/python -B -W error -u` exit `0`, `AST_SELF_AUDIT=PASS` / `ALL_CHECKS_PASSED`; external AST: 0 forbidden ops, exact-int ops `Mod`: 1 [L365], `divmod`: 0, `LShift`: 6 [L138,140,158,164,258,268], `RShift`: 5 [L99,106,181,239,244], `BitAnd`: 6 [L90,99,106,239,364,425], `BitOr`: 6 [L138,140,158,164,258,268], `BitXor`: 0)
  - Clean-room `/tmp/audit1_hefetz_cleanroom.py`: exit `0`, `CLEANROOM_HEFETZ_5_3=PASS G3=(opt:5,grd:3,ratio:5/3) COR3_TESTS=5` / `CLEANROOM_EXHAUSTIVE_N4=1182 ISO_N5_ALL21=1029(max_ratio=3/2) SAMPLED_N6=115`.
  - Zero `__pycache__` directories and zero `CONTESTED.md` files.

---

## Pass 1 Record (Resolved)

1. **`PROOF.md:79` (false equality inside Case 2 of the Claim proof):**
   - **Current text (`PROOF.md:79`):**
     > `Here $|B_k| = |E' \setminus E_{\mathrm{even}}| = (2 s_k - 1) - |E' \cap E_{\mathrm{even}}|$.`
   - **Why it is false:** By definition (`PROOF.md:63`), $B_k := \{e \in E' \setminus E_{\mathrm{even}} : w(e) > d_{k+1} = 0\}$. Because $w : E \to [0, \infty)$ allows zero-weight edges, $E' \setminus E_{\mathrm{even}}$ can contain weight-$0$ edges even when $k' = k$ and $s_k > r$ ($n - 1$ odd), making $|B_k| < |E' \setminus E_{\mathrm{even}}|$ strictly.
   - **Explicit verified optimal-play counterexample (connected simple graph on $n = 6$ vertices, $n - 1 = 5$ odd, $r = 2$, $p = 3$):**
     - $V = \{0, 1, 2, 3, 4, 5\}$, edges $e_0 = (4, 5)\text{ [w=2]}$, $e_1 = (0, 5)\text{ [w=1]}$, $e_2 = (3, 4)\text{ [w=0]}$, $e_3 = (0, 3)\text{ [w=2]}$, $e_4 = (0, 1)\text{ [w=2]}$, $e_5 = (0, 2)\text{ [w=0]}$, $e_6 = (1, 4)\text{ [w=0]}$, $e_7 = (2, 4)\text{ [w=2]}$.
     - Worst-case greedy play $(e_0, e_2, e_3, e_5, e_4)$ has $E_{\mathrm{odd}} = \{e_0, e_3, e_4\}$ (all weight $2$, so $k = k' = 1$, $d_1 = 2 > d_2 = 0$, $s_1 = 3 > r = 2$) and $E_{\mathrm{even}} = \{e_2, e_5\}$ (both weight $0$).
     - Optimal play $\pi^*_{\max}$ against $\pi'_{\min}$: turn 1 **max** picks $e_7 = (2, 4)$ (optimal, value $6$); turn 2 $\pi'_{\min}$ picks $e_2 = (3, 4) \in E_{\mathrm{even}}$; turn 3 **max** picks $e_3 = (0, 3)$ (optimal, blocking $e_5 = (0, 2)$); turn 4 $M(F'_3) \cap E_{\mathrm{even}} = \emptyset$, so $\pi'_{\min}$'s fallback can pick $e_6 = (1, 4)$ (weight $0$, outside $E_{\mathrm{even}}$); turn 5 **max** picks $e_0 = (4, 5)$ (optimal).
     - Resulting spanning tree $E' = \{e_0, e_2, e_3, e_6, e_7\}$ satisfies $E' \setminus E_{\mathrm{even}} = \{e_0, e_3, e_6, e_7\}$ (size **$4$**), while $B_1 = \{e_0, e_3, e_7\}$ (size **$3 \neq 4$**). (Our clean-room script found 16 such optimal-play instances on $n = 6$.)
   - **Fix:** Change the first `=` to `\le`:
     > `Here $|B_k| \le |E' \setminus E_{\mathrm{even}}| = (2 s_k - 1) - |E' \cap E_{\mathrm{even}}|$.`
   - **Optional non-blocking polish (`PROOF.md:129`):** In the parenthetical multigraph remark, Subcase 2b ($s_k = 2$, $n = 4$) invokes simplicity to get $|B_k| \le 2 < 3 = U_k$; in a multigraph with parallel edges, Subcase 2b still holds trivially without simplicity since $|B_k| \le |E'| = 3 = U_k$. Noting this (e.g., *"and noting $|B_k| \le |E'| = 3 = U_k$ directly in Subcase 2b"*) makes the multigraph remark completely literal as well.

No edits are required in `TARGET.md` or `verify.py`.

---

## 1. Primary-Source VoR Verification & Strict No-Journal-Extension Check

- **Compiled *LIPIcs* VoR PDF:** Downloaded `https://drops.dagstuhl.de/storage/00lipics/lipics-vol117-mfcs2018/LIPIcs.MFCS.2018.35/LIPIcs.MFCS.2018.35.pdf` (`738,686` bytes, `16` pages `pp. 35:1–35:16`, SHA-256 `484cf8a8bd929eb5bb14dabc5512d3cc898aca665cbfb951c762100cc2c87eee`) and visually inspected all 16 pages (`page_image`, high resolution).
- **Canonical metadata verified against VoR PDF, DROPS (`HTTP/1.1 200 OK`), DataCite API (`10.4230/LIPIcs.MFCS.2018.35`), and zbMATH (`7378352`):**
  - Title: *Spanning-Tree Games*
  - Authors: Dan Hefetz, Orna Kupferman, Amir Lellouche, and Gal Vardi
  - Venue: *43rd International Symposium on Mathematical Foundations of Computer Science (MFCS 2018)*, *LIPIcs* Vol. 117, Article No. 35, pp. 35:1–35:16, published `2018-08-27`
  - DOI / URN: `10.4230/LIPIcs.MFCS.2018.35`, `urn:nbn:de:0030-drops-96171`
  - License: `CC-BY 3.0` (`https://creativecommons.org/licenses/by/3.0/legalcode`)
  - Canonical `vor_url`: `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2018.35`
- **Strict proceedings check — ZERO subsequent paywalled journal extension exists:**
  - `zbMATH Open API` (`https://api.zbmath.org/v1/document/_search` + `/v1/document/7378352`):
    - `ti:"Spanning-Tree Games"` (`nr_total_results: 29`): only **1** paper by Hefetz/Kupferman/Lellouche/Vardi — doc `7378352` (*MFCS 2018*, *LIPIcs* 117, Article 35, 16 p.).
    - `au:Hefetz au:Kupferman` (`nr_total_results: 1`): only doc `7378352` (*MFCS 2018*).
    - `au:Lellouche` (`nr_total_results: 6`): only doc `7378352` (*MFCS 2018*) by Amir Lellouche.
  - `Crossref API`: queried `query.title=Spanning-Tree+Games`, `query.author=Amir+Lellouche`, `query.author=Orna+Kupferman&query.bibliographic=Spanning-Tree`, `query.author=Dan+Hefetz&query.bibliographic=spanning`, and `query.author=Gal+Vardi&query.bibliographic=spanning` — zero subsequent journal version of *Spanning-Tree Games* exists.
  - Web search (`"Spanning-Tree Games" "Hefetz" "Kupferman"`, `"Spanning-Tree Games" "Lellouche" OR "Gal Vardi" journal ...`, `"Hefetz" "Kupferman" "Lellouche" "Vardi" "Spanning-Tree Games" -MFCS`): confirms no subsequent journal extension exists. (Note: the author's HUJI URL `http://www.cs.huji.ac.il/~ornak/publications/mfcs18a.pdf` cited on p. 35:1 timed out on both HTTPS and HTTP.)
- **Exact verbatim statement & definitions:**
  - `TARGET.md:19` matches Section 7 (*Discussion*, p. 35:14, 3rd paragraph) of the compiled VoR PDF character-for-character.
  - All definitions in `TARGET.md:23–28` match Sections 2.1, 2.3, 2.4 (including Remark p. 35:7 on worst-case greedy strategies), 4.1, and 4.2 of the VoR PDF.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

1. **Theorem 1 (`PROOF.md:9–129`):**
   - **Step 1 (`PROOF.md:19–48`):** Decomposition of $T(g_{\max}, \pi_{\min})$ into $E_{\mathrm{odd}}$ (size $p = \lceil (n-1)/2 \rceil$) and $E_{\mathrm{even}}$ (size $r = \lfloor (n-1)/2 \rfloor$), monotonicity of **max**'s weights ($M(F)$ shrinks monotonically), $w(e_1) = d_1 = \max_{e \in E} w(e) > 0$ (using simplicity/looplessness so $M(\emptyset) = E$), definition of $k' \in \{1, \dots, k\}$ with $d_{k'+1} := 0$ (consistent whether $d_k = 0$ or $d_k > 0$), rank bound $|E' \cap E_{t'_i}| \le 2 s_i$, and weight threshold $\{e \in E : w(e) > d_{i+1}\} \subseteq E_{t'_i}$ for all $i \in \{1, \dots, k'\}$ with $s_i \le r$ are all verified exact.
   - **Step 2 (`PROOF.md:50–58`):** Greedy-prefix counter-strategy $\pi'_{\min}$ (pick smallest-index edge in $M(F) \cap E_{\mathrm{even}}$, else arbitrary edge in $M(F)$) is well-defined, positional, always legal, and cleanly avoids the undefined-$e_{t'_k}$ index flaw in the original MFCS 2018 proof of Theorem 7 (p. 35:10).
   - **Step 3 (`PROOF.md:60–89`, Claim $|B_i| \le U_i$):**
     - Case 1 ($s_i \le r$): Subcase 1a ($s_1 = 1$) uses simplicity cleanly — any two distinct edges $e'_1 \neq e_2$ in a simple graph form an acyclic subgraph, so $e_2 \in M(F'_1) \cap E_{\mathrm{even}}$ is forced at turn 2, giving $c_1 \ge 1$ and $|B_1| \le 2 - 1 = 1 = U_1$. Subcase 1b ($s_i \ge 2$) applies independent set exchange between $F'_{2m+1}$ (size $\le 2q_i - 1 < s_i$) and $A_i$ (prefix of $E_{\mathrm{even}}$ of size $s_i$) to force $e'_{2m+2} \in A_i$ for $m = 0, \dots, \lfloor s_i/2 \rfloor - 1$, giving $c_i \ge \lfloor s_i/2 \rfloor$ and $|B_i| \le 2s_i - \lfloor s_i/2 \rfloor = \lceil 3s_i/2 \rceil = U_i$.
     - Case 2 ($s_i > r$, hence $n - 1$ odd, $k' = k$, $i = k$): Subcases 2a ($s_k = 1$), 2b ($s_k = 2$), and 2c ($s_k \ge 3$) are all mathematically valid once line 79 is corrected from `=` to `\le` (flagged above).
   - **Step 4 (`PROOF.md:91–127`):** Abel summation with $U_i = \frac{3}{2} s_i + \delta_i$, exact identity $\sum_{i=1}^{k'} (d_i - d_{i+1}) s_i = W_{\mathrm{odd}}$, Bound 1 ($\Delta \le \frac{1}{6} W_{\mathrm{odd}}$, checking both $s_{k'} \le 2$ and $s_{k'} \ge 3$ via first index $j$ with $s_j \ge 3$ where $W_{\mathrm{odd}} \ge d_j s_j \ge 3 d_j$ and $\Delta \le \frac{1}{2} d_j$), Bound 2 ($\Delta \le \frac{1}{2} d_1 \le \frac{d_1}{w(\mathrm{MST}(G))} W_{\mathrm{odd}}$ using $W_{\mathrm{odd}} \ge \frac{1}{2} w(\mathrm{MST}(G))$ from Theorem 4 and $w(\mathrm{MST}(G)) \ge d_1 > 0$), and final combination with $w(E' \cap E_{\mathrm{even}}) \le w(E_{\mathrm{even}})$ and $\alpha \ge \frac{3}{2} > 1$ are all verified airtight.
2. **Proposition 2 (`PROOF.md:133–149`):** $G_3$ is verified simple and connected ($K_4 = T_1 \sqcup T_0$ on $\{v_0, u_1, u_2, u_3\}$ joined at $v_0$ to 3-bridge path $E_1$), with $w(\mathrm{MST}(G_3)) = 6$, $\operatorname{val}_{\max}(g_{\max}) = 3$, and $\operatorname{val}_{\max}(\pi^*_{\max}) = 5$ (Lemma 2, p. 35:6), achieving exact ratio $\frac{5}{3}$.
3. **Corollary 3 (`PROOF.md:153–162`):** Strictly positive pairwise-distinct weights for $t \ge 6$ ($M = t^2$, $\varepsilon = t$, $M - 5\varepsilon = t(t-5) \ge 6 > 3$) uniquely determine $g_{\max}$ with exact value $3t^2 - 3t + 6$ and $\operatorname{val}_{\max}(\pi^*_{\max}) \ge 5t^2 - 12t + 1$, driving the ratio to $\frac{5}{3}$ as $t \to \infty$.

---

## 3. Verifier Execution, External AST Audit & Clean-Room Cross-Check

### Author `verify.py` Execution & External AST Audit
Ran `.venv/bin/python -B -W error -u targets/hefetz-mfcs2018.35-simple-greedy-5-3/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS
G3_EXACT_OK MST=6 opt=5 grd=3 distinct_t=(6,10,100)_OK
EXHAUSTIVE_N2_N3_N4_OK instances=1142
LCG_SAMPLED_N5_N6_N7_OK instances=943
ABEL_BOUND_OK checks=2815
ALL_CHECKS_PASSED
```
- **External AST audit on `verify.py`:**
  - Imports: `ast` (L18), `itertools` (L19), `sys` (L20).
  - Forbidden hits (`Div`, `FloorDiv`, `Pow`, `float`/`complex` constants, `float`/`complex`/`Decimal`/`Fraction`/`pow`/`round`/`eval`/`exec`/`compile`/`__import__`): **0**.
  - Explicit exact-int operator disclosure:
    - `Mod` (`%`): **1** node — line `[365]` (deterministic LCG sampling `state % mod` in `verify_lcg_sampled`, not used in bound checks)
    - `divmod`: **0** nodes
    - `LShift` (`<<`): **6** nodes — lines `[138, 140, 158, 164, 258, 268]` (bitmask edge insertion `1 << i`)
    - `RShift` (`>>`): **5** nodes — lines `[99, 106, 181, 239, 244]` (bitmask extraction `(mask >> i) & 1`, exact floor-by-2 `full_rank >> 1`, `(3 * si + 1) >> 1`)
    - `BitAnd` (`&`): **6** nodes — lines `[90, 99, 106, 239, 364, 425]` (popcount, bitmask extraction, LCG 31-bit mask, parity `s & 1`)
    - `BitOr` (`|`): **6** nodes — lines `[138, 140, 158, 164, 258, 268]` (bitmask union `mask | (1 << i)`)
    - `BitXor` (`^`): **0** nodes

### Independent Zero-Shared-Code Clean-Room Script (`/tmp/audit1_hefetz_cleanroom.py`)
Implemented independently from scratch using `frozenset` state recursion (no bitmasks), independent DFS connected-components Kruskal MST, exact `fractions.Fraction` ratio checks, all 6 non-isomorphic $n = 4$ graphs (1,182 instances), all 21 non-isomorphic $n = 5$ graphs (1,029 instances), 115 sampled $n = 6$ graphs, exact $G_3$, and 5 Corollary 3 instances (`t = 6, 7, 10, 50, 200`), plus direct testing of `PROOF.md:79`. Exact verbatim output (`.venv/bin/python -B -W error -u /tmp/audit1_hefetz_cleanroom.py`, exit `0`):
```text
CLEANROOM_HEFETZ_5_3=PASS G3=(opt:5,grd:3,ratio:5/3) COR3_TESTS=5
CLEANROOM_EXHAUSTIVE_N4=1182 ISO_N5_ALL21=1029(max_ratio=3/2) SAMPLED_N6=115
LINE79_STRICT_INEQ_HITS opt_only=16 any_max=526
SAMPLE_OPT_HIT: (6, [(4, 5), (0, 5), (3, 4), (0, 3), (0, 1), (0, 2), (1, 4), (2, 4)], [2, 1, 0, 2, 2, 0, 0, 2], (True, 3, 4, [0, 2, 3, 6, 7], (0, 2, 3, 5, 4)))
```

---

## 4. `TARGET.md` YAML & Repository Hygiene

- `tools/gen_index.parse_target_md()` parses cleanly (`status: candidate`, `owner: scout-3`, `outcome: proved`, flat string `source:` with `source_has_escaped_quote: False`, flat YAML list `identifiers: ['doi:10.4230/LIPIcs.MFCS.2018.35', 'urn:nbn:de:0030-drops-96171']`, exact `vor_url`, `vor_pdf_url`, `license`).
- Zero `## Literature Check`, zero `notes/` links, zero internal pipeline/telemetry text in prose (`scout-3` appears only in required YAML `owner:` field).
- Balanced LaTeX delimiters: `TARGET.md` (`$$=4`, `$=112`, both even), `PROOF.md` (`$$=50`, `$=754`, both even).
- Zero `__pycache__` directories and zero `CONTESTED.md` files.

---

## Verdict

**`PASS`** (Pass 2 confirmed the `PROOF.md:79` inequality fix and `PROOF.md:129` multigraph polish; compiled *LIPIcs* VoR PDF, strict no-journal-extension check, Theorem 1, Proposition 2, Corollary 3, `TARGET.md`, `verify.py`, clean-room cross-check, and hygiene are all verified clean).
