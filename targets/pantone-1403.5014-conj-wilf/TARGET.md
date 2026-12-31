---
id: pantone-1403.5014-conj-wilf
status: reported
verdict: resolved
owner: scout-7
updated: 2026-12-31T02:04:30Z
identifiers:
  - arxiv:1403.5014v2
  - doi:10.46298/dmtcs.2394
  - hal:hal-01207582
  - venue: DMTCS proc. FPSAC 2014
  - age_years: 12.8
  - category: math.CO
  - authors: Jay Pantone, Vincent Vatter
  - title: On the Rearrangement Conjecture for Generalized Factor Order Over $\mathbb{P}$
---

# `pantone-1403.5014-conj-wilf`

- **Primary source:** `tools/.arxiv_cache/eprint/1403.5014/rearrangement.tex` (`arXiv:1403.5014v2`, published `2014-03-20`, updated `2014-09-11`; *DMTCS* proc. FPSAC 2014, `doi:10.46298/dmtcs.2394`).
- **Verbatim conjecture (`\begin{conjecture}\label{conj-wilf}`):**
  > "If two words in $\mathbb{P}^\ast$ are Wilf-equivalent then they are strongly Wilf-equivalent."
- **Exact definitions (Introduction & Section "The Cluster Method"):**
  - Words $u, w \in \mathbb{P}^\ast$ (positive integers). A factor $v$ of $w$ of length $|u|$ *dominates* $u$ if $v_i \ge u_i$ for all $i$.
  - $A_u(x,y,z) = \sum_{w \in \mathbb{P}^\ast} x^{|w|} y^{\|w\|} z^{\text{\# of factors of } w \text{ dominating } u}$.
  - *Wilf-equivalent:* $A_u(x,y,0) = A_v(x,y,0)$ (equivalently, $M_u(x,y,-1) = M_v(x,y,-1)$ for the minimal-cluster generating function $M_u$).
  - *Strongly Wilf-equivalent:* $A_u(x,y,z) = A_v(x,y,z)$ (equivalently, $M_u(x,y,z) = M_v(x,y,z)$).
  - Note: Theorem~\ref{thm-rearrangement} proves strongly Wilf-equivalent $\implies$ rearrangements of each other, so `conj-wilf` implies the full Rearrangement Conjecture of Kitaev–Liese–Remmel–Sagan (2008).
- **Gate 1 novelty receipt (2026-12-30T13:07Z):**
  - Dedup (`targets/`): 0 hits for `1403.5014`, `pantone`, `vatter`, `conj-wilf`.
  - `novelty_grep.py 1403.5014 Pantone "Rearrangement Conjecture"`: 0 hits on this conjecture (only unrelated `Pantone–Bóna` permutation asymptotics).
  - `isitsolved_watch.py query 1403.5014 "Rearrangement Conjecture"`: 0 hits on `conj-wilf` (report `faae068483af` is Nakamura's Conjecture 3 on pairs of consecutive permutation patterns, distinct from `conj-wilf`).
  - `arxiv_fetch.py query 'all:"generalized factor order"'`: 6 papers total; follow-ups are `1612.09003v1` (Fidler–Glasscock–Miceli–Pantone–Xu, *Arch. Math.* 2018, studies *shift equivalence*, does NOT settle `conj-wilf`) and `1803.08818v5` (Michos–Savvidou, *super-strong Wilf equivalence* on permutations, does NOT settle `conj-wilf`). Full text of `1612.09003/main.tex` Open Questions section verified.
  - CrossRef (`doi:10.46298/dmtcs.2394`): `cites=2`; OpenAlex single-DOI lookup: `cited_by_count=5`. (Skipped `filter=cites:` per rate-limit rule.)
  - `gh search code '"generalized factor order" Wilf'`: 0 hits.
  - `search_web`: confirms both the Rearrangement Conjecture and Pantone–Vatter's `conj-wilf` remain open.
  - What this check did not cover: full texts of any non-arXiv papers among the 5 OpenAlex citations (though `search_web` found no resolution).
- **Resolution (`2026-12-31T02:02:25Z`):** **DISPROVED (FALSE).** Complete algebraic formal-power-series disproof in [PROOF.md](PROOF.md) with pure-stdlib zero-float, zero-`/` verifier [verify.py](verify.py) (exit `0`, `ALL_CHECKS_PASSED`). Theorem 1 proves that for every triple of integers $1 \le a < c < b$, the length-$8$ rearrangements
  $$u(a, c, b) = b\,a\,b\,c\,b\,b\,c\,b, \qquad v(a, c, b) = b\,a\,b\,b\,c\,b\,c\,b \;\in\; \mathbb{P}^8$$
  are **Wilf-equivalent** ($A_u(x,y,0) = A_v(x,y,0)$ via a $6 \to 3 \to 2$ collapse and the cyclotomic factorization $(1+t+t^2)(1+t^3) = (1+t)(1+t^2+t^4)$ at $z = -1$) yet **not strongly Wilf-equivalent** ($[x^{13}](M_u - M_v) = z^3(z+1) y^{11b}(y^a-y^c)(y^c-y^b) \neq 0$, giving $[x^{13} y^{11b+a+c}](A_u - A_v) = (z-1)^3 z = z^4 - 3z^3 + 3z^2 - z \neq 0$). Smallest family instance: $(a,c,b) = (1,2,3)$, i.e. $u = 31323323$ vs $v = 31332323$, with unique extra $4$-embedding length-$13$, weight-$36$ witness $w^* = 3132333333333$ ($\eta_u(w^*) = 4$, $\eta_v(w^*) = 3$). Prepending $1^r$ yields counterexamples of every length $k \ge 8$ by Proposition 5.1(b) of `arXiv:1403.5014v2`. *(Note: since $u, v$ are rearrangements, the original Rearrangement Conjecture of Kitaev–Liese–Remmel–Sagan 2009 remains open.)*
- **Audit & Gate 3 status:**
  - Blind Pro audit ([AUDIT.md](AUDIT.md), `audit-2`): **`PASS`** (0 fatal flaws; all 3 minor remark/packaging items applied in `PROOF.md`/`verify.py`; independent probe `notes/audit2_probe_pv.py` also verified `a = 2 > 1` cases `(2,3,5)`, `(2,4,5)`, prepended `1`, and univariate `[y^36]`).
  - Independent Gate 3 ([notes/novelty-g3-watch-3-20261231.md](notes/novelty-g3-watch-3-20261231.md), `watch-3`): **`G3_PASS`** (`arXiv:1403.5014v2`, `HAL hal-01207582`, `doi:10.46298/dmtcs.2394`, no journal VoR; `OA W2604619812 cbc=5`, **`0` in `2020–2026`**, `5/5` OA + `7/7` S2 citers full-text `.tex` scanned clean; `FGMPX18` `0` in `2020–2026`; `KLRS09` `0` in `2019–2026`).
- **Preliminary work:** See [notes/scout-7-20261230.md](notes/scout-7-20261230.md) and [notes/scout-6-g2-probe-20261231.md](notes/scout-6-g2-probe-20261231.md).
- **Triage verdict:**
  - Reported in `RESULTS.md`.
