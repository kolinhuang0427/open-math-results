---
status: reported
reported_utc: 2026-12-29T14:02:12Z
owner: scout-3
updated: 2026-12-29T14:02:12Z
identifiers:
  - doi:10.4230/LIPIcs.STACS.2014.530
  - doi:10.1007/s00224-016-9694-0
  - OA:W2248758953
  - OA:W2476870142
  - Lohrey & Zetzsche STACS 2014 §5 Open Problem 2
---

# Lohrey & Zetzsche (STACS 2014), §5 Open Problem 2 — Reducing Theorem 9 to 1 Rational Transduction

## Source & License

- **Paper:** Markus Lohrey and Georg Zetzsche, *On Boolean closed full trios and rational Kripke frames*, in *31st Symposium on Theoretical Aspects of Computer Science (STACS 2014)*, LIPIcs **25**, article 46, pp. 530–541, Schloss Dagstuhl – Leibniz-Zentrum für Informatik, 2014.
- **DOI:** `10.4230/LIPIcs.STACS.2014.530` (available `2014-03-05`, 12.8 years old).
- **Journal version (paywalled, unread — flagged residual for G2/G3):** Georg Zetzsche, Dietrich Kuske, and Markus Lohrey, *On Boolean Closed Full Trios and Rational Kripke Frames*, *Theory of Computing Systems* **60**(3):438–472, 2017 (online `2016-07-25`, `doi:10.1007/s00224-016-9694-0`).
- **License:** Creative Commons Attribution 3.0 Unported (**CC-BY 3.0**), `https://creativecommons.org/licenses/by/3.0/legalcode` (verified on VoR page 1, DataCite `rightsList`).

## Verbatim Open Problem (VoR p. 540, §5)

Visually inspected page image of VoR p. 540 (PDF p. 11):

> Another open question is whether the number of rational transductions in Theorem 9 can be reduced to 1 or 2.

Relevant verbatim definitions & theorem (VoR pp. 532, 537, 539):

- **p. 532:** *"the smallest alphabet $X$ with $L \subseteq X^*$ is denoted by $\alpha(L)$. The complement of $L$ is defined as $\overline{L} = \alpha(L)^* \setminus L$."*
- **p. 532:** *"For a language $L \subseteq Y^*$ and a rational transduction $R$, we write $RL$ for $\{x \in X^* \mid \exists y \in L : (x, y) \in R\}$."*
- **Theorem 9 (p. 537):** *"Let $X = \{0, 1\}$. There are rational transductions $R, S, T$ over $X^*$ such that for any non-regular $L \subseteq X^*$, each $K \in \mathrm{AH}(L)$, $K \subseteq X^*$, can be obtained from $L$ using $R, S, T$ and Boolean operations."*
- **Theorem 14 (p. 539):** *"Let $X = \{0, 1\}$. There are rational transductions $E_r, E_s, E_t$ in $X^*$ such that the rational Kripke frame $\mathcal{F} = (X^*, E_r, E_s, E_t)$ has the following property: For every non-regular language $U_p \subseteq X^*$ and every language $K \in \mathrm{AH}(U_p)$, $K \subseteq X^*$, there exists a multimodal formula $\phi$ such that $K = \llbracket \phi \rrbracket_{\mathcal{K}}$, where $\mathcal{K} = (X^*, E_r, E_s, E_t, U_p)$."*

## Verdict

**YES — reduced all the way to `1` rational transduction (optimal; `0` transductions generate at most 4 sets).** See [PROOF.md](PROOF.md) and [verify.py](verify.py).

- Given *any* finite set $F = \{U_0, \dots, U_{k-1}\}$ ($k \ge 1$) of rational transductions over $X = \{0, 1\}$, we construct a **single** explicit rational transduction $\mathcal{T} \subseteq X^* \times X^*$ using pairwise-disjoint prefix-separated regular slots $\{s_0\}$ ($s_0 = 110$), $P_{\mathrm{enc}} = 10\{00, 01\}^*$, and $H_j = 1^{j+3}0\{00, 01\}^*$ ($0 \le j \le k+4$), with injective morphism $g(0)=00, g(1)=01$:
  - $\mathcal{T}(X^*) = X^* \setminus \{s_0\}$ yields $\{s_0\} = \overline{\mathcal{T}(X^*)}$ (and $\alpha(\mathcal{T}(L)) = X$ for every non-empty $L \subseteq X^*$ yields $X^* = \mathcal{T}(L) \cup \overline{\mathcal{T}(L)}$ and $\emptyset = \mathcal{T}(L) \cap \overline{\mathcal{T}(L)}$).
  - Iterating $\mathcal{T}$ and Boolean operations from $\{s_0\}$ recovers $P_{\mathrm{enc}}, H_0, H_1, \dots, H_{k+1}, H_{k+3}, H_{k+2}, H_{k+4}$ exactly.
  - Applying $\mathcal{T}$ to $L' = L \setminus \{s_0\}$ (split at $H_{k+2}$, routing $L' \cap H_{k+2}$ through $H_{k+4}$ via $R_{\mathrm{fix}}$) encodes $\widehat{L'} = 1^3 0\, g(L') \subseteq H_0$.
  - Each $U_i$ is simulated on $\widehat{M} \subseteq H_0$ by shifting to $H_{i+1}$ and returning to $H_0$ via $R_{\mathrm{op}, i}$; Boolean operations (including both $X^* \setminus M$ and $\alpha(M)^* \setminus M$ using $4$ constant transductions for $\emptyset^*, \{0\}^*, \{1\}^*, X^*$) are performed directly inside $H_0$.
  - Decoding via $H_{k+1}$ (outside $\{s_0\} \cup B_{\mathrm{res}}$) and $H_{k+2}$ (inside $B_{\mathrm{res}} = P_{\mathrm{enc}} \cup H_{k+2} \cup H_{k+3}$) recovers $K \setminus \{s_0\}$ exactly, and unioning with $\{s_0\}$ when $s_0 \in K$ yields $K$.
- **Corollaries:**
  1. Instantiating with $F = \{R, S, T, \{\lambda\}\times X^*, \{0\}^*\times X^*, \{1\}^*\times X^*, X^*\times X^*\}$ ($k=7$, using Theorem 9 on $L' = L \setminus \{110\}$ since $\mathrm{AH}(L') = \mathrm{AH}(L)$) yields **Theorem 9 with a single rational transduction $\mathcal{T}$**.
  2. Setting $E := \mathcal{T}$ yields **Theorem 14 for a fixed *unimodal* rational Kripke frame $\mathcal{F} = (X^*, E)$** (a single modality $\Diamond$).
- **Non-claims:** Does not address Open Problem 1 of §5 (replacing rational transductions by synchronized rational relations).

## Dedup & Novelty Summary (pre-`mkdir`)

- **Local `targets/`:** `find targets -maxdepth 1 -iname "*zetzsche*" -o -iname "*lohrey*" -o -iname "*530*"` — zero overlap (`lohrey-1102.2782`, `lohrey-1502.04625` are unrelated).
- **`INDEX.md` / `RESULTS.md`:** zero match for `STACS.2014.530`, full trios, or rational Kripke frames (`bekker-0810.5516` is unrelated).
- **`isitsolved_watch.py`:** clean (`counts={}` for `STACS.2014.530`, `Zetzsche`; unrelated hits for `Lohrey` and `full trio`).
- **`novelty_grep.py`:** `0` hits for `STACS.2014.530`, `s00224-016-9694-0`, `Boolean closed full trio` (`2` unrelated Bekker lines in `oa-recheck-batchA`).
- **DataCite:** `DC: 1` (the STACS 2014 VoR itself, CC-BY 3.0).
- **OpenAlex:**
  - `OA:W2248758953` (`10.4230/LIPIcs.STACS.2014.530`): `1` citer (`2019` `10.1109/lics.2019.8785892` = `1901.06900`, tarball-scanned below).
  - `OA:W2476870142` (`10.1007/s00224-016-9694-0`, *ToCS 2017*): `2` citers, `is_oa: False`.
- **OpenCitations v2:** `STACS.2014.530` → `[]`; `s00224-016-9694-0` → `1` citer (`2002.09393`, tarball-scanned below).
- **Semantic Scholar:** `s00224-016-9694-0` → `7/7` citers (`2002.09393` Zetzsche 2020, `1901.06900` Bojańczyk–Klin–Skryzypczak 2019, `1807.08506` Bojańczyk et al. 2018/2020, `1702.05334` Czerwiński–Lasota 2017, plus `Zetzsche 2016` PhD thesis `phd/dnb/Zetzsche16`). Tarballs of all 4 arXiv papers scanned — none address reducing the number of transductions in Theorem 9; `2002.09393` `main.tex:106-160` cites the journal version only for the general Boolean-closed full trio theorem.
- **Web searches:** searched `"On Boolean Closed Full Trios"`, `"single rational transduction"`, `"unimodal" "rational Kripke frame"`, and `"Monoids as Storage Mechanisms"` — no reduction to 1 or 2 found.
- **Priority residuals for G2/G3:** paywalled journal version `10.1007/s00224-016-9694-0` (*ToCS* **60**(3):438–472, 2017, Zetzsche–Kuske–Lohrey, unread — verify whether it already reduces `3` to `1` or `2`!) and `Zetzsche 2016` PhD thesis (*Monoids as Storage Mechanisms*, `phd/dnb/Zetzsche16`, unread).

## Verification

Run: `.venv/bin/python -B -W error -u targets/lohrey-stacs2014.530-one-transduction/verify.py` (exact finite-state transduction & language-set engine, zero floats, AST-audited; tests disjointness, `T(X*) = X* \ {s_0}`, full bootstrap of `{s_0}, P_enc, H_0..H_{k+4}, B_res`, encoding of adversarial `L` incl. unary `{0}^n`, `{1}^n`, `{λ}`, `s_0`, `H_{k+1}..H_{k+4}`, simulation of 7 concrete transductions $U_0..U_6$ incl. length-changing, erasing, nondeterministic, and constant transductions, both complement semantics, decoding with $s_0 \in K$ and $s_0 \notin K$, unimodal Kripke evaluation, and rationality of every component).
