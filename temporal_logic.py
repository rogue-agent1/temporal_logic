#!/usr/bin/env python3
"""Linear Temporal Logic (LTL) — formula construction and trace checking."""

class LTL:
    pass
class Atom(LTL):
    def __init__(self, name): self.name = name
    def __repr__(self): return self.name
class Not(LTL):
    def __init__(self, f): self.f = f
    def __repr__(self): return f"¬{self.f}"
class And(LTL):
    def __init__(self, a, b): self.a, self.b = a, b
    def __repr__(self): return f"({self.a} ∧ {self.b})"
class Or(LTL):
    def __init__(self, a, b): self.a, self.b = a, b
    def __repr__(self): return f"({self.a} ∨ {self.b})"
class Next(LTL):
    def __init__(self, f): self.f = f
    def __repr__(self): return f"X{self.f}"
class Until(LTL):
    def __init__(self, a, b): self.a, self.b = a, b
    def __repr__(self): return f"({self.a} U {self.b})"
class Eventually(LTL):
    def __init__(self, f): self.f = f
    def __repr__(self): return f"F{self.f}"
class Always(LTL):
    def __init__(self, f): self.f = f
    def __repr__(self): return f"G{self.f}"

def check(formula, trace, pos=0):
    if pos >= len(trace):
        if isinstance(formula, Always): return True
        if isinstance(formula, Eventually): return False
        return False
    if isinstance(formula, Atom): return formula.name in trace[pos]
    if isinstance(formula, Not): return not check(formula.f, trace, pos)
    if isinstance(formula, And): return check(formula.a, trace, pos) and check(formula.b, trace, pos)
    if isinstance(formula, Or): return check(formula.a, trace, pos) or check(formula.b, trace, pos)
    if isinstance(formula, Next): return check(formula.f, trace, pos + 1)
    if isinstance(formula, Eventually):
        return any(check(formula.f, trace, i) for i in range(pos, len(trace)))
    if isinstance(formula, Always):
        return all(check(formula.f, trace, i) for i in range(pos, len(trace)))
    if isinstance(formula, Until):
        for i in range(pos, len(trace)):
            if check(formula.b, trace, i): return True
            if not check(formula.a, trace, i): return False
        return False
    return False

if __name__ == "__main__":
    trace = [{"req"}, {"req","ack"}, {"ack"}, {"done"}, set()]
    f1 = Eventually(Atom("done"))
    f2 = Always(Or(Atom("req"), Atom("ack")))
    f3 = Until(Atom("req"), Atom("ack"))
    for f in [f1, f2, f3]:
        print(f"  {f}: {check(f, trace)}")
