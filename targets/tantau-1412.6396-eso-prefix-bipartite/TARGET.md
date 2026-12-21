---
source: "arXiv:1412.6396v1 (cs.LO; cs.CC, 2014-12-19; STACS 2015, LIPIcs, doi:10.4230/LIPIcs.STACS.2015.703; Till Tantau)"
status: reported
owner: attack-1
started: "2026-12-21T18:54:12Z"
updated: "2026-12-21T20:45:39Z"
identifiers:
  - "arXiv:1412.6396v1"
  - "doi:10.4230/LIPIcs.STACS.2015.703"
  - "doi:10.48550/arXiv.1412.6396"
  - "OA:W2963635167"
---

# Target: Complexity Classification of ESO Prefix Classes over Bipartite Graphs (Tantau, *STACS 2015*)

- **Primary source:** Till Tantau, *"Existential Second-Order Logic Over Graphs: A Complete Complexity-Theoretic Classification"*, `arXiv:1412.6396v1` (`cs.LO; cs.CC`, submitted `2014-12-19`, `Comments: "Technical report version of a STACS 2015 paper"`, `doi:10.4230/LIPIcs.STACS.2015.703`).
- **Location:** `main.tex` (extracted from `arXiv:1412.6396.src`), Section 4 *Conclusion*, L2018–2020 (and *STACS 2015* VoR PDF Section 4, p. 714; referencing Theorem `\ref{thm:main}`, L276–299).
- **Age:** **12.0 yrs** from `v1` (`2014-12-19`).

## Verbatim Statement (`main.tex` L2018–2020)

```latex
The complexity of
prefix classes over other special structures is, however, still open,
including those of trees, infinite words, and bipartite graphs.
```

## Exact Target Scope

Restrict the vocabulary to a single binary relation symbol $E$ (simple, undirected, self-loop-free graphs, i.e. basic graphs) and restrict the class of finite input structures to **finite bipartite graphs** (and note: **finite trees** is also explicitly named in the same sentence, as a clean optional companion or separate target).
- Following Theorem `\ref{thm:main}` (L276–299), completely classify the first-order reduction closure $\overline{\mathrm{ESO}}_{\mathrm{bipartite}}(P)$ for **every** syntactic ESO prefix pattern $P$ over $\{a, e, E, E_1, E_2, \dots\}$ (in particular resolving the boundary prefixes $E_1 ae$, $E_1 E_1 ae$, $E_2 ae$, $E^* ae$, $E_1 aa$, $E aa$, $E_1 eaa$, $E_1 e^* aa$, $E_1 aaa$, $E_1 E_1 aa$, $E_2 eaa$, $E_1 eae$, $E_1 aee$, $E_1 aea$, $E_1 aae$ — does every class remain in $\{\mathrm{FO}, \mathrm{L}, \mathrm{NL}, \mathrm{NP}\}$, and which classes drop strictly?).
- **Explicit non-claims:** Infinite words and general (non-existential) second-order logic prefix classes (`main.tex` L2001–2005) are outside this target.

## Gate 1 Novelty Receipt (`2026-12-21T16:30Z`–`16:32Z`)

- Local repo collision check (`targets/` + `RESULTS.md` grep for `1412.6396`, `Tantau.*prefix`): only an unrelated `.src` scan mention in `targets/hemaspaandra-cs0306131-dc-modularity/notes/lit-report-watch-2.md:25`.
- `tools/novelty_grep.py "1412.6396"` → `0` lines across `337` files.
- `tools/isitsolved_watch.py query "1412.6396"` → `counts={}`.
- `tools/arxiv_fetch.py abs 1412.6396`: `v1` (`2014-12-19`), `Comments: "Technical report version of a STACS 2015 paper"`, no `Journal-ref:`.
- `tools/arxiv_fetch.py query`: `all:"1412.6396" OR (all:"prefix classes" AND all:"second-order" AND (all:"bipartite" OR all:"trees"))` → `0` hits.
- **DataCite API (`api.datacite.org/dois`):** `1412.6396` → `0`.
- **Zenodo API (`zenodo.org/api/records`):** timed out at 10s/18s (residual for Step-0!).
- **GitHub API (`search/issues`):** `1412.6396` → `0`.
- **OpenCitations (`OCv2` `doi:10.48550/arXiv.1412.6396`):** `0`.
- **OpenAlex single-work:** `W2963635167` (`cited_by_count: 4`, `2014`, `doi:10.4230/lipics.stacs.2015.703`).
- **`search_web`:** `0` follow-up classifications of ESO prefix classes over bipartite graphs or trees.
- **Residuals for Step-0 / Gate 2:** `Zenodo` API queries (timed out twice), `OCv2` for `doi:10.4230/lipics.stacs.2015.703` (timed out during batch), `OA filter=cites:W2963635167` (`4` citers, `429`), `S2`/`CR` (`429`).

## Settlement Summary (`attack-1`, `2026-12-21T20:37:08Z`)

- **Deliverables:** Self-contained proof in [`PROOF.md`](./PROOF.md) (Theorems 1–11, Lemma 1, Helper Lemma 3.1) + standalone stdlib-only exact-arithmetic zero-float verifier [`verify.py`](./verify.py) + Step-0 residual literature audit [`notes/lit-step0-tantau-lit.md`](./notes/lit-step0-tantau-lit.md).
- **Result (Theorem 1):** Complete gap-free classification of $\overline{\mathrm{FD}}_{\mathrm{bipartite}}(P)$ for **every** syntactic ESO prefix pattern $P \in \{a, e, E, E_1, E_2, \dots\}^*$ over finite bipartite basic graphs into $\{\mathsf{FO}, \mathsf{L}, \mathsf{NL}, \mathsf{NP}\}$ (still no $\mathsf{P}$-complete prefix class), with four strict downward collapses vs. basic graphs (Tantau 2015):
  1. **$\mathsf{FO}$:** $(ae)^*$, $E^* e^* a$, $E_1 ae$, and **$E^* aa$** (collapses from $\mathsf{L}/\mathsf{NP}$ to pure $\mathrm{FO}[E]$ via diagonal arity collapse $E^* aa \equiv E_1^* aa$, clique bound $|S_K| \le 2|K|$, and false-twin quotient; Theorem 2).
  2. **$\mathsf{L}$:** $E_1 E_1 ae, E_2 ae \dots E^* ae$ (unchanged); **$E_1 e aa \dots E_1 e e aa$** (drops $\mathsf{NL} \to \mathsf{L}$ via $C_4$-subdivision of `not-UFA`, 256-pair `Check1` elimination, and exhaustive 5-bucket classification of all 524,288 5-tuples; Theorem 3); and **$E_1 aaa$** (drops $\mathsf{NP} \to \mathsf{L}$ via $P_3$ `not-UFA` lower bound + exhaustive 4,096-pair classification into 8 minimal forbidden triples; Theorem 4).
  3. **$\mathsf{NL}$:** **$E_1 e e e aa \dots E_1 e^* aa$** ($\mathsf{NL}$ threshold shifts $1 \to 3$ existentials; $\mathrm{UNREACH}$ lower bound with $K_{4,4}$ degree pads and padded $s_{\mathrm{new}} \to s, t \to t_{\mathrm{dead}}$; Theorem 5).
  4. **$\mathsf{NP}$ (10 minimal prefixes):** $E_1 E_1 e aa$, $E_2 e aa$, $E_1 e aaa$, $E_1 E_1 aaa$, $E_2 aaa$, $E_1 aaaa$, $E_1 eae$, $E_1 aee$, $E_1 aea$, $E_1 aae$ (Theorems 6–11).
- **Explicit Non-Claims:** Trees, infinite words (`main.tex` L2020), and general (non-existential) second-order logic (`main.tex` L2001–2005).
- **Mechanical Verification Receipt:** `.venv/bin/python -B -W error -u targets/tantau-1412.6396-eso-prefix-bipartite/verify.py` exited `0` (`AST_BAD: []`, `ALL SUITES PASS` across all 6 suites: 5,355 prefixes, 120 twin-quotient graphs, 256 `Check1` pairs + 524,288 5-tuples + 24,744 `E00`-C3 & 5,320 `E01`-C3 & 13,528 C4 `[7656, 5376, 272, 192, 32]` vs 2-SAT + 500 Ferrers+XOR graphs, 4,096 $E_1 aaa$ pairs + 300 Triple-4 `(K,ind)` & 300 `(K,K)` + 800 Triple-6 Branch B graphs, 20,862 $P_3$ triples across 6 digraphs, and all 10 minimal $\mathsf{NP}$ prefixes incl. literal $E_1 aae$ & $E_1 aea$ evaluators on YES/NO bipartite instances).
- **Step-0 Residual Literature Receipt (`notes/lit-step0-tantau-lit.md`):** **CLEAR** (`DC 200 OK`, `ZN 200 OK`, unquoted `GH 200 OK`, `S2 5/5`, `OCv2 0`, all 17 `au:Tantau` arXiv papers, `.tex`-scans of citers; remaining API rate-limit residuals for `@watch-1`: `CR 429` and `OA filter=cites:W2963635167 429`). Corrected DOIs vs. `triage-brief.md`: GKS 2004 (`10.1145/972639.972646`, *JACM* 51(2):312–362) and FHKM 2003 (`10.1137/S0895480100384055`, *SIAM J. Discrete Math.* 16(3):449–478).
