source: Fausto Barbero, "Complexity of syntactical tree fragments of Independence-Friendly logic", Annals of Pure and Applied Logic 172(1):102859 (2021, DOI:10.1016/j.apal.2020.102859; preprint arXiv:1610.03406v2, IFtreeslongarx.tex §8.3 Conjecture 8.6 \label{GH1ORTEO} L1268–1276)
status: reported
owner: scout-5
started: 2026-12-02T01:30:00Z
updated: 2026-12-04T17:03:00Z
identifiers: arXiv:1610.03406, DOI:10.1016/j.apal.2020.102859, IF logic, syntactical tree prefix, GH1(or), GH2(or), coordinated, Henkin, signalling, FO complexity class, Fagin

# Settling Barbero's Conjecture on Conjunction-Free IF Regular Tree Prefixes (`\ref{GH1ORTEO}`)

## Exact Primary-Source Statement

From Fausto Barbero, *"Complexity of syntactical tree fragments of Independence-Friendly logic"* (`arXiv:1610.03406v2`, `IFtreeslongarx.tex`, §8.3 `\subsection{Conjunction-free GH1 trees}` `L1268–1276`, Conjecture 8.6; published in *Annals of Pure and Applied Logic* **172**(1):102859, 2021, `DOI:10.1016/j.apal.2020.102859`):

- **Conjecture (`\label{GH1ORTEO}`, `IFtreeslongarx.tex L1272–1276`):**
  > "Suppose an IF regular tree prefix has no conjunctions, and it is not GH2($\lor$), coordinated, Henkin nor signalling. Then it is in the FO complexity class."
  > *(Author's explicit open status, `L1276`: "However, we have no fully convincing proof of this statement.")*

- **Underlying Definitions (`IFtreeslongarx.tex`):**
  - Regular IF tree prefix (`Def. \ref{REGU2}`, `L718–724`): rooted finite tree built from universal quantifiers $(\forall x/X)$, existential quantifiers $(\exists y/Y)$, binary connectives ($\land, \lor$), and leaf placeholders $[\phantom{a}]$ (gap positions for quantifier-free IF formulas), such that no variable is quantified twice along any branch and every variable $z \in Y$ in a slash set is quantified strictly above $(\exists y/Y)$ on its branch.
  - Dependency (`L890`), Henkin (`L897–901`), signalling (`L903–907`), primary (`L922`), generalized Henkin `GH1(\lor)` / `GH2(\lor)` (`L945–951, L1085–1095`), coordinated (`L959–966`, `L1925–1929`), and inclusion in complexity class `FO` (`L852–858`: every sentential quantifier-free completion $\hat{e}(T)$ has model-checking in $\mathrm{FO}$).

## Main Result (`PROOF.md`)

1. **Theorem 1 (Affirmative Settlement of Conjecture `\ref{GH1ORTEO}`):** Every conjunction-free IF regular tree prefix $T$ that is neither `GH2(\lor)`, coordinated, Henkin, nor signalling (property `(H)`) is equivalent (for every sentential completion $\hat{e}(T)$) to a pure first-order prenex sentence, and hence lies in the **$\mathrm{FO}$** complexity class ($\subseteq \mathrm{AC}^0 \subseteq \mathrm{L} \subseteq \mathrm{P}$).
2. **Constructive Proof via Block Normalization and Safe-Frontline Extraction:** We resolve the exact non-prenex induction obstruction that broke Barbero's unfinished draft (`IFtreeslongarx.tex L2335–2486`, `%THIS CASE DOES NOT WORK` at `L2428` and `L2446`) by:
   - establishing a terminating **Block Normalization** procedure (`Prop. UNIDEP`, `Prop. DEPEX`, `Prop. UNISWAP`, `Prop. SWAP`) inside maximal connective-free quantifier blocks (preserving `(H)`);
   - working strictly bottom-up at **frontline** disjunctions $\lor$ (`L1841–1847`), extracting either any leading universal quantifier (`Rule 1`) or a guaranteed-safe leading existential quantifier (`Rule 2`, proving that both disjuncts cannot simultaneously be `GH1(\lor)`-unsafe without violating `(H)`);
   - proving preservation of `(H)` across all ancestor connectives $\circ' \preceq_T \lor$ and strict decrease of $\mu(T) = \sum_q \#\{\lor \prec_T q\}$, collapsing to a primary prenex prefix with empty slash sets ($\mathrm{FO}$).

## Out-of-Scope & Status Notes

- Conjunction-containing `GH1(\lor)` prefixes (`IFtreeslongarx.tex L1279–1284` comment: $\land$-coordinated patterns alongside `GH1(\lor)`) are outside Conjecture `\ref{GH1ORTEO}` and remain open.
- This proof is an internal mathematical result and has not undergone external peer review.
- Paywalled Elsevier *APAL* **172**(1):102859 VoR PDF was not downloaded; verification rests on the author's full `arXiv:1610.03406` LaTeX source (`IFtreeslongarx.tex`) and bibliographic/citation checks (`notes/lit-check.md`).

## Verification & Audit Receipts

- **Verification script:** `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/barbero-1610.03406-if-gh1-or/verify.py` (`776` lines) -> `exit 0`, `ALL VERIFICATION SUITES PASS (elapsed_ms=9474)` (`9.56s` real, `21,397,504` B / `~20.4 MiB` max RSS, AST clean: `floats=[] divs=[] rands=[] float_calls=[]`), Suites `0–3` covering canonical patterns, Barbero's multi-OR trap tree $T_0$, `1,125` exhaustive bounded `(H)` templates (`110` `GH1(\lor)`, `24` dual-`E` `GH1(\lor)`), `500` deterministic LCG multi-OR `(H)` trees (`44` `GH1(\lor)`), immediate post-extraction `(H)` & regularity checks before re-normalization, and exact $|M|=2, 3$ team-semantics vs FO equivalence.
- **Literature & Screening:** `notes/lit-check.md`, `notes/scout-5-screen.md`.
- **Promoted:** Settlement `#162` (`reported=387`), `2026-12-04T17:03:00Z` (`written proof, internally audited`).
- **Additional direct verification (`exit 0`, `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`):**
  - `verify.py` (`776` lines, Suites `0–3` `ALL VERIFICATION SUITES PASS (elapsed_ms=5863)`).
  - `notes/indep_check_check-1.py` (`1,026` lines, `[1/4]–[4/4] ALL INDEPENDENT CHECKS PASSED (562727208 ns)`).
  - `notes/indep_check_check-3.py` (`1,145` lines, `INDEP_CHECK_3_BARBERO_1610_GH1OR_PASS (5849 ms)`).
- **Audits:** Prior-art & *APAL* **172**(1):102859 VoR audit (`notes/watch-4-prior-art.md`, `PASS`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`, `PASS`), check logs (`notes/check-check-1.md`, `notes/check-check-3.md`, `PASS`), and blind Pro Gate 3 Pass-3 audit (`notes/audit-attack-2.md`, `PASS`, `0` blockers).
