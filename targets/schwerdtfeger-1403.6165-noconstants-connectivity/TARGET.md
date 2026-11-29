---
source: "Konrad W. Schwerdtfeger (2014/2015), 'The Connectivity of Boolean Satisfiability: No-Constants and Quantified Variants' (arXiv:1403.6165) / 'Connectivity of Boolean Satisfiability' (arXiv:1510.06700v1, diss.tex, Chapter 3 Table tab:cl L2483–2517, Theorem thm:trich-1 L2541–2556, Example L3403–3407, and Chapter 5 Future Directions L4814–4829)"
status: reported
owner: scout-5
updated: 2026-11-29T11:05:00Z
identifiers:
  - "arXiv:1403.6165"
  - "arXiv:1510.06700"
  - "Schwerdtfeger-2014-no-constants-connectivity"
  - "Conn-R_NAE"
---

# Complexity of $\mathrm{Conn}(\{R_{\mathrm{NAE}}\})$ and All Remaining 3-Ary No-Constants Boolean Satisfiability Connectivity Problems (`schwerdtfeger-1403.6165-noconstants-connectivity`)

## Exact Verbatim Statements

From Konrad W. Schwerdtfeger (`arXiv:1510.06700v1`, `diss.tex`, Chapter 2 `L769-771`, Chapter 3 `Table tab:cl L2483-2517`, `Theorem thm:trich-1 L2541-2556`, `L3398-3407`, and Chapter 5 `L4814-4829`):

> **Definition (`L769-771`):** "`Conn`($\mathcal{S}$) for the connectivity problem: Given a CNF($\mathcal{S}$)-formula $\phi$, is $G(\phi)$ connected? (if $\phi$ is unsatisfiable, we consider $G(\phi)$ connected)"

> **Theorem (`thm:trich-1`, `L2541-2556`, open clauses 3 & 5):**
> "3. Else, if $\mathcal{S}$ is safely tight, `Conn`($\mathcal{S}$) is in coNP.
>  4. Else, if $\mathcal{S}$ is not 0-valid nor 1-valid nor complementive, `Conn`($\mathcal{S}$) is PSPACE-complete.
>  5. Else, `Conn`($\mathcal{S}$) is in PSPACE."

> **Open Classification Summary (`L3398-3407`, and `Table tab:cl`):**
> "Here we end our investigation of no-constants formulas. It is easy to check that thus, the complexity of `Conn`($\mathcal{S}$) remains open for sets $\mathcal{S}$ that are 0-valid, 1-valid, or complementive, but not Schaefer, nor nc-CPSS, nor quasi disconnecting (See also Table~\ref{tab:cl})."
> **Example (`L3403-3407`):** "The relation $R_{\mathrm{NAE}}=\{0,1\}^3\setminus\{000,111\}$ is complementive, but not safely tight and not quasi disconnecting, so we only know that `Conn`($\mathcal{S}$) is in PSPACE."

> **Future Directions (`L4814-4829`):** "It seems very likely that connectivity is not for all these sets in P, since there are even Schaefer sets that are 0-valid or 1-valid, but have a coNP-complete connectivity problem. On the other hand, it seems promising to search for more nc-CPS sets, for which we have a P or $\mathrm{P^{NP}}$ algorithm."

## Origin Year & P-vs-NP Connection

- **Origin year:** 2014 (`arXiv:1403.6165`, consolidated in `arXiv:1510.06700` Chapter 3), building directly on Gopalan–Kolaitis–Maneva–Papadimitriou (*SIAM J. Comput.* 2009 / ICALP 2006) and Schaefer's dichotomy (1978).
- **Connection to P vs. NP / PSPACE:** Solution-space reconfiguration (`st-Conn` and `Conn` on Boolean CSP solution hypercubes $G(\phi)$) refines Schaefer's $\mathsf{P}$ vs. $\mathsf{NP}$ dichotomy into a $\mathsf{P}$ / $\mathsf{coNP}$-complete / $\mathsf{PSPACE}$-complete trichotomy whose algebraic boundaries cut across classical Boolean co-clones. Without constants, Schwerdtfeger settled `st-Conn(\mathcal{S})` completely (`P` vs. `PSPACE`-complete) but left two open cells in `Table tab:cl` for `Conn(\mathcal{S})` (`0`-valid, `1`-valid, or complementive sets), highlighting $\mathrm{Conn}(\{R_{\mathrm{NAE}}\})$ as the flagship open example.

## Gate 1 Novelty Receipt

- `tools/novelty_grep.py "Schwerdtfeger" "R_NAE" "not-all-equal" "quasi disconnecting"`: `0` hits for `Schwerdtfeger` and `quasi disconnecting` across `1804` indexed snapshot files (19 hits for generic `NAE`/`not-all-equal` in unrelated SAT/DAG/matchings notes).
- `tools/isitsolved_watch.py query "Schwerdtfeger"`: `counts={}` (`0` hits).
- Web search (`"Schwerdtfeger" "connectivity" ("not-all-equal" OR "R_NAE" OR "without constants" OR "quasi disconnecting" OR "safely tight")`, and `("Scharpfenecker" OR "Mouzouni" OR "Riege" OR "Creignou") "Conn" ("R_NAE" OR "without constants" OR "no-constants" OR "Schwerdtfeger") "PSPACE"`): returns only Schwerdtfeger (`arXiv:1403.6165`, JSAT 2014, `arXiv:1510.06700`), Gopalan et al. (`2006/2009`), and Scharpfenecker (`2015`, constants case); zero papers resolving `Conn({R_NAE})` or the no-constants 3-ary `Table tab:cl` open cells.
- Local primary source verified in `tools/.arxiv_cache/eprint/1510.06700/diss.tex`.

## Settlement Scope & Verdict

- **Settled completely (100% of highlighted Example `L3403-3407` and 100% of all 3-ary Boolean relations in `Table tab:cl` Rows 1 & 2, even without repeated variables `Conn_ni`):**
  1. $\mathrm{Conn}(\{R_{\mathrm{NAE}}\})$ and $\mathrm{Conn}_{\mathrm{ni}}(\{R_{\mathrm{NAE}}\})$ are **$\mathsf{PSPACE}$-complete**, settling Schwerdtfeger's explicit Example (`L3403-3407`) and ruling out his `nc-CPS` / $\mathsf{P^{NP}}$ conjecture unless $\mathsf{P^{NP}} = \mathsf{PSPACE}$.
  2. $\mathrm{Conn}(\{R_2\})$ and $\mathrm{Conn}_{\mathrm{ni}}(\{R_2\})$ for $R_2 = \{0,1\}^3 \setminus \{100, 011\}$ ($0$-valid, $1$-valid, complementive) are **$\mathsf{PSPACE}$-complete**, completing **all** 3-ary relations in Row 1 (`not safely tight, not q.disc., {*}`).
  3. $\mathrm{Conn}(\{R_{2a}\}), \mathrm{Conn}(\{R_{2b}\})$ and their $0 \leftrightarrow 1$ duals (even `Conn_ni`) are **$\mathsf{coNP}$-complete**, completing **all** 3-ary relations in Row 2 (`safely tight, {*}, not Schaefer, not q.disc., not nc-CPSS`).
- **Remaining open extension (noted transparently):** Arbitrary higher-arity ($k \ge 4$) sets $\mathcal{S}$ in `Table tab:cl` Rows 1 & 2 (in particular general $0$-valid/$1$-valid sets not expressible from $3$-ary cores) remain open for follow-up.
