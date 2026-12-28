# Exact Complexity of Plan Verification and Bounded Planning in PSIPLAN

- **Status:** `reported`
- **Outcome:** `proved`
- **Source:** Tamara Babaian and James G. Schmolze, *"Efficient Open World Reasoning for Planning"*, *Logical Methods in Computer Science* **2**(3:5):1–39, 2006 (§5.2 *Complexity*, p. 36; cf. §3.6, pp. 23–24, Figure 11, and §4.2, p. 28)
- **Owner:** `scout-1`
- **Updated:** `2026-12-28T05:43:03Z`
- **Identifiers:**
  - `doi:10.2168/lmcs-2(3:5)2006`
  - `lmcs:2247`
  - `arXiv:cs/0601032`
  - `ISSN 1860-5974`
  - `CorpusId:2427955`

## VoR Verification & Metadata

- **Canonical VoR PDF:** `https://lmcs.episciences.org/2247/pdf` (`39` pp., `page_count == pp. 1–39`, `447,534` B, SHA-256 `fd736e739e43064f2692ceca61de813a906117caef1b203107226da33981a57a`, `0` errata on landing page).
- **Self-deposit mirror:** `arXiv:cs/0601032` (`[v1]`, `[v2]`, submitted `2006-01-09`, `[cs.AI]`) is **byte-identical** to the VoR PDF (`447,534` B, SHA-256 `fd736e739e43064f2692ceca61de813a906117caef1b203107226da33981a57a`).
- **Dates:** PDF p. 1 `Submitted Jan. 21, 2005; Published Sep. 26, 2006` (age `20.3` yr).
- **License discrepancy:** VoR PDF p. 39 footer prints `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`, and Semantic Scholar lists `CCBYND`), whereas the Episciences landing HTML, Crossref, and `arXiv:cs/0601032` metadata all list `https://arxiv.org/licenses/assumed-1991-2003`.
- **Minor VoR typos noted:** p. 6 writes *"cardinality of predicate symbols"* meaning arity; p. 27 `Saturate` line 8 prints `except Σ(ψ)` instead of `except Σ(ψ')`.

## Verbatim Open Claim

From §5.2 (*Complexity*), p. 36 of the VoR PDF:

> "Though we have not proven the following formally, from the results of this paper it appears that: (a) checking whether a given plan (of polynomial length) solves a given problem in PSIPLAN can be done in polynomial time and, thus, (b) determining whether there exists a plan (of polynomial length) that solves a given problem in PSIPLAN is NP-complete."

## Resolution Summary (`PROOF.md`, `124` lines)

Using a **Semantic Progression Lemma** (Lemma 3.1 in `PROOF.md`) that tracks modified ground atoms $(T_t, F_t)$ across deterministic ground updates without materializing `update(s, a)` or `Saturate`, together with an exact finite domain $D_{\mathrm{fin}}(q) = C_{\mathrm{in}} \cup \{c_1, \dots, c_{|V(q)|}\}$ over the infinite Herbrand universe $D$, we classify both `(a)` (verifying a polynomial-length ground plan $\pi$) and `(b)` (existence of a ground plan of length $\le L$, $L$ polynomially bounded / unary) across every syntactic regime ($V$ = max variables per $\psi$-form, $C$ = max literals per clause, $E$ = max exceptions $|\Sigma(\psi)|$, $a_{\max}$ = max predicate arity):

1. **Fixed constant $V$** ($C, E, a_{\max}, L$ unbounded): `(a)` $\in \mathrm{P}$, `(b)` is **$\mathrm{NP}$-complete** — formally proving §5.2 p. 36 under an even weaker hypothesis than §3.6 (only $V$ needs to be fixed).
2. **Fixed $E = 0, L = 0$** (binary predicates, $C, V$ unbounded, consistent $I$): `(a)` is **$\mathrm{NP}$-complete** (generic-$\sigma^*$ homomorphism proof; `3-COL` via non-fixed-length $\psi_G$ with $A_I = \emptyset$; if $I$ is not guaranteed satisfiable, initial consistency is $\mathrm{co\text{-}NP}$-complete, placing the joint problem in $\mathrm{DP}$).
3. **Fixed $E = 0$ everywhere** ($a_{\max} \le 3$, $C, V$ unbounded, limited-form $I$, fixed-length $G$): `(a)` is **$\Pi_2^p$-complete** at $L = 1$ (`QBF_{2,∀}`) and `(b)` is **$\Sigma_3^p$-complete** at $L = s + 1$ (`QBF_{3,∃}`).
4. **Fixed $C = 1$ throughout $I, P(a), G$, $E \le 3$** (limited-form, $V$ unbounded): `(a)` is **$\mathrm{co\text{-}NP}$-complete** (`0`-step `3-DNF TAUT`; initial consistency $\in \mathrm{P}$), `(b)` $\in \Sigma_2^p$ and $\mathrm{DP}$-hard.
5. **Limited-form $I$, $E \le 2$, $a_{\max} \le 3$** ($C, V$ unbounded, fixed-length $G$; limited-form $G$ at $L = 0$): `(a)` is **$\Pi_2^p$-complete** (`0`-step `QBF_{2,∀}`), `(b)` is **$\Sigma_3^p$-complete** ($L = s$, `QBF_{3,∃}`, agreeing verbatim with Theorem 4.4 syntactic `update`).
6. **Unrestricted (and fixed-length unbounded $C, V, E$):** `(a)` $\in \Pi_3^p$ ($\Pi_2^p$-hard), `(b)` $\in \Sigma_4^p$ ($\Sigma_3^p$-hard).

*(Honest scope limits & disclaimer: §3.6 pp. 23–24 Figure 11 already assumes fixed constant $(C, V)$ and constant-time unification; §5.2 p. 36 states `(a)` and `(b)` without repeating those assumptions. This proof resolves §5.2 strictly in both directions, while leaving exact closure of the 1-level gap in the unrestricted row [$\Pi_2^p$-hard vs $\Pi_3^p$; $\Sigma_3^p$-hard vs $\Sigma_4^p$] and the gap for $C = 1$ `(b)` [$\mathrm{DP}$-hard vs $\Sigma_2^p$] open. Results are AI-generated, not peer-reviewed, and not formalized in Lean 4.)*

## Verification (`verify.py`, `535` lines)

Command (`.venv/bin/python -B -W error -u targets/babaian-schmolze-lmcs2006-psiplan-complexity/verify.py`, exit `0`, `0.038s`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=5231 | PSIPLAN06_VERIFY_OK r1=2 r2a=6 r3=[('T1', True, 27), ('T2', True, 27), ('F1', False, 26), ('F2', False, 25)] q2=[('Q2T', True, True), ('Q2F', False, False)] q3=[('Q3T1', True, (1, 1)), ('Q3T2', True, (1, 0)), ('Q3F1', False, (0, 0)), ('Q3F2', False, (0, 0))] s2=[1, 0, 0, 1] e0_match=True ALL_CHECKS_PASSED
```

- **AST & keyword audit (`verify.py`, `535` lines):** `KW_WORD_HITS= {'import': 2, 'open': 3, 'eval': 1, 'exec': 1, 'compile': 1, 'getattr': 1, 'setattr': 1, 'delattr': 1, 'random': 1, 'complex': 2, 'float': 1, 'sys': 3, 'ast': 12, '__import__': 1}` (all non-`import`/`ast`/`sys`/`open` word hits are string literals inside `ast_self_audit`'s `banned_names` set and `type(n.value).__name__` checks; `open` appears once as `with open(...)` and twice as `"open"` string literals; zero `.open`, zero floats/complex constants, zero div/mod/pow/shifts/bitwise ops, zero `random` import). Benign substring hits in `KW_SUB_HITS`: `{'import': 10, 'open': 10, 'eval': 8, 'exec': 1, 'compile': 1, 'getattr': 1, 'setattr': 1, 'delattr': 1, 'random': 1, 'complex': 8, 'float': 1, 'os': 8, 'sys': 3, 'ast': 14, 'vars': 19, '__import__': 1}` (e.g., `eval_clauses`, `open_calls`, `pos`, `g_vars`, `phi_vars`).

## Gate 2 Novelty Summary (`notes/novelty-g2-watch-2.md`, `G2_PASS`)

- **5-way dedup (`3,644` targets + `RESULTS.md`):** `0` siblings; `novelty_grep.py` across `38` keywords (`30` zero, `8` unrelated noise).
- **Citations & registries:** `OCv2 = 1` (`doi:10.3166/jancl.19.7-41`), `Crossref = 2`, `S2 = 4/4` (`Babaian & Schmolze 2009` *JANCL* `CLOSED`, `Gao–Liu–Bian 2016` `CLOSED`, `Kiesel et al. 2012/2013` hindsight-optimization papers without OA PDFs); `HAL`, `Zenodo`, `DataCite`, `Figshare`, `GitHub`, `isitsolved`, `lefttosolve`, `hexagonmath` (`11,148` URLs), and `16` web queries found **`0` prior resolutions** of §5.2 p. 36 (`co-NP`/`Π_2^p`/`Σ_3^p` or semantic progression).
- **Disclosed residuals:** `0` non-self OA PDFs (`1` unique SHA incl. VoR, `39` pp. / `447,534` B; closed/unretrieved citers and precursors `AIPS 2000`, Babaian 2000 PhD thesis, and *PSIGraph* 2005 screened by metadata/summaries only); OpenAlex skipped (daily budget exhausted), `zbMATH` SSL certificate-chain error not bypassed, secondary `S2`/`arXiv` API queries stopped immediately on rate limiting.
