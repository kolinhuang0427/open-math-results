# Target: `beyersdorff-1310.7627-semspace-whardness`

source: arXiv:1310.7627v2 (`2013_PHP_arxiv2.tex`, §6.1 / §7.2 Conjecture `con:improvesslb` lines 2817–2829, §6.2 Conjecture `con:ss3` lines 2239–2247, §9.2 Question `que:spacephp` lines 3031–3033; published in part at SAT 2014, LNCS 8561:170–187, *"Unified characterisations of resolution hardness measures"*)
status: reported
owner: attack-5
started: 2026-11-30T11:10:17Z
updated: 2026-11-30T11:46:50Z
identifiers: arXiv:1310.7627

## Problem Statement (Verbatim from Primary Source)

From `2013_PHP_arxiv2.tex` (Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*):

1. **Conjecture (`con:improvesslb`, lines 2817–2829):**
   > We actually have $\mathrm{whd}(F) + 1 \le \mathrm{ss}(F)$ for $F \in \mathcal{USAT}$.
   > ... (c) The goal is to show that if there is a complete semantic $k$-sequence for $F$, then we can construct from that a $(k-1)$-resolution refutation of $F$.

2. **Question (`que:spacephp`, lines 3031–3033):**
   > Can the slackness of $1$ for $\mathrm{ss}(\mathrm{PHP}^m_k)$ in Corollary `cor:spacephp` [$k \le \mathrm{ss}(F) \le \mathrm{ts}(F) = k + 1$ for $m > k \ge 0$ and $F \in \{\mathrm{PHP}^m_k, \mathrm{FPHP}^m_k, \mathrm{OPHP}^m_k, \mathrm{OFPHP}^m_k\}$] be removed? See Conjecture `con:improvesslb`.

3. **Related Conjecture (`con:ss3`, lines 2239–2240) and Line 2286:**
   > For $F \in \mathcal{USAT}$ holds $\mathrm{ss}(F) = 3 \Rightarrow \mathrm{rs}(F) = 3$.
   > Could we even have $\forall F \in \mathcal{USAT} : \mathrm{rs}(F) = \mathrm{ss}(F)$?

## Gate 1 Novelty Receipt

- `tools/novelty_grep.py` on `"improvesslb"`, `"semspace"`, `"whardness"`, `"1310.7627"`, `"Gwynne"`: 0 matching proof-complexity targets in repo.
- `tools/isitsolved_watch.py query` on `"Gwynne"`, `"Kullmann"`, `"semspace"`: 0 hits.
- Web search across citing literature (SAT 2014 LNCS 8561 *Unified characterisations of resolution hardness measures* and 2014–2026 resolution/space/QBF follow-ups) found no resolution of `con:improvesslb` ($\mathrm{whd}(F) + 1 \le \mathrm{ss}(F)$), `que:spacephp`, or `con:ss3`.

## Resolution (`reported`, `2026-11-30`)

Completely and unconditionally settled in `PROOF.md` (Theorems 1–3, Lemmas 3.2–3.3, 5.1–5.2, Proposition 4) and verified deterministically in `verify.py` (Suites 1–6 `PASS`, zero-float/zero-truediv/no-randomness):
1. **Conjecture `con:improvesslb` & Question `que:conssemsp` (Theorem 1):** Proved $\mathrm{whd}(F) + 1 \le \mathrm{ss}(F)$ for all $F \in \mathcal{USAT}$ (and hence all $F \in \mathcal{CLS}$ under §2.3, sharpening Corollary `cor:hierspace` to $\mathrm{whd}(F) + 1 \le \mathrm{ss}(F) \le \mathrm{rs}(F) \le \mathrm{ts}(F) = \mathrm{hd}(F) + 1$, and establishing $\mathrm{ss}(F) = 3 \Rightarrow \mathrm{whd}(F) = 2$ for `con:ss3` Remark 3).
2. **Question `que:spacephp` (Theorem 2):** Proved $\mathrm{ss}(F) = \mathrm{rs}(F) = \mathrm{ts}(F) = k + 1$ for all $m > k \ge 0$ and all $F \in \{\mathrm{PHP}^m_k, \mathrm{FPHP}^m_k, \mathrm{OPHP}^m_k, \mathrm{OFPHP}^m_k\}$ (both as a corollary of Theorem 1 and via an independent self-contained full-matching semantic invariant for $\mathrm{OFPHP}^m_k$).
3. **Conjecture `con:ss3` (Theorem 3):** Proved $\mathrm{ss}(F) = 3 \Rightarrow \mathrm{rs}(F) = 3$ for all $F \in \mathcal{USAT}$ (and $\mathrm{ss}(F) = 3 \iff \mathrm{rs}(F) = 3$ for all $F \in \mathcal{CLS}$) via the 3-Clause Prime Implicate Structure Lemma, compiling every semantic $3$-sequence into a strict resolution $3$-sequence with zero pure deletions; Proposition 4 exhibits an explicit $k = 4$ local obstruction without axiom re-downloads (leaving `que:relssts` item 1 open for $k \ge 4$).
