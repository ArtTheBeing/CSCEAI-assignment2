import sys

BLOCKS = ['a', 'b', 'c']
T = 6

vars1 = {}
count1 = [0]

def v(name):
    if name not in vars1:
        count1[0] += 1
        vars1[name] = count1[0]
    return vars1[name]

def ontable(x, t): 
    return v(f"ontable_{x}_{t}")
def on(x, y, t):   
    return v(f"on_{x}_{y}_{t}")
def clr(x, t):     
    return v(f"clear_{x}_{t}")
def holding(x, t): 
    return v(f"holding_{x}_{t}")
def arm(t):        
    return v(f"armempty_{t}")
def pickup(x, t):  
    return v(f"pickup_{x}_{t}")
def putdown(x, t): 
    return v(f"putdown_{x}_{t}")
def stack(x, y, t):   
    return v(f"stack_{x}_{y}_{t}")
def unstack(x, y, t): 
    return v(f"unstack_{x}_{y}_{t}")

clauses = []

def add(*lits):
    clauses.append(list(lits))

#Whats true. C on b on a on table. Pos clauses
add(on('c', 'b', 0))
add(on('b', 'a', 0))
add(ontable('a', 0))
add(clr('c', 0))
add(arm(0))

#Whats false. Neg clauses
add(-on('a', 'b', 0))
add(-on('a', 'c', 0))
add(-on('b', 'c', 0))
add(-on('c', 'a', 0))
add(-ontable('b', 0))
add(-ontable('c', 0))
add(-clr('a', 0))
add(-clr('b', 0))
add(-holding('a', 0))
add(-holding('b', 0))
add(-holding('c', 0))

#What the final state should be
add(on('a', 'b', T))
add(on('b', 'c', T))
add(ontable('c', T))

for t in range(T):
    for x in BLOCKS:
        for y in BLOCKS:
            if x == y: continue

            
            u = unstack(x, y, t)
            #pre cond
            add(-u, on(x, y, t))
            add(-u, clr(x, t))
            add(-u, arm(t))
            #Effect
            add(-u, holding(x, t+1))
            add(-u, clr(y, t+1))
            add(-u, -on(x, y, t+1))
            add(-u, -clr(x, t+1))
            add(-u, -arm(t+1))

            s = stack(x, y, t)
            #pre cond
            add(-s, holding(x, t))
            add(-s, clr(y, t))
            #effects
            add(-s, on(x, y, t+1))
            add(-s, clr(x, t+1))
            add(-s, arm(t+1))
            add(-s, -holding(x, t+1))
            add(-s, -clr(y, t+1))

    for x in BLOCKS:
        p = pickup(x, t)
        #pre cond
        add(-p, ontable(x, t))
        add(-p, clr(x, t))
        add(-p, arm(t))
        #effects
        add(-p, holding(x, t+1))
        add(-p, -ontable(x, t+1))
        add(-p, -clr(x, t+1))
        add(-p, -arm(t+1))

        d = putdown(x, t)
        #precond
        add(-d, holding(x, t))
        #effects
        add(-d, ontable(x, t+1))
        add(-d, clr(x, t+1))
        add(-d, arm(t+1))
        add(-d, -holding(x, t+1))

    #Frame axiom
    for x in BLOCKS:
        for y in BLOCKS:
            if x == y: continue
            #x either already on y at t or just stacked
            add(-on(x, y, t+1), on(x, y, t), stack(x, y, t))
            #if x not on y at t+1, so wasnt there or just unstacked
            add(on(x, y, t+1), -on(x, y, t), unstack(x, y, t))

    for x in BLOCKS:
        #was true or put down
        add(-ontable(x, t+1), ontable(x, t), putdown(x, t))
        #was false or pick up
        add(ontable(x, t+1), -ontable(x, t), pickup(x, t))

    for x in BLOCKS:
        #actions that could make x clear
        adding_clr = []
        for y in BLOCKS:
            if y != x:
                adding_clr.append(unstack(y, x, t))
        for z in BLOCKS:
            if z != x:
                adding_clr.append(stack(x, z, t))
        adding_clr.append(putdown(x, t))

        #actions that could make x not clear
        deleting_clr = []
        for y in BLOCKS:
            if y != x:
                deleting_clr.append(stack(y, x, t))
        deleting_clr.append(pickup(x, t))
        for y in BLOCKS:
            if y != x:
                deleting_clr.append(unstack(x, y, t))

        add(-clr(x, t+1), clr(x, t), *adding_clr)
        add(clr(x, t+1), -clr(x, t), *deleting_clr)

    for x in BLOCKS:
        #actions that cause arm to hold x
        adding_h = []
        for y in BLOCKS:
            if y != x:
                adding_h.append(unstack(x, y, t))
        adding_h.append(pickup(x, t))
        #actions that cause arm to stop holding x
        deleting_h = [putdown(x, t)]
        for y in BLOCKS:
            if y != x:
                deleting_h.append(stack(x, y, t))
        #was holding or just grabbed
        add(-holding(x, t+1), holding(x, t), *adding_h)
        #wasnt holding or just released
        add(holding(x, t+1), -holding(x, t), *deleting_h)

    #actions that free the arm
    adding_arm = []
    for x in BLOCKS:
        adding_arm.append(putdown(x, t))
    for x in BLOCKS:
        for y in BLOCKS:
            if x != y:
                adding_arm.append(stack(x, y, t))
    #actions that fill the arm
    deleting_arm = []
    for x in BLOCKS:
        deleting_arm.append(pickup(x, t))
    for x in BLOCKS:
        for y in BLOCKS:
            if x != y:
                deleting_arm.append(unstack(x, y, t))
    #arm was empty or just became empty
    add(-arm(t+1), arm(t), *adding_arm)
    #arm was full or just grabbed something
    add(arm(t+1), -arm(t), *deleting_arm)

    #Lists of each possible action at time t
    all_acts = []
    for x in BLOCKS:
        all_acts.append(pickup(x, t))
    for x in BLOCKS:
        all_acts.append(putdown(x, t))
    for x in BLOCKS:
        for y in BLOCKS:
            if x != y:
                all_acts.append(stack(x, y, t))
    for x in BLOCKS:
        for y in BLOCKS:
            if x != y:
                all_acts.append(unstack(x, y, t))

    for i in range(len(all_acts)):
        for j in range(i+1, len(all_acts)):
            add(-all_acts[i], -all_acts[j])

#get total var
nvars = count1[0]
#loop, sort, and get pairs
for name, vid in sorted(vars1.items(), key=lambda x: x[1]):
    print(f"c {vid} = {name}")
print(f"p cnf {nvars} {len(clauses)}")
for c in clauses:
    print(' '.join(map(str, c)) + ' 0')
