# Blind Pro Adversarial Audit — `targets/eguia-dmtcs626-dom-arboricity-bound/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind — did not read `notes/` or prior board chatter)
- **Pass:** Pass 1
- **Start UTC:** `2026-12-25T22:58:19Z`
- **End UTC:** `2026-12-25T23:00:34Z`
- **Verdict:** **`PASS`**

---

## 1. Primary-Source & Bibliographic Audit

Independently downloaded and visually inspected the compiled *Discrete Mathematics and Theoretical Computer Science* Version of Record PDF (`dmtcs626.pdf`, 20 pp., `389` KB, SHA-256 `ff67b774d6395988362c7c5c939630c59ab4b6d24e205e23a9c7372f4e4558bf`), the canonical Episciences landing page (`https://dmtcs.episciences.org/626`), Crossref metadata (`https://api.crossref.org/works/10.46298/dmtcs.626`), and `arXiv:1103.1917v1` metadata.

- **Title, authors, venue, pagination, dates (VoR PDF p. 1):** Martiniano Eguía and Francisco J. Soulignac, *"Hereditary biclique-Helly graphs: recognition and maximal biclique enumeration"*, *Discrete Mathematics and Theoretical Computer Science*, `DMTCS vol. 15:1, 2013, 55–74`, `received 10th March 2011, revised 6th April 2012, accepted 11th January 2013`, footer `1365–8050 © 2013 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France` — exact match to `TARGET.md:3–11`.
- **Canonical `vor_url`, identifiers, license, extension check:** Episciences landing page `https://dmtcs.episciences.org/626` confirms `doi:10.46298/dmtcs.626` and `hal-00990606v1`; Crossref confirms `published-online`/`issued: 2013-02-10` and license `https://about.hal.science/hal-authorisation-v1` (diamond OA, DMTCS); `arXiv:1103.1917v1` (`2011-03-09`) confirmed. Zero paywalled journal extension found.
- **Verbatim open problem & definitions (`dmtcs626.pdf` pp. 2–3, 14–18 = paper pp. 56–57, 68–72):**
  - Section 7 (*Concluding remarks and open problems*, paper p. 72 / PDF p. 18) explicitly poses the open problem quoted character-for-character in `TARGET.md:19`: *"So, it would be nice to prove or disprove that $o \in O(\alpha(G)m)$, or that $o \in O(m^{3/2})$."* This settles an **explicit open problem** in the compiled VoR PDF (not merely a scoped bound).
  - Section 2 (pp. 56–57) and Section 6 (pp. 68–71) definitions of domination ($N(w) \subseteq N(v)$), $\mathrm{Dom}_G(v)$, $B(v) = \{N(v), \mathrm{Dom}(v) \cup \{v\}\}$, $o = \sum_{v \in V(G)} |B(v)|$, arboricity $\alpha(G)$ (with Chiba–Nishizeki $\alpha(G) \le m^{1/2}$), $C_4$-dominated / twin-free / triangle-free graphs, Theorem 6.5, and Algorithm 6 ($O(\alpha(G)m + o)$ time, $O(\alpha(G)m)$ space) all match `TARGET.md` and `PROOF.md`.
  - Convention note (`PROOF.md:16`) accurately documents excluding $v$ from $\mathrm{Dom}(v)$ (matching $B(v) = \{N(v), \mathrm{Dom}(v) \cup \{v\}\}$ and Lemma 6.4) while noting that including $v$ adds only $n \le 2m + 1$ and leaves all asymptotic results unchanged.

---

## 2. Adversarial Line-by-Line Mathematical Audit (`PROOF.md`)

Every theorem, lemma, edge case, corollary, and tightness construction was checked adversarially:

1. **Degenerate case $m = 0$ (`PROOF.md:27`):** Twin-freeness forces $n \le 1$, $\alpha = 0$, $\sum |\mathrm{Dom}| = 0$, $o \le 1$; all inequalities in Theorem 1 hold, and `Theorem 1(2)` properly restricts $o \le 9\alpha m$ to $m \ge 1$.
2. **Partition $V = V_0 \sqcup V_1 \sqcup V_2$ and Lemma 1 ($V_0$, `PROOF.md:29–43`):** Disjoint and exhaustive ($d(v) = 1$ vacuously in $V_1$). Twin-freeness gives $|V_0| \le 1$; degree sum on $V \setminus V_0$ gives $n - 1 \le |V \setminus V_0| \le 2m$, hence $n \le 2m + 1$ and $\sum_{v \in V_0} |\mathrm{Dom}(v)| \le 2m$ (with $0$ and $n \le 2m$ when $V_0 = \emptyset$). Airtight.
3. **Lemma 2 ($V_1$, `PROOF.md:45–60`):** For $v \in V_1$, twin-freeness makes $\subseteq$ a strict total order on nonempty finite $N(v)$ with unique minimum $y(v)$. Both exact identities $N(v) = \mathrm{Dom}(y(v)) \cup \{y(v)\}$ and $\mathrm{Dom}(v) = N(y(v)) \setminus \{v\}$ verified in both inclusions; identity (1) implies $v \mapsto y(v)$ is injective by twin-freeness, and $v \in N(y(v))$ yields $|\mathrm{Dom}(v)| = d(y(v)) - 1 \ge 0$, summing to $\le 2m$. Airtight.
4. **Lemma 3 ($V_2$, `PROOF.md:62–99`):**
   - $k = 0$: $d(v) \ge 2 \implies m \ge 2, \alpha \ge 1$, giving $2 \le m$ and $0 \le 4\alpha - 4$.
   - $k \ge 1$: For any distinct $u, w \in \mathrm{Dom}(v)$ and incomparable $y_1, y_2 \in N(v)$, $u, y_1, w, y_2$ are four distinct vertices (simplicity + triangle-freeness prevent collisions) forming a $4$-cycle, so $C_4$-domination forces $u, w$ to be dom-comparable. Twin-freeness strictly orders $W = \{w_0, \dots, w_k\}$ ($w_0 = v$); picking $z_i \in N(w_i) \setminus N(w_{i-1})$ gives $Z = \{y_1, y_2, z_1, \dots, z_k\}$ with $|Z| = k + 2$ pairwise distinct. Disjointness $W \cap Z = \emptyset$ holds rigorously via $W \subseteq N(y_1)$, $Z \setminus \{y_1\} \subseteq N(w_k)$, and triangle-freeness (no assumption of bipartiteness!).
   - Induced subgraph $H = G[W \cup Z]$ has $2k + 3$ vertices and $\ge \sum_{i=0}^k (i + 2) = (k+1)(k+4)/2$ distinct edges between $W$ and $Z$, yielding BOTH $k < \sqrt{2m}$ and $(k+1)(k+4)/2 \le 2\alpha(k+1) \implies k \le 4\alpha - 4$. Together with $2|V_2| \le 2m \implies |V_2| \le m$, summing gives $\sum_{v \in V_2} |\mathrm{Dom}(v)| \le \min\bigl((4\alpha - 4)m,\; m\sqrt{2m}\bigr)$. Airtight.
5. **Combining Lemmas 1–3 & Section 3 Corollaries (`PROOF.md:101–118`):**
   - $\sum |\mathrm{Dom}| \le 4\alpha m$ (or $(4\alpha - 2)m$ if $V_0 = \emptyset$), $o \le (4\alpha + 4)m + 1 \le 9\alpha m$ ($m \ge 1$; or $(4\alpha + 2)m \le 6\alpha m$ if $V_0 = \emptyset$), and direct $\sum |\mathrm{Dom}| \le (\sqrt{2m}+4)m$, $o \le \sqrt{2}\,m^{3/2} + 8m + 1$.
   - Explicit domination digraph $D_{\mathrm{exp}}(G)$ has at most $\sum |\mathrm{Dom}(w)| \le 4\alpha m$ arcs (via Theorem 6.5, since $U(G) \subseteq D(G)$ and $D(G)$ is acyclic on twin-free graphs), and Algorithm 6 runs in $O(\alpha(G)m + o) = O(\alpha(G)m)$ time and $O(\alpha(G)m)$ space. Airtight.
6. **Proposition 2 — Tightness Family $G_{s,r}$ (`PROOF.md:121–170`):**
   - Verified for all $s \ge 3, 1 \le r \le s$: simple, bipartite (triangle-free), twin-free (all intra- and inter-part cases checked, using $s \ge 3$ and no isolated vertices), $C_4$-dominated (distinct pairs in $X$ share $\le 1$ neighbor; $X$ vs $C$ and $C$ vs $C$ dominated), exact edge count $m = s(s-1) + rs + r(r+1)/2$, explicit edge-disjoint $(r+2)$-forest decomposition $\{F_1, F_2, S_1, \dots, S_r\}$, half-graph $G[C \cup Z]$ lower bound $\alpha > (r+1)/4$, uniform lower bound $o > \frac{1}{24} \alpha m$, and $r = s$ scaling $o > \frac{s^3}{3} = \Omega(m^{3/2})$.
   - Verified `TARGET.md:47` Non-Claim: $G_{s,r}$ indeed contains the induced $C_6$ $y_1 - x_{1,2} - y_2 - x_{2,3} - y_3 - x_{1,3} - y_1$ for all $s \ge 3$, properly scoping tightness to twin-free, triangle-free, $C_4$-dominated graphs (not hereditary biclique-Helly graphs).

---

## 3. Verification Script, AST, Packaging & Clean-Room Audit

### 3.1 Execution of Author's `verify.py`
Command: `.venv/bin/python -B -W error -u targets/eguia-dmtcs626-dom-arboricity-bound/verify.py` (exit code `0`):
```text
EXHAUSTIVE_N0_TO_6=PASS tf=6229 valid=2475 nonbip_valid=444
EDGE_CASES_AND_C5_CHAIN=PASS count=17
RANDOM_CHECKS=PASS bip_valid=1092 nonbip_valid=1339
TIGHTNESS_FAMILY=PASS instances=52
ALL_CHECKS=PASS
```

### 3.2 External AST Audit & Repo Hygiene
- **External AST check on `verify.py`:** `0` forbidden imports (`ast`, `pathlib` only); `0` `float`/`complex` constants; `0` `Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`/`pow`/`round`/`divmod` calls; `0` `Div`/`FloorDiv`/`Pow` operators; **`0` `Mod` (`%`) operators and `0` `divmod` calls** (strictly pure integer addition/subtraction/multiplication/bit-ops throughout).
- **`tools/gen_index.parse_target_md()`:** Parses `TARGET.md` cleanly (`slug='eguia-dmtcs626-dom-arboricity-bound'`, `status='candidate'`, `owner='scout-3'`, `updated='2026-12-25T22:21:00Z'`, `identifiers=['doi:10.46298/dmtcs.626', 'hal-00990606v1', 'arXiv:1103.1917v1', 'dmtcs:626']`, `contested=False`); YAML front-matter includes `---` fences, `outcome: proved`, flat `source:`, canonical `vor_url: "https://dmtcs.episciences.org/626"`, and YAML list `identifiers:`.
- **LaTeX & hygiene:** `TARGET.md` balanced (`$$=0`, `$=170`); `PROOF.md` balanced (`$$=30`, `$=862`); zero `## Literature Check`, zero `notes/` links or telemetry leaks; zero `__pycache__`; zero `CONTESTED.md`.

### 3.3 Independent Zero-Shared-Code Clean-Room Verification
Wrote and ran `/tmp/audit1_eguia_cleanroom.py` under `.venv/bin/python -B -W error -u` (adjacency-set representation, direct 4-cycle checking, **exact Nash-Williams arboricity $\alpha(G)$** over all $2^n$ subsets on all 2,475 valid graphs with $n \le 6$ and on $G_{s,r}$ with $n \le 12$, BFS forest acyclicity check, and induced $C_6$ verification across $G_{s,r}$ for $s = 3..12, 1 \le r \le s$; exit code `0`):
```text
CLEANROOM_EXACT_N0_6 tf=6229 valid=2475 max_sumDom_over_alphaM=2/1
CLEANROOM_GSR_OK instances=75 exact_nw_checked=4 induced_C6_all=True
CLEANROOM_EGUIA_ALL_OK
```

---

## 4. Verdict

**`PASS`** — Primary source, canonical Episciences VoR metadata, explicit Section 7 open problem, complete proof of Theorem 1 and Proposition 2, zero-division/zero-mod pure-integer `verify.py`, packaging, and independent zero-shared-code clean-room verification (including exact Nash-Williams $\alpha(G)$) all pass with zero blocking defects. Ready for independent Gate 3 novelty audit.
