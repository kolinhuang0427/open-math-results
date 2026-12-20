---
source: Géza Horváth and Benedek Nagy, "Pumping lemmas for linear and nonlinear context-free languages", arXiv:1012.0023v1 (30 Nov 2010; journal: Acta Universitatis Sapientiae, Informatica, 2(2):194–209, 2010, no journal DOI, OA PDF at acta.sapientia.ro), Section 4 Conjecture 24 (p. 206, info22-6.tex L900–903) and Section 3 Theorem 12 (p. 200, \label{THM-1}, L497–510)
status: reported
owner: scout-2
started: 2026-12-20T21:30:22Z
updated: 2026-12-20T21:51:47Z
identifiers:
  - "arXiv:1012.0023v1"
  - "doi:10.48550/arXiv.1012.0023"
  - "k-rated-linear-languages"
  - "pumping-lemma"
  - "regular-languages"
  - "counterexample"
---

# Target: Horváth–Nagy (2010) Conjecture on $k$-Rated Linear Pumping Lemmas

## Exact Problem Statement (Verbatim)

From Géza Horváth and Benedek Nagy, *"Pumping lemmas for linear and nonlinear context-free languages"*, `arXiv:1012.0023v1` (30 Nov 2010; official OA published journal PDF: *Acta Universitatis Sapientiae, Informatica* **2**(2):194–209, 2010, `https://acta.sapientia.ro/content/docs/-pumping-lemmas-for-linear-and-nonlinear.pdf`, 16 pp., no journal DOI, verified verbatim against `info22-6.tex`; arXiv DataCite DOI `10.48550/arXiv.1012.0023`). Note that `acta-info` numbers all theorem-like environments with a single shared counter.

From **Section 4** (*Applications of the new iteration lemmas*), p. 206 (`info22-6.tex`, L895–906; **Conjecture 24** at L900–903, reiterated in **Section 5** *Conclusions*, p. 207, L945–946):

> It is a more interesting question what we can say about a language for which there are values $k_1 \ne k_2$ such that all its enough long words can be pumped both as $k_1$-rated and $k_2$-rated linear language. We have the following conjecture.
>
> **Conjecture 24.** If a language $L$ satisfies any of our pumping lemmas for two different values of $k$, then $L$ is regular.
>
> If the previous conjecture is true, then exactly the regular languages form the intersection of the $k$-rated linear language families (for $k \in \mathbb{Q}$).

Where **Theorem 12** (`\label{THM-1}`, **Section 3** *Main results*, p. 200, `info22-6.tex`, L497–510) is:

> Let $L$ be a $(\frac{g}{h} = k)$-rated linear language. Then there exists an integer $n$ such that any word $p \in L$ with $|p| \ge n$, admits a factorization $p = uvwxy$ satisfying
>
> 1. $uv^i w x^i y \in L$ for all integer $i \in \mathbb{N}$
> 2. $0 < |u|, |v| \le n \frac{h}{g+h}$
> 3. $0 < |x|, |y| \le n \frac{g}{g+h}$
> 4. $\frac{|x|}{|v|} = \frac{|y|}{|u|} = \frac{g}{h} = k$.

And for $k = 0$, **Remark 14** (**Section 3**, p. 202, `info22-6.tex`, L663–667) identifies the lemma with the classical pumping lemma for regular languages, **Lemma 10** (`\label{reg-pump}`, **Section 2** *Preliminaries*, p. 199, L420–432): $p = uvw$ with $uv^i w \in L$ for all $i \in \mathbb{N}$, $|v| > 0$, $|uv| \le n$.

## Gate 1 Novelty Check (`2026-12-20T21:29:21Z`–`2026-12-20T21:30:22Z`)

- `grep -rn "1012.0023" targets/`: 0 hits.
- `tools/novelty_grep.py "1012.0023" "k-rated linear" "fix-rated linear" "Horvath" "Benedek Nagy"`: 0 hits on `1012.0023` or $k$-rated linear pumping lemmas (1 unrelated `Alexandru Horváth` hit).
- `tools/isitsolved_watch.py query "1012.0023"`: 0 hits. `query "rated linear"`: 0 relevant hits.
- CrossRef search for `"Pumping lemmas for linear and nonlinear context-free languages" Horvath Nagy`: no published refutation found; top related works are unrelated (`10.1016/j.ic.2025.105358`, `10.1051/ita/2020002`, `10.1142/s0129054125450017`).
- `search_web` checks for Horváth–Nagy (`1012.0023`, *Acta Univ. Sapientiae* 2:194–209, 2010), `"k-rated linear" "pumping lemma" "counterexample"`, and `"Benedek Nagy" "intersection" "rated linear"`: 0 prior refutations found.
- *(Note: the published journal version has no journal DOI; arXiv DataCite DOI is `10.48550/arXiv.1012.0023`. Post-2010 novelty audits in `notes/novelty-gate2-watch-2.md` and `AUDIT.md` checked the published OA journal PDF, Nagy `arXiv:2507.15316` + 9 Nagy eprints, `ami.2023.08.004`, S2 `10/10`, OCv2 `2`, HAL `0` — 0 prior refutations of Conjecture 24.)*
- **Historical distinction (Semenov 1974):** A. L. Semenov (*Dokl. Akad. Nauk SSSR* **215**(2):278–281 / *Soviet Math. Dokl.* **15**:492–496, 1974; not cited by Horváth–Nagy 2010) studies *grammar membership* ($k$-linear for different $k$), not the pumping-lemma **Conjecture 24** (L900–903).
- **Disclosed unread / blocked residuals:** `10.1093/logcom/exr049` (Nagy 2013, paywalled), `10.1007/978-3-319-15579-1_34` (Nayak & Kapoor 2015, paywalled), `10.59380/crj.v1i1.2760` (Fetaji et al. 2023, OA 404 / Cloudflare not bypassed), B. Nagy (*ICAI* 2010, pp. 73–81), Nagy & Parchami (*Acta Inform.* 2021, paywalled), Nagy & Otto (*RAIRO-ITA* 2020, HTTP 403), primary texts of Semenov (1974) and Amar–Putzolu (1964, 1965), plus CrossRef/S2-search `429`, `dblp` Anubis PoW, and the journal-only no-DOI citation gap.

## Non-Claims

- We refute the formal **Conjecture 24** (**Section 4**, p. 206, L900–903) for **Theorem 12** (`\label{THM-1}`, **Section 3**, p. 200) (and in fact for **arbitrarily many** distinct values of $k$: $k = 0$ via **Lemma 10** / **Remark 14** and all $k = g/h \in \mathbb{Q}_{>0}$ with $\max(g, h) \le M$ for any chosen $M \ge 1$; e.g. $M = 2$ gives $k \in \{0, 1/2, 1, 2\}$).
- We do **not** claim to refute the conjecture for **Theorem 13** (`\label{THM-2}`, **Section 3**, p. 201, L622–637) specifically, nor the parenthetical `"or for all values of k"` in **Section 5** *Conclusions* (p. 207, L945–946), nor the remark on the intersection of $k$-rated linear language families (L904–906).

## Verdict

**REFUTED.** For every integer $M \ge 1$ with $S := 4M + 2$ (take $M = 2$, $S = 10$), the explicit **linear context-free** language $\widetilde{L}_M := \Sigma^* \setminus \{a^s c^m d^r b^t \mid s \ge S,\; t \ge S,\; s \equiv t \pmod 2,\; m \ne r\}$ over $\Sigma = \{a, b, c, d\}$ is **not regular**, yet satisfies **Theorem 12** (`\label{THM-1}`) for every $k = g/h \in \mathbb{Q}_{>0}$ with $\gcd(g, h) = 1$ and $1 \le g, h \le M$, as well as for $k = 0$ (**Lemma 10**, `\label{reg-pump}`, via **Remark 14**) — e.g. for $k \in \{0, \frac{1}{2}, 1, 2\}$ when $M = 2$ — with $i \ge 0$ (covering both $\mathbb{N} = \{0, 1, \dots\}$ and $\mathbb{N} = \{1, 2, \dots\}$) and $|w| \ge 1$. See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).
