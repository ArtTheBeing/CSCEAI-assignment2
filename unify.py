import sys

def parse(s):
    tokens = s.replace('(', ' ( ').replace(')', ' ) ').split()
    result, _ = read(tokens, 0)
    return result

def read(tokens, i):
    if tokens[i] == '(':
        i += 1
        items = []
        while tokens[i] != ')':
            item, i = read(tokens, i)
            items.append(item)
        return items, i + 1
    else:
        return tokens[i], i + 1

def is_var(x):
    return isinstance(x, str) and x[0] == '?'

def unify(A, B, theta):
    if theta is None:
        return None
    if A == B:
        return theta
    if is_var(A):
        return unify_var(A, B, theta)
    if is_var(B):
        return unify_var(B, A, theta)
    if not isinstance(A, list) or not isinstance(B, list):
        return None
    if len(A) != len(B):
        return None
    for a, b in zip(A, B):
        theta = unify(a, b, theta)
    return theta

def unify_var(var, expr, theta):
    if var in theta:
        return unify(theta[var], expr, theta)
    if is_var(expr) and expr in theta:
        return unify(var, theta[expr], theta)
    new = dict(theta)
    new[var] = expr
    return new

def subst(theta, expr):
    if is_var(expr) and expr in theta:
        return subst(theta, theta[expr])
    if not isinstance(expr, list):
        return expr
    return [subst(theta, x) for x in expr]

def to_str(expr):
    if isinstance(expr, list):
        return '(' + ' '.join(to_str(x) for x in expr) + ')'
    return expr

A = parse(sys.argv[1])
B = parse(sys.argv[2])
theta = unify(A, B, {})

if theta is None:
    print("not unifiable")
else:
    for var, val in theta.items():
        print("%s -> %s" % (var, to_str(subst(theta, val))))
    print("%s = %s" % (to_str(subst(theta, A)), to_str(subst(theta, B))))
