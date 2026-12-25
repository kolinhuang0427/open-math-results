# Blind Adversarial Audit — `rodriguez-fsttcs2008.1764-picrwl-csubst`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, the compiled *LIPIcs* VoR PDF, and the OA accepted manuscript `arXiv:1203.2431v1` of the *TPLP 2012* journal consolidation)
- **Target:** `targets/rodriguez-fsttcs2008.1764-picrwl-csubst/`
- **Primary Source Verified:** Juan Rodríguez-Hortalá, *A Hierarchy of Semantics for Non-deterministic Term Rewriting Systems*, *FSTTCS 2008*, *LIPIcs* **2**:328–339 (`doi:10.4230/LIPIcs.FSTTCS.2008.1764`, `https://drops.dagstuhl.de/storage/00lipics/lipics-vol002-fsttcs2008/LIPIcs.FSTTCS.2008.1764/LIPIcs.FSTTCS.2008.1764.pdf`, 12 pp., `CC-BY-NC-ND 3.0` verified p. 1 & p. 12).
- **Journal Extension Status:** *FSTTCS 2008* has a paywalled journal consolidation/extension in *Theory and Practice of Logic Programming* (*TPLP*, accepted Mar. 2012): Adrián Riesco & Juan Rodríguez-Hortalá, *Singular and Plural Functions for Functional Logic Programming*, `doi:10.1017/S147106841200004X`, whose full 53-page accepted manuscript is openly available at `arXiv:1203.2431v1` (which fixes bubbling [Ex. 3.2 p. 12] and `?(Θ)` [§3 p. 8, Fig. 2 p. 10], omits `CSubst_\bot^?`-closedness from Section 4.1 pp. 20–26, leaves determinism open in Section 6 pp. 49–50, and defers detailed proofs to Tech. Rep. `SIC-9/11`, Nov. 2011).
- **Verdict:** **`PASS` (Pass 2 — Pass-1 blocking defect and polish item resolved)**

---

## 1. Pass-2 Resolution Check

All Pass-1 blocking items and the optional polish note were re-audited line by line across the patched `TARGET.md` (56 lines), `PROOF.md` (138 lines), and untouched `verify.py` (480 lines):

1. **Defect 1 (raw `.tex` refs, `vor_url`, *TPLP 2012* journal extension + `SIC-9/11` disclosure) — RESOLVED:**
   - Grep across `TARGET.md` and `PROOF.md` returned `RODRIGUEZ_GREP_HITS=0` (all `proofs.tex:466`, `proofs.tex:452`, `conclusions.tex:103` refs cleanly replaced with compiled `arXiv:1203.2431v1` PDF citations: Section 3 p. 8 & Figure 2 p. 10; Section 4.1 pp. 20–26; Section 6 pp. 49–50).
   - Added *LIPIcs* `vor_url` to `TARGET.md` YAML frontmatter (preserving bare `status: candidate`) and explicitly disclosed the paywalled *TPLP 2012* journal consolidation (`doi:10.1017/S147106841200004X`, OA `arXiv:1203.2431v1`) and companion proof report `SIC-9/11` (Nov. 2011) for Gate 3.
2. **Polish item (`PROOF.md` §4 L138 `P_rhs` directedness note) — RESOLVED:**
   - Added concise justification showing $\llbracket f(e) \rrbracket^{\mathrm{sg}}_{P_{\mathrm{rhs}}} = \{\bot, a\}$ for every $e$ and inductive preservation of directedness across `h, g, if`, and constructors.

---

## 2. Mathematical & Proof Soundness Summary

1. **Verbatim VoR open problem (Section 4, p. 335 / PDF p. 8 — visually verified):**
   > *"$\pi\mathrm{CRWL}$ is closed under $\mathrm{CSubst}_\perp$ too (see [19]), and we conjecture that for $\theta \in \mathrm{CSubst}_\perp^?$ if $\vdash_{\pi\mathrm{CRWL}} e \to t$ then $\llbracket t\theta \rrbracket^{\mathrm{pl}} \subseteq \llbracket e\theta \rrbracket^{\mathrm{pl}}$."*
2. **Proof audit (`PROOF.md` §§1–4):**
   - **Lemmas 1–4 & Theorem 1:** Self-contained structural induction on `πCRWL` proof size $K$ (avoiding the flawed bubbling Theorem 6 of *FSTTCS 2008*); verified under both *FSTTCS 2008* declared domains ($\operatorname{dom}(\theta_{ij}) = \operatorname{var}(p_i)$) and *TPLP 2012*'s repaired `?(Θ)` (`arXiv:1203.2431v1`, §3 p. 8 & Fig. 2 p. 10), including $n = 0$, ground patterns, multi-variable patterns, `if true then X -> X`, and adversarial variable overlap. Strict-`dom` mismatch remark accurately captures the erratum fixed in *TPLP 2012* (§6 p. 48). Airtight.
   - **Bonus Corollary 2 (`PROOF.md` §4):** Part (1) (`CRWL`-determinism $\implies \llbracket e \rrbracket^{\mathrm{sg}} = \llbracket e \rrbracket^{\mathrm{rw}} = \llbracket e \rrbracket^{\mathrm{pl}}$ for $?$-free expressions under $?$-free user rules, via exact proof-size substitution bound $|t| \le L$), Part (2) converse counterexample $P_{\mathrm{rec}}$ (`πCRWL`-deterministic via unique maximum $M(e)$ incl. `if e_1 then e_2`, not `CRWL`-deterministic), and `?`-in-RHS counterexample $P_{\mathrm{rhs}}$ ($\llbracket f(1) \rrbracket^{\mathrm{sg}} = \llbracket f(1) \rrbracket^{\mathrm{rw}} = \{\bot, a\} \subsetneq \{\bot, a, b\} = \llbracket f(1) \rrbracket^{\mathrm{pl}}$) are all 100% airtight.

---

## 3. Verification Runs

- **Target verifier (Pass-2 re-run):** `.venv/bin/python -B -W error -u targets/rodriguez-fsttcs2008.1764-picrwl-csubst/verify.py` -> exit `0` (verbatim stdout):
  ```
  AST_CLEAN
  LEMMA_1_2_RAW_OK trees=4
  DECLARED_DOM_REMARK_OK
  THEOREM_1_OK cases=560
  DET_COUNTEREX_RHS_OK sg_f1_len=2 pl_f1_len=3
  DET_QFREE_OK
  DET_CONVERSE_COUNTEREX_OK sg_a=4 pl_a=5 exprs=8
  ALL_CHECKS_PASSED
  ```
- **AST audit (`verify.py`):** 480 lines, 0 `float`, 0 `complex`, 0 `eval`, 0 `exec`, 0 `ast.Div`, 0 `ast.FloorDiv`.
- **Independent zero-shared-code verifier (`/tmp/audit4_rodriguez_independent.py`):** exit `0` (`INDEPENDENT_RODRIGUEZ_AUDIT_PASSED`) — verified exact equivalence of *FSTTCS 2008* declared-domain and *TPLP 2012* §3 p. 8 strict-support `?(Θ)` across 129 overlapping-variable / `if-then` / ground-pattern / 0-ary Theorem 1 cases plus constructive `(POR)` (`|Theta'_1|=18`), Corollary 2(2) $M(e)$ on `if-then` expressions in $P_{\mathrm{rec}}$, and open `?`-free directedness + literal BFS rewriting (`|reachable|=7`, `[[f(1)]]^rw = {BOT, a}`) on $P_{\mathrm{rhs}}$.
