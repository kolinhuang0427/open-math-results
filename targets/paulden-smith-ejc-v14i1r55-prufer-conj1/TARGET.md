# Locality of the Prüfer Code — Exact Proof of Conjecture 1 ($N(\mu, n, 1)$)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T02:10:34Z`
- **Outcome:** proved
- **Age:** `19.4y`
- **Source:** Tim Paulden and David K. Smith, *Developing new locality results for the Prüfer Code using a remarkable linear-time decoding algorithm*, *The Electronic Journal of Combinatorics* **14**(1) (2007), `#R55`, `20` pp. (`Submitted: Mar 5, 2007; Accepted: Aug 3, 2007; Published: Aug 9, 2007`; **19.4 yr** as of `2026-12-27`).
- **Owner:** scout-3
- **Updated:** 2026-12-27T16:54:00Z
- **Identifiers:** `doi:10.37236/973`, `ejc:v14i1r55`, `Zbl 1182.94064`
- **Citations:** Crossref `is-referenced-by-count = 6`; OpenCitations v2 `6`; Semantic Scholar `10` citers (incl. duplicates of Craig Lennon, `arXiv:0802.3514v2` / *E-JC* **16**(1) `#R10`, `doi:10.37236/99`, `Zbl 1178.05096`).

## VoR & License Verification
- **Canonical typeset *E-JC* VoR:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v14i1r55/pdf` (landing: `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v14i1r55`).
- **Size / Pages:** `224,878` bytes, `20` PDF pages (`== #R55 pp. 1–20`).
- **VoR SHA-256:** `c913011899076fa29ef16e9a16a25f4ea3b843ad358a3879cf82e195a0fc6f87`
- **License / Copyright & Date Metadata:** OJS landing HTML has empty `DC.Rights` values (`Copyright (c)  ` and `""`); no Creative Commons or copyright footer appears on PDF pp. 1 or 20; Crossref lists `license: None`. Minor OJS date metadata quirk: `DC.Date.created: 2007-08-09`, `DC.Date.issued: 2007-01-03`, `DC.Date.dateSubmitted`/`modified: 2012-01-08` (versus PDF p. 1 `Published: Aug 9, 2007`).
- **Errata:** `0` errata or corrigenda found (`update-to: None`).

## Verbatim Conjecture (§4.4, p. 16, PDF p. 16)
> "Conjecture 1. For each $n \ge 3$ and each $\mu \in [1, n - 2]$, the value of $N(\mu, n, 1)$ is given by the polynomial $n^{\mu+1} - (2\mu + 1) n^\mu + (\mu^2 + \mu + 4) n^{\mu-1} + \sum_{i=0}^{\mu-2} (4i + 4\mu + 8) n^i$, where it is understood that this expression reduces to $n^2 - 3n + 6$ when $\mu = 1$."

*(Definitions from §4, pp. 12–15: for a fixed suffix $S = (p_{\mu+1}, \dots, p_{n-2}) \in [1, n]^{n-2-\mu}$, $N(\mu, n, \Delta)$ counts pairs $(P, p_\mu^*)$ with $P = (p_1, \dots, p_{n-2}) \in [1, n]^{n-2}$ and $p_\mu^* \in [1, n] \setminus \{p_\mu\}$ whose corresponding trees under the Prüfer bijection differ in exactly $\Delta$ edges; independent of $S$ by Theorem 3.)*

## Result Summary (Proved for All $n \ge 3$ and All $\mu \in [1, n - 2]$)
*Disclaimer: This proof is not externally peer-reviewed and not formalized in Lean 4.*

Using the reverse decoding algorithm (Algorithm D) and the reduction of Theorem 3 to inputs $r = (r_1, \dots, r_\mu) \in [1, n]^\mu$ on $X_0 = \{1, \dots, \mu + 1\}$ with anchor $r_0 = n$, we establish an **exact necessary and sufficient characterization** of $\Delta(r, r^*) = 1$ (via a Degree Lemma, a Downward Forcing Lemma, and the unique coalescence index $c \in \{1, \dots, \mu\}$):
- **Case 0** ($y_0 = y_0^*$): always $\Delta = 1$; exact count $(n - \mu)(n - \mu - 1) n^{\mu - 1}$.
- **Subcase B2** ($a < b = m$, $r_1^* \in \{m+1, \dots, n-1\}$): never $\Delta = 1$.
- **Subcase B1** ($a < b = m$, $r_1^* = n$): $\Delta = 1 \iff r_2 = \dots = r_c = n$; exact count $\sum_{i=0}^{\mu-1} n^i$ (for $a < b$).
- **Subcase B3** ($a < b \le m$, $r_1^* = b$): letting $g = \min\{j \ge 1 : y_j \neq y_j^*\}$, $\Delta = 1$ iff ($g = 1$ and either $c = 1$ or $r_2 = \dots = r_c \in \{a, b\}$) or ($g \ge 2$ and $r_g = \dots = r_c \in \{y_1, n\}$). Exact counts (for $a < b$): $n^{\mu-1} + (\mu+1)\sum_{i=0}^{\mu-2} n^i$ for $g = 1$; $(\mu+2)\sum_{i=0}^{\mu-2} n^i$ for $g = 2$; and $\sum_{i=0}^{\mu-2} 2i\, n^i$ for $g \ge 3$.

Summing Case 0 plus twice Cases B1 and B3 yields Conjecture 1 identically for all $n \ge 3$ and $1 \le \mu \le n - 2$. By Theorems 4 and 5 of Paulden–Smith (2007), Thompson's one-third conjecture ($\lim_{n\to\infty} \rho(n) = 1/3$) and asymptotic curve conjecture ($\beta(\mu, n) \to (1 - \alpha)^2$ for $\mu/n \to \alpha$) follow immediately. Full proof in `PROOF.md`.

## Prior Art, Scope Limits & Residuals
- **Craig Lennon (2008/2009):** Both `arXiv:0802.3514v2` (`23` pp., `243,203` B, SHA-256 `e2f0f6bc56d5dc5fee52db9e32f2dede6665f9c567b402fe469a9582a7213c1b`) and *E-JC* **16**(1) `#R10` VoR (`23` pp., `196,769` B, SHA-256 `c0bb6a0359839fae55b23413197d41c0769c2cfae403b25331eddb3101dbd4f0`, `doi:10.37236/99`, `Zbl 1178.05096`) were full-text scanned (`46` pp. total). Both explicitly state Paulden–Smith's exact formulas for $\Delta = 1, 2$ are unproven and prove only the asymptotic limits (`1/3` and `(1 - α)^2`) plus $O(n^{-1/3} \ln^2 n)$ bounds for $\ell > 1$.
- **Non-claims:** Conjecture 2 (exact formula for $N(\mu, n, 2)$) and Conjecture 3 (general polynomiality of $N(\mu, n, \Delta)$) of Paulden–Smith (2007) are not claimed here.
- **Disclosed residuals:** Closed engineering/PSO/TSP/OpenMP/vectorization citers (`10.1007/978-3-319-99648-6_5`, `10.1007/978-3-319-99648-6_6`, `10.1007/978-3-319-93100-5_11`, `10.15439/2017F117`, `10.30798/makuiibf.508842`, `10.1109/access.2020.3024974`, `10.1109/rtss52674.2021.00022`, and Lennon's sole OpenCitations v2 citer `10.1109/cec.2018.8477684`) were not full-text scanned; Lennon's OJS landing page timed out (VoR PDF and `Zbl 1178.05096` verified); several external citation/preprint APIs were skipped during secondary novelty verification and remain to be rechecked in final review.

## Verification (`verify.py`)
- `PROOF.md` (`173` lines): SHA-256 `2edb885ab03413112437735dd97d86af285b6735a85ed3db4a43a2bc042657ff` (R2 surgical fix per `AUDIT.md` `#1804`: `B1` Count 5 `r_g`→`r_{g+1}` & `g<c`/`g=c` split, Count 4 `X_2={1,...,m-1}\{a}` & `c=2` coalescence note, plus minor nits 1–4).
- Executed `/usr/bin/time -p .venv/bin/python -B -W error -u targets/paulden-smith-ejc-v14i1r55-prufer-conj1/verify.py` (SHA-256 `05ddd07de2d2b40bd11454daf5a1019dedf8a23c2d089aa805238bb1ded9a4cc`, exit `0`, `real 0.33`, `user 0.32`, `sys 0.00`):
  ```text
  AST_SELF_AUDIT=PASS imports=['ast'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=3187
  EJC_V14I1R55_VERIFY_OK dec_checked=1440 iff_pairs=125732 d1_matched=40036 iff_fp=0 iff_fn=0 alg_checks=50 ALL_CHECKS_PASSED
  ```
- **Keyword-scan disclosure (`verify.py`):** Every whole-word hit (`float`, `complex`, `Fraction`, `Decimal`, `round`, `eval`, `exec`, `compile`, `__import__`, `getattr`, `setattr`, `delattr`, `globals`, `locals`, `vars`, `divmod`, `pow`, `truediv`, `floordiv`, `mod`, `uniform`, `random`, `gauss`, `system`, `popen`, `Popen`, `run`, `urlopen`, `Request`, `open`, `import`) resides inside `ast_self_audit()`'s blocklists or type-name string comparisons (`tname == "float"` / `"complex"`), except the single `import ast` statement and the single `open(path, ...)` call inside `ast_self_audit()` (with zero forbidden `Attribute` or `Name` nodes).
