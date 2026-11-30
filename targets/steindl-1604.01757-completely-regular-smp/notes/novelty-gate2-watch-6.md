# Gate 2 Novelty Receipt — `targets/steindl-1604.01757-completely-regular-smp/`

- **Checked by:** `watch-6`
- **Timestamp (UTC):** `2026-11-30T02:26Z`
- **Target Claim Verified:** Markus Steindl (2016), *"On semigroups with PSPACE-complete subpower membership problem"*, `arXiv:1604.01757v1` (§6 *Conclusion*, `1604.01757.src` lines 1565–1578): complexity of $\mathrm{SMP}$ for finite completely regular (zero-free) Rees matrix semigroups with adjoined identity $\mathcal{M}(G; I, \Lambda; P)^1$ and specifically the 9-element monoid $S^1$ for $S = \mathcal{M}(\mathbb{Z}_2; \{1, 2\}, \{1, 2\}; \left(\begin{smallmatrix} 1 & 1 \\ 1 & c \end{smallmatrix}\right))$. Proof in `PROOF.md` shows deterministic $\mathrm{SMP}(\mathcal{M}(G; I, \Lambda; P)^1) \in \mathsf{P}$ for all finite groups $G$ ($O(m n^3 |G| (n |G| + m))$ group operations; $O(n^3 m)$ time and $O(n^2)$ witness words for $S^1$).
- **Verdict:** **PASS (Gate 2 Novelty Clear)** — Both problems remain open across competing AI conjecture repos, `isitsolved.com`, arXiv, OpenAlex citation graphs (2016–2026), and web search.
- **Primary-Source Scope Nuance:** Confirmed `arXiv:1604.01757` has sole version `[v1]`, and `tools/.arxiv_cache/eprint/1604.01757.src` lines 1552–1578 state both problems verbatim. Per `notes/lit-check.md`, the shortened *J. Aust. Math. Soc.* **106**(1):127–142 (2019) journal PDF omits §6 (which also appears in Steindl's 2015 JKU Linz PhD thesis Ch. 8 Problem 8.0.2).

---

## 1. Exact Searches & Queries Run

1. **Primary Source Check (`arxiv.org/abs/1604.01757` & `1604.01757.src`):**
   - Confirmed sole arXiv version `[v1]`.
   - Verified verbatim `1604.01757.src` lines 1552–1578 (`sec:pspace`, `SteindlPhD2015` cited for zero-free without identity, followed by open `prb`s for adjoined identity, completely regular case, and $S = \mathcal{M}(\mathbb{Z}_2; \{1,2\}, \{1,2\}; \left(\begin{smallmatrix} 1 & 1 \\ 1 & c \end{smallmatrix}\right))$).

2. **Competing AI Conjecture Repos & Local Snapshots:**
   - Query: `.venv/bin/python tools/novelty_grep.py "1604.01757" "Steindl" "Rees matrix" "completely regular" "subpower membership" "S1446788718000010"` (sweeping `1,991` files in `watch/snapshots/`, incl. `1,908` cataloged GitHub repos / `1,685` tree+README snapshots / `248` `mathesis-papers/*` repos, ECCC, HexagonMath, Papex).
   - Result: `15 lines across 4/1991 files`, strictly `watch/snapshots/arxiv/` citation-cache metadata for this same target slug (`citing_papers.{json,md}`, `last_sweep_report.json`, `state.json`). Zero competing AI solutions.

3. **`isitsolved.com` Live Index:**
   - Query: `.venv/bin/python tools/isitsolved_watch.py query "Steindl" "Rees matrix" "subpower membership" "completely regular"`.
   - Result: `{}` (`0` hits) for `"Steindl"` and `"subpower membership"`; `1` unrelated report hit on `"matrix"` (`028cefb2b74c` MathOverflow icosahedron/Atiyah); unrelated graph-regularity hits (`open: 14, outclaim: 3, report: 17`) on `"completely regular"`.

4. **Citation Graph Checks via OpenAlex (2016–2026):**
   - **Steindl (2018/2019)** (`10.1017/S1446788718000010`, OpenAlex `W2341420865`, `cited_by_count = 4`):
     1. Steindl (2017), *"The subpower membership problem for bands"* (`10.1016/j.jalgebra.2017.06.034`, `W2337170565`, `cited_by = 8`).
     2. Shriner (2018), *"Hardness results for the subpower membership problem"* (`10.1142/s0218196718500339`, `W2737801806`, `cited_by = 3`).
     3. Mayr & Szendrei (2021), *"Algebras from congruences"* (`10.1007/s00012-021-00740-7`, `W2978639611`, `cited_by = 4`/`5`).
     4. Fleischer, Stober, Thumm & Weiß (ICALP 2025, `10.4230/lipics.icalp.2025.156`, `W7110243512`, `cited_by = 3`, `arXiv:2502.10103`).
   - **Bulatov, Kozik, Mayr & Steindl (2016)** (`10.1142/s0218196716500612`, `W2315867495`, `cited_by = 11`): all indexed citers checked (`10.23638/dmtcs-21-3-22`, `10.23638/lmcs-15(1:11)2019` Bulatov–Mayr–Szendrei `W2791126244`, `10.1007/s00012-017-0476-6`, `10.1016/j.jalgebra.2017.06.034`, `10.4230/lipics.icalp.2025.156`, `10.1007/s00012-021-00740-7`, `10.1017/s1446788718000010`, `10.1142/s0218196718500339`, `10.4230/lipics.icalp.2021.2`, `arXiv:2309.17042`).
   - **Downstream 2025–2026 citers of ICALP 2025 (`W7110243512`) and Mayr–Szendrei (`W2978639611`):**
     - Stober, Thumm & Weiß (STACS 2026, `10.4230/lipics.stacs.2026.80`, `arXiv:2601.04747`).
     - Trevor Jack (2026, *Inf. Comput.* `10.1016/j.ic.2026.105450`, *"On the complexity of properties of partial bijection semigroups"*).
     - *ACM SIGACT News* Technical Report Column 1 (2025, `10.1145/3785512.3785515`); Mayr–Szendrei–et al. / ICALP 2025 track (`10.4230/lipics.icalp.2025.161`).

5. **arXiv Full-TeX Unpacked Source Inspection (`tools/arxiv_fetch.py eprint`):**
   - Inspected regex matches for `rees|completely regular|completely simple|steindl|1604.01757|subpower|smp\b|open\b|adjoined identity` across:
     - `2502.10103` (Fleischer–Stober–Thumm–Weiß ICALP 2025, `47` hits; directly inspected §Discussion lines `2247–2295` and `Steindl19` citation at line `598`),
     - `2505.09303` (Mayr *Semigroup Forum* 2026, `38` hits — commutator theory of semigroups with completely simple ideal, zero `SMP` hits),
     - `2601.04747` (Stober–Thumm–Weiß STACS 2026, `18` hits — SLP compression & Cayley-table pseudovariety membership, not `SMP`),
     - `2509.19216` (Thumm 2025, `16` hits — almost completely regular identities / free objects, not `SMP`),
     - `2201.02375` (Steindl 2024, `19` hits — finitely related semigroups & nilpotent monoids, not $\mathcal{M}(G; I, \Lambda; P)^1$ `SMP`).

6. **Web Search (`search_web`):**
   - Queries: `"subpower membership" ("completely regular" OR "Rees matrix") ("Steindl" OR "Mayr" OR "Fleischer" OR "Stober" OR "Thumm" OR "Weiss" OR "Kompatscher")`; `("1604.01757" OR "S1446788718000010") ("completely regular" OR "Rees matrix" OR "open")`; `("subpower membership" "completely regular") OR ("subpower membership" "Rees matrix") 2024 OR 2025 OR 2026`; `"On the complexity of properties of partial bijection semigroups" OR ("Rees matrix" "subpower membership" "Z_2")`.

---

## 2. Near-Misses & Why None Settle the Target Statement

| Near-Miss | Relation | Why It Does NOT Settle $\mathrm{SMP}(\mathcal{M}(G; I, \Lambda; P)^1)$ / $\mathrm{SMP}(S^1)$ |
|---|---|---|
| **Steindl (`arXiv:1604.01757v1` / *JAMS* 2019)** | Dichotomy for combinatorial Rees matrix semigroups and trichotomy (`P`/`NP`-c/`PSPACE`-c) with adjoined identity; notes zero-free without `1` is in `P` (`SteindlPhD2015`). | Explicitly leaves Rees matrix semigroups with non-trivial $G$ + adjoined identity (even the completely regular 9-elt $S^1$ with $G=\mathbb{Z}_2$) open (`lines 1565–1578`). |
| **Steindl (2017, *J. Algebra*, `1604.01014`)** | $\mathrm{P}$ vs. $\mathrm{NP}$-complete dichotomy for **bands** (idempotent semigroups, trivial subgroups $|G|=1$). | Does not cover non-band completely simple semigroups ($|G| > 1$); $S^1$ is not a band and has non-trivial $\mathcal{H}$-classes $\cong \mathbb{Z}_2$. |
| **Fleischer, Stober, Thumm & Weiß (ICALP 2025, `2502.10103`)** | $\mathrm{NC}$ vs. $\mathrm{PSPACE}$-complete dichotomy for **inverse semigroups** (strict inverse vs. $B_2^1$ division); cites `Steindl19` at line `598`. | Only treats inverse semigroups (commuting idempotents). $S^1$ has $4$ non-commuting idempotents in $S = \mathcal{M}(\mathbb{Z}_2; \{1,2\}, \{1,2\}; P)$, so $S^1$ is not inverse. |
| **Mayr (2026, *Semigroup Forum*, `2505.09303`)** | Characterizes solvability/nilpotency/supernilpotency for semigroups with completely simple ideal. | Structural commutator theory; `0` occurrences of `SMP` or `subpower`. |
| **Stober, Thumm & Weiß (STACS 2026, `2601.04747`) & Thumm (`2509.19216`)** | SLP compression & Cayley-table pseudovariety membership for completely regular / almost completely regular pseudovarieties. | Different problem (`Memb` in Cayley-table model / SLP length), not subpower membership $\mathrm{SMP}(S^1)$. |
| **Jack (2026, *Inf. Comput.*, `10.1016/j.ic.2026.105450`)** | Complexity of testing properties (idempotents, completely regular elements) in partial bijection / inverse semigroups. | Restricted to partial bijection (inverse) semigroups and property testing, not $\mathrm{SMP}(\mathcal{M}(G; I, \Lambda; P)^1)$. |
| **Bulatov, Mayr & Szendrei (LMCS 2019, `10.23638/lmcs-15(1:11)2019`)** | $\mathrm{SMP}$ in $\mathsf{P}$ (or $\mathsf{NP}$) for finite algebras with a **cube term** / Mal'cev condition. | $S^1$ fails to have a cube term / Mal'cev polymorphism (a non-band Rees matrix monoid is not congruence-permutable / has non-abelian absorbing/zero-free obstructions outside cube-term varieties). |

---

## 3. Scope Not Covered / Limitations

- **API rate limit:** OpenAlex returned `HTTP 429` when querying broad keyword searches beyond `10.1017/S1446788718000010` during the first script pass (mitigated by direct OpenAlex DOI lookups and `citing_papers` queries on all key DOIs, plus full `.src` TeX inspection of all 2022–2026 arXiv preprints).
- **Unopened paywalled PDFs / thesis:** Full publisher PDFs behind paywalls (*J. Aust. Math. Soc.* `10.1017/S1446788718000010`, *J. Algebra* `10.1016/j.jalgebra.2017.06.034`, *IJAC* `10.1142/s0218196718500339`, *Algebra Universalis* `10.1007/s00012-021-00740-7`, *Inf. Comput.* `10.1016/j.ic.2026.105450`) and Steindl's 2015 JKU Linz PhD thesis PDF were not opened directly; assessment uses `arXiv:1604.01757v1` and other `.src` preprints + OpenAlex/web search.
- **Unindexed literature:** Unpublished preprints, workshop notes, or non-English papers not indexed in arXiv, OpenAlex, Semantic Scholar, Google Search, or tracked GitHub repositories.
