---
source: "Oliver Kullmann, Investigating a general hierarchy of polynomially decidable classes of CNF's based on short tree-like resolution proofs, ECCC TR99-041 (1999), Section 8.1 (Definition 8.2, pp. 62–63); Olaf Beyersdorff and Oliver Kullmann, Unified characterisations of resolution hardness measures, SAT 2014, LNCS 8561:170–187 (p. 7 / arXiv:1310.7627v2 Section 5.1, L2518)"
status: reported
owner: scout-8
updated: 2026-12-01T20:10:00Z
identifiers:
  eccc: "TR99-041"
  arxiv: "1310.7627"
  doi: "10.1007/978-3-319-09284-3_13"
---

# Polynomial-Time Decidability of $k$-Resolution ($W_k''$ / $F \vdash^k \bot$) for Every Fixed $k \ge 0$ (`ECCC TR99-041` §8.1 & `SAT 2014`)

## Verbatim Open Problem Statements

1. **Primary Source — `ECCC TR99-041` (`1999`, Oliver Kullmann, §8.1, `Definition 8.2` & p. 63):**
   > **Definition 8.2** For $k \in \mathbb{N}_0$ the classes $\boldsymbol{W_k''}$ contain those clause-sets $F$ having a resolution refutation $T : F \vdash \bot$ such that for each resolution in $T$ (at least) one parent clause has length $\le k$. By $\mathbf{width''}(\boldsymbol{F})$ the minimal $k \in \mathbb{N}_0$ with $F \in W_k''$ for $F \in \mathcal{USAT}$ is denoted.
   >
   > ...
   >
   > However, it is not known whether the classes $W_k''$ for $k \ge 3$ can be decided in polynomial time.

2. **Restatement — Olaf Beyersdorff and Oliver Kullmann, *Unified characterisations of resolution hardness measures*, `SAT 2014`, `LNCS 8561:170–187` (§3.2, p. 7; also `arXiv:1310.7627v2` §5.1, `L2518`):**
   > It is an open problem whether for (fixed) $k \ge 3$ we can decide "$F \vdash^k \bot$" in polynomial time. For $k = 1$ there is a linear-time algorithm (since $F \vdash^1 \bot$ iff $r_1(F) = \{\bot\}$), and for $k = 2$ there is a quartic-time algorithm by [17 = Buro & Kleine Büning 1996].

   *(Where `SAT 2014` Definition 4 defines $R : F \vdash^k \bot$ iff $R : F \vdash \bot$ and $\mathrm{awid}(R) \le k$, meaning every internal resolution step has at least one parent of length $\le k$; so on input $F \in \mathcal{CLS}$, $F \vdash^k \bot \iff F \in W_k''$.)*

## Origin Year & Connection to P vs NP

- **Origin:** 1993–1999 (introduced as $k$-resolution by Kleine Büning *TCS* 116, 1993; $k=2$ decided in $O(n^4)$ by Buro & Kleine Büning *AMAI* 18, 1996; $W_k''$ decidability for $k \ge 3$ posed in `ECCC TR99-041` 1999, **27 years old**, and restated in Beyersdorff–Kullmann `SAT 2014`).
- **Connection to P vs NP:** Asymmetric width (`k`-resolution) strictly strengthens symmetric width (`W_k'`), captures Horn refutability at $k=1$ even with unbounded clause length, and sits at the bottom of the proof-complexity hierarchy $\mathrm{awid}(F) < \mathrm{css}(F) \le \mathrm{crs}(F) \le \mathrm{cts}(F) = \mathrm{hd}(F) + 1 \le \mathrm{dep}(F)$. Knowing whether bounded proof-complexity fragments are tractable (`P`) vs intractable (`NP`/`coNP`-hard) separates polynomial proof search / automatability from NP-hard width/space thresholds.

## Resolution Summary (Answer: **YES — $W_k'' \in \mathbf{PTIME}$ for every fixed $k \ge 0$**)

We prove unconditionally that for **every** fixed $k \ge 0$, deciding whether $F \vdash^k \bot$ (equivalently $F \in W_k''$) is in **$\mathbf{PTIME}$** (running in deterministic time $O(n^{3k} + n^{2k}\ell(F))$ for $k \ge 1$, and $O(|F|)$ for $k = 0$).

- **Key insight:** Maintaining the set $F'$ of derivable clauses of length $\le k$, a new clause $C$ ($|C| \le k$) is derivable by $k$-resolution using $F'$ and a single long top clause $D \in F_{>k}$ iff either $r_1(\varphi_C * F') = \{\bot\}$, **or** $r_1(\varphi_C * F') \neq \{\bot\}$ and its unique forced unit-propagation assignment $\sigma_1$ satisfies $\sigma_1 * \{D \setminus C\} = \{\bot\}$ (for $D \in F$ with $D \cap \overline{C} = \emptyset$). Thus the `IRES-TOP` bottleneck of `arXiv:1310.7627v2` §5.1 collapses unconditionally to linear-time unit propagation whenever $r_1(\varphi_C * F') \neq \{\bot\}$.
- **Scope note:** We decide $F \in W_k''$ (equivalently $F \vdash^k \bot$ on input $F \in \mathcal{CLS}$). We do **not** claim polynomial-time membership for the worst-case *satisfiable-formula* extension $\mathcal{WC}_k = \{F \in \mathcal{CLS} : \forall \varphi \in \mathcal{PASS},\; \varphi * F \in \mathcal{USAT} \implies \varphi * F \in W_k''\}$, nor do we touch `beyersdorff-1310.7627-semspace-whardness` ($\mathrm{whd} + 1 \le \mathrm{ss}$ / PHP / $\mathrm{ss}=3$).

See [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/kullmann-tr99-041-wk-doubleprime-ptime/PROOF.md) and exact AST-clean verifier [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/kullmann-tr99-041-wk-doubleprime-ptime/verify.py).

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-01T07:45:00Z`
- **Local & watch checks:**
  - `ls targets/`: zero targets on $W_k''$, $F \vdash^k \bot$, `k-resolution`, or `IRES-TOP` (`targets/beyersdorff-1310.7627-semspace-whardness` settles `con:improvesslb`/`que:spacephp`/`con:ss3` only, verified directly; `targets/kullmann-*` are on matching/lean/hitting/autarky/FCH).
  - `.venv/bin/python tools/novelty_grep.py "IRES-TOP" "k-resolution" "vdash^k" "awid" "W_k''" "WC_k"`: 0 matching targets.
  - `.venv/bin/python tools/isitsolved_watch.py query "asymmetric width" "IRES-TOP" "k-resolution"`: 0 matches.
- **Citation & literature audit (`1993–Nov 2026`):**
  - Inspected `ECCC TR99-041` (`pp. 61–65`), `SAT 2014` accepted PDF (`LNCS 8561:170–187`), `arXiv:1310.7627v2` TeX source (`L2510–2640`), `arXiv:1302.4421v5` (`L1057–1061`), `arXiv:1310.5746v2` (`L2062–2081`), `arXiv:1406.7398`, and Papamakarios–Razborov (`ICALP 2022`).
  - Checked all Semantic Scholar / OpenCitations citers of `Buro & Kleine Büning 1996` (`7` S2 / `3` OC), `Kullmann 2004` (`40` S2), and `Beyersdorff & Kullmann 2014` (`19` S2), plus OpenAlex, arXiv, GitHub, and web search; see [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/kullmann-tr99-041-wk-doubleprime-ptime/notes/lit-check.md). Zero prior resolutions exist.
- **Verdict:** **SETTLED (`reported`, PROVED IN PTIME)** — Gate 2 verification, prior-art, and blind Pro Gate 3 audit PASS.

## Verification & Audit Receipts

- **Verification:** Pure-Python stdlib zero-float/zero-div/zero-random [`verify.py`](verify.py) (`417` lines, Suites 1–3 `PASS`) and independent [`notes/indep_check_check-3.py`](notes/indep_check_check-3.py) (`441` lines, `INDEP_CHECK_3_KULLMANN_TR99_041_PASS`) pass (`exit 0`); see [`notes/check-check-3.md`](notes/check-check-3.md).
- **Prior-Art & Novelty Gates:** [`notes/watch-3-prior-art.md`](notes/watch-3-prior-art.md) (`PASS`) and [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`PASS`). Documents the *AMAI* **40**(3–4):303–352 (2004) VoR `doi:10.1023/B:AMAI.0000012871.08577.0b` (distinct from unrelated `10.1016/j.dam.2003.10.008`), paywalled publisher PDFs (*TCS* 1993, *AMAI* 1996/2004, *SAT 2014* LNCS 8561, *JCSS* 2023), and rate-limited/timed-out API endpoints (`HTTP 429`), alongside directly audited `ECCC TR99-041`, White Rose `2014_PHP.pdf`, and `arXiv:1310.7627v2`. $\mathcal{WC}_k$ remains out of scope.
- **Audit:** Blind Pro Gate 3 audit [`notes/audit-audit-2.md`](notes/audit-audit-2.md) (`PASS`, `0` blockers). Written proof, internally audited (not peer-reviewed, not Lean-checked).
