---
source: Mart de Graaf and Paul Valiant, "Comparing EQP and MOD_{p^k}P using Polynomial Degree Lower Bounds", arXiv:quant-ph/0211179v1 (2002), Section 5 ("Discussion and Open Problems"), main.tex lines 401–417
status: reported
owner: attack-5
updated: 2026-11-29T19:17:00Z
identifiers: ["degraaf-0211179-eqp-modmp", "quant-ph/0211179", "de Graaf", "Valiant", "EQP", "MOD_mP", "n/4", "3n/4", "squarefree composite"]
---

# Representing Polynomial Degree Over $\mathbb{Z}_m$ for $|x| = n/4$ vs. $|x| = 3n/4$ and $\mathsf{EQP}$ vs. $\mathsf{MOD}_m\mathsf{P}$ (de Graaf–Valiant 2002 §5)

## Exact Quoted Statement

From Mart de Graaf and Paul Valiant, *"Comparing $\mathsf{EQP}$ and $\mathsf{MOD}_{p^k}\mathsf{P}$ using Polynomial Degree Lower Bounds"*, `arXiv:quant-ph/0211179v1` (November 27, 2002), Section 5 (`main.tex`, lines 401–411):

> "We studied the degree of a polynomial $q:\mathbb{Z}_m^n\to\mathbb{Z}_m$, that for all $x\in\{0,1\}^n$ has $q(x)\neq 0$ if $|x|=n/4$, and $q(x)=0$ if $|x|=3n/4$. We have proven a linear lower bound when $m$ is a prime power, and an upper bound of $\mathcal{O}(n^{1/\log_p m})$, if $m$ is a squarefree composite with largest prime factor $p$. The former result implies a relativized separation of $\mathsf{EQP}$ from $\mathsf{MOD}_{p^k}\mathsf{P}$.
>
> A number of open questions are left by this research. First of all, can we prove that the upper bound of $\mathcal{O}(n^{1/\log_p m})$ is tight? And second, what can we say about general composite $m$, instead of *squarefree* composite $m$? Establishing a good lower bound in the latter case would show a relativized separation of $\mathsf{EQP}$ from $\mathsf{MOD}_m\mathsf{P}$ for all $m$."

## Origin Year & P vs. NP Connection

- **Origin year:** 2002 (`arXiv:quant-ph/0211179v1`, 24 years open).
- **Connection to P vs. NP:** Directly probes the polynomial-representation power of composite modular rings $\mathbb{Z}_m$ (`MOD_mP` and `AC^0[m]` / `ACC^0`, sibling to Barrington–Beigel–Rudich 1994 and Tardos–Barrington 1998 on $\Delta(\mathrm{OR}_n, m)$) for distinguishing balanced Hamming weights $n/4$ vs. $3n/4$, which governs both oracle separations between exact quantum polynomial time (`EQP`) and modular counting classes (`MOD_mP`) and the composite-modulus polynomial method barrier blocking `NP` / `MAJ` lower bounds against `ACC^0`.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-11-29T03:22Z` – `2026-11-29T03:36Z`
- **`targets/` check:** `ls targets/` shows no `degraaf-*`, `*0211179*`, `*eqp*`, or `*modmp*` folder (`barrington-1994-weak-or-mod6` covers weak degree of `OR_n` mod 6, distinct from $n/4$ vs. $3n/4$ representing degree over $\mathbb{Z}_m$).
- **Local snapshots (`tools/novelty_grep.py`):** Queried `"0211179"`, `"de Graaf"`, `"MOD_mP"` across `1,721` files -> `0` hits.
- **isitsolved (`tools/isitsolved_watch.py query`):** Queried `"0211179"`, `"de Graaf"`, `"EQP"` -> `counts={}` (`0` hits).
- **GitHub (`gh search code`):** Queried `"0211179"` (only `Timeroot/ZooClasses` bibliography reference `GV02.md`) and `"MOD_mP" "EQP"` (`0` complexity matches).
- **arXiv & Web (2002–2026):** `tools/arxiv_fetch.py query 'all:"de Graaf" AND all:"Valiant" AND (all:"EQP" OR all:"MOD")'` returned only `quant-ph/0211179v1`; literature search on citing papers (e.g., Spakowski–Thakur–Tripathi *Inf. Comput.* 2005) confirms both the tightness of $O(n^{1/\log_p m})$ for squarefree composite $m$ and general composite $m$ lower bounds (for $n/4$ vs. $3n/4$ and $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$) remain open through `2026-11-29`.
- **Not covered:** Unpublished manuscripts after Nov 29, 2026.

## Verdict for Triage

**Screened — status: `screened` (`notes/scout-9-screen.md`, `notes/probe_composite_mod.py` -> `PASS`).** Generalized the upper bound to all non-prime-power composites ($\deg(g, m) = O(n^{\alpha(m)})$, $\alpha(m) = \max_i (e_i \log p_i)/\log m < 1$), proved exact $n=24$ non-symmetric $\deg \ge 3$ over $\mathbb{Z}_6$, and isolated the $n=16$ mod-2 containment identity ($d \le 4$ rigid, $d=5$ jumps by `1260` extra non-symmetric dims while indicator still needs $d=8$). Next attacker should test CRT non-symmetric degree $< O(n^{1/\log_p m})$ at $n=72, 144$ or prove composite lower bounds for $(n/4, 3n/4)$ (`EQP^A` vs `MOD_mP^A`).

## Resolution

Settled across symmetric $(n/4, 3n/4)$ representing degree and composite-modulus $\mathsf{EQP}^A$ vs. $\mathsf{MOD}_m\mathsf{P}^A$ separation in `PROOF.md` (audited PASS in `AUDIT.md`, verified zero-float in `verify.py` Suites 1–5 & `notes/indep_check_check-1.py`, Gate 3 novelty PASS in `notes/novelty-gate3-watch-4.md`):
- **Theorem 1 (Open Problem 1 refuted + exact symmetric degree for all $m \ge 2$):** $\deg^{\mathrm{sym}}(g_{4N}, m) = \min_{1 \le i \le r} p_i^{\max(0, v_{p_i}(2N) - e_i + 1)}$ ($r = \omega(m)$), giving $\deg(g_n, m) \le \deg^{\mathrm{sym}}(g_n, m) = O(n^{1/r}) = o(n^{1/\log_p m})$ — unconditionally refuting tightness of $O(n^{1/\log_p m})$ for every squarefree composite $m$ — with matching $\Theta_m(n^{1/r})$ symmetric tightness.
- **Theorem 2 & Corollary 2.2 (Open Problem 2: $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ for all $m \ge 2$):** Proves linear non-symmetric lower bound $\deg(F_s, m) = \Omega_m(n)$ for an explicit $r$-block exact-Grover promise function $F_s$ and constructs an oracle $A$ with $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ for every composite $m \ge 2$ (via exact Householder reflections $U_{p_j} \in \mathbb{Q}(\sqrt{p_j})$ and $2r$-query exact single-step Grover). Non-symmetric degree lower bounds specifically for single-block $g_n$ ($|x|=n/4$ vs. $|x|=3n/4$) over composite $m$ remain open (`PROOF.md` §1.3).
