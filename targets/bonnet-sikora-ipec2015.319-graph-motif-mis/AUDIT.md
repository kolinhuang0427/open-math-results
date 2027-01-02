# Independent Blind Audit (Pass 2) — Bonnet–Sikora (IPEC 2015, Q2: Cluster Editing Kernelization)

- **Verdict:** **`PASS`** (`0` blockers, `0` nits). All Pass-1 blockers (`B1`, `B2`) and nits (`N1`–`N4`) have been cleanly resolved with zero regressions.
- **Audited Artifacts & Digests (Pass 2):**
  - [TARGET.md](TARGET.md) — `35` lines, SHA-256 `9f2173932ac1156863d3fd65cdfca39ab19fce3ea531631e276ac2fcbeddb71c` (`sha8=9f217393`).
  - [PROOF.md](PROOF.md) — `114` lines, SHA-256 `39ea87cdaf76bdd99036dbbd7eb5978f0ce851b583a2c5c8ffcb6034d521eb7f` (`sha8=39ea87cd`).
  - [verify.py](verify.py) — `540` lines, SHA-256 `ad29bf91a6e375fceeef9f90eb378e0bde7b23e125fc0ba6953d4d89e1905de7` (`sha8=ad29bf91`).

---

## 1. Executive Summary

The resolution of **Q2** in [PROOF.md](PROOF.md) — proving via OR-cross-composition from `X3C` that `Colorful Graph Motif` on connected graphs parameterized by the cluster editing number $\mathrm{ce}(G)$ admits no polynomial compression (and hence no polynomial kernel) unless $\mathrm{NP} \subseteq \mathsf{coNP}/\mathrm{poly}$, even when an explicit optimal cluster-editing set of size $\mathrm{ce}(G)$ is supplied — is **mathematically complete, airtight, and verified**. Scope boundaries are stated explicitly throughout ([TARGET.md](TARGET.md) L31–L33; [PROOF.md](PROOF.md) L3–L5, L114): this result settles **Q2 only**, while **Q1** (parameterized complexity by maximum independent set size $\alpha(G)$) remains open.

All Pass-1 findings (`B1`, `B2`, `N1`–`N4`) were re-verified directly against the updated files and primary sources:
- **B1 resolved ([TARGET.md](TARGET.md) L29):** Now accurately quotes `(Theorem 11)` matching `arXiv:1503.05110v3` §5 p. 21 verbatim.
- **B2 resolved ([PROOF.md](PROOF.md) L25, L105):** Now accurately cites Bodlaender–Jansen–Kratsch (*SIAM J. Discrete Math.* **28**(1):277–305, 2014), `Corollary 3.6` (`arXiv:1206.5941v1`, `Corollary 2`, p. 9).
- **N1 resolved ([PROOF.md](PROOF.md) L18):** Corrected page reference for `Graph Motif` to `§2 pp. 320–321` (boxed formal definition on p. 320; *colorful* on p. 321).
- **N2 resolved ([TARGET.md](TARGET.md) L16, L21, L31):** Heading now covers both Q1 and Q2, L21 cites the *Discrete Applied Mathematics* **231** (2017), pp. 78–94 (`doi:10.1016/j.dam.2016.11.016`) journal version corresponding to `arXiv:1503.05110v3`, and L31 reads `## Resolution Status (Q2 only; Q1 remains open)`.
- **N3 resolved ([PROOF.md](PROOF.md) L57):** Adds the parenthetical clarification that unlike dominating set (VoR §4.2, p. 328), deleting all $\bot$-colored vertices yields an equivalent instance with $c(V) \subseteq M$ and $\mathrm{ce}(G - \bot) \le \mathrm{ce}(G) = d$ (because cluster graphs are hereditary), so the dummy vertices never artificially deflate the parameter.
- **N4 resolved ([verify.py](verify.py) L24–L94, L514–L533):** Hardens `ast_self_audit()` (explicitly forbidding `ast.ImportFrom`, import aliases, `ast.Div`, `ast.Pow`, `float`/`complex` constants, `pow`/`input`/`random`/`bytes`/`bytearray`/`chr`/`ord`/`argv`, `.argv` attributes, verifying `open_calls == 1` on `__file__`, verifying `signal.alarm(30)`, and enforcing `found_imports == {"ast", "signal", "sys"}`) and replaces hardcoded summary counts with dynamic counters `q1_cc` and `q2_mix`.

---

## 2. Primary Source, Verbatim Statement, License, and Prior-Art Verification

- **Primary VoR PDF:** Édouard Bonnet and Florian Sikora, *The Graph Motif Problem Parameterized by the Structure of the Input Graph*, *IPEC 2015*, LIPIcs **43**:319–330 (`doi:10.4230/LIPIcs.IPEC.2015.319`). Verified VoR PDF size `578,777` bytes, SHA-256 `1f7e50924609167394e239da66f53b9bd236dfb4f63be24b04e25aa75f97543a` — exact match to [TARGET.md](TARGET.md) L12 & L22.
- **License:** `CC-BY 3.0` (`Creative Commons Attribution 3.0 Unported license`), verified on VoR PDF p. 1 footer and DataCite metadata.
- **Authors & order:** Édouard Bonnet, Florian Sikora (matches VoR p. 1).
- **Verbatim open problem quote:** [TARGET.md](TARGET.md) L27 and [PROOF.md](PROOF.md) L16 match *IPEC 2015* VoR §5 (*Conclusion and open problems*), p. 329 character-for-character; [TARGET.md](TARGET.md) L29 matches `arXiv:1503.05110v3` §5 p. 21 (`[2]`, `(Theorem 11)`, `"Is it also the case"`).
- **Journal full version & prior-art status:** `arXiv:1503.05110v3` (accepted manuscript for *Discrete Applied Mathematics* **231** (2017), pp. 78–94, `doi:10.1016/j.dam.2016.11.016`) leaves Q2 explicitly open on §5 p. 21. Citation-graph and web checks across citing papers (including Das–Enduri–Misra–Reddy *CALDAM 2017*, Fertin–Komusiewicz *CPM 2016*, and Knop–Koutecký–Masařík–Toufar *WG 2017* / *LMCS 2019*) confirm no prior resolution of Q2.

---

## 3. Mathematical Audit of [PROOF.md](PROOF.md)

All five proof steps were verified with zero mathematical defects:

1. **Step 1 — Polynomial equivalence relation $\mathcal{R}$ (L33–L42):** Partitions $\Sigma^*$ into one malformed dummy class and well-formed `X3C` classes indexed by $q = |X|/3 \in \mathbb{N}$. Poly-time decidable; under standard explicit ground-set encoding of `X3C` (Garey–Johnson `[SP2]`), $3q = |X| \le L := \max_{x \in S} |x|$, yielding at most $\lfloor L/3 \rfloor + 2 \le L + 2$ classes on any finite $S \subseteq \Sigma^*$.
2. **Step 2 — Construction (L44–L60):** Handles malformed class ($K_2$, $M = \{c_2\}$, $\mathrm{ce}=0$, NO), $q = 0$ ($K_1$, $M = \{c_1\}$, $\mathrm{ce}=0$, YES via empty cover), and $q \ge 1$ for every $t \ge 1$ (including $t = 1$ with $s = 0$, non-power-of-2 padding $t \le t' = 2^s < 2t$ with $\mathcal{S}_j = \emptyset$, and degenerate $q = 1, t = 1, \mathcal{S}_0 = \emptyset$ where $f_{0,0,\{0,1,2\}} \in M$ has $0$ occurrences in $G$). Output $G$ is simple, undirected, connected (diameter $\le 4$); motif $M$ is colorful. Dummy $\bot \notin M$ vertices are legal under the problem definition (VoR §2 p. 320) and preserve $\mathrm{ce}(G - \bot) \le \mathrm{ce}(G) = d$ by heredity of cluster graphs.
3. **Step 3 — Exact parameter bound $\mathrm{ce}(G) = d$ (L61–L70):** Deleting the $d = 2s + q\binom{3q}{3}$ bridge edges $F_0$ incident to $r$ leaves $\{r\}$ ($K_1$) and $d$ disjoint cliques $B_{i,b}, C_{\ell,T}$, giving $\mathrm{ce}(G) \le d$. Conversely, each clique $K_a$ has $|K_a| \ge 3$, so choosing $v_a \in K_a \setminus \{p_a\}$ yields $d$ induced $P_3$s on $\{r, p_a, v_a\}$ whose unordered-pair sets $P_a = \{\{r, p_a\}, \{p_a, v_a\}, \{r, v_a\}\}$ are pairwise disjoint; any cluster-editing set $F \subseteq \binom{V}{2}$ (arbitrary edge deletions and/or additions) must hit every $P_a$, so $|F| \ge d$. Hence $k^* = \mathrm{ce}(G) = 2\lceil\log_2 t\rceil + q\binom{3q}{3} \le O(\log t + (\max_j |x_j|)^4) = \mathrm{poly}(\max_j |x_j| + \log t)$, both with and without $F_0$ in the input.
4. **Step 4 — Size and running time (L71–L78):** Exact cardinalities $|M| = 1 + s + 4q + \Sigma_{\mathrm{miss}}$ and $|V(G)| = 1 + 3d + 3q\binom{3q}{3} + (s + \binom{3q}{3} - 1)\Sigma_{\mathrm{miss}}$ with $\Sigma_{\mathrm{miss}} < 2tq\binom{3q}{3}$ are polynomial in $\sum_{j=0}^{t-1} |x_j|$, as is the construction time for $(G, c, M)$ and $F_0$.
5. **Step 5 — Equivalence & conclusion (L80–L106):** Both $(\Rightarrow)$ and $(\Leftarrow)$ are airtight: unique $\rho$ forces $r \in R$, cut-vertex bridges isolate cliques, unique $\beta_i$ and $\sigma_\ell$ select a single index $j^* \in \{0, \dots, t'-1\}$ ($j^* = 0$ when $s = 0$) and single triple $T_\ell$ per slot, element colors $e_x$ force $\{T_0, \dots, T_{q-1}\}$ to partition $[3q]$, validity colors $f_{j^*, \ell, T}$ prevent cross-instance mixing by forcing $T_\ell \in \mathcal{S}_{j^*}$ for all $\ell$ simultaneously, and $q \ge 1$ excludes padded indices $j \ge t$. Applying Bodlaender–Jansen–Kratsch (*SIAM J. Discrete Math.* **28**(1):277–305, 2014), Corollary 3.6 (`arXiv:1206.5941v1`, Corollary 2, p. 9), rules out polynomial compressions and polynomial kernels unless $\mathrm{NP} \subseteq \mathsf{coNP}/\mathrm{poly}$.

---

## 4. Verifier Audit ([verify.py](verify.py))

- **AST & purity inspection:** `540` lines, `3918` AST nodes. Imports strictly `['ast', 'signal', 'sys']` (`ImportFrom=[]`, zero aliases). `signal.alarm(30)` on L21. Zero `ast.Div`, zero `ast.Pow`, zero `float`/`complex` constants, zero `random`, zero `sys.argv`, zero `eval`/`exec`/`compile`/`input`, single `open(__file__)`, zero bytecode cache artifacts.
- **Integer floor division (`//`) line-by-line audit:** Exactly **1** `ast.BinOp(op=ast.FloorDiv)` node in the entire file:
  - **L109** (`return num // den` inside `comb(n, k)`, L98–L109): computes $\binom{n}{k} = \frac{\prod_{i=1}^k (n-k+i)}{k!}$, an exact integer quotient with zero remainder.
- **Internal metadata consistency:** [TARGET.md](TARGET.md) L35 and [PROOF.md](PROOF.md) L7, L111 match the exact Pass-2 digest (`ad29bf91a6e375fceeef9f90eb378e0bde7b23e125fc0ba6953d4d89e1905de7`), line count (`540`), AST node count (`3918`), and `L109` exact `//` location.
- **Deterministic execution:** Executed `.venv/bin/python -u -B -W error targets/bonnet-sikora-ipec2015.319-graph-motif-mis/verify.py` across `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`:
  - `RC=[0, 0]`, empty stderr, byte-identical stdout (`DET=True`):
    ```text
    AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=3918
    SUITE_BONNET_CROSS_COMP=PASS total=25 yes=15 no=10 q1_lit_crosscheck=13 q2_mixing_traps=2
    ALL_CHECKS_PASSED
    ```
- **Independent brute-force cross-check:** Re-ran an independent, assumption-free connected colorful-motif DFS directly on raw `(n, adj, colors, motif)` across all $2^1 + 2^2 + 2^3 = 14$ input patterns for $q = 1, t \in \{1, 2, 3\}$ (`INDEPENDENT_BRUTE_FORCE=PASS cases=14`), together with exact brute-force cluster-editing verification over all edge additions and deletions on $q=1, t=1$ ($\mathrm{ce} = 1$, $n = 7$) and $q=1, t=2$ ($\mathrm{ce} = 3$, $n = 13$).

---

## 5. Hygiene Check

- **Balanced math delimiters:** [TARGET.md](TARGET.md) (`0` display delimiters, `8` inline delimiters), [PROOF.md](PROOF.md) (`6` display delimiters, `648` inline delimiters) — all balanced.
- **Links & paths:** Only relative local links ([TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py)); zero absolute filesystem paths, zero local file-URI schemes, zero raw TeX/source line references, zero bytecode cache artifacts.
