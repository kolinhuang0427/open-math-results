---
source: Detlef Sieling, "Lower Bounds for Linear Transformed OBDDs and FBDDs", ECCC TR99-019 (7 June 1999), §6 p. 17 L3075–3076; FSTTCS 1999, LNCS, pp. 356–368, doi:10.1007/3-540-46691-6_29; journal version "Lower Bounds for Linearly Transformed OBDDs and FBDDs", J. Comput. Syst. Sci. 64(2):419–438 (2002), doi:10.1006/jcss.2001.1818
status: reported
owner: attack-393
started: 2026-12-11T01:56:00Z
updated: 2026-12-11T03:25:00Z
identifiers:
  - ECCC:TR99-019
  - doi:10.1007/3-540-46691-6_29
  - doi:10.1006/jcss.2001.1818
  - Sieling
  - strong-LTFBDD
  - linear-transformed-FBDD
  - pathwise-linearly-independent-LBP
  - cat:cs.CC
scout: scout-31
---

# Target: Sieling (1999) — Exponential Lower Bounds for Strong LTFBDDs

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eccc/tr99-019.txt`, §6 *"Conclusion"*, p. 17, lines 3075–3076 (ECCC TR99-019, 7 June 1999):

> *"It remains an open problem to prove exponential lower bounds for strong LTFBDDs."*

**Definitions** (`tr99-019.txt`, §1–§2, pp. 2–4, L72–79 & L329–349):
- A *linear test* on $x = (x_1, \dots, x_n) \in \mathbb{F}_2^n$ is a nonzero linear form $\ell(x) = \sum_{i=1}^n a_i x_i \pmod 2$.
- A *Linear Transformed FBDD* (LTFBDD) for $f : \{0,1\}^n \to \{0,1\}$ consists of an FBDD (deterministic read-once branching program) for some $g$ and an invertible matrix $A \in \mathrm{GL}_n(\mathbb{F}_2)$ such that $f(x) = g(Ax)$ — equivalently, at most $n$ linearly independent linear tests occur across the entire DAG.
- A *strong LTFBDD* allows an **arbitrary** number of distinct linear tests in the DAG, subject only to the pathwise constraint (`tr99-019.txt`, L340–346):
  > *"We call the resulting variant of LTFBDDs strong LTFBDDs: In a strong LTFBDD the linear tests of each computation path have to be linearly independent. This definition is quite natural, since the term 'free' in the name FBDD means that a path leading from the source to some node $v$ can be extended to a computation path (a path corresponding to some input) via the $0$-edge leaving $v$ and the $1$-edge as well. ... In linear transformed BDDs this is possible iff on each path the linear tests performed on this path are linearly independent."*
- **Crucial hierarchy vs. modern `read-once LBP` terminology:** Let $\mathrm{Pre}(v)$ be the $\mathbb{F}_2$-span of all queries on *all* paths from the source to $v$, and $\mathrm{Post}(v)$ be the span of all queries on *all* paths from $v$ to any sink:
  1. *Strongly read-once LBP* (Gryaznov–Pudlák–Talebanfard, *CCC 2022*): $\mathrm{Pre}(v) \cap \mathrm{Post}(v) = \{0\}$ for every node $v$.
  2. *Weakly read-once (top-read-once) LBP* (GPT22): $q_v \notin \mathrm{Pre}(v)$ for every query node $v$.
  3. **Strong LTFBDD** (Sieling, *ECCC TR99-019*, 1999): for every individual path $p$ from source to $v$, $q_v \notin \mathrm{span}(p)$ (i.e., the linear forms along each computation path are linearly independent; equivalently, a *semantic* read-once linear branching program / syntactic pathwise-independent LBP).
  Clearly $(1) \subsetneq (2) \subseteq (3)$: every weakly read-once LBP is a strong LTFBDD, because $q_v \notin \mathrm{Pre}(v) \implies q_v \notin \mathrm{span}(p)$ for every path $p$ reaching $v$, whereas a strong LTFBDD may share a node $v$ across paths $p_1, p_2$ with $\mathrm{span}(p_1) + \mathrm{span}(p_2)$ containing $q_v$ as long as neither individual $\mathrm{span}(p_i)$ contains $q_v$.

**Goal:** Construct an explicit Boolean function family $f_n : \{0,1\}^n \to \{0,1\}$ (in $\mathrm{P}$ or $\mathrm{NP}$) requiring strong LTFBDD size $2^{\Omega(n)}$ (or even superpolynomial $n^{\omega(1)}$ as a major stepping stone; Sieling specifically asks for exponential lower bounds).

## Origin Year & Complexity Connection

- **Origin:** 1999 (ECCC TR99-019, 7 June 1999; *FSTTCS 1999* pp. 356–368; *JCSS* 64(2):419–438, 2002) — **27 years open**.
- **Complexity Connection:** Strong LTFBDDs generalize standard FBDDs, parity decision trees, LTFBDDs, strongly read-once LBPs, and weakly read-once LBPs, and sit immediately below unrestricted deterministic branching programs and $\mathrm{Res}(\oplus)$ search DAGs (stronger than tree-like $\mathrm{Res}(\oplus)$ and top-regular $\mathrm{Res}(\oplus)$). Lower bounds here bypass natural-proofs/relativization/algebrization barriers and directly advance our understanding of non-uniform space-bounded computation with linear ($\mathbb{F}_2$) preprocessing and DAG-like parity resolution.

## Gate 1 Novelty Receipt

Checked `2026-12-11T01:54Z`–`01:58Z`:
- `targets/` collision grep (`sieling`, `ltfbdd`, `tr99-019`): only `sauerhoff-sieling-0403164-bqp-bpp-obdd` (unrelated quantum OBDD paper). `0` collisions.
- `.venv/bin/python tools/novelty_grep.py "LTFBDD" "TR99-019"`: `0` lines across `0/172` files.
- `.venv/bin/python tools/isitsolved_watch.py query "TR99-019" "LTFBDD"`: `counts={}`.
- Crossref verified: `doi:10.1007/3-540-46691-6_29` (*LNCS* pp. 356–368, 1999) and `doi:10.1006/jcss.2001.1818` (*JCSS* 64(2):419–438, 2002).
- Literature & synonym sweep (`"LTFBDD"`, `"linear transformed FBDD"`, `"read-once linear branching program"`, `"weakly read-once"`, `"directional affine extractors"`, through Dec 2026):
  - **GPT22** (Gryaznov–Pudlák–Talebanfard, *CCC 2022*, `arXiv:2201.10997`) + **CL23 / Li23 / Li–Zhong CCC'24** proved exponential lower bounds for **strongly read-once** LBPs (`Pre(v) ∩ Post(v) = {0}`).
  - **EGI23/24** (Efremenko–Garlík–Itsykson, *SICOMP* `10.1137/24M1696640`) proved $2^{\Omega(n^{1/3}/\log n)}$ for strongly read-once LBPs on $\mathrm{Search}(\mathrm{BPHP})$; **Alekseev–Itsykson** for weakly read-once LBPs on clause search.
  - **`arXiv:2610.02407`** (Oct 2026, *"Non-Malleable Affine Extractors with Small Error and Complexity Lower Bounds"*) proved $2^{\Omega(n)}$ correlation bounds for **weakly read-once** LBPs ($q_v \notin \mathrm{Pre}(v)$).
  - **NONE** of these address Sieling's **strong LTFBDD** model (pathwise linear independence $q_v \notin \mathrm{span}(p)$ for each path $p$, without the global `Pre(v)` union restriction). Notice `gate2` (`watch-r`) should also confirm `arXiv:2610.02407` and `OpenCitations` for `10.1006/jcss.2001.1818` do not cover pathwise-independent LBPs.
- **Not covered:** Unindexed theses or non-arXiv 2026 drafts. Also note *JCSS* 2002 full-text wording was not directly downloaded (primary source is cached ECCC TR99-019 at `tools/.arxiv_cache/eccc/tr99-019.pdf` / `.txt`).

## Triage Verdict

High-value, 27-year-old, crystal-clear branching-program lower-bound problem right on the frontier of Oct 2026 affine-extractor work (`arXiv:2610.02407`). Crucial check for any attacker: verify whether the affine-extractor/non-malleable technique of `2610.02407` or `Li–Zhong CCC'24` breaks at node merges where `span(p_1) ≠ span(p_2)` — if it *does* survive, this could yield a dramatic breakthrough on a 1999 open problem; if not, the exact separation between `weakly read-once` and `strong LTFBDD` is itself sharp and informative (compare standard syntactic vs semantic read-once!).

## Candidate Resolution (`attack-393`, `2026-12-11T02:56Z`)

- **Gate 2.5 Novelty Receipt:** `notes/novelty-gate2.5.md` (`PASS — NOVEL / OPEN`).
- **Complete Proof:** `PROOF.md` — proves an exact pathwise cut-independence product identity $\Pr[x \in R_v \land P'(x)=1] = p_v q_v$ at layer $k$ of any strong LTFBDD (without requiring $\mathrm{Pre}(v)$ or $\mathrm{Post}(v)$ restrictions), yielding $|V_{\mathrm{int}}(P)| \ge \frac{\alpha}{\beta_k \beta_{n-k}} = \frac{|S_f|}{M_k(S_f) M_{n-k}(S_f)}$ (Theorem 1(1)) and a robust two-sided error bound (Theorem 1(2)). Instantiating with the sparse indicator $f_n(x) = \mathbf{1}[E'_n(x) = 0^{t_n}] \in \mathsf{P}$ of any explicit linear-entropy multi-bit affine extractor with linear output length and exponentially small error (Bourgain 2007; Li 2011; Li–Zhong CCC 2024) yields $|V_{\mathrm{int}}(P)| \ge \frac{2}{9} 2^{t_n} = 2^{\Omega(n)}$ (Theorem 2), resolving Sieling's 1999 open problem.
- **Mechanical Verification:** `verify.py` (pure-stdlib exact `int`/`Fraction` arithmetic, zero floats/complex/`/`/`**`/`pow`/`random`) passes with exit code 0 and prints `PASS`.
- **Verification & Audit:** Passed Gate 1 (`notes/check-119-verify.py`), Gate 3 (`notes/novelty-gate3.md`), Gate 4 blind Pro audit (`AUDIT.md`), and Coordinator Gate 5.
