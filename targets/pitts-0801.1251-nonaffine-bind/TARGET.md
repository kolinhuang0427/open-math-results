---
slug: pitts-0801.1251-nonaffine-bind
title: "Conjecture in Example 5.11 of Pitts & Shinwell (2008): failure of extensionality at atom-binding types for non-affine equivariant observations"
owner: scout-4
status: reported
verdict: PROVED
updated: 2026-12-25T09:58:42Z
slice: m-r
identifiers:
  arxiv: "0801.1251"
  doi: "10.2168/LMCS-4(1:4)2008"
  venue: "Logical Methods in Computer Science 4(1:4):1-33 (2008)"
  vor_url: "https://lmcs.episciences.org/916/pdf"
  license: "CC-BY-ND 2.0"
  year: 2008
  oa: true
  source_ref: "Section 5, Example 5.11 (exa:conjecture), LMCS p. 21 (genun.tex:2146-2183; LMCS eqs. (5.16)/(5.17), Fig. 7 p. 12)"
  authors:
    - "Andrew M. Pitts"
    - "Mark R. Shinwell"
---

# Target: Pitts & Shinwell (2008), Example 5.11 (`exa:conjecture`)

## Primary Source & Exact Statement

From `arXiv:0801.1251` / *LMCS* `4(1:4):1-33` (2008, published Mar 18, 2008, `doi:10.2168/LMCS-4(1:4)2008`, `genun.tex:2146-2183`), **Example 5.11** (`exa:conjecture`):

> We conjecture that Proposition 5.10 (`prop:ext-bind-2`) fails to hold if we drop the requirement that observations are affine (but still require them to be equivariant). For example consider the equivariant but non-affine observation `ord` in Figure 7 (LMCS p. 12; `fig:exaoa`) and the values
>
> - `v  ≜ fun(f x = f x)`
> - `v' ≜ fun(f x = match ord a with (Zero -> () | Succ y -> v ()))`
>
> where `a` is some atom. We claim that
> - `(5.16)` (`\label{eq:19}`) `⊢_{a} «a»v ≅ «a»v' : (unit -> unit) bnd`
> - `(5.17)` (`\label{eq:21}`) `⊢_{a,a'} v{a'/a} ≉ v'{a'/a} : unit -> unit` (for any `a' ≠ a`).

## Resolution

**PROVED (conjecture is TRUE; Proposition 5.10 fails for non-affine equivariant observations).**

- `(5.17)` holds as stated in the paper, witnessed by `s = [a', a]` and `S = Id ∘ (x. x ())`: `⟨[a', a], S, v'{a'/a}⟩` terminates in 6 steps at `⟨[a', a], Id, ()⟩`, whereas `⟨[a', a], S, v{a'/a}⟩ ⟶ ⟨[a', a], Id, v ()⟩` self-loops forever.
- `(5.16)` is proved unconditionally for **any** finite set `Obs` of equivariant observations on atoms containing `eq` and `ord`, via a syntax-directed binder-indexed simulation relation `▷_{c₀, B}` (indexed by `c₀ = s[0]` and the set `B` of enclosing `«d»`-bound atoms) together with closed-value substitution, fresh-atom renaming (using `a' ∉ atom(s) ⇒ a' ≠ c₀`), Type Safety (Theorem 2.4 / `thm:typs`), and the 5-step deterministic divergence of `v'_d u` whenever `d ∈ atom(s) \ {c₀}`.

See [`PROOF.md`](./PROOF.md) and zero-float [`verify.py`](./verify.py).

## Minor Primary-Source Typos Disclosed

- In Example 5.11 (`genun.tex:2155`), `match ord a with (Zero -> () | Succ y -> v ())` uses unreduced form (Figure 3 / `fig:unrfe`: `let z = ord a in match z with ...`) and omits the constructor argument variable on `Zero` (the formal reduced grammar in Figures 2 and 4 requires `Zero z₀ -> ()` since `Zero : unit -> nat`; note Example 2.2 / `genun.tex:878`, VoR p. 9 eq. `(2.8)`, writes `Zero() -> Zero()`, as does Figure 3's `if` abbreviation). Also in `genun.tex:2167`, `\stk \defeq \es\comp(\vid.\,\vid\,\UNIT)` writes `\UNIT` (`unit` in LMCS) for the unit value `()` (`\UNITVAL`).

## Dedup & Novelty Log (2026-12-24T02:25Z)

- Local `targets/*0801*` / `targets/*pitts*`: none.
- `INDEX.md` / `RESULTS.md`: 0 hits for `0801.1251`.
- `tools/isitsolved_watch.py query --no-fail 0801.1251 pitts shinwell`: `{}` for `0801.1251` and `shinwell`; unrelated `pittel` hits for `pitts`.
- `tools/novelty_grep.py 0801.1251 pitts shinwell "generative unbinding" "non-affine"`: 0 relevant hits.
- DataCite (`Generative Unbinding of Names`): only `10.48550/arxiv.0801.1251` (plus unrelated Zenodo `22927115`).
- OpenCitations v2 (`doi:10.2168/LMCS-4(1:4)2008`): **5** citers total — Lepigre & Raffalli (*EPTCS* 274.4, 2018), Lakin & Pitts (*JFP* 2013 & *FOSSACS* 2009), Pitts (CUP chapter *"Howe's method for higher-order languages"*, 2011), Ancona–Giannini–Zucca (*ENTCS* 2016); none claim a proof of Example 5.11.
- Web search (`"Generative Unbinding of Names" "ord" "non-affine" / "Example 5.11" / conjecture`): no published proof found.
- API residual: Semantic Scholar returned HTTP 429; OpenAlex held off per swarm policy.
