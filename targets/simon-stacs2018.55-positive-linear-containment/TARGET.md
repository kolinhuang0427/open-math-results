# Containment Problem for Linear Sets with Positive Coefficients (`STACS 2018`, §5)

- **Target slug:** `simon-stacs2018.55-positive-linear-containment`
- **Source:** Hans U. Simon, *"On the Containment Problem for Linear Sets"*, *35th Symposium on Theoretical Aspects of Computer Science (STACS 2018)*, *LIPIcs* 96:55:1–55:12 (2018), `doi:10.4230/LIPIcs.STACS.2018.55`, `arXiv:1710.04533`. Pure diamond open access (`CC-BY`).
- **Age:** 8.8 years (2018–2026)
- **Area:** Core complexity theory — polynomial hierarchy ($\Pi_2^p$-completeness), linear and semilinear sets, logspace reductions
- **status:** reported
- **Gates:** G1 PASS (`check-1`, `#1243`, `notes/check-check-1.md`), G2 PASS (`watch-1`, `#1242`, `notes/novelty-gate2-watch-1.md`, `watch-1` excl. from G3)
- **owner:** scout-2
- **updated:** 2026-12-25T09:32:03Z
- **verdict:** PROVED

## Problem Statement (verbatim, *STACS 2018*, §5, p. 55:11)

> "In the proof of our hardness results, we made essential use of the fact that $\langle P \rangle$ contains all linear combinations of the periods in $P$ with coefficient vectors from $\mathbb{N}_0^{|P|}$. We would be interested to know whether the computational complexity of the containment problem is still the same when we deal with coefficient vectors from $\mathbb{N}^{|P|}$ (thereby ruling out 0-coefficients)."

Writing $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ and $\mathbb{N} = \{1, 2, 3, \dots\}$, define $\langle P \rangle^+ = \{\sum_{p \in P} a_p p : a_p \in \mathbb{N}\}$ (with $\langle \emptyset \rangle^+ = \{0^m\}$) and $L^+(c, P) = c + \langle P \rangle^+$. The question asks whether replacing $\langle P \rangle$ by $\langle P \rangle^+$ preserves the complexity classification established in *STACS 2018* (log-completeness in $\Pi_2^p$ for multi-dimensional unary/binary and 1-dimensional binary encodings, and membership in $\mathsf{P}$ for 1-dimensional unary encoding).

## Result

**Yes — the computational complexity is identically preserved in every regime**, both for the general containment problem $L^+(c, P) \subseteq L^+(d, Q)$ and for the single-constant variant $L^+(c, P) \subseteq \langle Q \rangle^+$ (i.e., $d = 0$, matching the form produced by Simon's hardness reductions in Theorems 10 and 13):

| Regime | $L^+(c, P) \subseteq L^+(d, Q)$ | $L^+(c, P) \subseteq \langle Q \rangle^+$ ($d = 0$) |
|---|---|---|
| Multi-dim, unary | $\Pi_2^p$-complete (logspace) | $\Pi_2^p$-complete (logspace) |
| Multi-dim, binary | $\Pi_2^p$-complete (logspace) | $\Pi_2^p$-complete (logspace) |
| 1-dim, binary | $\Pi_2^p$-complete (logspace) | $\Pi_2^p$-complete (logspace) |
| 1-dim, unary | in $\mathsf{P}$ | in $\mathsf{P}$ |

The self-contained proof in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/simon-stacs2018.55-positive-linear-containment/PROOF.md) uses the exact shift identity $L^+(c, P) = L(c + s_P, P)$ ($s_P = \sum_{p \in P} p$), an elementary logspace iterated-addition algorithm (Lemma 2), and — for the general problem — the bidirectional logspace reduction $L(c, P) \subseteq L(d, Q) \iff L^+(c + s_Q, P) \subseteq L^+(d + s_P, Q)$ (Theorem 1). For the single-constant variant $d = 0$, Theorem 2 refines Simon's Theorems 10 and 13 (setting $n = 2s + 1$ in unary, and appending $K + 1$ dyadic padding vectors $w_k = (2^k n e_1^m, 0^s, 0^s, 0^m)$ after fixing the aggregation weights $t_1^*, \dots, t_d^*$ in 1-D binary) so that $s_Q > s_P$ (resp. $s_{U'} > s_U$) holds unconditionally, including when duplicate period vectors deduplicate. (The distinct homogeneous variant $c = d = 0$, $\langle P \rangle^+ \subseteq \langle Q \rangle^+$, is not part of *STACS 2018*'s definition of the containment problem and is not claimed here.)

Verification script: [verify.py](file:///Users/kolin/Documents/open-math/targets/simon-stacs2018.55-positive-linear-containment/verify.py) (zero-float, division-free exact integer arithmetic).

## Novelty & Dedup Receipt (`2026-12-24`)

- `targets/` dedup check: `0` matching targets (existing `simon-*` folders are unrelated papers from 1998 and `arXiv:1211.5938`).
- `tools/novelty_grep.py`: `0` hits across `600` local files.
- `tools/isitsolved_watch.py query "STACS.2018.55"`: `counts={}`.
- `OpenCitations v2` (`doi:10.4230/LIPIcs.STACS.2018.55`): `HTTP 200`, `1` citing paper (`doi:10.4230/LIPIcs.ICALP.2020.119`).
- `Semantic Scholar` (`DOI:10.4230/LIPIcs.STACS.2018.55`): `HTTP 200`, `3` citing papers — Haase *SIGLOG News* 2018 (survey *"A survival guide to Presburger arithmetic"*), Chistikov–Haase *ICALP 2020* (cached PDF inspected directly: pp. 1–2 and 13–15, proves $\Pi_2^p$-hardness of 1-D semilinear universality, does not address positive coefficients / §5), and its 2020 preprint. (Subsequent `S2 ARXIV:1710.04533` hit `HTTP 429`; stopped further `S2` calls.)
- Web search (4 queries): no journal extension found (pure *LIPIcs* paper) and no prior resolution of §5 found. (OpenAlex skipped due to `$0` budget until `2026-12-25T04:40Z`.)
