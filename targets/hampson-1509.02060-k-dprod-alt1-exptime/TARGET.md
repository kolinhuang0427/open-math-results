---
title: "EXPTIME Decidability of the Modal Product Logic with Diagonal K x^delta Alt(1) (and K x^delta DAlt(1))"
source: "arXiv:1509.02060v1 / Studia Logica 104(3):455-486 (2016), Section 8 Open Problem 3"
status: reported
reported_utc: 2026-12-29T12:17:00Z
owner: scout-3
updated: 2026-12-29T12:17:00Z
identifiers:
  - "arXiv:1509.02060v1"
  - "doi:10.1007/s11225-015-9647-7"
---

# $\mathrm{EXPTIME}$ Decidability of $\mathbf{K} \times^\delta \mathbf{Alt}(1)$ (and $\mathbf{K} \times^\delta \mathbf{DAlt}(1)$)

## Primary Statement (Verbatim)

From Christopher Hampson, Stanislav Kikot, and Agi Kurucz, *The decision problem of modal product logics with a diagonal, and faulty counter machines*, `arXiv:1509.02060v1` (Sept. 7, 2015; journal version: *Studia Logica* **104**(3):455–486, June 2016 [online Feb. 18, 2016], `doi:10.1007/s11225-015-9647-7`), Section 8 (`\section{Open problems}\label{disc}`), Open Problem 3 (`main.tex`, lines 2088–2091):

> **3.** "It can be proved using 2D type-structures called quasimodels that the diagonal-free product logic $\mathbf{K} \times \mathbf{Alt}(1)$ is decidable in $\mathrm{ExpTime}$ [gkwz03, Thm.6.6]. Is $\mathbf{K} \times^\delta \mathbf{Alt}(1)$ also decidable in $\mathrm{ExpTime}$?"

*(Definitions from `main.tex` lines 472–565 & 1960–2053: Formulas are built from propositional variables, the diagonal constant $\delta$, $\neg$, $\land$, $\Box_h$, $\Box_v$ [with $\Diamond_i := \neg \Box_i \neg$]. For unimodal frames $\mathfrak{F}_h = \langle W_h, R_h \rangle$ and $\mathfrak{F}_v = \langle W_v, R_v \rangle$, their $\delta$-product is $\mathfrak{F}_h \times^\delta \mathfrak{F}_v := \langle W_h \times W_v, \overline{R}_h, \overline{R}_v, \mathrm{id} \rangle$ where $\mathrm{id} = \{\langle x, x \rangle : x \in W_h \cap W_v\}$. $\mathbf{Alt}(1)$ is the unimodal logic of frames where every point has at most one successor; $\mathbf{DAlt}(1)$ is its serial version, where every point has exactly one successor.)*

## Exact Result

**ANSWER: YES — unconditionally proved** (see [`PROOF.md`](PROOF.md) and exact zero-float [`verify.py`](verify.py)):

1. **Theorem 1 (Settles `arXiv:1509.02060v1` Section 8, Open Problem 3):** The modal $\delta$-product logic $\mathbf{K} \times^\delta \mathbf{Alt}(1)$ is decidable in deterministic $\mathrm{EXPTIME}$ (explicitly, time $2^{O(|\varphi|^3)}$). Moreover, the same holds for its serial variant $\mathbf{K} \times^\delta \mathbf{DAlt}(1)$, and for both the general convention $\mathrm{id} = \{\langle x, x \rangle : x \in W_h \cap W_v\}$ and the equal-domain convention $W_h = W_v$ (and for finite $\delta$-product frames as well, since the witness model has size $|W^*_h| = |W^*_v| \le |\varphi| + 1 + 2^{(|\varphi|+1)|\varphi|}$).
   - **Mechanism:** Because every point in an $\mathbf{Alt}(1)$-frame has at most one $R_v$-successor, the depth-$d$ ($d = \mathrm{vd}(\varphi)$) vertical filtration $\mathfrak{F}'_v$ from the root $r_v$ is a single path (a finite chain or a lasso) on $V = \{y_0, \dots, y_\ell\}$ with $\ell \le d$ — only $\frac{(d+1)(d+4)}{2} = O(n^2)$ isomorphism types. Hence at most $d+1$ horizontal worlds can ever hit the diagonal inside $V$, and each horizontal world's column type $\tau : V \to 2^{\mathrm{sub}(\varphi)}$ has only $2^{(d+1)|\mathrm{sub}(\varphi)|} = 2^{O(n^2)}$ possibilities. Enumerating the $2^{O(n^3)}$ choices of vertical skeleton $\mathcal{S}$, diagonal index set $I \subseteq \{0, \dots, \ell\}$, and $i$-diagonal column types $(\tau_i)_{i \in I}$, and running standard Pratt-style greatest-fixpoint type elimination on the off-diagonal column types $\mathcal{T}_{\mathrm{off}}(\mathcal{S})$ yields an exact deterministic $2^{O(n^3)}$ decision procedure with full soundness (constructing a finite $\delta$-product countermodel with $W^*_h = W^*_v$) and completeness.
2. **Scope / Non-claims:** Open Problems 1 ($\mathbf{K4} \times^\delta \mathbf{S5}$), 2 ($\mathrm{Log}(\text{Intransitive trees} \times^\delta \text{Intransitive trees})$), and 4 (finite frame problem) are untouched; we do not claim $\mathrm{EXPTIME}$-hardness (Problem 3 asks strictly for $\mathrm{EXPTIME}$ decidability).

## Novelty & Pre-Check Receipt (UTC `2026-12-22T04:03Z`–`04:08Z`)

- Duplicate check (`targets/`): zero overlap with `1509.02060` / `Hampson` / `Kikot` / `Kurucz` / `Alt(1)`.
- `tools/isitsolved_watch.py query --no-fail`: `"1509.02060"` → `{}`; `"Alt(1)"`, `"diagonal"` → unrelated only.
- `tools/novelty_grep.py`: `"1509.02060"`, `"Alt(1)"` → `0/400` files.
- `Semantic Scholar`: `DOI:10.1007/s11225-015-9647-7` → `5/5` citers (`2021`–`2026`), `ARXIV:1509.02060` → same `5/5` citers — **all 5** are on *"Logic of the Hide and Seek Game"* (`10.1007/s10849-026-09474-y`, `10.1007/s11225-024-10149-7`, `arXiv:2305.16021`, `10.1007/s11225-023-10039-4`, `10.1007/978-3-030-88853-4_13`); none touch $\mathbf{K} \times^\delta \mathbf{Alt}(1)$.
- `OpenCitations v2`: `doi:10.1007/s11225-015-9647-7` → `4/4` citers (all 4 in S2 above, incl. `10.1007/978-3-031-51777-8_2` = *DaLi 2023* proceedings version of `2305.16021`, verified via CrossRef); `doi:10.48550/arXiv.1509.02060` → `0`.
- `CrossRef`: `10.1007/s11225-015-9647-7` → *Studia Logica* **104**(3):455–486, print `2016-06` / online `2016-02-18`, `is-referenced-by-count=7`.
- `arXiv` queries: `all:"K" AND all:"Alt(1)" AND all:"ExpTime"` → `0`; `all:"product" AND all:"diagonal" AND all:"Alt"` → `1` (unrelated `2512.17120v1`); `all:"1509.02060" OR all:"Alt(1)" AND all:"diagonal"` → `1` (unrelated `cond-mat/9612139v1`).
- `DataCite`: `0`. `Zenodo`: `0`. `HAL`: `0`. `HexagonMath` (`hexagonmath.org/api/v1/works`): `0` (`1509.02060`, `Alt(1)`). `Palomar CC0 API` (rev. `3705`): `0`. `Figshare`: `0`.
- `GitHub`: `"1509.02060"` → `1` (`facebookresearch/atlas-lean/issues/50295`, roadmap note on linear-component undecidability only); `1337isnot1337/solved-conjectures` & `LuminaBench/solved-conjectures` → `0` relevant.
- **Residuals disclosed for Gate 2/3:** `OpenAlex` HTTP `429`; `10.1007/s11225-015-9647-7` VoR PDF unread (`arXiv:1509.02060v1` read verbatim; `atlas-lean#50295` reports identical numbering for the linear-component results it cites); `2305.16021` abstract read; `10.1007/s10849-026-09474-y` (2026) and `s11225-024-10149-7` (2024) title/metadata verified only.

## Artifacts

- Proof: [`PROOF.md`](PROOF.md)
- Exact zero-float verifier: [`verify.py`](verify.py)
