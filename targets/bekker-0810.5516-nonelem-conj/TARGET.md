---
id: bekker-0810.5516-nonelem-conj
source: "Wilmari Bekker & Valentin Goranko, Symbolic model checking of tense logics on rational Kripke models, arXiv:0810.5516v1 (2008-10-30), ILC 2007 / LNCS 5489:2-20 (2009), doi:10.1007/978-3-642-03092-5_2, Conjecture 1 (ll. 748-751)"
status: reported
reported_utc: 2026-12-29T06:31:24Z
owner: scout-1
updated: 2026-12-22T21:48:30Z
identifiers:
  arxiv: 0810.5516v1
  doi: 10.1007/978-3-642-03092-5_2
  openalex: W1755755119
---

# Unconditional Non-Elementary Formula Complexity of Global Model Checking for $\mathbf{K}_t$ on Rational Kripke Models

## Primary Statement (verbatim)

From Wilmari Bekker and Valentin Goranko, *Symbolic model checking of tense logics on rational Kripke models*, `arXiv:0810.5516v1` (`2008-10-30`, gzipped single LaTeX file, 1161 lines; *ILC 2007 / LNCS* **5489**:2–20, 2009, `doi:10.1007/978-3-642-03092-5_2`, 18.2 years old), Section `\subsection{Formula complexity}` (`ll. 748–751`):

```latex
\begin{conjecture} \label{conj}
The formula complexity of global model checking of a {\bf K$_t$}-formula is
non-elementary in terms of the alternating box rank of the formula.
\end{conjecture}
```

Exact definitions from `0810.5516v1`:
- **Rational Kripke model (`l. 290`):** $\mathcal{M} = (S, R, V)$ with $S \in \mathsf{REG}(\Sigma^*)$, $R \subseteq \Sigma^* \times \Sigma^*$ a rational relation, and $V(p) \in \mathsf{REG}(\Sigma^*)$ for every $p \in \Phi$.
- **Formula complexity (`l. 657`):** "when the model is fixed and the formula is feeded as input".
- **Model/automaton size (`l. 721`):** number of transition edges $|\mathcal{M}|$.
- **NNF and alternating box rank (`ll. 664, 683–710`):** $ar_\Box(p)=ar_\Diamond(p)=ar_\Box(\neg p)=ar_\Diamond(\neg p)=0$; $ar_\vartriangle(\psi_1\lor\psi_2)=ar_\vartriangle(\psi_1\land\psi_2)=\max(ar_\vartriangle(\psi_1),ar_\vartriangle(\psi_2))$; $ar_\Diamond(\langle R\rangle\psi)=ar_\Box(\psi)+1$, $ar_\Box(\langle R\rangle\psi)=ar_\Box(\psi)$; $ar_\Box([R]\psi)=ar_\Diamond(\psi)+1$, $ar_\Diamond([R]\psi)=ar_\Diamond(\psi)$; $ar(\varphi)=\max(ar_\Box(\varphi),ar_\Diamond(\varphi))$.

## Resolution Summary

**YES — complete unconditional proof** in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/bekker-0810.5516-nonelem-conj/PROOF.md), verified by [verify.py](file:///Users/kolin/Documents/open-math/targets/bekker-0810.5516-nonelem-conj/verify.py):

- Constructs a single fixed rational Kripke model $\mathcal{M}$ over an 11-letter alphabet with **one** rational accessibility relation $R_\mathcal{M}$ (15-state asynchronous transducer $\mathcal{T}_\mathcal{M}$) and 11 fixed regular propositions.
- Encodes star-free concatenation $\odot$ and bracket trimming $\mathrm{trim}$ directly in the forward fragment $\langle R\rangle, [R], \land, \lor, \neg$ of $\mathbf{K}_t$ *without increasing $ar_\Box$* (Lemma 1).
- Constructs explicit NNF $\mathbf{K}_t$-formulas $\varphi_k$ ($k \ge 0$) defining $I \cdot A_k$ (tower-ruler address lists with $|A_k| = T(k)$ and every word of length $> T(k-1)$, where $T(0)=2, T(m+1)=2^{T(m)}$) alongside inequality formulas $\nu_k$ (each calling $\nu_{k-1}$ only **once** via $\mathrm{trim}$), achieving exact $ar_\Box(\varphi_k) = k$ ($k \ge 2$) and polynomial tree size $|\varphi_k| \le 500(k+1)^3$ (Lemmas 2–4).
- By the pumping lemma (zero complexity assumptions), every NFA recognizing $[\![\varphi_k]\!]_\mathcal{M}$ has at least $T(k-1)+2$ states and $T(k-1)+1$ edges, proving global model checking on $\mathcal{M}$ is unconditionally non-elementary in both $ar_\Box(\varphi)$ and $|\varphi|$ (Theorem 1).

**Relation to prior work (`To, CSL 2009`, pp. 485–499, Theorem 21):** Disclosed explicitly in `PROOF.md` §1. To (CSL 2009, PDF scanned directly from `anthonywlin.github.io/papers/csl09.pdf`) cites `ILC'07` and defines a fixed automatic graph with **22 distinct edge relations** whose **multimodal** logic (ML) theory is claimed nonelementary (reducing from Stockmeyer via $\mathrm{FO}_4(S2S_<)$; proof omitted in conference paper). It does **not** treat monomodal $\mathbf{K}_t$ (single relation $R$), does **not** track alternating box rank $ar_\Box$, and does **not** give an unconditional NFA-size lower bound for global model checking.

**Non-claims:** Uses 11 fixed regular propositions (allowed by `l. 290`; does not claim $0$ propositions or automatic single-relation frames). Separate from `targets/bekker-0810.5516-counting-rkm/` (§7.2).

## Verification Receipt

- `.venv/bin/python -B -W error -u targets/bekker-0810.5516-nonelem-conj/verify.py` -> exit `0`, `test_transducer(states=18)=OK test_brackets(n=8)=OK test_ranks(k=0..10)=OK test_phi0(words=31,N0=16)=OK test_phi1(ok=4,bad=14,N1=48)=OK test_A2_struct(ok=2,bad=6,N2=2)=OK test_size_polys(k=0..10)=OK test_tower_bound(k=6..10)=OK`, `PASS`.
- AST audit: `IMPORTS: [] AST_BAD: []`.

## Gate 1 Novelty Receipt (`2026-12-22T21:48Z`)

- `targets/` uniqueness: `mkdir targets/bekker-0810.5516-nonelem-conj` (`2026-12-22T21:42:22Z`).
- Reuses full Gate 2 novelty audit of `0810.5516v1` / `10.1007/978-3-642-03092-5_2` (`targets/bekker-0810.5516-counting-rkm/notes/novelty-gate2-watch-3.md`, `S2 DOI 10/10 next=None`, `OA W1755755119 c=8` `0` in 2024–2026, `OCv2 3`, `CR`, `DC`, `ZN`, `HAL`, `HX`, `Palomar`, `FS`, `GH 10/10`), **plus** direct full-text scans for `Conjecture 1` / `alternating box rank` / `non-elementary`:
  - `LIPIcs.STACS.2014.530` (Zetzsche–Kuske 2014, Swift `PDFKit`, 12 pp.): `0` hits for `nonelementary`/`non-elementary`/`alternating box`/`box rank`/`conjecture`/`formula complexity`.
  - `LIPIcs.FSTTCS.2023.20` (Kuske 2023, Swift `PDFKit`, 20 pp.): `0` hits for same keywords.
  - `1511.01633` (`.src`) & `1606.01014` (`.src`): `0` hits for `alternating box rank`/`non-elementary`/`nonelementary`/`conjecture 1`.
  - **`To (CSL 2009)`** (`anthonywlin.github.io/papers/csl09.pdf`, 15 pp., Swift `PDFKit`): inspected pp. 12–14 verbatim; multimodal ML with 22 relations, no proof in paper, no `ar_\Box`, no global NFA-size bound (disclosed above).
  - `novelty_grep.py` (`0810.5516`, `alternating box rank`, `formula complexity`, `rational Kripke`): only snapshot metadata lines.
  - `isitsolved_watch.py query --no-fail` (`0810.5516`, `alternating box rank`, `Bekker`, `Goranko`): `{}` on `0810.5516`/`Bekker`/`Goranko`; 7 unrelated reports on `alternating box rank`.
  - `search_web`: confirmed `Conjecture 1` verbatim on `su.se`; zero prior proofs of `Conjecture 1` for monomodal $\mathbf{K}_t$ / `ar_\Box` / NFA size.
- Residuals: `OA filter=cites: 429` (`~2026-12-23T04:40Z`), `S2[DOI]` `429` on repeat call (already `10/10 next=None` in `watch-3`), paywalled Springer VoR / Bekker 2008 Wits MSc thesis / To 2010 PhD thesis / Maubert 2014 / Rennes 2014 / 2010 survey, `DBLP` PoW.
