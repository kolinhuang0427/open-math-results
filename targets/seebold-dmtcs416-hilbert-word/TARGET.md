# Tag-Systems for the Hilbert Curve — Subword Complexity and Square / Super-Critical Exponent Classification of $\mathcal{H}$

- **Status:** reported
- **Outcome:** proved
- **Source:** Patrice Séébold, *Tag-systems for the Hilbert curve*, *Discrete Mathematics and Theoretical Computer Science* **9:2** (2007), pp. 213–226 (`received 20 Dec 2004, revised 23 Apr 2005, accepted 27 Jun 2005`; online `2007-01-01`; **19.9 yr** as of `2026-12-27`).
- **Owner:** scout-3
- **Updated:** 2026-12-28T06:06:11Z
- **Identifiers:** `doi:10.46298/dmtcs.416`, `dmtcs:416`, `hal:lirmm-00184092v2`, `hal:hal-00966523v1`, `CorpusId:7940012`, `DBLP:journals/dmtcs/Seebold07`
- **Citations:** Crossref `is-referenced-by-count = 1`; OpenCitations v2 `1` (`2019-08-18 doi:10.1080/09720529.2019.1689611`, `c20+ = 0`); Semantic Scholar `19` citers (all `19` checked by title: antennas, P-systems, space-filling curve arithmetic/visualization; none addressing subword complexity or super-critical exponent).

## Primary VoR & Related PDF Copies
- **Primary typeset *DMTCS* 9:2 VoR (HAL v2):** `https://hal-lirmm.ccsd.cnrs.fr/lirmm-00184092/file/667-2366-1-PB.pdf` — `272,947` bytes, `15` PDF pages (`1`-p. HAL v2 cover + `14`-p. typeset *DMTCS* **9:2**, pp. 213–226), SHA-256 `9906e315c782eed4b6fe684fe1f3d5f74bc85b845fc876d4505c02d6204c3355`. Prints `received 20 Dec 2004, revised 23 Apr 2005, accepted 27 Jun 2005`, `1365–8050 © 2007 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`, `hal-authorisation-v1`, watermark `hal-00966523, version 1 - 26 Mar 2014` (no CC license string).
- **Episciences overlay PDF (author-copy discrepancy disclosed):** `https://dmtcs.episciences.org/416/pdf` (`220,837` bytes, `15` pp., SHA-256 `dcb485efb9fe0946646c25258fd0be9f139221d24a94797d4a555a3db1183dc3`) carries a *Journal of Automata, Languages and Combinatorics* author-copy LaTeX template header (`© Otto-von-Guericke-Universität Magdeburg`, no CC string). Its Theorem 10 $\gamma'$ table matches the typeset *DMTCS* VoR identically, and §5 matches up to a single `1`-character line-wrap difference (`'e- powers'` vs. `'e-powers'`).
- **HAL v1 copy:** `https://hal.science/lirmm-00184092v1/document` (`304,560` bytes, `16` pp., SHA-256 `a3b271bce1cb1508bd06c26e3f0fb65c831215b82a4d61b873598b6f6d4bb345`) is a `1`-p. HAL v1 cover sheet prepended to the Episciences *JALC*-template PDF.
- **Errata:** `0` errata, corrigenda, or retractions on the DMTCS landing page (`https://dmtcs.episciences.org/416`).

## Verbatim Open Problems (§5 Further questions, pp. 225–226 of *DMTCS* VoR / PDF pp. 14–15)
> "The subword complexity of an infinite word $w$ is the function counting the number of distinct length-$n$ subwords of $w$. It is reasonable to hope that, using either the HD0L-system or the tag-system generating $H$, the complexity function of this word could be obtained."
>
> "Let us call *super-critical exponent* of an infinite word $w$ the number $e_s$ such that $w$ contains $\alpha$-powers for every rational number $\alpha < e_s$, but has no $\alpha$-powers for $\alpha > e_s$ (again, it may or may not have $e_s$-powers). Of course $e_s \le e$. ... But, in the present case the super-critical exponent is undoubtedly less than $3$ because, from Theorem 7, $H$ cannot contain all rational powers less than $3$."

*(Context: Theorem 10, p. 224 / PDF p. 13, expresses the infinite Hilbert word as $H = h'((\gamma'^2)^\omega(\omega_1))$, where $\gamma' : \Omega'^* \to \Omega'^*$ is a `4`-uniform morphism on $\Omega' = \{\omega_1, \dots, \omega_8\}$ and $h' : \Omega'^* \to \{u, \bar u, r, \bar r\}^*$ is a literal coding. Theorem 7 states that the only cubes in $H$ are $x^3$ for a single letter $x$, and that $H$ is $4$-power-free.)*

## Summary of Results (`PROOF.md`, verified by `verify.py`)
1. **Theorem 1 — Exact subword complexity $p_H(n)$ for all $n \ge 1$:**
   $p_H(1..5) = (4, 12, 28, 44, 60)$, and for every $k \ge 1$ and $4^k + 2 \le n \le 4^{k+1} + 1$:
   - $20n - 4 \cdot 4^k - 24$ for $4^k + 2 \le n \le 2 \cdot 4^k$,
   - $16n + 4 \cdot 4^k - 24$ for $2 \cdot 4^k + 1 \le n \le 3 \cdot 4^k + 2$,
   - $12n + 16 \cdot 4^k - 16$ for $3 \cdot 4^k + 3 \le n \le 4^{k+1} + 1$.
   Proved via `4`-uniform synchronization ($|F_4(W)| = 56$, $|F_5(H)| = 60$), the exact $F_5$ prefix-coding collision lemma (all $12$ collisions of $(h'(a_0), a_1, \dots, a_4)$ occur strictly at starting residue $3$, while $4$ non-residue-$3$ collisions at $F_4$ account for $q_B(4) = h_B(13) = h_B(49) = 12$), $d^+_H(u) = 2$ for all right-special factors of length $m \ge 5$, and exact recurrences for $t_A, t_B, q_A, q_B, h_A, h_B$.
2. **Theorem 2 — Complete square classification & super-critical exponent:**
   - For every $k \ge 0$, $L_W(4^k) = 2 \cdot 4^k$ and **$L_H(4^k) = 2 \cdot 4^k + 1$** (witnessed by $h'(\gamma'^k(7,1,1,3))$, using the $2$-cycle $\gamma'(7)[3] = 1, \gamma'(1)[3] = 7$ and the strengthened induction $P(k)$ over all residues $r \in \{0,1,2,3\}$).
   - For every $p \notin \{4^k : k \ge 0\}$, $L_W(2) = 3$, $L_W(p) \le 2p - 2$ ($p \ge 3$), and **$L_H(p) < 2p$** (specifically $L_H(2)=3, L_H(3)=4, L_H(8)=12$, $L_H(p) \le p+4$ for $4 \nmid p, p \ge 5$, and $L_H(4p') \le 2p - 4$ for $p' \ge 3, p' \notin \{4^k\}$).
   - Thus $H$ contains a square of period $p$ **iff** $p = 4^k$ ($k \ge 0$).
   - **Wording caveat & non-claims:** Because $H$ contains unary cubes $u^3$ ($p = 1$, exponent $3$), no real $e_s < 3$ literally avoids all $\alpha$-powers with $\alpha > e_s$. The maximum **non-unary** exponent ($p \ge 2$) is **$9/4$** (uniquely at $p = 4$), and excluding unary cubes (or taking the asymptotic critical exponent $\limsup_{|x|\to\infty} |x|/\mathrm{per}(x)$), the super-critical exponent of $H$ is **$2$**. Other remarks in §5 (e.g., general tag-systems or higher-dimensional space-filling curves) are **not** claimed here.
   - **Disclaimer:** This proof is not externally peer-reviewed and not formalized in Lean 4.

## Verification
Command: `/usr/bin/time -p .venv/bin/python -B -W error -u targets/seebold-dmtcs416-hilbert-word/verify.py` (`real 21.30`, `user 21.19`, `sys 0.07`, exit `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 nodes=4713
DMTCS416_VERIFY_OK f2=24 f3=40 sync_w4=56 sync_h5=60 f4_multi=12(non_res3=4) f5_multi=12(non_res3=0) p_h_1_270=EXACT(p257=4092,p270=4352) rs_5_68=EXACT(d+=2) qA_1_4=[4, 4, 4, 4] qB_1_4=[4, 12, 12, 12] bad_xxz=0 wit_7113_at=94(k0_5=6/6) w_lens=[2, 3, 4, 8, 8, 7, 8, 12] h_lens=[3, 3, 4, 9, 9, 7, 9, 12] sq_pers=[1, 4, 16, 64, 256] pow4_lens=[3, 9, 33, 129, 513] max_nonunary=9/4(p=4)
```
Keyword scan on `verify.py` matches only inside `ast_self_audit` (`open` at L6, L70, L74; banned-call/type string literals `eval`, `exec`, `__import__`, `getattr`, `setattr`, `delattr`, `compile`, `globals`, `locals`, `vars` at L29–L38; `float`, `complex` at L62, L65).

## Residual Prior-Art Notes
Closed/unretrieved secondary works screened by title/abstract/web summaries only (not full text): Thiagarajan et al. (2019, `doi:10.1080/09720529.2019.1689611`), Couch–Daniel–McNicholl (2012), Ceterchi et al. (2015/2018), Yang–Tan (2014/2015), Kitaev–Mansour–Séébold (2004, Peano curve), and Shallit (2022, *The Logical Approach to Automatic Sequences*). Full-text checked OA papers (`arXiv:2106.01062v1`, `arXiv:1311.2868v2`, `arXiv:1508.03817`, `doi:10.1051/ita/2011104`) contain no subword complexity formula or square/super-critical exponent classification for $H$.
