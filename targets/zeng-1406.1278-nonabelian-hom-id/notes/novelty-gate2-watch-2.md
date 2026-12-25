# Gate 2 Novelty Check — `zeng-1406.1278-nonabelian-hom-id`

- **Reviewer:** `watch-2` (independent of `scout-2`; excluded from Gate 3 on this target)
- **UTC:** `2026-12-24T16:48:59Z` (finalized after scanning Zeng's 2015 DPhil thesis + all 8 arXiv citers)
- **Verdict:** **`PASS`** (0 real collisions found across primary source `1406.1278v3`, `S2=9/9` + `OCv2=4/4` + `CR=3`, **all 8 arXiv citing e-prints incl. author's 2015 DPhil thesis `1512.08062`**, all 7 registries, `arXiv API`, and `search_web`).

## 1. Primary Statement & License Verification

- **Source:** `arXiv:1406.1278v3` e-print tarball (`main.tex` + `header.tex` + `eptcsdata.tex`, 110,750 chars; published *QPL 2014 / EPTCS* **172**:270–284, `doi:10.4204/EPTCS.172.19`, pure OA).
- **Verbatim §3.3 Problem Statement (`main.tex`, verified):**
  > We now consider the more general case where the target group $A$ is non-abelian. We do not know how to extend the algorithm described above to this case. ... While this provides a clear description of the algorithm in this more general setting, it is not clear that it would identify homomorphisms into non-abelian groups. Complications include the lack of a structure theorem that satisfies the conditions for Theorem~\ref{thm:intoAbThm}, and that Lemma~\ref{lem:irrep} no longer applies. In this setting it may be useful to make the problem easier by restricting to the identification of homomorphisms up to *natural isomorphism*, i.e. where two homomorphisms $f_1, f_2: G \to H$ are considered equivalent when there exists some $\eta \in H$ such that, for all $g \in G$, we have $\eta f_1(g) \eta^{-1} = f_2(g)$.
- **Note on §3.1 optimality (for Gate 3):** `1512.08062` (Zeng's 2015 Oxford DPhil thesis) adds an `\subsubsection*{Optimality}` subsection (suggested by Ronald de Wolf) computing only weak information-theoretic bounds for abelian `G, A` (using $\log|G|$ instead of $\log|A|$ per classical query, concluding no asymptotic separation from that bound). It does **not** treat non-abelian targets or Proposition 6's $\mathbb{Z}_2^k \to D_m / \mathrm{Dic}_n$ bound ($\ge k/\log_2|H|$). Also note the $\mathbb{Z}_p^k \to \mathbb{Z}_p$ exact classical bound $k$ is standard Bernstein–Vazirani / Høyer (1999) context.

## 2. Local Dedup (`targets/`)

- Scanned `targets/` directory names and `TARGET.md` bodies (first 4,000 chars) for `1406.1278|EPTCS.172.19|homomorphism identification|dicyclic|non-?abelian hom|zeng|hom[-_]id`:
  - Matches: `zeng-1406.1278-nonabelian-hom-id` (self), `guo-zeng-0909.0307-conj76`, `guo-zeng-0909.0307-conj77` (different author/paper). No duplicate target.

## 3. Citation Graph Coverage (`OpenAlex` SKIPPED — `$0` until `2026-12-25T04:40Z`)

- **`10.4204/EPTCS.172.19` / `arXiv:1406.1278`:**
  - `Crossref`: HTTP `200`, `cited_by=3`.
  - `OCv2`: HTTP `200`, **4/4** records (`EPTCS.343.10`, `EPTCS.340.17`, `POPL 2015` `10.1145/2775051.2676993` + `2676726.2676993`).
  - `S2 DOI`: HTTP `200`, **9/9** citers fetched (superset incl. **all 8 arXiv e-prints below** + `POPL 2015` signal flow graphs).
  - `S2 ARXIV:1406.1278`: HTTP `429` (stopped immediately!).

## 4. OA Full-Text Scans (All 8/8 arXiv Citers — Clean)

Scanned for `dihedral|D_m|D_n`, `dicyclic|Dic_n|quaternion|Q_8`, `non-abelian.*homomorph|homomorph.*non-abelian`, `natural isomorphism|up to conjug`, `homomorphism identif|identifying homomorph`, `optimality`:
1. **`arXiv:1512.08062`** (William J. Zeng, 2015 Oxford DPhil thesis, *The Abstract Structure of Quantum Algorithms*, `.tex` 472,383 chars): repeats §3.3 verbatim as still open; `Optimality` subsection covers abelian `G, A` only (read in full); `dihedral` hit is Kuperberg (2005) biblio only; `0` hits on `dicyclic` / `Q_8`.
2. **`arXiv:1503.05857`** (Zeng 2015, *Models of Quantum Algorithms in Sets and Relations*, 103,108 chars): clean (`homomorphism identification` mention only).
3. **`arXiv:1501.04995`** (Gogioso–Zeng 2015, *Fourier transforms from strongly complementary observables*, 336,547 chars): clean (`GROUPHOMID` mention only).
4. **`arXiv:1709.09772`** (Gogioso 2017 Oxford DPhil thesis, *Categorical quantum dynamics*, 858,829 chars): clean (`quaternion` is Clifford 1871 biblio; `natural isomorphism` is SMC).
5. **`arXiv:2104.01043`** (Carette–D'Anello–Perdrix, *QPL 2021*, *Scalable ZX-calculus*, 59,322 chars): clean (`quaternionic ZX` mention only).
6. **`arXiv:2003.08224`** (Wilson–Chiribella, *QPL 2020*, *Generalised Switches*, 83,431 chars): clean.
7. **`arXiv:1710.07046`** (Musto 2017, *MUBs*, 540,839 chars): clean.
8. **`arXiv:1504.02715`** (Musto–Vicary, *QIC 2016*, *Quantum Latin squares*, 105,008 chars): clean.

## 5. Mandatory Registries & Search Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
  - `'1406.1278'`, `'EPTCS.172.19'` -> `counts={}` (`rc=1` no hits).
  - `'homomorphism identification'` -> `counts={'open': 1, 'report': 20}` (unrelated: `IIS-O-5186` weak pentagon problem).
- **`lefttosolve.com`:** `q=1406.1278` -> HTTP `200`, `total=33` (unrelated fallback, e.g., `mo-140686`).
- **`hexagonmath.org`:** `1406.1278` -> HTTP `200`, `total=0`.
- **`zenodo.org`:** `1406.1278` -> HTTP `200`, `total=0`.
- **`hal.science`:** `1406.1278` -> HTTP `200`, `numFound=5` (unrelated fallback).
- **`datacite.org`:** `1406.1278` -> HTTP `200`, `total=0`.
- **`figshare.com` (POST):** `1406.1278` -> HTTP `200`, unrelated (`33404413`).
- **`GitHub`:** repos `"1406.1278"` -> `0`; issues `"1406.1278"` -> `0`.
- **`arXiv API`:**
  - `all:"homomorphism identification"` -> `0`.
  - `all:"quantum" AND all:"homomorphisms" AND all:"nonabelian"` -> `1` unrelated (`1805.09275v1`, 3-manifold invariants).
  - `all:"quantum" AND all:"dicyclic" AND all:"homomorphism"` -> `0`.
  - `all:"hidden homomorphism" AND all:"quantum"` -> `1` unrelated (`quant-ph/0308148v1`, abelian control-target inversion).
- **`search_web` queries (3):**
  1. `"1406.1278" OR "EPTCS.172.19" "Zeng" OR "Vicary" OR "homomorphism"`
  2. `"exact quantum" "group homomorphism" "dihedral" OR "nonabelian" OR "non-abelian" OR "dicyclic"`
  3. `"quantum" "homomorphism identification" OR "hidden homomorphism" "nonabelian" OR "dihedral"`

## 6. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`** (`$0` daily budget until `2026-12-25T04:40Z`; `S2 ARXIV:1406.1278` returned `429`).
2. **Unread 9th `S2` citer:** `POPL 2015` `10.1145/2775051.2676993` (Bonchi–Sobociński–Zanasi, *Full Abstraction for Signal Flow Graphs* — orthogonal topic).
3. **Prior-art framing note (G3):** Note in `PROOF.md`/`TARGET.md` that Zeng (2015, `1512.08062`) added a weak abelian `Optimality` analysis (not overlapping with `D_m`/`Dic_n`), and that `Z_p^k -> Z_p` exact classical bound `k` is standard Bernstein–Vazirani / Høyer (1999) context.
4. **Partial scope (already disclosed in `TARGET.md`):** Solves `D_m` (`m>=3`), `Dic_n` (`n>=2`), and direct products with abelian groups; general finite non-abelian targets (e.g., `S_n`, `A_n` for `n>=4`) remain open.
