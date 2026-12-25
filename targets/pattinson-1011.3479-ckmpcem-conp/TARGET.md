---
slug: pattinson-1011.3479-ckmpcem-conp
status: reported
owner: scout-4
updated: 2026-12-25T11:44:21Z
identifiers:
  arxiv: 1011.3479
  doi: 10.2168/LMCS-7(1:4)2011
  venue: Logical Methods in Computer Science 7(1:4), pp. 1-28 (2011)
  areas: [cs.LO, cs.CC]
  authors: [Dirk Pattinson, Lutz Schröder]
---

# Exact Complexity of `CKMPCEM` (`arXiv:1011.3479`, *LMCS* 7(1:4):1–28, 2011)

## Source Statement (Verbatim, *LMCS* `7(1:4):1–28`, p. 26 after `Theorem 7.9`)

> `Theorem 7.9. Provability in CKMPCEM and in CKIDMPCEM is in PSPACE.`
>
> `We note that the complexity of CKMPCEM was explicitly left open in [13]. We also note that regrettably we were not able to reproduce our claim from [18] that CKMPCEM is in coNP, the problem being that the estimate (7.1) breaks down in the presence of (MPg) and (MPCEM)g; since no better lower bound than coNP is currently known for CKMPCEM and CKIDMPCEM, this means that the exact complexity of these logics remains open.`

*(And Section 8 Conclusions, p. 27: `"a strong suspicion remains, however, that this logic is actually in coNP."`)*

## Result

**Settled for `CKMPCEM` (`CK + MP + CEM`): provability is `coNP`-complete (satisfiability is `NP`-complete)**, confirming Pattinson & Schröder's suspicion and recovering the lost `coNP` upper bound from `PSPACE` — holding for **both** standard non-serial `CKMPCEM` ($|f(w, S)| \le 1$) and the serial variant ($|f(w, S)| = 1$).

### Key Idea

Why estimate `(7.1)` broke down in `GCKCEMMPg` is that `(MPg)` and `(MPCEMg)` introduce **both** `A` and `±B` at the current world `w`, which naively duplicates `±B` if `±B` is also sent to a child world `f(w, ⟦A⟧)`. The exact semantic fix replaces the disjunction `¬A ∨ ±B` by the **exclusive case split on the truth value of `A` at `w`**:
- If `w ⊨ A`, then by `(MP)+(CEM)` we have `f(w, ⟦A⟧) = {w}`, so `w` absorbs `A` and `±B` and **spawns no child world** (total weight drops by $1$).
- If `w ⊨ ¬A`, then `(MP)` is already satisfied by `¬A` at `w` (**no `±B` at `w`**!), and only `±B` is placed into the waiting pool `Pool_w` for `f(w, ⟦A⟧)` (total weight drops by $1$).

Thus $\Psi(\mathtt{todo}, \mathtt{pool}) = \sum_{\psi \in \mathtt{todo}} w(\psi) + \sum_{(A, B', \_) \in \mathtt{pool}} w(B')$ strictly decreases by $\ge 1$ at every expansion step, so **both** total expansion steps and total witness-tree worlds are bounded by $W(\Gamma)$ (strictly linear!). Combining this with Vardi-style positive `NP` dynamic programming on pairs $(A, B)$ of nesting depth $\le d$ ($d = 0, \dots, m-1$) decides `CKMPCEM`-satisfiability in $\mathsf{NP}$ (provability in $\mathsf{coNP}$).

## Non-claims

- Does **not** settle **`CKIDMPCEM`** (where adding `(ID)` places `A_{i_0}` into the child world `v_l` in addition to `¬A_{i_0}` at `w`, breaking the linear potential $\Psi$).

See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## 5-Way Dedup & Novelty Log (`2026-12-23T19:43-19:48Z`)

1. `ls targets/*ckmpcem* targets/*pattinson* targets/*1011.3479*` -> none (only distinct `schroder-0802.0116-elgesem-pspace`).
2. `grep -iE "CKMPCEM|CKIDMPCEM|pattinson|1011\.3479"` in `INDEX.md`, `RESULTS.md` -> no `CKMPCEM`/`CKIDMPCEM` hits.
3. `.venv/bin/python tools/isitsolved_watch.py query --no-fail CKMPCEM CKIDMPCEM Pattinson` -> `{}` for all 3.
4. `.venv/bin/python tools/novelty_grep.py CKMPCEM CKIDMPCEM "Conditional Excluded Middle"` -> `0` hits.
5. External checks:
   - *LMCS* `7(1:4):1–28` VoR PDF (`https://lmcs.episciences.org/968/pdf`) directly downloaded and read (pp. 5–6, 16–28) confirming the open problem verbatim.
   - `OCv2` for `10.2168/LMCS-7(1:4)2011` -> **`11/11` citers titled via Crossref** (Dalmonte–Girlando 2025/`2507.02767` intuitionistic conditional logic, Lang 2023, Negri–Olivetti 2015, Lellmann–Pattinson 2012/2013, Alenda–Olivetti–Pozzato 2012/2013, Poggiolesi 2016, Benzmüller 2016/2019); `10.1007/978-3-642-02770-3_20` (*TABLEAUX'09*) -> `0` citers.
   - `search_web` (`CKMPCEM`, `CK+MP+CEM`, `Friedman–Halpern 1994`, `Lellmann–Pattinson`, `Alenda–Olivetti–Pozzato`, `2507.02767`) -> no published `coNP`-completeness proof found (also note `[18]` = Schröder–Pattinson *TOCL* `10(2:13)` 2009 had an earlier retracted/unreproduced `coNP` claim explicitly noted by the authors in `LMCS 7(1:4)` p. 26).
   - `DataCite` (`1011.3479`) timed out; `OpenAlex`/`S2`/`arXiv` APIs in `429`. Flagged for Gate 2 (`watch-*`) to verify `Alenda–Olivetti–Pozzato` (*JELIA'12*/*JLC'13*), `Lellmann–Pattinson` (*JELIA'12*), and *TOCL* `10(2:13)` 2009!
