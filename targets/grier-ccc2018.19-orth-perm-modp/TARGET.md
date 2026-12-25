---
status: reported
owner: scout-3
updated: 2026-12-25T09:27:25Z
identifiers:
  doi: 10.4230/LIPIcs.CCC.2018.19
  arxiv: 1610.04670v2
  venue: CCC 2018 (LIPIcs 102:19:1-19:29)
  license: CC-BY 3.0
---

# Grier & Schaeffer (CCC 2018) — Permanent of an Orthogonal Matrix Modulo Every Prime $p \ge 5$

## Source & Verbatim Open Problem

- **Paper:** Daniel Grier and Luke Schaeffer, *"New Hardness Results for the Permanent Using Linear Optics"*, 33rd Computational Complexity Conference (CCC 2018), *LIPIcs* 102, Article 19, pp. 19:1–19:29, `doi:10.4230/LIPIcs.CCC.2018.19`, `arXiv:1610.04670v2` (CC-BY 3.0 per VoR PDF p. 1 and DataCite).
- **Verbatim question** (§6 *Open Problems*, p. 19:17):
  > "For instance, is computing the permanent of an orthogonal matrix modulo a prime $p$ hard for all $p \neq 2, 3$? Notice that our result only gives $\mathrm{Mod}_p\mathrm{P}$-hardness for $1/16$th of all primes."
- **Related remark** (§4, p. 19:14):
  > "We leave open how hard it is to compute the permanent of an orthogonal matrix over $\mathbb{F}_p$ for the remaining $15/16$ of all primes."

## Verdict

**YES — completely settled for every prime $p \ge 5$.** For every fixed prime $p \ge 5$, testing $\mathrm{per}(L) \not\equiv 0 \pmod p$ for an input matrix $L \in \mathrm{SO}(n, \mathbb{F}_p)$ (and hence also for $L \in \mathrm{O}(n, \mathbb{F}_p)$) is $\mathrm{Mod}_p\mathrm{P}$-complete under polynomial-time many-one reductions (Def. 28), and the function problem of computing $\mathrm{per}(L) \bmod p$ is $\mathrm{Mod}_p\mathrm{P}$-hard under single-call scaling reductions $\mathrm{FP}^{\mathcal{O}[1]}$ (§1.1).

## Summary of Proof (`PROOF.md`)

Instead of porting a real-optical $\mathbb{Q}(\sqrt{2}, \sqrt{3}, \sqrt{2+\sqrt{2}}, \sqrt{3+\sqrt{6}})$ circuit modulo $p$, we construct a direct, square-root-free linear-optical reduction from `#3-SAT mod p` (via `#IND-SET mod p` with $K_{p-1}$ cliques) using explicit rational/finite-field special orthogonal gadgets of constant size:
1. **Encoding gadget $E \in \mathrm{SO}(4, \mathbb{Z}[1/6])$** (works for **all** $p \ge 5$, zero exceptions): row-permuted Householder reflection $I_4 - \frac{2}{12} v v^T$ for $v = (1,1,1,3)$, giving exact amplitudes $c_{11} = 1/18$, $c_{20} = 0$, and $c_{02} = -4/9$ (in division-free multiset-permanent normalization; $d_0 = -12/25$ at $D$ for $p \ge 11$, giving $w_0^{\mathrm{ED}} = 16/75$ and $w_1^{\mathrm{ED}} = -7/450$).
2. **Decoding gadget $D \in \mathrm{SO}(2, \mathbb{Z}[1/5])$** for all $p \ge 11$ (and explicit $D_5 \in \mathrm{SO}(3, \mathbb{F}_5)$, $D_7 \in \mathrm{SO}(3, \mathbb{F}_7)$): yields nonzero encoding+decoding weights $w_0^{\mathrm{ED}}, w_1^{\mathrm{ED}} \in \mathbb{F}_p^\times$ (ratio $-7/96$ for all $p \ge 11$).
3. **Interaction gadget $V(t) \in \mathrm{SO}(4, \mathbb{Q})$**: $t = 2$ covers all $p \ge 5$ except $p = 7, 17$ (exact `NAND` at $p = 5$; Ising parameter $\omega = -15/49 \notin \{0,1,-1\} \pmod p$ for all $p \ge 11, p \neq 17$); $t = 5$ covers $p = 17$ ($\omega \equiv 10 \pmod{17}$); explicit $V_7 \in \mathrm{SO}(5, \mathbb{F}_7)$ covers $p = 7$ ($\omega \equiv 3 \pmod 7$).
4. **Vertex-weight gadgets $W \in \mathrm{SO}(k, \mathbb{F}_p)$**: Householder reflections $H(1,b,c)$ with negated row for $p = 5, 7$, and left-quaternion matrices $Q(a,b,c,d) \in \mathrm{SO}(4, \mathbb{F}_p)$ for all $p \ge 11$. We prove their weight ratios generate $\mathbb{F}_p^\times$ for every prime $p \ge 5$ (elementary 3-line Lagrange argument for $p \equiv 3 \pmod 4$; index-$4$ closure + Riemann–Hurwitz/Weil bound for $p \equiv 1 \pmod 4$ with $p \ge 53$, plus direct verification for $p < 53$).
5. **Division-free composition over $\mathbb{F}_p$**: every intermediate occupation number in every nonzero term is at most $2$, so only division by $2! = 2 \in \mathbb{F}_p^\times$ is ever used (no $\sqrt{2}$, no $m! \ge p$ issue even at $p = 5$).

## Dedup & Novelty Notes

- Checked `targets/`, `INDEX.md`, `RESULTS.md`, `tools/isitsolved_watch.py`, `tools/novelty_grep.py`, DataCite (`CC-BY 3.0`), OpenCitations (`OCv2 = 2`, neither touches this open problem), arXiv API (`1610.04670v2` latest), and `search_web` — no prior settlement found. Note: Zenodo `25463444` concerns the unrelated Aaronson–Grier–Schaeffer trichotomy conjecture.
- Zero paywalled journal extension.

## Verification

- `verify.py` (pure integer, zero-float, zero-div, AST-clean): run `.venv/bin/python -B -W error -u targets/grier-ccc2018.19-orth-perm-modp/verify.py`.
