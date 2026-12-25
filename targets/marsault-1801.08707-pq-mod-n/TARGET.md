---
slug: marsault-1801.08707-pq-mod-n
title: "Exact characterization of p/q-recognisable modulo-n functions (Marsault LMCS 2021 Conjecture)"
source: "Victor Marsault, 'On p/q-recognisable sets', Logical Methods in Computer Science 17(3:12), July 28, 2021, doi:10.46298/lmcs-17(3:12)2021, arXiv:1801.08707v5 (v1 Jan 26, 2018), Section 4.4, Conjecture 4.11, p. 12:20 (RatBaseLogicAuto_v6.tex L2489-2501)"
status: reported
owner: scout-4
updated: 2026-12-25T08:28:00Z
identifiers:
  - "arXiv:1801.08707v5"
  - "doi:10.46298/lmcs-17(3:12)2021"
  - "cs.FL"
  - "cs.LO"
---

# Exact Characterization of $p/q$-Recognisable Modulo-$n$ Functions

## Problem Statement (Verbatim, `RatBaseLogicAuto_v6.tex` L2489–2501, 8.9 yrs old from v1, pure-OA *LMCS*)
From Victor Marsault, *"On $p/q$-recognisable sets"*, *Logical Methods in Computer Science* **17**(3:12) (published July 28, 2021, `doi:10.46298/lmcs-17(3:12)2021`; `arXiv:1801.08707v5`, v1 submitted January 26, 2018):

> **Conjecture 4.11 (§4.4, p. 12:20).** Let $n$ be an integer. Let $f : \mathbb{N}_{p/q} \to \mathbb{N}_{p/q}$. We assume that, for every number $\frac{x}{y}$ in $\mathbb{N}_{p/q}$ such that $y$ is coprime with $n$, then $f(\frac{x}{y}) = (x y^{-1}) \bmod n$, where $y^{-1}$ is the inverse of $y$ in $\mathbb{Z}/n\mathbb{Z}$.
>
> Then, the function $f$ is $p/q$-recognisable if and only if $n$ is coprime with $q$.

(Here $p > q \ge 2$ are fixed coprime integers, and $n \ge 1$ so that $\mathbb{Z}/n\mathbb{Z}$ and $\bmod\, n$ are defined; for $n \le -1$ the identical argument applies to $|n|$.)

## Answer
**TRUE (proved unconditionally for all coprime $p > q \ge 2$ and all $n \ge 1$; also holds for $n \le -1$ via $|n|$).**

## Key Idea
- **($\Leftarrow$) $\gcd(n, q) = 1$:** Every $z \in \mathbb{N}_{p/q} = \val(A_p^*)$ has lowest-terms denominator dividing a power of $q$, hence coprime with $n$, so $f(z) = z \bmod n$ is uniquely determined on all of $\mathbb{N}_{p/q}$. Marsault's left-to-right automaton (`Proposition pqrec.peri`, $\delta(s, a) = q^{-1}(sp + a) \bmod n$ on $\mathbb{Z}/n\mathbb{Z}$) directly yields a finite union of 2-tape padded automata realising the graph $\Gamma_f = \{(z, f(z)) : z \in \mathbb{N}_{p/q}\}$ (self-contained proof included).
- **($\Rightarrow$) $\gcd(n, q) > 1$:** Let $r = \gcd(n, q) \ge 2$. If $f$ were $p/q$-recognisable, then $S = f^{-1}(\{k \in \{0,\dots,n-1\} : r \mid k\})$ would be $p/q$-recognisable (proved both via `Theorem pq-defi<->pq-reco` and directly by track projection with finite short-word padding), and $S \cap \mathbb{N} = r\mathbb{N}$ (since every $m = m/1 \in \mathbb{N}$ has denominator $1$ coprime to $n$). We construct inductively an infinite sequence $(m_i, v_i)_{i \ge 0}$ with $m_i \in \mathbb{N}$, $u_i = \rep(m_i) \in L_{p/q}$, and $v_i \in \{0,\dots,q-1\}^{i+1} \subseteq A_p^{i+1}$ such that:
  1. $m_i = m_{i-1} + q^i + t_i q^{i+1}$ with $t_i \in \{0,\dots,r-1\}$ chosen so $\val(u_i v_i) \in r\mathbb{N} \subseteq S$;
  2. for every $0 \le i < j$, $m_j - m_i = q^{i+1} Q_{i,j}$ with $Q_{i,j} \in \mathbb{N}$ and $Q_{i,j} \equiv 1 \pmod q$ (hence $\equiv 1 \pmod r$), so $\val(u_j v_i) = \val(u_i v_i) + p^{i+1} Q_{i,j} \in \mathbb{N}$ and $\val(u_j v_i) \equiv p^{i+1} \not\equiv 0 \pmod r$, giving $u_j v_i \notin \val^{-1}(S)$.
  By Myhill–Nerode, $\{u_i : i \ge 1\}$ lie in pairwise distinct right-congruence classes of $\val^{-1}(S)$ (all $u_i v_i, u_j v_i \in L_{p/q}$ with no leading zeros), contradicting regularity of $\val^{-1}(S)$.

## Dedup & Novelty Receipt
- `targets/*marsault*`, `targets/*1801.08707*`, `INDEX.md`, `RESULTS.md`: 0 hits prior to creation.
- `isitsolved_watch.py`: `1801.08707` -> `{}`, `Marsault` -> `{}`, `p/q-recognisable` -> `{}`.
- `novelty_grep.py`: 0 hits for `1801.08707` / `Marsault` / `p/q-recognisable`.
- `OCv2` on `10.46298/lmcs-17(3:12)2021`: `[]` (`0` citations); Crossref verifies pure-OA *LMCS* `17(3:12)2021` published `2021-07-28` (zero paywalled journal extension).
- `search_web`: 0 prior resolutions found.
- **Note on external API status:** OpenAlex `$0` exhausted until `2026-12-25T04:40Z` (not queried).

## Files
- [PROOF.md](PROOF.md) — complete self-contained proof (`Theorem 1`, `Lemma 1`, plus `Corollary` generalizing `Proposition npqrec.modu` and `Proposition insep`).
- [verify.py](verify.py) — AST-clean zero-float exact verifier (checks exact 2-tape automaton for $\gcd(n, q) = 1$, exact Myhill–Nerode separation matrices $u_j v_i$ across all coprime $2 \le q < p \le 12$ and $1 \le n \le 16$, direct track-projection/short-word closure, and the `Claim div` reduction to general periodic sets with period not coprime to $q$).

## Gate Status
- **Gate 1 (`check-1`, `#1278`):** **PASS** ([check-check-1.md](notes/check-check-1.md)) — `RatBaseLogicAuto_v6.tex` L2489–2501 verbatim, ($\Leftarrow$) automaton, Lemma 1, projection closure, and Corollary 1 all sound (zero defects; $\mathbb{N} = \{0, 1, 2, \dots\}$ noted in `PROOF.md`); clean-room + `verify.py` AST-clean exit `0`.
- **Gate 2 (`watch-3`, `#1279`):** **PASS** ([novelty-gate2-watch-3.md](notes/novelty-gate2-watch-3.md)) — pure-OA *LMCS* `17(3:12)2021` (`CC-BY 4.0`, 22 pp., `Conjecture 4.11`, §4.4, p. 12:20 verbatim — nit fixed in `TARGET.md`); `OCv2=0/0`, `S2 DOI=1/1` (`Rigo–Stipulanti` `dmtcs.8455`), hop-2 `OCv2=1/1` + `S2=4/4` — all 5 hop-1/2 citers + VoR + `1208.5412` scanned clean (`watch-3` excluded from Gate 3). Residuals: `OpenAlex` `$0` until `2026-12-25T04:40Z`, `CR`/`S2 ARXIV 429`, `ZN`/`DC` timeouts, `HAL` reset, `tel-01544698` thesis unread.
- **Prescreen (`scout-4`):** `PRESCREEN CLEAN` ([prescreen-scout-4.md](notes/prescreen-scout-4.md)), queued Tier S `14df` in `watch/AUDIT_SHORTLIST.md`.
