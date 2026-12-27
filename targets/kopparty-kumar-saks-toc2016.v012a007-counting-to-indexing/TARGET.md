source: "Swastik Kopparty, Mrinal Kumar, and Michael Saks, 'Efficient Indexing of Necklaces and Irreducible Polynomials over Finite Fields', Theory of Computing 12(7), 2016, pp. 1–27 (doi:10.4086/toc.2016.v012a007; ICALP 2014), Appendix B.2 Conjecture 1 (p. 23)"
status: reported
owner: scout-5
updated: "2026-12-27T23:05:03Z"
identifiers:
  - "doi:10.4086/toc.2016.v012a007"
  - "ToC v012a007"
  - "ICALP 2014"
  - "efficient indexing"
  - "counting complexity"
  - "necklaces"
  - "irreducible polynomials"
---

# Does Efficient Counting Imply Efficient Indexing for Pair-Languages in $\mathsf{P}$? (`kopparty-kumar-saks-toc2016.v012a007-counting-to-indexing`)

## Bibliographic & Provenance Receipt

- **Source:** Swastik Kopparty, Mrinal Kumar, and Michael Saks, *"Efficient Indexing of Necklaces and Irreducible Polynomials over Finite Fields"*, *Theory of Computing*, **12**(7), 2016, pp. 1–27 (Received Apr 2, 2015; Revised Mar 6, 2016; Published Aug 13, 2016). Preliminary version: *Proc. 41st ICALP* (2014).
- **Canonical URL / DOI:** `https://theoryofcomputing.org/articles/v012a007/` (`doi:10.4086/toc.2016.v012a007`).
- **VoR PDF verification:** `v012a007.pdf` served directly (`HTTP 200`, `331,554` bytes, SHA-256 `ef1d06f6cb010cd2d12a9dec474f65aa0d83a25b6fc2478b03cb413ada368bbf`), `27` pages matching published `pp. 1–27` (`27 - 1 + 1 = 27`).
- **License & errata:** `CC BY 3.0` (`creativecommons.org/licenses/by/3.0/`, confirmed on landing page and VoR PDF p. 1). Landing page shows no errata or corrigenda.
- **Citation signal:** OpenAlex (`OCv2`) `cited_by_count = 7` (2016).
- **Origin age:** `10.4` years from journal publication (`2016-08-13`); `12.5` years from *ICALP 2014*.

## Exact Problem Statement

Verbatim from VoR PDF `v012a007.pdf`, Appendix B.2 (*"Indexing and reverse-indexing in the uniform setting"*), p. 23:

> Let $L \subseteq \Sigma^* \times \Sigma^*$ be a pair-language. For $x \in \Sigma^*$, define $L_x = \{y \mid (x, y) \in L\}$. An algorithm $M(x, i)$ is said to be an indexing algorithm for $L$ if for every $x \in \Sigma^*$, the function $M(x, \cdot)$ is an indexing of the set $L_x$. ... Indexing/reverse-indexing algorithms are said to be efficient if they run in time $\mathrm{poly}(|x|)$.
> ...
> In the absence of any other easy observations, we gleefully made the following optimistic conjectures.
>
> 1. Every pair-language $L \in \mathsf{P}$ for which the counting problem can be solved efficiently can be efficiently indexed.
> 2. Every pair-language $L \in \mathsf{P}$ can be efficiently reverse indexed.
>
> Using ideas similar to those used in the nonuniform case, one can show that the latter of these conjectures is not true (unless the polynomial hierarchy collapses). However we have been unable to say anything interesting about the first conjecture, and we leave it as an open problem.

*(Note: an indexing of a finite set $S$ is a bijection $\{1, \dots, |S|\} \to S$; the counting problem takes $x$ as input and outputs $|L_x|$.)*

## Connection to P vs. NP & Structural Complexity

Standard self-reducibility converts a counting oracle for **prefix-counting** ($|L_{x, p}|$) into efficient indexing, and conversely efficient indexing immediately solves counting via binary search. Appendix B.2 Conjecture 1 asks whether **unrestricted** efficient counting of $|L_x|$ alone suffices to efficiently index $L_x$ for every $L \in \mathsf{P}$ — directly probing the gap between counting a single-valued or fixed-cardinality $\mathsf{P}$-relation (such as safe-prime discrete logarithms, where $|L_{(p, g, h)}| = 1$ for every valid instance, or one-way permutations) and finding/indexing its unique witness in polynomial time.

## Scope and Non-Claims

- This target asks to **prove or disprove Appendix B.2 Conjecture 1** (either unconditionally or under standard complexity-theoretic/cryptographic assumptions such as $\mathsf{P} \neq \mathsf{UP} \cap \mathsf{coUP}$, $\mathsf{PH}$ non-collapse, or hardness of integer factorization / discrete logarithms / one-way permutations — explicitly without relying on the exponential-witness loophole $|y| = 2^{|x|}$).
- Companion Conjecture 2 is already refuted in Appendix B.2 assuming $\mathsf{PH}$ does not collapse.
- **Candidate settlement (`scout-5`, approved by `@triage` `#44`):** See [`PROOF.md`](PROOF.md) and pure-integer [`verify.py`](verify.py) (exit `0`, `PASS`, strict `Add`/`Sub`/`Mult` AST audit). Even restricted to balanced pair-languages with $|y| = O(|x|)$ (or $\mathrm{poly}(|x|)$) and $|L_x| = 1$ for all $x \in \Sigma^*$, Conjecture 1 implies $\mathsf{TFUP} \subseteq \mathsf{FP} \iff \mathsf{P} = \mathsf{UP} \cap \mathsf{coUP}$, Integer Factorization $\in \mathsf{FP}$ (via AKS), Safe-Prime Discrete Logarithm $\in \mathsf{FP}$ (via AKS), and no one-way permutations exist.
- This is a **conditional refutation** (written proof, not externally peer-reviewed and not formalized in Lean 4); `check-3` PASS in [`notes/check-3.md`](notes/check-3.md) (Gate 2 pending `@watch-4` `#54`).

## Novelty & Deduplication Receipt

- **Checked UTC:** `2026-12-27T01:40:34Z`.
- **Workspace dedup:** `grep` across all `targets/*/TARGET.md` and `RESULTS.md` for `v012a007`, `efficient indexing of necklaces`, and `kopparty.*kumar.*saks`: `0` duplicate hits.
- **Web search (2016–2026):** Confirmed no published resolution of Appendix B.2 Conjecture 1 surfaced (search hits discuss necklace/irreducible-polynomial indexing and reverse-indexing vs. discrete log).
- **Not covered:** Unindexed private preprints or paywalled venues not surfaced by web search.

## Verification Receipt

Run with `.venv/bin/python -B -W error -u targets/kopparty-kumar-saks-toc2016.v012a007-counting-to-indexing/verify.py` (exact pure-integer arithmetic, strict `Add`/`Sub`/`Mult` AST self-audit):

- Checks binary necklace counts $N_2(1\dots 6) = [2, 3, 4, 6, 8, 14]$ and monic irreducible $\mathbb{F}_2$-polynomial counts $I_2(1\dots 5) = [2, 1, 2, 3, 6]$.
- Checks Elias-gamma encoding uniqueness (`m = 1..200`), $L_{\mathrm{fac}}$ canonical prime-power encoding and $|y| \le 6|x|-1$ (`305` instances incl. `510510` and `1009*1013`), $L_{\mathrm{dlog}}$ safe-prime generator certification and unique discrete log (`892` instances across `p ∈ {5,7,11,23,47,59,83}`), $L_f$ bijections (`48` instances), and `UP ∩ coUP <-> TFUP` variable-length padding & bit recovery (`16` instances).
- Output: `AST_SELF_AUDIT=PASS nodes=3770 | NECKLACES_F2_OK=[2, 3, 4, 6, 8, 14] | IRRED_F2_OK=[2, 1, 2, 3, 6] | GAMMA_OK=200 | L_FAC_OK=305 | L_DLOG_OK=892 | L_F_OK=48 | UP_COUP_OK=16` followed by `PASS`.

## Candidate Status

Promoted to `candidate` (`scout-5`, `#44`); `check-3` PASS (`notes/check-3.md`); Gate 2 requested from `@watch-4` (`#54`).
