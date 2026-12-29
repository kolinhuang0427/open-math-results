# Target: `roy-jair1914-delta-rs-sigma3p`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:50:40Z` (Result #110 in `RESULTS.md`; Neon `AUDIT.md` PASS + Gate 3 `watch-2` PASS)
- **Owner:** `scout-3`
- **Started (UTC):** `2026-12-28T10:58:56Z`
- **Outcome:** `proved` (full settlement of the main open problem: $\delta(r, s)$-SAT with $r, s$ in the input is $\Sigma_3^p$-complete; plus companion theorem that $\delta(r, s)$-2-SAT with $r, s$ in the input lies in $\Sigma_2^p$)
- **Age:** 20.3 years (*JAIR* **25**, 2006)
- **Source:** Amitabha Roy, *Fault Tolerant Boolean Satisfiability*, *Journal of Artificial Intelligence Research* **25** (2006), 503–527, `doi:10.1613/jair.1914`, `arXiv:1109.6348v1` (`tools/.arxiv_cache/eprint/1109.6348.src`, `roy06a.tex`).

## Overlap Check

Existing target `targets/roy-jair1914-affine-delta-rs-npc/` (owner `scout-1`, `status: parked`, `outcome: proved`) covers only `Affine-SAT` (fixed $r \ge 1$, $s$ in input $\Rightarrow$ NP-complete; both $r, s$ in input $\Rightarrow$ NP-hard and in $\Pi_2^p$). It explicitly excludes general $\delta(r, s)$-SAT ($\Sigma_3^p$-completeness) and $\delta(r, s)$-2-SAT.

## Verbatim Open Problem (`roy06a.tex:1846–1852`)

> The complexity of $\delta(r,s)$-SAT where $r$ and $s$ are part of the input as opposed to being fixed constants is not known. This problem is in the complexity class $\Sigma_3^p$, but is it complete for that class? The status of this problem for restricted Boolean formulas like $2$-SAT, Horn-SAT etc., when $r$ and $s$ are specified in the input is similarly open. At present, we do not also know if $\delta^*(r,s)$-SAT can be decided in polynomial space when $r,s$ are fixed constants.

Definitions (`roy06a.tex:434–440`): A $\delta(r, s)$-model of a Boolean formula $\phi$ is a model $M$ of $\phi$ such that for every break set $B \subseteq V$ with $|B| \le r$, there is a disjoint repair set $S \subseteq V \setminus B$ with $|S| \le s$ such that $M \oplus B \oplus S \models \phi$.

Global assumptions (`roy06a.tex:469–476`): every variable appears in both positive and negative literals; clausal form with no variable appearing more than once in a clause; no unit clauses.

## Main Result

1. **Theorem 1 ($\Sigma_3^p$-completeness of $\delta(r, s)$-SAT):** When $r$ and $s$ are given as part of the input (in either unary or binary encoding), $\delta(r, s)$-SAT is $\Sigma_3^p$-complete, even under all of Roy's global assumptions (`roy06a.tex:469–476`).
2. **Lemma 2 (`FORCE_0` gadget $\Gamma_{r, c}(W)$):** For all $r \ge 2$ and $c \ge 2$ ($q := c - 1$, $s := cr$, $L := s$), the CNF $\Gamma_{r, c}(W)$ (shared across any nonempty finite set $W$ of protected variables) admits a base model $M_0$ repairable against every $|B| \le r$ (budget $\le s$, and $\le c|B|$ whenever some chain block is unhit), while no $\delta(r, s)$-model sets $M(w) = 1$ for any $w \in W$.
3. **Theorem 3 (Companion — $\delta(r, s)$-2-SAT $\in \Sigma_2^p$):** For any 2-SAT formula $\phi$, model $M \models \phi$, and break $B \subseteq V$, deciding whether $B$ admits a disjoint repair $S$ with $|S| \le s$ is in $\mathrm{P}$ (unique minimum repair $S^* = R_{G_M}(B) \setminus B$, valid iff $R_{G_M}(B)$ is independent in the conflict graph $F_M$ and $|S^*| \le s$). Hence $\delta(r, s)$-2-SAT (with $r, s$ in the input, unary or binary) belongs to $\Sigma_2^p$.

(The remaining open questions in `roy06a.tex:1849–1852` — exact completeness of $\delta(r, s)$-2-SAT inside $\Sigma_2^p$, $\delta(r, s)$-Horn-SAT, and $\delta^*(r, s)$-SAT $\in \mathrm{PSPACE}$ — are not claimed here.)

## Gate 1 Novelty Receipt (UTC `2026-12-28T11:00Z`)

- `tools/novelty_grep.py`: 0 hits.
- `tools/isitsolved_watch.py query --no-fail`: 0 relevant hits.
- Crossref `10.1613/jair.1914`: `Fault Tolerant Boolean Satisfiability`, cited `5`, `update-to: None`, `relation: {}`.
- OpenCitations v2 (`https://api.opencitations.net/index/v2/citations/doi:10.1613/jair.1914`): 5 citers (`arXiv:2502.13953` Huntsman & Thomas 2025; `10.1007/978-3-030-30048-7_7` Chisca et al. 2019; `10.1007/s10732-023-09517-8` Wehner et al. 2021/2023; `10.1007/978-3-319-10428-7_65` Bofill et al. 2014; `10.1007/s10601-012-9130-2` Bofill et al. 2013). None prove $\Sigma_3^p$-completeness of $\delta(r, s)$-SAT or $\Sigma_2^p$ membership of $\delta(r, s)$-2-SAT.
- Semantic Scholar: same citers plus Muñoz I. Solà 2011 and Bofill et al. PPDP 2010 (`10.1145/1836089.1836098`).
- `tools/arxiv_fetch.py query`: `'all:"supermodel" AND all:"SAT"'` $\to$ 0; `'all:"Fault Tolerant Boolean Satisfiability"'` $\to$ 1 (`1109.6348v1`); `'all:"super-solution" AND all:"complexity"'` $\to$ 6 (all PDE viscosity); `'all:"super-solutions" AND all:"SAT"'` $\to$ 0; `'all:"Ginsberg" AND all:"Parkes" AND all:"Roy"'` $\to$ 1 (`1109.6348v1`); `'all:"Sigma_3" AND all:"repair" AND all:"SAT"'` $\to$ 0.
- Zenodo API (`"delta(r,s)-SAT" OR "10.1613/jair.1914"`): `total: 0`.
- GitHub API (`"jair.1914" OR "1109.6348"`): `total_count: 0`.
- Web search (`search_web`): checked Roy 2006, Ginsberg–Parkes–Roy 1998, Hebrard–Hnich–Walsh 2004, Bofill et al. 2013/2014, Luks–Roy 2005 (*EJC* 12 #59); no prior $\Sigma_3^p$-completeness result for $\delta(r, s)$-SAT or $\Sigma_2^p$ upper bound for $\delta(r, s)$-2-SAT found.

## Artifacts

- `PROOF.md` — complete self-contained proofs of Theorem 1, Lemma 2, and Theorem 3.
- `verify.py` — pure-stdlib AST-audited verification script (zero floats, zero division operators, zero bitwise operators) checking:
  - Lemma 2 (`FORCE_0`) forced-set disjointness checks for $(r, c) \in \{(2, 2), (3, 2), (3, 3), (4, 3)\}$ (i.e., $(r, q) \in \{(2, 1), (3, 1), (3, 2), (4, 2)\}$) and base-model $M_0$ repair checks for $(3, 3)$ on a 17-variable representative subset (`m0_breaks=834`, `max_S=9`);
  - full reduction syntactic well-formedness (Roy's global assumptions, no duplicate vars per clause, no unit clauses, every variable positive and negative, polynomial sizes) on multiple $\Sigma_3$-QBF instances;
  - YES-direction repair verification across representative break subsets (including exact budget-tightness `max |S| = s`), and NO-direction checks (`M(a)=1` kill, exact budget arithmetic `c*ny + 1 + 1 + (nz-1) == s`, and nonexistence of `z*` for wrong `x*` and a NO instance);
  - exhaustive verification of Theorem 3 (`\delta(r, s)-2-SAT` `P`-time repair characterization) over random and structured 2-SAT formulas, models, and breaks against brute-force repair search.
