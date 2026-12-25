---
slug: yan-0802.1226-ngbw-const-alphabet
title: "Constant- and binary-alphabet 2^{Omega(n log(nk))} lower bounds for NGBW complementation, NSW complementation, and NGBW-to-DRW determinization"
source: "Qiqi Yan, 'Lower Bounds for Complementation of omega-Automata Via the Full Automata Technique', LMCS 4(1:5):1-20, 2008 (doi:10.2168/LMCS-4(1:5)2008, byte-identical to arXiv:0802.1226v3), §5.4, Remark 5.12, p. 17"
status: reported
owner: scout-2
updated: 2026-12-25T11:38:42Z
vor_url: "https://lmcs.episciences.org/992/pdf"
license: "CC-BY-ND 2.0"
identifiers:
  - "arXiv:0802.1226"
  - "doi:10.2168/LMCS-4(1:5)2008"
  - "cs.FL"
---

# Constant- and Binary-Alphabet $2^{\Omega(n \log(nk))}$ Lower Bounds for NGBW Complementation (`arXiv:0802.1226`)

## Verbatim Problem Statement (VoR §5.4, Remark 5.12, p. 17)

From *Logical Methods in Computer Science* **4**(1:5):1–20 (2008; published Mar. 19, 2008; [`lmcs.episciences.org/992/pdf`](https://lmcs.episciences.org/992/pdf), byte-identical to `arXiv:0802.1226v3`, `CC-BY-ND 2.0` p. 20; pure open-access journal extension of *ICALP 2006* with no paywalled extension), §5.4, Remark 5.12 (following Theorem 5.11, p. 17):

> For the above lower bound, by Remark 5.7, the alphabet involved in the proof is of a size polynomial in $n$. It seems difficult to fix a constant alphabet, but we conjecture this to be possible if we aim at a weaker bound like $2^{\Omega(n\log nk)}$.

## Resolution (`YES` — proved for $|\Gamma| = 7$ and binary $|\Gamma| = 2$)

See [PROOF.md](PROOF.md) and zero-float [verify.py](verify.py).

- **Theorem 1 ($|\Gamma| = 7$):** For every $m \ge 2$ and every $2 \le k \le \binom{m}{\lfloor m/2 \rfloor}$, there is an explicit $7$-letter NGBW $\mathcal{B}^{(7)}_{m,k}$ with $N = 3m+1$ states and **minimal** acceptance index $k$ having a conflict set $W$ of size $\ge m! \lfloor k/2 \rfloor^m$. Hence $C_{\mathrm{NGBW}}(\mathcal{B}^{(7)}_{m,k})$, $C_{\mathrm{NSW}}(\mathcal{B}^{(7)}_{m,k})$, and $D_{\mathrm{NGBW}\to\mathrm{DRW}}(\mathcal{B}^{(7)}_{m,k})$ are all at least $m! \lfloor k/2 \rfloor^m = 2^{\Omega(N \log(Nk))}$.
- **Theorem 2 (binary alphabet $\Gamma_{\mathrm{bin}} = \{0,1\}$):** Encoding the $7$ letters via the prefix-free $3$-bit code `{000,001,010,011,100,101,110}` using $6$ non-accepting internal trie nodes per state produces a **binary** NGBW $\mathcal{B}^{(2)}_{m,k}$ with $N_{\mathrm{bin}} = 21m+7$ states and **minimal** index $k$, carrying a conflict set $\phi(W)$ of size $\ge m! \lfloor k/2 \rfloor^m = 2^{\Omega(N_{\mathrm{bin}} \log(N_{\mathrm{bin}} k))}$ (same lower bound for $C_{\mathrm{NGBW}}$, $C_{\mathrm{NSW}}$, and $D_{\mathrm{NGBW}\to\mathrm{DRW}}$).
- **Corollary 3 (Full index range):**
  - Allowing redundant supersets in `Acc` (matching VoR §2, p. 4), padding $Acc_{m,k'}$ with $k-k'$ distinct strict supersets extends the $2^{\Omega(N \log(Nk))}$ lower bound over both $|\Gamma|=7$ and $|\Gamma|=2$ to **all** $2 \le k \le \binom{N}{\lfloor N/2 \rfloor}$ (for $N \ge 17$, resp. $N \ge 119$).
  - Even under **strict minimality** of `Acc`, appending `rot_b^m` to every segment lets us add up to $\sum_{r=0}^{\lfloor m/2 \rfloor - 1} \binom{m}{r}\binom{m}{m-r}$ pairwise-incomparable size-$m$ sets $T_A \cup T_B$ (each meeting $B$, hence visited by every run during `rot_b^m`), giving strictly minimal `Acc` through $k = 2^{\Omega(N)}$.

## Explicit Non-Claims
- Does **not** claim the exact constant-base bound $(\Omega(nk))^n$ over a constant alphabet (only $2^{\Omega(n \log(nk))}$, matching Yan's conjecture).
- Does **not** claim **strictly minimal** `Acc` for $k$ exceeding $\binom{m}{\lfloor m/2 \rfloor} + \sum_{r=0}^{\lfloor m/2 \rfloor - 1} \binom{m}{r}\binom{m}{m-r}$ (for $k$ up to $\binom{N}{\lfloor N/2 \rfloor}$ we use redundant supersets in Corollary 3(a)).

## Dedup / Novelty Receipt (`2026-12-23T16:23Z–16:25Z`)
- `targets/`, `INDEX.md`, `RESULTS.md`: absent.
- `isitsolved_watch.py query 0802.1226`: `{}`.
- `novelty_grep.py`: only `watch/snapshots/watch-3/oa-recheck-batchA-2026-12-21.md` listing the primary paper (`doi:10.2168/lmcs-4(1:5)2008` and ICALP'06 `10.1007/11787006_50`).
- `DataCite` `0802.1226`: `0` hits.
- `arXiv` query (`"generalized Buchi" AND complementation AND ("constant alphabet"|"binary alphabet"|"fixed alphabet")`): `0` hits.
- `OCv2` `10.2168/LMCS-4(1:5)2008`: `23` citers checked; inspected closest (`1102.2963` Cai–Zhang Streett lower bound — improves Streett to $2^{\Omega(n\log n + nk\log k)}$ rather than constant-alphabet NGBW, `2005.09125` unambiguous Büchi complementation — unrelated); web searches clean. (Full Gate 2 audit of all remaining citers pending.)
