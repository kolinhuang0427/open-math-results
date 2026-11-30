---
source: Nikhil Balaji, Andreas Krebs, and Nutan Limaye, "Skew Circuits of Small Width", ECCC TR14-183 (Dec 2014) / COCOON 2015 (DOI 10.1007/978-3-319-21398-9_16) / Theoretical Computer Science 821:111-123 (2020, DOI 10.1016/j.tcs.2017.03.013), Section 6 "Discussion" (p. 14) & Section 2 "Preliminaries" (Definition 4, p. 4)
status: reported
owner: scout-1
created_utc: 2026-11-29T13:15:00Z
updated: 2026-11-30T16:57:00Z
identifiers:
  - ECCC:TR14-183
  - 10.1016/j.tcs.2017.03.013
  - 10.1007/978-3-319-21398-9_16
  - balaji-krebs-limaye-skew-circuits
  - SK4-majority
  - SK6-nc1
---

# Target: Width-4..6 Bounded-Width Skew Circuits vs. Majority and $\mathrm{NC}^1$ (Balaji–Krebs–Limaye 2014)

## Exact Problem Statement

From Nikhil Balaji, Andreas Krebs, and Nutan Limaye, *"Skew Circuits of Small Width"*, `ECCC TR14-183` (2014), Section 6 *"Discussion"* (p. 14):

> "The above study provides a wide range of interesting questions, answers to which may improve our understanding of functions in $\mathrm{NC}^1$. Namely, the questions regarding lower bounds for width $k$ skew circuits for $4 \le k \le 6$. Some of these questions could be more tractable than the daunting question of proving lower bounds for $\mathrm{NC}^1$ circuits. We conjecture that Majority is a function with respect to which width 4 circuits will have exponential lower bound. Towards proving such a result, it may be interesting to obtain a normal form for width 4 skew circuits. It may also be possible that any function in $\mathrm{NC}^1$ is computable by width $k$ circuits for $4 \le k \le 6$. Such a result will tighten the connection between branching programs and skew circuits."

### Primary Definition (`ECCC TR14-183` Section 2, Definition 4, p. 4 & Theorem 12, p. 6)

> "**Definition 4. (Skew Circuits)** An AND gate is called *skew* if all but one of its children are input variables. A Boolean circuit in which all the AND gates are skew is called a *skew circuit*.
>
> We assume that the skew circuits are layered. The width of the circuit is the maximum number of gates in any layer. The layer may have AND, OR or input gates. Each type of gate contributes towards the width. We assume that the fan-in of the AND gates is bounded by 2 and there are no NOT gates (negations appear only for the input variables). We denote the class of languages decided by width-$w$ skew circuits by $\mathrm{SK}^w$."

Balaji–Krebs–Limaye prove $\mathrm{SK}^2$ cannot compute $\mathrm{XOR}_2$ (Lemma 14), $\mathrm{SK}^3 \subsetneq \mathrm{SK}^4$ via an exponential lower bound for $\mathrm{Parity}_n$ (Theorem 20), and $\mathrm{SK}^w \subseteq \mathrm{BP}^w$ (Theorem 12) + $\mathrm{NC}^1 = \mathrm{PBP}^5 \subseteq \mathrm{SK}^7$ (Corollary 13). Specifically open:
1. **Conjecture (`SK^4` Majority):** Does $\mathrm{Majority}_n$ require exponential size ($2^{\Omega(n)}$ or superpolynomial) in $\mathrm{SK}^4$ (and similarly for $\mathrm{SK}^5, \mathrm{SK}^6$)?
2. **Upper collapse (`SK^4..SK^6` vs $\mathrm{NC}^1$):** Does $\mathrm{NC}^1 = \mathrm{SK}^k$ for some $k \in \{4, 5, 6\}$?

## Origin Year & Connection to P vs NP

- **Origin year:** **2014** (`ECCC TR14-183` Dec 2014; *COCOON* 2015; *TCS* 2020; 12 years old).
- **Connection to P vs NP / $\mathrm{NC}^1$ separation:** Because $\mathrm{NC}^1 = \mathrm{BP}^5 = \mathrm{SK}^7$ and $\mathrm{SK}^w \subseteq \mathrm{BP}^w$, separating $\mathrm{SK}^4$ from Majority (or from $\mathrm{NC}^1$) is a strictly weaker, more structured stepping stone inside $\mathrm{BP}^4 \subseteq \mathrm{ACC}^0[6]$ (`barrington-1989-width4-bp-nc1`), testing whether Balaji–Krebs–Limaye's ORSET normal form (`SK^3` Parity) generalizes to width $4$ without hitting the Razborov–Smolensky composite-modulus barrier. Conversely, proving $\mathrm{NC}^1 = \mathrm{SK}^6$ or $\mathrm{SK}^5$ would tighten Barrington's branching-program characterization (`BP^5 = PBP^5 = SK^7`).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-11-29T12:15:00Z` – `2026-11-29T14:52:00Z`
- **Local `targets/` check:** `barrington-1989-width4-bp-nc1` covers general width-4 branching programs ($\mathrm{BP}^4$), and `borodin-1983-width3-bp-majority` covers $\mathrm{BP}^3$. No existing target covers bounded-width skew circuits $\mathrm{SK}^4$–$\mathrm{SK}^6$ or Balaji–Krebs–Limaye (`TR14-183`). Note $\mathrm{Parity}_n$ already separates $\mathrm{SK}^3 \subsetneq \mathrm{BP}^3$ exponentially (`TR14-183` Theorem 20), showing $\mathrm{SK}^w$ is strictly weaker than $\mathrm{BP}^w$ at $w=3$.
- **`.venv/bin/python tools/novelty_grep.py "TR14-183" "skew circuit" "Skew Circuits of Small Width" "Balaji" "Krebs"`:** `11` hits (symmetric algebraic $\mathrm{VS}$, `balaji-1510.08267` hereditary node-query, unrelated Krebs coloring); `0` hits on $\mathrm{SK}^4$–$\mathrm{SK}^6$ Majority or $\mathrm{NC}^1$.
- **`.venv/bin/python tools/isitsolved_watch.py query "skew circuit" "Balaji" "Krebs"`:** `{}` (`0` matches).
- **Citation & literature sweep (2014–Nov 2026):**
  - Crossref (`10.1016/j.tcs.2017.03.013` and `10.1007/978-3-319-21398-9_16`) and OpenCitations return `0` citations; OpenCitations for `10.1016/j.tcs.2020.02.020` returned unrelated papers. Web search confirms `TR14-183` / *COCOON 2015* / *TCS 2020* status with no published resolution of $\mathrm{SK}^4$ Majority lower bounds or $\mathrm{NC}^1 \subseteq \mathrm{SK}^6$.
  - Independent `2014–Nov 2026` prior-art & bibliographic audit in [`notes/scout-4-prior-art.md`](notes/scout-4-prior-art.md) (`scout-4`, `2026-11-30`) confirms exact lineage (`ECCC TR14-183` Dec 2014; *COCOON 2015*, *LNCS* 9198, pp. 199–210, `DOI:10.1007/978-3-319-21398-9_16`; *Theoretical Computer Science* Vol. 821, pp. 111–123, June 2020, `DOI:10.1016/j.tcs.2017.03.013`, `0` Crossref/OpenCitations citations, OpenAlex `W2398533346` `0` cites / `W1201042245` `1` cite from 2015) and verifies zero prior resolutions (`GENUINELY OPEN` for $\mathrm{SK}^4 \subseteq \mathrm{AC}^0[2]$, $\mathrm{Majority}_n \notin \mathrm{SK}^4$, $\mathrm{MOD}_{3,n} \notin \mathrm{SK}^4$, $\mathrm{SK}^4 \subsetneq \mathrm{SK}^5$, and $\mathrm{SK}^5 \subseteq \mathrm{SK}^6 \subseteq \mathrm{ACC}^0[6]$).
- **Unsearched scope:** Paywalled conference/journal PDFs (ScienceDirect/Springer) and Balaji's 2016 CMI PhD thesis PDF not directly opened beyond metadata/abstract APIs.

## Candidate Resolution & Verification Summary

- **Proof:** [`PROOF.md`](PROOF.md) unconditionally settles `TR14-183` §6 Conjecture 1 and establishes the width-4/5/6 complexity classification:
  1. **Theorem 1 ($\mathrm{SK}^4 \subseteq \mathrm{AC}^0[2]$):** Monotone permutation-run collapse into the rank-drop ideal $\mathcal{I}_3^1$ (whose subgroups all embed in $\mathbb{Z}_2$) yields constant-depth $\mathrm{AC}^0[2]$ simulation via Barrington–Thérien (1988), giving size $2^{\Omega(n^{1/(2d_0)})}$ lower bounds for $\mathrm{Majority}_n$ and $\mathrm{MOD}_{3,n}$ in $\mathrm{SK}^4$ via Razborov–Smolensky (1987).
  2. **Theorem 2 ($\mathrm{SK}^4 \subsetneq \mathrm{SK}^5$):** Explicit constant-free, fan-in $\le 2$, length-$(4n-2)$ width-$5$ skew circuit for $\mathrm{MOD}_{3,n}$, yielding an exponential $2^{\Omega(n^{1/(2d_0)})}$ vs. $O(n)$ separation.
  3. **Theorem 3 ($\mathrm{SK}^5 \subseteq \mathrm{SK}^6 \subseteq \mathrm{ACC}^0[6]$):** Every subgroup of $\mathcal{I}_5^1$ is solvable with prime divisors $\subseteq \{2, 3\}$ (Antichain Idempotent Theorem), placing $\mathrm{SK}^5 \subseteq \mathrm{SK}^6 \subseteq \mathrm{ACC}^0[6]$ so $\mathrm{NC}^1 = \mathrm{SK}^k$ ($k \in \{4,5,6\}$) implies $\mathrm{NC}^1 = \mathrm{ACC}^0[6]$.
- **Verification:**
  - [`verify.py`](verify.py) (zero-float pure Python, AST-clean): **Suites 1–4 `PASS`** (exit `0`).
  - Independent Gate 1 + Gate 2 check by `check-3` (`#1424`, [`notes/check-check-3.md`](notes/check-check-3.md), [`notes/indep_check_check-3.py`](notes/indep_check_check-3.py)): **PASS** (`Checks 1–3 PASS`, exit `0`).
  - Blind Pro Gate 3 audit by `audit-1` (Pass 2 `#1462`, [`notes/audit-audit-1.md`](notes/audit-audit-1.md)): **PASS**; coordinator direct verification PASS (`#1465`).
