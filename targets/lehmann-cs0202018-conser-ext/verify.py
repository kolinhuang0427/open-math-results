# Exact zero-import, zero-float verifier for the counterexample to
# Lehmann (2001) Theorem 7 (the:conser) and Section 11 open problem
# (arXiv:cs/0202018v2, doi:10.1093/logcom/11.2.229).


def is_subset(x, y):
    return (x & y) == x


def build_models(r_count):
    # Atom indices: p0=0, p1=1, p2=2, r_0=3, ..., r_{r_count-1}=3+r_count-1
    # Models: a={p0,p2}, b={p0,p1}, c={p1,p2}, d=R
    r_mask = 0
    for i in range(r_count):
        r_mask = r_mask | (1 << (3 + i))
    a = (1 << 0) | (1 << 2)
    b = (1 << 0) | (1 << 1)
    c = (1 << 1) | (1 << 2)
    d = r_mask
    return (a, b, c, d), r_mask, (1 << (3 + r_count)) - 1


def compute_hat(models, atom_set):
    h = 0
    for idx in range(len(models)):
        if is_subset(atom_set, models[idx]):
            h = h | (1 << idx)
    return h


def compute_overline(models, model_set, full_p):
    out = full_p
    for idx in range(len(models)):
        if (model_set >> idx) & 1:
            out = out & models[idx]
    return out


def make_f0():
    # Model bits: a=1, b=2, c=4, d=8, M=15
    return {
        15: 8,  # M -> {d}
        3: 2,   # {a,b} -> {b}
        6: 4,   # {b,c} -> {c}
        5: 1,   # {a,c} -> {a}
        8: 8,   # {d} -> {d}
        4: 4,   # {c} -> {c}
        2: 2,   # {b} -> {b}
        1: 1,   # {a} -> {a}
        0: 0,   # empty -> empty
    }


def check_f0_on_d0(models, full_p, f0):
    d0 = set()
    for atom_set in range(full_p + 1):
        d0.add(compute_hat(models, atom_set))
    if d0 != set(f0.keys()):
        return False, "D0 mismatch"
    for x in d0:
        fx = f0[x]
        if fx not in d0:
            return False, "DP failed"
        if not is_subset(fx, x):
            return False, "Contraction failed"
    for x in d0:
        for y in d0:
            if is_subset(x, y):
                if not is_subset(x & f0[y], f0[x]):
                    return False, "Coherence failed"
            if is_subset(f0[x], y) and is_subset(y, x):
                if not is_subset(f0[y], f0[x]):
                    return False, "Local Monotonicity failed"
    return True, len(d0)


def closed_form_c(atom_set, r_mask, full_p):
    p012 = 7
    if (atom_set & p012) == 0:
        return r_mask
    if atom_set == 1 or atom_set == 3:
        return 3
    if atom_set == 2 or atom_set == 6:
        return 6
    if atom_set == 4 or atom_set == 5:
        return 5
    return full_p


def check_c_axioms(n_atoms, r_mask, full_p, c_map):
    # Check Inclusion, Idempotence, CM, CondM, full 3-quantifier TM
    for a in range(full_p + 1):
        ca = c_map[a]
        if not is_subset(a, ca):
            return False, "Inclusion failed"
        if c_map[ca] != ca:
            return False, "Idempotence failed"
    for a in range(full_p + 1):
        ca = c_map[a]
        for b in range(full_p + 1):
            if is_subset(a, b) and is_subset(b, ca):
                if not is_subset(ca, c_map[b]):
                    return False, "CM failed"
            if not is_subset(c_map[a | b], c_map[ca | b]):
                return False, "CondM failed"
            if is_subset(ca, b):
                for d in range(full_p + 1):
                    if is_subset(b, d):
                        if not is_subset(c_map[b], c_map[d]):
                            return False, "TM failed"
    # Check Weak Compactness with witness size <= 3
    for a in range(full_p + 1):
        if c_map[a] == full_p:
            found = False
            # Try 2-element witness hitting p012 and r_mask
            for i in range(3):
                if (a >> i) & 1:
                    for j in range(3, n_atoms):
                        if (a >> j) & 1:
                            w = (1 << i) | (1 << j)
                            if is_subset(w, a) and c_map[w] == full_p:
                                found = True
            # Try 3-element witness {p0, p1, p2}
            if is_subset(7, a) and c_map[7] == full_p:
                found = True
            if not found:
                return False, "Weak Compactness witness failed"
    # Check empty set and every singleton are consistent
    if c_map[0] == full_p:
        return False, "Empty set inconsistent"
    for i in range(n_atoms):
        if c_map[1 << i] == full_p:
            return False, "Singleton inconsistent"
    return True, full_p + 1


def check_no_extension_to_abc(f0):
    target = 7  # {a, b, c}
    valid = []
    for fx in range(16):
        if not is_subset(fx, target):
            continue
        ok = True
        for y in f0:
            if is_subset(target, y) and not is_subset(target & f0[y], fx):
                ok = False
            if is_subset(y, target) and not is_subset(y & fx, f0[y]):
                ok = False
            if is_subset(f0[y], target) and is_subset(target, y) and not is_subset(fx, f0[y]):
                ok = False
            if is_subset(fx, y) and is_subset(y, target) and not is_subset(f0[y], fx):
                ok = False
        if ok:
            valid.append(fx)
    return len(valid) == 0


def check_formal_proof(c4_map):
    # Formulas encoded as tuples: atom ("p", i) or disjunction ("or", left, right)
    p0 = ("p", 0)
    p1 = ("p", 1)
    p2 = ("p", 2)
    p12 = ("or", p1, p2)
    p02 = ("or", p0, p2)
    phi = ("or", p0, p12)

    # Known memberships: (premise_formula, conclusion_formula) meaning concl in C'({prem})
    mem = set()
    # Known equalities of C'({alpha}) = C'({beta}) as unordered pairs (sorted repr)
    eq_classes = {}

    def find_eq(x):
        if x not in eq_classes:
            eq_classes[x] = x
        while eq_classes[x] != x:
            eq_classes[x] = eq_classes[eq_classes[x]]
            x = eq_classes[x]
        return x

    def union_eq(x, y):
        rx = find_eq(x)
        ry = find_eq(y)
        if rx != ry:
            eq_classes[ry] = rx

    def add_inc(x):
        mem.add((x, x))

    def add_or_r_left(prem, a, b):
        # a in C'({prem}) => (a v b) in C'({prem})
        if (prem, a) not in mem:
            raise AssertionError("or-R1 precondition failed")
        mem.add((prem, ("or", a, b)))

    def add_or_r_right(prem, a, b):
        # b in C'({prem}) => (a v b) in C'({prem})
        if (prem, b) not in mem:
            raise AssertionError("or-R2 precondition failed")
        mem.add((prem, ("or", a, b)))

    def add_or_l(a, b, concl):
        # concl in C'({a}) and concl in C'({b}) => concl in C'({a v b})
        if (a, concl) not in mem or (b, concl) not in mem:
            raise AssertionError("or-L precondition failed")
        mem.add((("or", a, b), concl))

    def add_star(a, b):
        # b in C'({a}) and a in C'({b}) => C'({a}) = C'({b})
        if (a, b) not in mem or (b, a) not in mem:
            raise AssertionError("star precondition failed")
        union_eq(a, b)

    def transfer_eq(src, dst, concl):
        if (src, concl) not in mem or find_eq(src) != find_eq(dst):
            raise AssertionError("eq transfer precondition failed")
        mem.add((dst, concl))

    # Premise memberships from conservativity on C4
    if not ((c4_map[1] >> 1) & 1):
        return False, "p1 not in C4({p0})"
    if not ((c4_map[2] >> 2) & 1):
        return False, "p2 not in C4({p1})"
    if not ((c4_map[4] >> 0) & 1):
        return False, "p0 not in C4({p2})"
    mem.add((p0, p1))
    mem.add((p1, p2))
    mem.add((p2, p0))

    # Inclusion
    add_inc(p0)
    add_inc(p1)
    add_inc(p2)
    add_inc(p12)

    # Step 2: p2 in C'({p1 v p2})
    add_or_l(p1, p2, p2)

    # Step 3: p0 in C'({p0 v p2})
    add_or_l(p0, p2, p0)

    # Step 4: C'({phi}) = C'({p1 v p2}), hence p2 in C'({phi})
    add_or_r_left(p0, p1, p2)        # p1 v p2 in C'({p0})
    add_or_l(p0, p12, p12)           # p1 v p2 in C'({phi})
    add_or_r_right(p12, p0, p12)     # phi in C'({p1 v p2})
    add_star(phi, p12)               # C'({phi}) = C'({p1 v p2})
    transfer_eq(p12, phi, p2)        # p2 in C'({phi})

    # Step 5: C'({phi}) = C'({p0 v p2}), hence p0 in C'({phi})
    add_or_r_left(p0, p0, p2)        # p0 v p2 in C'({p0})
    add_or_r_right(p1, p0, p2)       # p0 v p2 in C'({p1})
    add_or_r_right(p2, p0, p2)       # p0 v p2 in C'({p2})
    add_or_l(p1, p2, p02)            # p0 v p2 in C'({p1 v p2})
    add_or_l(p0, p12, p02)           # p0 v p2 in C'({phi})
    add_or_r_left(p0, p0, p12)       # phi in C'({p0})
    add_or_r_right(p2, p1, p2)       # p1 v p2 in C'({p2})
    add_or_r_right(p2, p0, p12)      # phi in C'({p2})
    add_or_l(p0, p2, phi)            # phi in C'({p0 v p2})
    add_star(phi, p02)               # C'({phi}) = C'({p0 v p2})
    transfer_eq(p02, phi, p0)        # p0 in C'({phi})

    # Step 6: C'({p0}) = C'({phi}), hence p2 in C'({p0})
    add_star(p0, phi)                # C'({p0}) = C'({phi})
    transfer_eq(phi, p0, p2)         # p2 in C'({p0})

    # Verify contradiction with conservativity: p2 not in C4({p0})
    if (p0, p2) not in mem:
        return False, "Derived statement missing"
    if (c4_map[1] >> 2) & 1:
        return False, "Expected p2 not in C4({p0})"
    return True, "p2 derived in C'({p0}) contradicting C4({p0}) = {p0, p1}"


def main():
    f0 = make_f0()

    # Verify r_count = 1 (|P| = 4, finite refutation of Theorem 7)
    # and r_count = 3 (|P| = 6, representative of arbitrary infinite R)
    c4_map = None
    for r_count in (1, 3):
        n_atoms = 3 + r_count
        models, r_mask, full_p = build_models(r_count)
        ok, info = check_f0_on_d0(models, full_p, f0)
        if not ok:
            print("FAIL: f0 check r_count=" + str(r_count) + " " + str(info))
            return 1
        c_map = {}
        for atom_set in range(full_p + 1):
            val = compute_overline(models, f0[compute_hat(models, atom_set)], full_p)
            exp = closed_form_c(atom_set, r_mask, full_p)
            if val != exp:
                print("FAIL: closed form mismatch at " + str(atom_set))
                return 1
            c_map[atom_set] = val
        ok, info = check_c_axioms(n_atoms, r_mask, full_p, c_map)
        if not ok:
            print("FAIL: C axioms r_count=" + str(r_count) + " " + str(info))
            return 1
        if r_count == 1:
            c4_map = c_map

    # Check f0 has no valid extension to {a, b, c} on M
    if not check_no_extension_to_abc(f0):
        print("FAIL: unexpected extension of f0 to {a,b,c}")
        return 1

    # Check KLM 3-Loop violation on C4 at ({p0}, {p1}, {p2})
    if not (is_subset(2, c4_map[1]) and is_subset(4, c4_map[2]) and is_subset(1, c4_map[4])):
        print("FAIL: 3-loop cycle premise failed")
        return 1
    if c4_map[1] == c4_map[2]:
        print("FAIL: 3-loop conclusion unexpectedly held")
        return 1

    # Machine-check the formal proof from Inclusion, Idempotence, CM, or-L, or-R
    ok, msg = check_formal_proof(c4_map)
    if not ok:
        print("FAIL: formal proof check " + str(msg))
        return 1

    print("PASS (f0 DP/Cont/Coh/LM on 9-set D_M; C4 and C6 exact+5 axioms+WC+singleton-cons; no ext to {a,b,c}; 3-loop violation; formal proof checked: " + msg + ")")
    return 0


raise SystemExit(main())
