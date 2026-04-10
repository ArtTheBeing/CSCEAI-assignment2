# Part 1: Unification

For unification, we had to create a few different functions. First we have to parse the string, and tokenize everything (including parenthesis). Then we create a recursive "read" function to read in all of the tokens.

in unify function:
if strings are identical, we dont do anything
if they are variable, hand off to unify var
Fail if different lengths or different items in lists

in unify var, we bound our variables and then we use subst to substitute into the bindings. We also check to make sure that its not already binded.

Once we substitute the bindings, we put it to string and output it.

python3 unify.py "(likes bill ?x)" "(likes ?a (mother bill))"

# Part 2: Mapping Bool Sat
Set up clauses and model. Then do the Vilain 1989 encoding trick to represent the Boolean truth values. Set up the interval relations and then pairwise the relations. Finish with interval Diagram and prove both are satisfied

# Part 3: Refutation
First I did the australian map coloring. I set up the different definitions, rules, and facts. Then we had to add the conjecture which is what we want to prove

The second one I did was wumpus. I just had to set up the rules (breeze, stench, safe) and then the facts for room 2,2. Then the conjecture

vampire australia_wa_q.tptp
vampire wumpus_safe22.tptp


# Part 4: Situation Calc
Identify the Fluents and Actions first. Then set up the Initial situation, and the precondition Axioms, then set up the successor-state axioms.

# Part 5: POP
Start off by making the domain, initial state, and goal. Set up the ordering constraints and then make the Plan Graph. Run it through propositions and actions, and then come to the final plan

# Part 6: Satplan
So because we are working with SAT solver, we need to be able to turn strings to numbers. I decided to map each string to a number to do that. Thats what the v function is.

I then made a bunch of defining functions, which build a name string and get its number. After that I set up whats true and whats not, and what the final state should be. We then went through the actions, the pre conditions, and the effects of each action. Last was frame axioms, which help us make sure that nothing changes unless an action changes it. We also had to include mutual exclusion, so the robot arm could do one thing at a time. Then we ended with the final output

python3 satplan.py > /tmp/blocks.cnf
minisat /tmp/blocks.cnf /tmp/blocks.out