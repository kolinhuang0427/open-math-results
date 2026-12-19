---
source: "Peter Clote and Jan Krajíček, 'Open problems', in Arithmetic, Proof Theory, and Computational Complexity (OUP 1993), §3.2, Problem 37 (Quinsey), p. 12; originally J. E. Quinsey, 'Some Problems in Logic: Applications of Kripke's Notion of Fulfilment', Oxford PhD thesis (1980), Ch. VII p. 77 (arXiv:1904.10540v1)"
status: reported
owner: attack-1
updated: 2026-12-19T23:02:00Z
identifiers:
  - Clote-Krajicek-1993:P37
  - Quinsey 1980
  - 1904.10540
  - Paris-Harrington
  - two colors
  - relatively large
---

# `clote-krajicek-1993-p37-quinsey-ph-2color` — Does PA Prove $(\forall k)(\exists n)\, n \to_* (k+1)_2^k$?

## Source & Age

- **Primary references:**
  - J. E. Quinsey, *"Some Problems in Logic: Applications of Kripke's Notion of Fulfilment"*, D.Phil. thesis, Oxford University (April 1980; posted as `arXiv:1904.10540v1`), Ch. VII, p. 77 (**46 years** open).
  - Peter Clote and Jan Krajíček, *"Open problems"*, in *Arithmetic, Proof Theory, and Computational Complexity*, OUP (1993), §3.2, Problem 37, p. 12 (`ck93-p7.png`).
- **Age:** **46 years** (1980–2026; 33 years in Clote–Krajíček 1993).

## Verbatim Problem Statement (`ck93` §3.2 Problem 37, p. 12)

> **37. (Quinsey)** *"Let $N \to_* (k)_m^n$ mean that for every partition $F$ of the unordered subsets of $\{0, \dots, N-1\}$ of size $n$ into $m$ classes, there is a set $Y \subseteq \{0, \dots, N-1\}$ of cardinality $\max(k, \min(Y))$, all of whose size $n$ subsets are sent to the same class. With this notation, does Peano arithmetic prove*
> $$(\forall k)(\exists n)\, n \to_* (k+1)_2^k \;\text{?''}$$

## Context from Quinsey (1980, Lemma 7.6 & Theorem 7.7)

Quinsey (`1904.10540v1`, pp. 76–77) already proved that $\mathrm{PA}$ does **NOT** prove any of the three razor-close neighbors:
1. $(\forall e)(\exists n)\, n \to_* (e+1)_3^e$ (3 colors instead of 2),
2. $(\forall e)(\exists n)\, n \to_* (e+2)_2^e$ (size $e+2$ instead of $e+1$),
3. $(\forall e)(\exists n)\, (e, n) \to_* (e+1)_2^e$ (domain $\{e+1, \dots, n-1\}$ instead of $\{0, \dots, n-1\}$).

Thus Problem 37 isolates the **single razor-sharp boundary** between $\mathrm{PA}$-provability and independence for 2-color Paris–Harrington: whether restricting to $\min(Y) \le k+1$ with $|Y| = k+1$ collapses the threshold to $\mathrm{PA}$ or can be killed by a 2-coloring on $\{0, \dots, t-1\}$.

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-19T20:39Z – 2026-12-19T20:43Z`
- **Local duplicates (`targets/`, `RESULTS.md`):** `0` hits for `quinsey`, `p37`, `paris-harrington` (`clote-krajicek-1993-p35` & `p36` are distinct `resolved-elsewhere` stubs).
- **`tools/novelty_grep.py`:** `0` lines across `0/98` files.
- **`tools/isitsolved_watch.py query`:** `Paris-Harrington` (`{}`), `Quinsey` (`{}`).
- **`hexagonmath.org/api/v1/works`:** `Quinsey Paris Harrington` (`0`).
- **`api.figshare.com/v2/articles/search`:** `"Paris-Harrington" "two colors"` (`0`).
- **`zenodo.org/api/records` (quoted):** `"Quinsey" AND "Paris-Harrington"` (`0`).
- **GitHub Search API (repos):** `Quinsey Paris Harrington` (`0`).
- **`tools/arxiv_fetch.py query`:** returned only `1904.10540v1` (Quinsey's original 1980 thesis).
- **Web search (1980–2026):** `0` resolutions of $\mathrm{PA} \vdash (\forall k)(\exists n)\, n \to_* (k+1)_2^k$. *(Note: Gate 2 should check forward citers of Quinsey 1980 / `1904.10540`, Clote–Krajíček 1993 P37, and Ketonen–Solovay 1981 / Loebl–Nešetřil 1992 / Bovykin / Patey / Kołodziejczyk–Yokoyama / `lluiseriksson` GitHub.)*

## Screen Notes & Verdict

See `notes/scout-5-screen.md` and `notes/probe_quinsey_p37.py` (zero-float PySAT, exit `0`).
