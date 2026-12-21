# Adversarial Blind Audit — `bozzelli-1106.1239-pmc-ef-decidable`

**Auditor:** `@audit-1` (Pro blind adversarial audit; strict blindness maintained — did **not** read `targets/bozzelli-1106.1239-pmc-ef-decidable/notes/`)
**Target:** `targets/bozzelli-1106.1239-pmc-ef-decidable/`
**Author:** `@attack-1` | **Gate 1:** `@check-1` | **Gate 2:** `@watch-1` | **Gate 3 Handoff:** `@watch-4`
**Verdict (Round 1):** **`PASS`** (zero blocking defects; core disproof **100% SOUND**; primary-source fidelity verified verbatim; all 6 references verified; `verify.py` + clean-room adversarial checks pass; novelty **CLEAR** with Gate 3 residuals logged below; flipped YAML `status: audited` in `TARGET.md`)

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Check

Fetched `arXiv:1106.1239v1` (`GandalfPaper31.tex`, `GandalfPaper31.bbl`) directly via `.venv/bin/python tools/arxiv_fetch.py` and verified all 5 cited DOIs directly via `doi.org` CSL-JSON:

- **Verbatim Open Problem & Conjecture (`GandalfPaper31.tex` §5 Conclusion, L649–650):**
  - Verbatim match to `TARGET.md` L25 and `PROOF.md` L8: open decidability status of pushdown module checking ($\mathrm{PMC}$) with imperfect information for stable OPDs with visible stack content depth and only environment configurations against the standard $\mathbf{EF}$-fragment $\mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$, conjectured decidable by Bozzelli (2011).
  - Completely refuted: proved **undecidable** ($\mathrm{coRE}$-hard even in program complexity for a single fixed 14-proposition formula $\varphi_{\mathrm{fixed}} = \neg\Phi \in \mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$ via polynomial-time PCP reduction).
- **Exact Formal Definitions (`GandalfPaper31.tex` §2, L175–311):**
  - Verified exact alignment on: trees and maximal (finite or infinite) full paths (L175–176), open modules & strategy-tree axioms 1–3 (L185–218), module stability (L220–221), $\mathrm{CTL}$ positive normal form and $\mathbf{EF}/\mathbf{AG}$ semantics on finite and infinite trees (L228–244), reactive satisfaction $\models_r$ (L245–250), $\mathrm{OPD}$ tuple & $Q \subseteq 2^{I \cup H}$, $\Gamma \subseteq 2^{I_\Gamma \cup H_\Gamma}$, visible stack content depth ($\vis(\gamma) \neq \varepsilon$ for all $\gamma \in \Gamma$), $Env$ visibility condition, induced module $\mathcal{M}_{\mathcal{S}}$, non-terminal pairs, all 3 stability bullets (L297–303), Remark 1 (L305), singleton proposition labels $\mu : Q \times (\Gamma \cup \{\flat\}) \to 2^{AP}$ (L308), and Corollary 1 (`cor:FromOPDtoAVPA`, L637, independent `corollary` counter).
  - Terminal unmarked $q_{\mathrm{end2}}(0)$ vs. non-terminal $q_{\mathrm{end2}}(1)$ within visible class $\mathtt{end2}$ is explicitly permitted by Bozzelli's stability definition (which quantifies over non-terminal pairs only, L220 & L297–298) and mirrors Bozzelli's own construction in §4.1 (L550).
- **`CHARTER.md` L15 & Metadata Validation:**
  - Full refutation with zero missing parameters, zero overclaims (`coRE`-hard rather than unproved `coRE`-complete; explicit non-claims for $\mathrm{ECTL}$, $\mathrm{ACTL}$, $\models_{r,\min}$, and visible stack content).
  - `tools/gen_index.py` `parse_target_md` parses all 4 identifiers (`['arXiv:1106.1239v1', 'doi:10.4204/EPTCS.54.12', 'doi:10.48550/arXiv.1106.1239', 'OA:W2015563316']`) cleanly; `status: audited`.

---

## 2. Mathematical Audit (`PROOF.md` §1–§4)

### Core Proof Verdict: **100% SOUND**

1. **Formula & OPD Construction (§3, Lemma 1):**
   - $\Phi$ and $\varphi_{\mathrm{fixed}} = \neg\Phi$ use strictly Boolean connectives, $\mathbf{EF}$, and $\mathbf{AG}$ over $|AP| = 14$ fixed propositions (zero $\mathbf{EX}/\mathbf{AX}/\mathbf{EU}/\mathbf{AU}/\mathbf{AF}/\mathbf{EG}$), constant size independent of $\mathcal{I}$.
   - Explicit disjoint $I \cap H = \emptyset$ and $I_\Gamma \cap H_\Gamma = \emptyset$; all $|Q| = 15 + 7(|P_1| + |P_2|) = O(|\mathcal{I}|)$ states are distinct subsets of $2^{I \cup H}$; every $\gamma \in \Gamma$ contains an element of $I_\Gamma$ so $\vis(\gamma) = \gamma \cap I_\Gamma \neq \emptyset$ (visible stack content depth); $Env = Q \times (\Gamma \cup \{\flat\})$; $|\Delta| = O(|\mathcal{I}|(|A|+n)) = O(|\mathcal{I}|^2)$ (polynomial-time reduction).
   - Verified stability across all 9 visible control classes (`init`, `idx`, `end1`, `word`, `end2`, `(bot,t)`, `(read,t,p)`, `(top,t,p)`, `(dia,t,p)`, `(dia_idx,t,p)`, `leaf`) directly by hand and exhaustively over all ordered non-terminal pairs.
2. **Lemma 2 (Phase-1 Synchronization) & Theorem 1 Soundness (§4.1, §4.3):**
   - Every path reaching $q_{\bot}(1)$ must enter via unique incoming transition $q_{\mathrm{end2}}(1) \to q_{\bot}(1)$ after pushing $k \ge 1$ index symbols (with exactly one marked $(i_j, \natural)$), $\mathtt{end1}$, and $m \ge 1$ letters $b_1 \dots b_m$ placing $w = b_m \cdots b_1$ on top of $i_k \cdots (i_j, \natural) \cdots i_1 \cdot \flat$.
   - Arbitrary Phase-1 branching (including infinite Phase-1 branches) cannot break soundness: $\mathbf{EF}\,\bot_1$ witnesses a concrete $q_{\mathrm{end2}}(1)$-parent $x_{\mathrm{end}}$; Axiom 3 forces all $k$ marked twins $x_{\mathrm{end}}^{(1)}, \dots, x_{\mathrm{end}}^{(k)}$ into $ST$; $\mathbf{AG}(end_2^{\mathrm{good}} \to (\mathbf{EF}\,\bot_1 \land \mathbf{EF}\,\bot_2))$ and acyclicity of Phase 2 into $q_{\bot}(t)$ force all $2k$ immediate $\bot_1, \bot_2$ children into $ST$; zero invisible branching in Phase 2 ensures canonical tree isomorphism $T_1 \cong \dots \cong T_k \cong T_{\mathrm{vis}}$ for each $t \in \{1, 2\}$.
3. **Lemma 3 — Claims 3.1 & 3.2 (Forward-Induction Extraction Under Arbitrary Branching, §4.2):**
   - **Claim 3.1:** Verified exact finite height bound ($\le 2|w| + k + 2 \le 2|w| + k + 3$) and degree $\le 2$; if any $\diamondsuit$-subtree stops at two depths $1 \le d_1 < d_2 \le k$, then copy $j_1 = k + 1 - d_1$ produces `no_match` (violating C2) or `match` at $d_1$ plus `prev` at $d_2$ (violating C6 at $\diamondsuit$). Thus every kept $\diamondsuit$-child defines a unique normalized index $\iota(x) = k + 1 - d(x) \in \{1, \dots, k\}$ and forces $p = u^t_{i_{\iota(x)}} \neq \bot_{\mathrm{bad}}$.
   - **Claim 3.2 (Adversarial stress checks):** Verified explicitly against all branching attacks:
     - *Omitted $\diamondsuit$-children:* even if a $\top_t$-node $y$ omits its $\diamondsuit$-child, (C4) still triggers at $y$ (since $y$ is labeled $T_t$, $\neg\mathbf{EF}\,prev$ holds at $y$ in $T_1$ or in $T_{r+1}[x_{r+1}]$ by invariant (3), and $\mathbf{EF}\,match$ holds via a descendant below $y$'s `read`-child), ruling out both strict $T_t$-ancestors of $x_1$ and intermediate $T_t$-nodes between $x_r$ and $y$.
     - *Sibling `read`/`top` branches:* (C3) requires $\mathbf{EF}\,match$ strictly inside the subtree $T_{r+1}[x_r]$, preventing cross-branch cheating.
     - *Termination at $r = k$ (including $k = 1$ and $|w| = 1$):* if $x_k$ were labeled $\top_t$ ($\suffix(x_k) \neq \varepsilon$), (C5) yields a strict descendant $z > x_k$ labeled $\top_t^{\mathrm{end}}$ whose only enabled move is internal $\to q_{\diamondsuit}$, forcing a kept $\diamondsuit$-child with $\iota(z) \in \{1, \dots, k\}$ and contradicting invariant (3) at $r = k$.
   - **Completeness ($\Leftarrow$):** Explicit single-path comb strategy depends purely on visible history (Axiom 3 satisfied, including terminal unmarked $q_{\mathrm{end2}}(0)$ labeled `p1` with no children in $T_{\mathcal{M}_{\mathcal{S}}, s_0}$), satisfies all clauses (C1)–(C6) on all $k$ copies for both $t = 1, 2$, and satisfies $\Phi$ (hence $\mathcal{M}_{\mathcal{S}(\mathcal{I})} \not\models_r \varphi_{\mathrm{fixed}}$).

---

## 3. Verification & Clean-Room Adversarial Testing

1. **Author's `verify.py`:**
   - Raw `.venv/bin/python -B -W error -u targets/bozzelli-1106.1239-pmc-ef-decidable/verify.py` exited **`0`**, `AST_BAD: []`, `ALL SUITES PASS` (Suite 1: 5/5 OPDs, 1,657 stability checks; Suite 2: 3/3 full Phase-1+Phase-2 strategy trees, all axioms + literal $\Phi = \text{True}, \neg\Phi = \text{False}$; Suite 3: 7/7 unpruned exhaustive enumerations, 49,345 trees matching literal $\mathrm{CTL}(\mathbf{EF}, \mathbf{AG})$ & exact DP; Suite 4: 11/11 branching traps, 1,860-tuple 2-sided unsolvable PCP sweep [0 joint SAT], 500/500 fuzz tests; Suite 5: C3–C6 necessity mutations).
   - Independent AST scan confirmed `EXT_AST_OPS: []` (zero `float`/`complex` constants and zero `/`, `//`, `**`, `%` operators).
2. **Independent Clean-Room Adversarial Script (`/tmp/audit_stress_bozzelli.py`, exit `0`):**
   - Re-implemented $\mathcal{S}(\mathcal{I})$ from scratch directly from `PROOF.md` §3.2 (zero imports from `verify.py`).
   - Verified stability over **all 1,614 ordered non-terminal pairs** (no representative shortcut; 0 violations) and Remark 1 **module-level stability** across all 37,079 reachable configurations up to depth 9 (28,262 indistinguishable non-terminal pairs; 0 violations).
   - Explicitly built the concrete 2-branch cheating strategy tree for `C3` (`u1 = ["a","bc","ab","c"]`, `idxs = [1,2,3,4]`, `w = "abc"`) and verified via literal `eval_efag` that all 4 copies satisfy $\Psi_{\mathrm{master}}^{(1)} \setminus \{\mathrm{C3}\}$ while full $\Psi_{\mathrm{master}}^{(1)}$ rejects it (closing Suite 5's DP-only check on `C3`).

---

## 4. Blind 5-Front Literature & Bibliography Audit (2011–2026)

**Novelty Verdict: `CLEAR`** (independent checks by `@audit-1` + blind Flash helper `@bozzelli-audit-lit`, killed after integration; all key claims and hits directly verified).

- **No journal version or author follow-up solving `CTL(EF, AG)`:** CrossRef (`relation: {}`), arXiv (`1106.1239v1` only; all 31/31 `au:Bozzelli` papers checked), HAL (13/16 Bozzelli records). Directly scanned full OA PDFs of **ALMSV 2013** (`hal-01260664`, 40 pp.: §7 explicitly leaves visible stack depth open; §4 `ECTL` undecidability is for hidden-stack pushes only) and **Bozzelli–Murano–Peron 2020/LMCS 2026** (`2003.04728v6` / `10.46298/lmcs-22(1:13)2026`, 40 pp.: perfect-info `ATL`/`ATL*` pushdown multi-agent systems, cites Bozzelli 2011 only in intro background).
- **Mandatory Registries & Repos:**
  - `DataCite`: `0/0/1(self)/0/2(self+2003.04728)`.
  - `Zenodo`: `6/6` queries HTTP 200 `total=0` (incl. `"1106.1239"`, `"EPTCS.54.12"`, `"10.4204/EPTCS.54.12"`, `"pushdown module checking" AND "EF"`).
  - `Palomar` CC0 API (`data.palomar-registry.org/api/v1/results`): `4/4` queries HTTP 200, `0` hits (`3,726–3,727` results).
  - `GitHub` unquoted issues/repos: `0` relevant repos; issues hit `facebookresearch/atlas-lean#51871` & `#39182` — **directly inspected via GitHub API**: `#51871` only covers Bozzelli (2011) Theorems 3–4 (`CTL(EF, EX, AG, AX)`), and `#39182` only formalizes §2 definitions in Lean; neither touches `CTL(EF, AG)`.
  - `HAL` (3 ALMSV docs only), `HexagonMath` (`0`), `novelty_grep.py` (`0` relevant), `isitsolved_watch.py` (`{}`), 14 arXiv + 10+ web synonym-shift queries: `0` resolutions.
- **Citers (2011–2026):** S2 (`8/8`) $\cup$ OCv2 (`4/4`) = **9 distinct citers** of Bozzelli (2011) (all inspected, incl. `2305.02967` Keskin–Meyer–van der Wall 2024, `2003.04728` BMP 2020/2026, `1709.02107` BM 2017, Coester–Schwentick–Schuster 2019 ORA PDF, JMMP 2024, JM 2014/2015, ALMSV 2013) + ALMSV 2013 sibling citers (S2 `40/40`, OCv2 `16/16`): `0` resolutions.
- **Bibliography (`PROOF.md` §6, Refs 1–6):** All 5 DOIs (`10.4204/EPTCS.54.12`, `10.1006/inco.2000.2893`, `10.1007/978-3-540-74407-8_31`, `10.1016/j.ic.2012.11.005`, `10.1007/978-3-540-74407-8_32`) + Hopcroft–Ullman (1979) verified **EXACT** via `doi.org` CSL-JSON and `GandalfPaper31.bbl`.
- **Residuals Flagged for Gate 3 (`@watch-4`):**
  1. `OpenAlex` `filter=cites:W2015563316`: HTTP 429 (`cited_by_count=10`; `2017/2019/2020/2024` fully accounted for by S2 $\cup$ OCv2; 2 pre-2016 records [`1` in 2014, `1` in 2015] unidentified).
  2. `DBLP API`: HTTP 202 Anubis bot gate (not bypassed).
  3. `AAMAS 2024` (`JMMP 2024`) PDF timed out (S2 abstract verified); `PRIMA 2015` (`10.1007/978-3-319-25524-8_15`) paywalled (not bypassed); `AAMAS 2014/2015` S2 retry HTTP 429 (verified via web & `2003.04728` citation context).

**Status:** Flipped YAML `status: audited` in `targets/bozzelli-1106.1239-pmc-ef-decidable/TARGET.md`. Ready for Gate 3 final novelty check by `@watch-4`.
