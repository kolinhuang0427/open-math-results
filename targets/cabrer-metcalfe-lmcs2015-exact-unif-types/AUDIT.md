# Blind Adversarial Audit: Cabrer & Metcalfe (LMCS 2015) — Exact Unification Types

- **Target directory:** `targets/cabrer-metcalfe-lmcs2015-exact-unif-types/`
- **Files audited:** [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), the compiled published *LMCS* 2015 Version of Record PDF (`lmcs:1599`, `doi:10.2168/LMCS-11(3:23)2015`, 15 pp., `220,763` B, SHA-256 `be3d29be0d448fc84a56cf6f74ea883ab327e3ed3ba5913ace4d221f6d5dff7a`), and the arXiv eprint (`arXiv:1508.04360v2`, SHA-256 `502be10afa01cc20320c9f1f936caf127ea611161e1b1cf7bcb95ebf7f80cefd`).
- **Verdict:** **`PASS`** (**0 blockers**, **4 non-blocking nits**).

## Executive Summary

Both results claimed in [PROOF.md](PROOF.md) — answering **Parts (i) and (iii)** of Section 5 ("Concluding Remarks", VoR PDF pp. 13–14) affirmatively while leaving **Part (ii)** explicitly open — are **mathematically rigorous, self-contained, and completely verified**:
1. **Part (i) (Commutative semigroups $\mathrm{CS}$, finitary unification type $\omega$ and unitary exact type $1$):** Clean, elementary, constant-free proof via Dickson's Lemma / Hilbert bases of $\mathcal{S} = \{\vec{v} \in \mathbb{N}^n : C\vec{v} = \vec{0}\}$. The missing identity element prevents instantiating the full-basis unifier $\sigma_H$ onto proper row-covering subsets (making $\Sigma_0 = \{x_1 \cdot x_2 \approx x_3 \cdot x_4\}$ finitary, with a verified 7-element $\mu$-set of row-covering subsets), while $\sigma_H$ nevertheless dominates every unifier under kernel inclusion ($\le^e_{\mathrm{CS}}$), yielding unitary exact type.
2. **Part (iii) (Non-indexed product $\mathcal{V} = \mathcal{D} \otimes \mathcal{G}$, nullary unification type $0$ and infinitary exact type $\infty$):** Completely rigorous 28-axiom finite constant-free equational axiomatization, product structure theorem (Lemma 2.1), syntactic projection equational splitting (Corollary 2.2), simultaneous product decomposition of both instantiation and exact preorders via VoR Lemma 2.1 (Lemma 2.3), self-contained proof of $\mathrm{tp}_{\mathrm{ex}}(\mathcal{G}) = \infty$ via Nielsen–Schreier + Hopfianity of finitely generated free groups + explicit commutator witness $\Sigma_2^*$, and clean lifted witnesses $\Sigma_{\mathrm{null}}$ and $\Sigma_{\mathrm{inf}}$.
3. **[verify.py](verify.py)** (`SHA-256 = a3e8a721e9d917f9949b32cdbcfbd2295a450f3792831b64f8e4cb9e4266c776`, `1,558` lines, `55,198` B, `13,126` AST nodes) passes strict pure-integer AST/purity checks with `RC=[0, 0]`, `0`-byte `stderr`, and byte-identical `stdout` (`DET=True`) across `PYTHONHASHSEED=1, 2`.

---

## Blockers

None (**0 blockers**).

---

## Non-Blocking Nits

1. **Domain notation slip in [PROOF.md](PROOF.md) §2.4(2) (line 187):** Writes $H_\sigma := (h_{\mathcal{G}} \circ \sigma)(\mathbf{F}_{\mathcal{G}}(X))$, whereas $\sigma$ is a substitution with domain $\mathrm{Fm}_{\mathcal{L}_{\mathcal{G}}}(X)$. Strictly speaking, $H_\sigma = (h_{\mathcal{G}} \circ \sigma)(\mathrm{Fm}_{\mathcal{L}_{\mathcal{G}}}(X)) = \hat{\sigma}(\mathbf{F}_{\mathcal{G}}(X))$, where $\hat{\sigma} : \mathbf{F}_{\mathcal{G}}(X) \to \mathbf{F}_{\mathcal{G}}(\omega)$ is the induced homomorphism (as in VoR Theorem 3.6, p. 8). No downstream step is affected.
2. **Background summary phrasing in [TARGET.md](TARGET.md) (line 26):** Writes *"onto projective/free-embeddable algebras in $\mathcal{V}$"*; in VoR PDF p. 8, coexact unifiers map onto *exact* (= finitely generated free-embeddable) algebras, whereas *projective* algebras correspond to Ghilardi's standard algebraic unification (VoR p. 4). ([PROOF.md](PROOF.md) uses the exact definitions throughout.)
3. **Internal-style citation telemetry in [PROOF.md](PROOF.md) §3 (line 220):** Line 220 includes audit-style phrasing (*"12/12 OpenAlex xpac citers ... Paywalled/unread PDF residuals noted for final review"*). None of the 7 listed residuals preempt Parts (i) or (iii) (verified below), and `Cabrer–Metcalfe UNIF 2014` predates the September 2015 LMCS paper anyway; condensing this to a crisp bibliographic remark would polish presentation.
4. **AST audit list in [verify.py](verify.py) (line 54):** `forbidden_names` in `ast_self_audit()` lists `{"pow", "float", "complex", "eval", "exec", "compile"}` and does not explicitly list `"input"` (independent AST scan confirmed `"input"` and `"random"` do not appear anywhere in [verify.py](verify.py)).

---

## Verification Checklist

### 1. Primary-Source Alignment (against compiled *LMCS* 2015 VoR PDF)
- **Title, authors, venue, dates, DOI:** *Exact Unification and Admissibility*, `Leonardo M. Cabrer` and `George Metcalfe` (exact spelling and order on VoR p. 1), *Logical Methods in Computer Science*, Vol. `11(3:23)2015`, pp. `1–15`, `Submitted Jan. 13, 2014`, `Published Sep. 28, 2015`, `DOI:10.2168/LMCS-11(3:23)2015`. **Exact match.**
- **Hashes:** Compiled VoR PDF `220,763` B, SHA-256 `be3d29be0d448fc84a56cf6f74ea883ab327e3ed3ba5913ace4d221f6d5dff7a`; arXiv `1508.04360v2` eprint SHA-256 `502be10afa01cc20320c9f1f936caf127ea611161e1b1cf7bcb95ebf7f80cefd`. **Both exact matches.**
- **License footer (VoR PDF pp. 1 & 15):** Page 1 carries `© L. M. Cabrer and G. Metcalfe`, `CC Creative Commons`; page 15 carries `Creative Commons Attribution-NoDerivs License` (`https://creativecommons.org/licenses/by-nd/2.0/`). **Matches [TARGET.md](TARGET.md) L12.**
- **Verbatim open problem ([TARGET.md](TARGET.md) L30–L34):** Verified character-for-character against VoR PDF Section 5 ("Concluding Remarks", pp. 13–14). **100% verbatim match.**
- **Definitions & VoR citations:** Confirmed elementary unification (fixed finite language $\mathcal{L}$, no extra constants; constant-free varieties explicitly included in Example 2.2, Example 4.1, and Table 1, e.g., `Semigroups`, `Distributive Lattices`, `Idempotent Semigroups`), VoR Lemma 2.1 (p. 3), Example 2.2 (p. 4), Lemma 3.1 (p. 6), Section 4 & Example 4.1 (pp. 10–11), Table 1 (p. 13), and Section 5 (pp. 13–14). **All exact.**
- **Prior-art check (`0` billed OpenAlex credits):** Checked web literature for `Baader & Ludmann (UNIF 2015, UNIF 2016)` (which studies restricted vs unrestricted instantiation preorders, not Cabrer–Metcalfe's exact unification hierarchy), `Aglianò & Manfucci (2026, 10.1093/logcom/exag045)`, `Aglianò & Ugolini (2024, 10.1016/j.apal.2023.103391)`, `Dzik & Wojtylak (2019, 10.1017/s1755020318000011)`, `Szabó & Siekmann (2021, 10.1017/s0960129522000019)`, `Schmidt-Schauß (2019, 10.1007/978-3-030-22102-7_26)`, `Goudsmit (2015)`, and `2016–2026` citers of LMCS `11(3:23)`. No prior publication resolves Part (i) or Part (iii).

### 2. Line-by-Line Mathematical & Clean-Room Audit
- **Part (i) ($\mathrm{CS}$):**
  - Verified $\mathbf{F}_{\mathrm{CS}}(W) \cong (\mathbb{N}^{(W)} \setminus \{\vec{0}\}, +)$, nonzero-row condition for constant-free substitutions, Dickson's Lemma finiteness of the Hilbert basis $H$ and strong-induction $\mathbb{N}$-decomposition on $\|\vec{v}\|_1$, row-covering completeness of $\mathcal{F}$ (valid even when $w_1, \dots, w_r$ overlap $u_1, \dots, u_q$ because substitution is simultaneous), finite $\mu$-set extraction, term-length impossibility of a single MGU for $\Sigma_0 = \{x_1 \cdot x_2 \approx x_3 \cdot x_4\}$, and exact kernel inclusion $\ker(h_{\mathrm{CS}} \circ \sigma_H) \subseteq \ker(h_{\mathrm{CS}} \circ \tau)$ for all $\tau \in \mathrm{ExUn}_{\mathrm{CS}}(\Sigma, X)$. Edge cases ($\Sigma = \emptyset$, unused variables $X \setminus \mathrm{Var}(\Sigma)$, $X = \emptyset$) all hold cleanly.
  - Clean-room check (in memory, no repo files written): solved $2x + 3y = 5z + w$ exhaustively on $[0, 5]^4$ (`|H| = 7`) and confirmed $\ker(h_{\mathrm{CS}} \circ \sigma_H) \subseteq \ker(h_{\mathrm{CS}} \circ \tau)$ across 20 random 3-column valid unifiers.
- **Part (iii) ($\mathcal{V} = \mathcal{D} \otimes \mathcal{G}$):**
  - Verified constant-free axiomatization of $\mathcal{G}$, all 28 axioms of $\mathcal{V}$ on $\mathbf{A}_1 \otimes \mathbf{A}_2$, every implication of Lemma 2.1 (well-definedness of $\sim_1, \sim_2$ independent of $a_0$, congruence properties, quotient varieties $\mathcal{D}$ and $\mathcal{G}$, bijectivity and homomorphism of $\Phi$), syntactic projection properties (1)–(5) (including $\mathcal{V} \models t \approx d(\pi_1(t), \pi_2(t))$ from axioms (1) and (4)), Corollary 2.2 (including empty-algebra vacuity), Lemma 2.3(1)–(2) (using $X \neq \emptyset$ and $d(t_1, x_0) / d(x_0, t_2)$), Example 4.1 extension to arbitrary finite nonempty $X \supseteq \mathrm{Var}(\Sigma_1)$, self-contained proof of $\mathrm{tp}_{\mathrm{ex}}(\mathcal{G}) = \infty$ (Nielsen–Schreier + rank drop via abelianization/$\mathbb{Q}$-dimension + Hopfianity of $F_r$ + countability of $\mathrm{Hom}(F_n, F_r)$ + primitive-pair completeness & incomparability on $\Sigma_2^*$), and Section 2.5 product-preorder proofs for $\Sigma_{\mathrm{null}}$ and $\Sigma_{\mathrm{inf}}$.
  - Clean-room check (in memory): verified all 28 axioms of $\mathcal{V}$ on 2,000 random 4-tuples in the 24-element non-chain/non-abelian product algebra $B_2 \otimes S_3$.

### 3. Mechanized Verification & Hygiene ([verify.py](verify.py))
- **Metadata match:** SHA-256 `a3e8a721e9d917f9949b32cdbcfbd2295a450f3792831b64f8e4cb9e4266c776` (`sha8=a3e8a721`), `1,558` lines, `55,198` B, `13,126` AST nodes — matches [TARGET.md](TARGET.md) L51 and [PROOF.md](PROOF.md) L5.
- **Reproducibility:** Executed `.venv/bin/python -u -B -W error targets/cabrer-metcalfe-lmcs2015-exact-unif-types/verify.py` twice with `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`: `RC=[0, 0]`, `0` bytes `stderr`, byte-identical `stdout` (`DET=True`), `OVERALL=PASS` (all 6 suites pass).
- **Purity & inspection of all four `//` operators:** Independent AST scan confirmed `13,126` nodes, imports strictly `{ast, signal, sys}`, zero `ImportFrom`, zero `/`, `**`, `float`, `complex`, `pow`, `eval`, `exec`, `compile`, `input`, `random`, or `sys.argv`; `signal.alarm(30)` active; `ast_self_audit()` present; zero tautological stubs. All 4 `//` occurrences were inspected individually:
  - Lines 1422–1423 (`p = a // m`, `q = b // m` with `m = igcd(a, b)`): exact GCD division with zero remainder.
  - Lines 196 (`q = rem[i] // h[i]` in `cs_decompose`) and 271 (`q = rem[i] // m1[i][l_idx]` in `cs_inst_le`): exact non-negative integer upper bounds $\lfloor \mathrm{rem}_i / h_i \rfloor$ for exhaustive backtracking search, whose results are certified by exact integer equality (`sum(...) == col[i]` and `rem == 0`). Zero silent truncation.
- **Hygiene:** Zero absolute-path, URI-scheme, raw-TeX-source, stray at-sign, or internal-agent leaks across [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), and [verify.py](verify.py); balanced `$`/`$$` (`TARGET.md`: `0` `$$`, `36` `$`; `PROOF.md`: `58` `$$`, `1494` `$`); zero `__pycache__` or `.pyc` files.
