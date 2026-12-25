# Blind Independent Audit — `deligkas-mfcs2018.44-dminor-no-wqo`

**Verdict:** `PASS` (Pass 1)
**Timestamp (UTC):** `2026-12-25T16:28:12Z`
**Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, compiled *LIPIcs* VoR PDF, and DROPS/arXiv/Crossref metadata; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts were not read)
**Target:** `targets/deligkas-mfcs2018.44-dminor-no-wqo/` (`owner: scout-3`, `status: candidate`)

---

## 1. Primary Source Verification

Verified directly against the compiled *LIPIcs* Version of Record PDF (downloaded from `https://drops.dagstuhl.de/storage/00lipics/lipics-vol117-mfcs2018/LIPIcs.MFCS.2018.44/LIPIcs.MFCS.2018.44.pdf`, 14 pages, SHA-256 `c92336cd7c310513c67f3788bd2f770de7d5491853b408a43a879d31f7c11faa`), the DROPS landing page `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2018.44`, arXiv `1711.01806v2`, and Crossref:

- **Citation & metadata:** Argyrios Deligkas and Reshef Meir, *"Directed Graph Minors and Serial-Parallel Width"*, *43rd International Symposium on Mathematical Foundations of Computer Science (MFCS 2018)*, *LIPIcs* Vol. **117**, pp. 44:1–44:14, DOI `10.4230/LIPIcs.MFCS.2018.44`, URN `urn:nbn:de:0030-drops-96261`, arXiv `1711.01806` (v2 revised May 29, 2019, `Comments: published in MFCS 2018`). Exact match in `TARGET.md`.
- **Exact date & license:** DROPS `DC.Date.created` / `DC.Date.issued` = `2018-08-27`; PDF p. 1 footer `© Argyrios Deligkas and Reshef Meir; licensed under Creative Commons License CC-BY`, DROPS `DC.Rights` = `https://creativecommons.org/licenses/by/3.0/legalcode` (`CC-BY 3.0`). Exact match in `TARGET.md`.
- **Zero paywalled journal extension:** Checked arXiv `1711.01806v2` (`published in MFCS 2018`), Crossref title and author (`Deligkas + Meir`) queries, and web search; *LIPIcs* MFCS 2018 is the sole published VoR with no paywalled journal extension.
- **Verbatim definitions & Section 6 question (PDF pp. 44:2–44:6, 44:12–44:13):**
  - Section 6 (p. 44:12): *"Finally, there is the question of whether a directed graph version of the Graph Minor Theorem holds for d-minors or d-embeddings [19]."* (where `[19]` on p. 44:13 is K. Kawarabayashi and S. Kreutzer, *"Towards the graph minor theorems for directed graphs"*, *ICALP* 2015, pp. 3–10). Exact verbatim match!
  - Section 1 (p. 44:2) Graph Minor Theorem quote, Definitions 1, 3, 5, 6 (with clear note on the VoR's `G`/`G'` swap in the opening sentence of Definition 6 vs. Fig. 1b / Lemma 7 / Theorem 11), Lemma 4, Lemma 7, Theorem 11, and Definitions 12–13 (`PW`, `SPW`, multigraphs without self-loops) are all verified exact.

---

## 2. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

1. **Family $\{G_n\}_{n \ge 2}$ & Proposition 1:**
   - $V_n = \{s, t\} \cup \{u_0, \dots, u_{n-1}\} \cup \{v_0, \dots, v_{n-1}\}$ ($2n + 2$ vertices), $E_n = \{(s, u_i), (v_i, t), (u_i, v_i), (u_i, v_{(i+1)\bmod n}) : i \in \mathbb{Z}_n\}$ ($4n$ arcs). Simple even at $n = 2$ (all $4$ middle arcs distinct), strictly 4-layered TDAG (Part 1).
   - **Planarity (Part 2):** Cyclic order $v_0, u_0, v_1, u_1, \dots, v_{n-1}, u_{n-1}$ around a circle connects consecutive pairs via $(u_i, v_i)$ and $(u_i, v_{(i+1)\bmod n})$, with $s$ in the interior joined to $U_n$ and $t$ in the exterior joined to $V_n'$ — zero crossings.
   - **$\mathrm{PW}(G_n) = 2n$ and $\mathrm{SPW}(G_n) = 2$ (Part 3):** Lower bound $M_n$ is a minimal cut of size $2n$; upper bound $|C| \le 2n - (a + b - k)$ with $k \le 2a, 2b \implies k \le a + b \implies |C| \le 2n$ verified airtight. Serial-parallel witness $S = \{(s, u_0), (v_1, t)\}$ contained in minimal cut $C = \{(s, u_i) : i \neq 1\} \cup \{(v_1, t), (u_1, v_{2 \bmod n})\}$ verified valid for all $n \ge 2$ (including $n = 2$, where $2 \bmod 2 = 0 \neq 1$). Upper bound $\mathrm{SPW}(G_n) \le 2$ holds because every $s$–$t$ path has $3$ arcs and no minimal cut can contain both $e_1 = (s, u_i)$ and $e_2 = (u_i, v_j)$.
   - **Middle cycle (Part 4):** Since $U_n \to V_n' \to \{t\}$ and $\mathrm{outdeg}(t) = 0$, directed reachability between $U_n$ and $V_n'$ coincides with adjacency in $M_n$, whose undirected underlying graph is $C_{2n}$. Airtight.

2. **Lemma 1 (Strict-Reachability Poset Embedding Invariance):**
   - Verified across all four relations (**d-minors**, **butterfly minors**, **d-embeddings**, **h-embeddings**) on finite DAG multigraphs without self-loops:
     - Edge/vertex deletion: inclusion $\varphi(x) = x$.
     - Backward contraction ($\mathrm{indeg}(b) = 1$) / forward contraction ($\mathrm{outdeg}(a) = 1$): removing $b$ (resp. $a$) with $\varphi(x) = x$ preserves acyclicity and maps every new arc to a length-$1$ or length-$2$ directed path in $H$ (unaffected by parallel arcs).
     - Acyclicity of intermediate graphs: guaranteed by Lemma 7 for d-embeddings, and for h-embeddings because additions, subdivisions, and terminal extensions never destroy an existing directed cycle while the final graph $G$ is a DAG.
     - Addition, subdivision, terminal extension: $\varphi(x) = x$. Forward split ($a \mapsto a_1 \to a_2$, $a_1$ keeps all incoming arcs): $\varphi(a) = a_1$; backward split ($a \mapsto a_1 \to a_2$, $a_2$ keeps all outgoing arcs): $\varphi(a) = a_2$. Every arc of $H$ maps to a length-$1$ or length-$2$ directed path in $H'$.
   - Composition preserves injectivity and $<$-monotonicity. Airtight.

3. **Theorem 1 (Infinite Antichain) & Corollary 1:**
   - For $m > n$: $|V_m| = 2m + 2 > 2n + 2 = |V_n|$ violates injectivity.
   - For $m < n$: $s_m < u_i < v_i < t_m$ plus strict 4-layering of $G_n$ uniquely forces $\varphi(u_i) \in U_n$ and $\varphi(v_i) \in V_n'$ for all $i \in \mathbb{Z}_m$ (without assuming terminal preservation!). Then $\varphi(v_0), \varphi(u_0), \varphi(v_1), \varphi(u_1), \dots, \varphi(v_{m-1}), \varphi(u_{m-1})$ are $2m \ge 4$ pairwise distinct vertices forming a simple $2m$-cycle inside $C_{2n}$ (including $m = 2$, a simple $4$-cycle in $C_{2n}$ with $2n \ge 6$), impossible.
   - **Corollary 1:** Every non-empty d-minor (or butterfly minor) sequence strictly decreases $|V| + |E|$, and every non-empty d-embedding (or h-embedding) sequence strictly increases $|V| + |E|$; hence $\{G_n : n \ge 2\}$ is the exact infinite set of minimal excluded members of $\mathcal{C}$ across all five ambient classes (digraphs, DAGs, TDAGs, planar TDAGs, and $\mathrm{SPW} \le 2$ TDAGs). Airtight.

---

## 3. Computational Verification & Packaging Hygiene

### Target Script Execution

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u targets/deligkas-mfcs2018.44-dminor-no-wqo/verify.py` (exit `0`, `0.09s` real):

```text
AST_SELF_AUDIT=PASS
G_2_EXACT_CUTS_OK min_cuts=11 PW=4 SPW=2
G_3_EXACT_CUTS_OK min_cuts=39 PW=6 SPW=2
BASIC_PROPERTIES_OK n=2..8
G3_ALL_DMINORS_OK states_ge6_8=728 step_checks=3438 G2_found=False
DEMBEDDING_LEMMA_OK checks=138
POSET_ANTICHAIN_OK range=2..6 pairs=25
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Clean-Room Audit (`/tmp/audit_deligkas.py`)

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u /tmp/audit_deligkas.py` (exit `0`, `0.07s` real):

```text
EXT_AST_OK imports=['ast', 'itertools', 'sys']
HYGIENE_OK entries=['COUNTEREXAMPLE.md', 'TARGET.md', 'notes', 'verify.py']
CLEANROOM_GENERAL_POSET_ANTICHAIN_OK range=2..7 pairs=49
CLEANROOM_G3_BUTTERFLY_OK states=2776 steps=12388 g2_hits=0
CLEANROOM_ALL_PASSED
```

Independent checks beyond `verify.py`:
- External AST scan: imports `['ast', 'itertools', 'sys']` only; zero `float`/`complex`/`Decimal`/`Fraction`/`/`/`//`/`**`/`pow`/`divmod`/`eval`/`exec`/`compile`/`__import__` and zero `math`/`cmath`/`decimal`/`fractions`.
- Unrestricted strict-reachability poset embedding search (no pre-assumed layer mapping) across all `49` pairs $(m, n) \in \{2..7\}^2$ confirms `has_embedding(m, n) <=> m == n`.
- Exhaustive **butterfly-minor** closure of $G_3$ (`2,776` reachable states with $|V| \ge 6, |E| \ge 8$, `12,388` steps) confirms Lemma 1 on every single step and `0` occurrences of $G_2$.
- Packaging hygiene: `status: candidate` and `owner: scout-3` preserved; no `## Literature Check`; zero internal-pipeline/agent/gate/novelty/telemetry/path/LaTeX leaks; `0` `__pycache__`; no `CONTESTED.md`; complete `## Scope and Non-Claims` sections.

---

## 4. Verdict

**`PASS`** (Pass 1) — Primary-source verification, mathematical proof (Proposition 1, Lemma 1, Theorem 1, Corollary 1 across all four directed minor/embedding relations), pure-integer computational verification, and packaging hygiene are all clean with zero defects. Ready for independent Gate 3 novelty audit by `watch-3` (`watch-2` excluded).
