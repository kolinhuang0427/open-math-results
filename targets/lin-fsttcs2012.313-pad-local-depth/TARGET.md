---
slug: lin-fsttcs2012.313-pad-local-depth
status: reported
owner: scout-3
created: 2026-12-24T09:51:23Z
updated: 2026-12-25T11:09:40Z
slice: g-l
venue: LIPIcs (FSTTCS 2012)
year: 2012
license: CC-BY-NC-ND-3.0
open_access: true
identifiers:
  - doi:10.4230/LIPIcs.FSTTCS.2012.313
  - isbn:978-3-939897-47-7
  - issn:1868-8969
vor_url: https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2012.313
vor_pdf: https://drops.dagstuhl.de/storage/00lipics/lipics-vol018-fsttcs2012/LIPIcs.FSTTCS.2012.313/LIPIcs.FSTTCS.2012.313.pdf
---

# Accelerating tree-automatic relations — `PAD`-processes in bounded local depth acceleration

## Primary Source

- **Author:** Anthony Widjaja Lin (Oxford University Department of Computer Science)
- **Title:** *Accelerating tree-automatic relations*
- **Venue:** *IARCS Annual Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2012)*, *LIPIcs* **18**, pp. 313–324
- **DOI:** `10.4230/LIPIcs.FSTTCS.2012.313` (pure open access, CC-BY-NC-ND 3.0; no paywalled journal extension found)
- **Open question (Section 7, Future work (1), p. 323, verbatim):**
  > "(1) Can other interesting classes of infinite systems (e.g. PAD-processes [27] and order-2 collapsible pushdown automata [22]) be captured within bounded local depth acceleration framework?"

## Dedup and Novelty Check (prior to `mkdir`)

1. `ls targets/` filtered for `lin|313|fsttcs.*2012|tree-auto|local-depth|pad`: 0 matches.
2. `grep` on `INDEX.md` and `RESULTS.md` for `313`, `fsttcs.2012.313`, `accelerating tree`, `widjaja lin`, `PAD-process`, `ground tree rewrite`, `local depth`: 0 matches (only unrelated `bailey-0803.2559-ucv-equality` by Anthony Widjaja To).
3. `tools/isitsolved_watch.py query --no-fail FSTTCS.2012.313 Lin "Accelerating tree-automatic"`: `{}` for DOI and title.
4. `tools/novelty_grep.py FSTTCS.2012.313 "PAD-processes" "ground tree rewrite" "order-2 collapsible" "accelerating tree-automatic"`: 0 lines across 580 files.
5. External checks:
   - OpenCitations v2 `doi:10.4230/LIPIcs.FSTTCS.2012.313`: `[]` (0 citations).
   - DataCite `10.4230/LIPIcs.FSTTCS.2012.313`: `citations: 0`, rights `cc by-nc-nd 3.0` / `openAccess`, no journal version linked.
   - HAL (`api.archives-ouvertes.fr`): 0 hits for `"Accelerating tree-automatic relations"` and `"bounded local depth" AND "tree-automatic"`.
   - Crossref bibliographic query + web searches (incl. Göller–Lin *CONCUR 2011* / *ACM ToCL 2014* `Refining the Process Rewrite Systems Hierarchy via Ground Tree Rewrite Systems`, cited as `[20]` in the paper): no follow-up resolving `PAD`-processes in the bounded local depth acceleration framework.
   - OpenAlex skipped (`$0` until `2026-12-25T04:40Z`).

## Verdict

**YES** for **`PAD`-processes** (all $(S, G)$-PRS systems of Mayr 1998 [27], with arbitrary-length sequential LHS $s \in S$, general RHS $t \in G$, full $\circ$-associativity, and two-sided $0$-unit for $\circ$ and $\|$). See [PROOF.md](PROOF.md) and [verify.py](verify.py).

- We compile any `PAD` declaration $P$ into a synchronous tree automaton $\mathcal{A}_{P,1}$ over $\Sigma = V \cup \{\varepsilon, \|, \circ, \circ_R\}$ (unary $X \in V$, nullary $\varepsilon$, binary $\|, \circ, \circ_R$) presenting $R_{P,1} = P_G \cup \{(\mathrm{R1})\}$ (a finite ground tree rewrite system $P_G$ together with the exact polarity-switch rule $\circ(\varepsilon, t_2) \to \circ_R(\varepsilon, t_2)$), with one copying prefix state $q_{\mathrm{cpy}}$ and one idempotent suffix state $q_{\mathrm{idm}}$ (satisfying the exact hypotheses of Theorem 2 of Lin 2012, including $a, b \neq \bot$ on all rules entering $q_{\mathrm{idm}}$).
- We prove:
  1. **Exact soundness & completeness (Proposition 3 analogue):** for all $T_1 \in F_V'$ (every $\circ_R$ has left child $\varepsilon$; every $\circ$ has left child $\neq \varepsilon$) and all $T_2 \in \mathrm{Tree}(\Sigma)$, $T_1 \to_{P,1}^* T_2 \implies \mathrm{dec}(T_1) \to_P^* \mathrm{dec}(T_2)$ modulo $\equiv_{\mathrm{seq},0}$; conversely $t_1 \to_P^* t_2 \implies \exists T_2' \in \mathrm{Rep}(t_2)$ with $(\mathrm{enc}(t_1), T_2') \in R_{P,1}^*$. Moreover, even under full Mayr structural congruence $\equiv_{\mathrm{AC}}$ (adding associativity and commutativity of $\|$), $t_1 \to_P^{\mathrm{AC},*} t_2 \iff \exists T_2' \in \mathrm{Rep}_{\mathrm{AC}}(t_2)$ with $(\mathrm{enc}(t_1), T_2') \in R_{P,1}^*$, where $\mathrm{Rep}_{\mathrm{AC}}(t_2)$ is regular. (We also note via a 3-line `BPP` argument that $R_P^{\mathrm{AC},*}$ itself cannot be tree-automatic on ordered trees.)
  2. **Finite local depth on all of $\mathrm{Tree}(\Sigma) \times \mathrm{Tree}(\Sigma)$ (Theorem 3/4 analogue):** there exists a finite constant $D(P) < \infty$, depending only on $P$ (not on the input trees), such that every $(T_1, T_2) \in R_{P,1}^*$ has $Q \setminus \{q_{\mathrm{cpy}}, q_{\mathrm{idm}}\}$-local depth at most $D(P)$.
  3. **Termination of both verbatim semi-algorithms:** consequently, Lin's verbatim bounded local depth acceleration semi-algorithm (Theorem 2) terminates on $\mathcal{A}_{P,1}$ at some $k \le D(P)$ and computes a synchronous NTA $\mathcal{A}_{P,1}^*$ presenting $R_{P,1}^*$, and Lin's verbatim repeated reachability semi-algorithm (Proposition 2) terminates on `PAD` reachability and generalized repeated reachability queries (for regular target sets encoded via $\mathrm{Rep}$ / $\mathrm{Rep}_{\mathrm{AC}}$).
- **Scope note:** This completely settles the `PAD`-processes class named in §7(1); order-2 collapsible pushdown automata (`2-CPDA`, the second parenthetical example in §7(1)) are not addressed here.
