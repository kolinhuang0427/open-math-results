# Schaeffer & Shallit (2011/2012) — $\limsup_{x \in L} \mathrm{quo}_k(x)$ for Regular Languages

- **slug:** `schaeffer-1104.2303-limsup-regular`
- **status:** reported
- **owner:** scout-2
- **created:** 2026-12-23T20:47:13Z
- **updated:** 2026-12-31T04:53:00Z
- **source:** Luke Schaeffer and Jeffrey Shallit, *"The Critical Exponent is Computable for Automatic Sequences"*, `arXiv:1104.2303` (`crit9.tex`, §7 Acknowledgments `L1043–1048`, `ws-ijfcs.cls`); *WORDS 2011* / *EPTCS* `63:231–239` (2011), `doi:10.4204/EPTCS.63.29` (note: `63.30` is Sidorov); *International Journal of Foundations of Computer Science* `23(8):1611–1626` (2012), `doi:10.1142/S0129054112400655`.
- **age:** 15 years (2011–2026)
- **area:** Automata theory / formal languages / automatic sequences (`cs.FL`)

## Exact Problem Statement

In §7 (`crit9.tex:1043–1048`), Schaeffer and Shallit note:

> In a previous version of this paper that was presented at WORDS 2011, the second author stated that if $L$ is regular, then $\limsup_{x \in L} \mathrm{quo}_k(x)$ is either rational or infinite, and is computable [Shallit:2011]. Unfortunately the envisioned proof of this more general result contained a subtle flaw that we have not been able to repair. The present paper contains slightly weaker results. We are indebted to Michaël Cadilhac for raising the question.

Here $k \ge 2$, $\Sigma_k = \{0, 1, \dots, k-1\}$, $\pi_1, \pi_2 : (\Sigma_k^2)^* \to \Sigma_k^*$ are the coordinate projections, $[w]_k$ is the base-$k$ value of $w$ (most significant digit first; the reversed LSD-first convention follows by closure of regular languages under reversal, `crit9.tex:283–290`), and for $[\pi_2(x)]_k \ne 0$, $\mathrm{quo}_k(x) = [\pi_1(x)]_k / [\pi_2(x)]_k$. Following `crit9.tex:823` ("the largest accumulation point (that is, $\limsup \, \mathrm{quo}_k(L)$)"), $\limsup_{x \in L} \mathrm{quo}_k(x)$ denotes the largest accumulation point of the set $\mathrm{quo}_k(L) \subseteq \mathbb{Q}_{\ge 0}$ in $[0, \infty]$ (with the convention $-\infty$ when $\mathrm{quo}_k(L)$ is finite; the distinct-word variant "largest special point" is already proved in `crit9.tex:657–807`).

## Result Summary

**YES — proved completely and self-containedly.** See [PROOF.md](PROOF.md) and zero-float exact verification script [verify.py](verify.py).

For any integer $k \ge 2$ and any regular language $L \subseteq (\Sigma_k^2)^*$ (accepted by a DFA $M$ with $n$ states, with no zero denominators; zero-denominator words are trivially filtered out by intersecting with $(\Sigma_k^2)^*(\Sigma_k \times (\Sigma_k \setminus \{0\}))(\Sigma_k^2)^*$):

1. It is decidable whether $\sup \mathrm{quo}_k(L) = \infty$ (iff $\limsup \mathrm{quo}_k(L) = \infty$).
2. Assuming $\sup \mathrm{quo}_k(L) < \infty$, it is decidable whether $\mathrm{quo}_k(L)$ is finite (in which case it has no accumulation points).
3. Assuming $\mathrm{quo}_k(L)$ is infinite and bounded above, let $M'$ be the $(n+1)$-state NFA obtained from $M$ by stripping all leading $[0,0]$ symbols (deterministic after the first transition). Then the largest accumulation point $\alpha = \limsup \mathrm{quo}_k(L)$ is rational and lies in the explicit finite set $T$ of slopes $\gamma(u, v) = ([\pi_1(uv)]_k - [\pi_1(u)]_k) / ([\pi_2(uv)]_k - [\pi_2(u)]_k)$ arising from single-loop paths $u v$ ($|u| \ge 1$, $u_1 \ne [0,0]$, $|v| \ge 1$, $|uv| \le n+1$) and double-loop paths $u v a b$ (with additionally $|b| \ge 1$, $|ab| \le n$, $\delta(q_1, a) = \delta(q_1, ab)$) in $M'$ that can reach an accepting state.
4. For each $\beta \in T$, it is decidable (completely self-containedly using only the $\sup$ algorithm on $L' \cap L_{<\beta}$ and coordinate-swapped $L' \cap L_{>\beta}$) whether $\beta$ is an accumulation point of $\mathrm{quo}_k(L)$. Hence $\alpha = \max\{\beta \in T : \beta \text{ is an accumulation point of } \mathrm{quo}_k(L)\}$ is computable.

Note: In [PROOF.md](PROOF.md) we prove every helper lemma self-containedly (including $L_{\le \beta}, L_{<\beta}, L_{>\beta}, L_{\ne \beta}$ regularity, the mediant monotonicity lemma, the limit lemma, $\sup$ computability, finiteness of $\mathrm{quo}_k(L)$ decidability, and left/right accumulation decidability) and also check the subtle edge cases ($[\pi_2(u)]_k = 0$, $v = [0,0]$, $b = [0,0]$, leading $[0,0]$s, $|a| = 0$, $|y_j| = 0$, $\beta = 0$, and infinite descending chains of isolated special points converging to $\alpha$).

## Pre-Claim Dedup & Novelty Checks

- `targets/`: 0 matches for `schaeffer`, `1104.2303`, `quo_k` (`ws-1612.09343-info-critical-core` unrelated).
- `INDEX.md` / `RESULTS.md`: 0 matches for `schaeffer`, `1104.2303`, `quo_k`.
- `tools/novelty_grep.py Schaeffer Shallit quo_k 1104.2303`: only unrelated `C-6000` (Brzozowski–Shallit–Xu subword-convexity) and `hexagon` base-$3/2$ Thue–Morse.
- `tools/isitsolved_watch.py query "limsup quotient regular"`: `counts={}`.
- `OCv2` citations for `10.1142/S0129054112400655` (15 citations): checked Rowland & Shallit `arXiv:1110.2382` (`krat16.tex`, Feb 2014 / *IJFCS* `26(3):343–365`, 2015, `10.1142/S0129054115500197` — only decides whether a *given* $p/q$ is an accumulation point, does NOT prove $\limsup$ is rational or computable; 0 hits for `limsup` / `limit superior`), Shallit *CSR 2013* survey (`10.1007/978-3-642-38536-0_5`), Goč–Schaeffer–Shallit `1206.5352`, Mousavi–Schaeffer–Shallit *RAIRO* 2016 (`10.1051/ita/2016010`), Baranwal–Schaeffer–Shallit *TCS* 2021 (`10.1016/j.tcs.2021.01.018`), Endrullis–Shallit–Smith *DLT 2017* (`10.1007/978-3-319-62809-7_11`), Ghareghani–Sharifani *TCS* 2021 (`10.1016/j.tcs.2021.02.027`), Bell *JTNB* 2020 (`10.5802/jtnb.1135`), Bugeaud *JTNB* 2015 (`10.5802/jtnb.910`), Coven–Dekking–Keane *Indag. Math.* 2017 (`10.1016/j.indag.2016.11.006`). No resolution of the retracted *WORDS 2011* $\limsup$ claim found.
- `DataCite` `10.4204/EPTCS.63.29`: `404` (EPTCS DOI not indexed on DataCite); `OCv2` `10.4204/EPTCS.63.29`: `200` (contains CSR 2013 citation). `CrossRef` returned `429` during session.
- **Note on VoR:** Paper has both *EPTCS* 63 (2011) and *IJFCS* 23(8) (2012) VoRs; `crit9.tex` in `arXiv:1104.2303` uses `ws-ijfcs.cls` and explicitly cites the *WORDS 2011* / *EPTCS* 63 version as the one with the retracted claim.
