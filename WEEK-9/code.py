# Representation of a literal: (is_negated, predicate_name, tuple_of_arguments)
# Standardized CNF Clauses exactly as listed on Slide 10 & 11:
KB = {
    "a": [(True, "food", ("x",)), (False, "likes", ("John", "x"))],
    "b": [(False, "food", ("Apple",))],
    "c": [(False, "food", ("vegetables",))],
    "d": [(True, "eats", ("y", "z")), (False, "killed", ("y",)), (False, "food", ("z",))],
    "e": [(False, "eats", ("Anil", "Peanuts"))],
    "f": [(False, "alive", ("Anil",))],
    "g": [(True, "eats", ("Anil", "w")), (False, "eats", ("Harry", "w"))],
    "h": [(False, "killed", ("g",)), (False, "alive", ("g",))],
    "i": [(True, "alive", ("k",)), (True, "killed", ("k",))]
}
print("AVIRAL Pandey-1WA24CS069")


# Negated Goal from Slide 12: ~likes(John, Peanuts)
negated_goal = [(True, "likes", ("John", "Peanuts"))]

def is_variable(term):
    # Variables in the slide are single lowercase letters: x, y, z, w, g, k
    return term.islower() and len(term) == 1

def unify(args1, args2):
    """Unifies two argument tuples and returns a substitution dictionary."""
    if len(args1) != len(args2):
        return None
    subst = {}
    for a, b in zip(args1, args2):
        # Apply existing substitutions
        a = subst.get(a, a)
        b = subst.get(b, b)
        if a == b:
            continue
        elif is_variable(a):
            subst[a] = b
        elif is_variable(b):
            subst[b] = a
        else:
            return None  # Constants don't match
    return subst

def apply_substitution(clause, subst):
    """Replaces variables in a clause according to the substitution dictionary."""
    new_clause = []
    for neg, pred, args in clause:
        new_args = tuple(subst.get(arg, arg) for arg in args)
        new_clause.append((neg, pred, new_args))
    return new_clause

def resolve(clause1, clause2):
    """Resolves two clauses if they have complementary literals."""
    for i, (neg1, pred1, args1) in enumerate(clause1):
        for j, (neg2, pred2, args2) in enumerate(clause2):
            if pred1 == pred2 and neg1 != neg2:
                subst = unify(args1, args2)
                if subst is not None:
                    # Combine remaining literals and apply substitution
                    rem1 = clause1[:i] + clause1[i+1:]
                    rem2 = clause2[:j] + clause2[j+1:]
                    resolvent = apply_substitution(rem1 + rem2, subst)
                    return resolvent, subst
    return None, None

def format_clause(clause):
    if not clause:
        return "{   }  Hence proved."
    parts = []
    for neg, pred, args in clause:
        sign = "~" if neg else ""
        parts.append(f"{sign}{pred}({', '.join(args)})")
    return " V ".join(parts)

def format_subst(subst):
    if not subst:
        return "{}"
    pairs = [f"{val}/{var}" for var, val in subst.items()]
    return "{" + ", ".join(pairs) + "}"

def prove_by_resolution(kb, goal):
    print("=== STANDARDIZED CNF CLAUSES (Slide 10) ===")
    for label, clause in kb.items():
        print(f"{label}. {format_clause(clause)}")
    print(f"Negated Goal: {format_clause(goal)}\n")

    print("=== RESOLUTION PROOF TREE (Slide 12) ===")
    current_clause = goal
    used_clauses = set()
    step = 1

    # Linear / Set-of-Support Resolution matching Slide 12
    while current_clause:
        resolved_in_step = False
        for label, kb_clause in kb.items():
            if label in used_clauses:
                continue
            resolvent, subst = resolve(current_clause, kb_clause)
            if resolvent is not None:
                print(f"Step {step}:")
                print(f"  Left  : {format_clause(current_clause)}")
                print(f"  Right : [{label}] {format_clause(kb_clause)}")
                print(f"  Unify : {format_subst(subst)}")
                print(f"  Result: {format_clause(resolvent)}\n")
                
                current_clause = resolvent
                used_clauses.add(label)
                step += 1
                resolved_in_step = True
                break
        
        if not resolved_in_step:
            print("Resolution failed: No contradiction found.")
            return False

    return True

# Run the proof
prove_by_resolution(KB, negated_goal)
