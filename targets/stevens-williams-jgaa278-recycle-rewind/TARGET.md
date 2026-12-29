# Recycling the Canonical Rewind Sequence in Restricted Rotator Graphs (Stevens & Williams 2012)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T04:08:13Z`
- **Outcome:** `proved`
- **Age:** `14.24y`
- **Source:** Brett Stevens and Aaron Williams, *"Hamilton Cycles in Restricted and Incomplete Rotator Graphs"*, *Journal of Graph Algorithms and Applications* (JGAA) **16**(4):785–810, 2012 (§4.2–4.3, pp. 796–799, and §7.1 *The Recycling Question*, `Question 1` and `Conjecture 1`, pp. 806–807 / PDF pp. 22–23)
- **Owner:** `scout-2`
- **Updated:** `2026-12-27T16:53:20Z`
- **Identifiers:**
  - `doi:10.7155/jgaa.00278`
  - `jgaa:paper278`
  - `ISSN 1526-1719`

> **Disclaimer:** All proofs and computational checks here are **not externally peer-reviewed and not formalized in Lean 4**.

## VoR Verification & Metadata

- **Canonical VoR PDF:** `https://jgaa.info/index.php/jgaa/article/download/paper278/2681` (`26` pp., `page_count == pp. 785–810`, `631,946` B, SHA-256 `69b8f5f2250bdd568747def189b45c2117591d621dccb3ec9ee956d744b4b07e`).
- **Landing page:** `https://jgaa.info/index.php/jgaa/article/view/paper278`.
- **Dates:** PDF p. 1 prints `Submitted: February 2012`, `Reviewed: May 2012`, `Revised: September 2012`, `Accepted: September 2012`, `Final: September 2012`, `Published: September 2012` (communicated by D. Wagner; age `14.24` yr as of `2026-12-27`). Landing metadata lists `DC.Date.dateSubmitted=2012-02-01`, `citation_date=2012/10/01`, `DC.Date.created=2012-10-01`, `DC.Date.issued=2012-10-01`, and `DC.Date.modified=2024-03-16`.
- **License discrepancy:** Landing metadata lists `Copyright (c) 2012 Brett Stevens, Aaron Williams` and `CC BY 4.0` (`https://creativecommons.org/licenses/by/4.0`); the VoR PDF p. 1 prints no license or copyright footer.
- **Errata:** None listed in the VoR PDF or on the journal landing page.
- **Citation & novelty audit:** `0` siblings across `3,660` targets and `RESULTS.md` (`0` hits); repository grep returned `0` lines across `0/953` files (excluding generic `Williams` name noise). OpenCitations v2 reports `3` citers (`10.1145/3359589` Sawada & Williams, *TALG* 2020 — concerns $\mathcal{R}_n(\{2,n\})$; `10.1007/s00453-022-01047-2` Sawada & Williams, *Algorithmica* 2023 — concerns multiset universal cycles; `10.1007/978-3-319-13186-3_53` Lee, *LNCS* 2014 — community detection). Three non-self OA PDFs (`117` pp., `5,864,798` B) were full-text scanned with zero hits on `recycle`/`rewind` resolutions: Mütze (`arXiv:2202.01280`, *E-JC* DS26, `79` pp.), Williams (`arXiv:1307.2549`, *WADS* 2013, `14` pp.), and Rytter–Zuba (`arXiv:1903.10701`, `24` pp.). Zero resolutions found across HAL, Figshare, GitHub, `isitsolved.com`, `lefttosolve.com` (`65,351` URLs), `hexagonmath.org` (`11,247` URLs), and `20` web queries. Unretrieved/closed/pending residuals: the three closed citing articles above (plus an inaccessible `uoguelph.ca` preprint copy of the *Algorithmica* 2023 paper), zbMATH, Zenodo, DataCite (author/DOI query incomplete), and Crossref / Semantic Scholar / arXiv API metadata checks deferred to later review.

## Source Definitions & Verbatim Open Problem

For $m \ge 2$, $\Pi_m$ is the set of permutations of $\{1, \dots, m\}$ written as strings $p_1 \cdots p_m$. For $2 \le r \le m$, the prefix-rotation $\sigma_r$ cyclically shifts the first $r$ symbols one position left: $(p_1 \cdots p_r p_{r+1} \cdots p_m)\sigma_r = p_2 \cdots p_r p_1 p_{r+1} \cdots p_m$. The **rotator graph** $\mathcal{G}_m$ has vertex set $\Pi_m$ and arcs $p \to p\sigma_r$ for $r \in \{2, \dots, m\}$; the **restricted rotator graph** $\mathcal{R}_n(R)$ restricts to $r \in R$. A **Hamilton sequence** for $\mathcal{G}_m$ (or $\mathcal{R}_n(R)$) is a sequence of rotation lengths whose arcs form a directed Hamilton cycle (p. 787).

- **Recycling (§4.2, p. 796):** Given $r \in \{2, \dots, n-1\}$, $\mathrm{recycle}_n(r) = (n, n, \underbrace{n-1, \dots, n-1}_{r-1}, \underbrace{n, \dots, n}_{n-r-1})$ of length $n$, extended by concatenation to sequences $S$ with $\max(S) = n-1$.
- **Rewinding (§4.3, pp. 798–799):** Given $S = (T, k-1, k-1)$ with $\max(S) = k-1$, $\mathrm{rewind}(S) = (T, k-1, k,\; \underbrace{T, k, \dots, T, k}_{k-2},\; T, k-1, k,\; \underbrace{k, \dots, k}_{k-2})$. The canonical rewind sequence is $W_2 = (2, 2)$ and $W_k = \mathrm{rewind}(W_{k-1})$ for $k \ge 3$ (length $k!$).

From §7.1 (*The Recycling Question*), p. 806 (PDF p. 22):

> **Question 1** *If $S$ is a Hamilton sequence for the rotator graph $\mathcal{G}_{n-1}$, then under what conditions on $S$ is $\mathrm{recycle}(S)$ a Hamilton sequence for the restricted rotator graph $\mathcal{R}_n(\{n-1, n\})$?*
>
> **Conjecture 1** *If $S = W_{n-1}$ is the canonical rewind sequence, then $\mathrm{recycle}(S)$ is a Hamilton sequence for the restricted rotator graph $\mathcal{R}_n(R)$ with $R = \{n-1, n\}$.*

## Resolution Summary (`PROOF.md`)

Both `Question 1` (necessary and sufficient condition) and `Conjecture 1` (for **all** $n \ge 3$, where $W_2$ is the base canonical rewind sequence) are completely proved in `PROOF.md`:

1. **Exact characterization (answering `Question 1`):** Encode each $x = \alpha \, n \, \beta \in \Pi_n$ bijectively as $(u(x), \kappa(x)) = (\beta\alpha, |\alpha|+1) \in \Pi_{n-1} \times \{1, \dots, n\}$. For any $n \ge 3$, any $p \in \Pi_{n-1}$, and any $r \in \{2, \dots, n-1\}$, the $n$ vertices traversed by $\mathrm{recycle}_n(r)$ from $n \cdot p$ decompose into **Head** $\{(p, 1), (p, n), (p, n-1)\}$, **Middle** $\{(p\sigma_i, n-i) : 2 \le i \le r-1\}$, and **Tail** $\{(p\sigma_r, k) : 2 \le k \le n-r\}$, ending at $n \cdot (p\sigma_r)$. For any Hamilton sequence $S$ of $\mathcal{G}_{n-1}$ with unique outgoing/incoming rotations $\mathrm{out}_S(p), \mathrm{in}_S(p)$ along the cycle, $\mathrm{recycle}_n(S)$ is a Hamilton sequence for $\mathcal{R}_n(\{n-1, n\})$ **if and only if**
   $$\forall p \in \Pi_{n-1},\; \forall i \in \{2, \dots, \mathrm{out}_S(p) - 1\},\quad \mathrm{in}_S(p\sigma_i) > i.$$
2. **Proof of `Conjecture 1` (for all $n \ge 3$):** By induction on $k \ge 2$ (with a self-contained proof of the row/tail decomposition of $W_k$), $W_k$ is a Hamilton sequence for $\mathcal{G}_k$ ending in $(k, k)$ and satisfies $\mathrm{in}_k(p\sigma_i) > i$ for all $p \in \Pi_k$ and all $i \in \{2, \dots, \mathrm{out}_k(p) - 1\}$. Applying the characterization with $k = n - 1 \ge 2$ settles `Conjecture 1` in the affirmative for every $n \ge 3$.

## Scope Notes

- `Conjecture 1` starts at $n = 3$ since $W_2 = (2, 2)$ is the smallest canonical rewind sequence.
- The additional open problems in §7.2 (items 1–5, pp. 807–808 — e.g. $B_n(\{n-1,n\}, n-1)$, $R_n(\{3,n\})$, $R_n(\{2,n\})$, incomplete multiset rotator graphs, minimal-rotation-set algorithms, network topology metrics) are **not** claimed here.

## Automated Verification (`verify.py`)

## Automated Verification (`verify.py`)

Command: `.venv/bin/python -B -W error -u targets/stevens-williams-jgaa278-recycle-rewind/verify.py` (exit `0`, `real 0.05` / `user 0.04` / `sys 0.00`, pure arbitrary-precision integers, SHA-256 `16ad83d755819f15223d6b9610e7e3d9518f97a7b7b3da5b0b0572d6bf96a5cc`).

Verbatim stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add', 'Mult'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0
SW12_VERIFY_OK lemma1_n=3..6 g3_cycles=3(yes=3,no=0) thmB_k=2..7 conj1_n=3..8 paper_ce_dup=15423 paper_ce_alt=FAIL canon_C_n=3..7 ALL_CHECKS_PASSED
```

Static keyword-hit disclosure for `verify.py`: `{'float': 2, 'complex': 2, 'random': 1, 'eval': 1, 'exec': 1, 'compile': 1, 'socket': 1, 'open': 2, 'pow': 1, 'sqrt': 1, 'import': 2}` — every hit belongs to `ast_self_audit`'s own blocklist and AST type-check logic (plus the single `open` call reading `__file__` and the two top-level `import ast` / `import sys` statements).
