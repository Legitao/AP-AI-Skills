# Six building blocks

Use one section per lesson. Use the question and code to pick the simplest accurate phrases. The worked examples below use the practice programs for passing scores, the school show and race times. Never treat them as the learner’s program. Replace the phrases, patterns and example together to fit the learner’s code. Keep the explanation in the same order as the patterns. Explain a new term in plain English in the heading or the example.

## Iteration

A loop repeats steps. Pick one loop and explain the work it does. Include how it stops when useful. For a loop with an early return, explain what ends the search early and what happens if no item matches. Never assume a loop visits every item.

**Useful phrases** · processes one item at a time · adds one to the count · stops when

**Sentence patterns**
- The loop processes one [item] at a time. It [action] whenever [condition].
- It stops when [stopping rule].

**Your code**

The loop processes one score at a time. It adds one to the count whenever `score >= 6`. It stops when there are no more scores to check.

## Selection

A condition decides which code runs. Say what the test means and what changes or stays the same in each case. A skipped update can matter even with no explicit `else`. If a particular value matters, show why the comparison is true or false.

**Useful phrases** · checks whether · at least · stays the same

**Sentence patterns**
- The condition [test] checks whether [meaning].
- If so, [action]. Otherwise, [other outcome].

**Your code**

The condition `score >= 6` checks whether the score is at least 6. If so, the count goes up by one. Otherwise, the count stays the same.

## Procedures

A procedure is a named group of instructions. Connect one real call to its definition. Show how a parameter affects the work. A procedure can print or change data without returning the displayed value. Follow the actual code.

**Useful phrases** · takes a list of · passes a value to · returns the number of

**Sentence patterns**
- [Procedure] takes [input] and returns [result].
- In [call], [argument] supplies [data] to [parameter], so [effect].

**Your code**

`count_passes` takes a list of scores and returns the number of passing scores. In `count_passes(marks)`, `marks` supplies `[4, 6, 9]` to `scores`, so the procedure counts 6 and 9 and returns 2.

## Lists

A list groups values in order. Follow a value from storage to use. Say what one element represents and what the program does with it. When code uses two names for the same list, connect them through the actual call or assignment.

**Useful phrases** · stores · each element represents · compares each value with

**Sentence patterns**
- [List] stores [data]. Each element represents [meaning].
- [Procedure] compares [value] with [target] to [purpose].

**Your code**

`seat_blocks` stores the seating limits for the rows. Each element represents the largest group that can sit together in one row. `find_row` compares each row’s limit with `group_size` to find the first row that fits the group.

## Abstraction

Abstraction lets us use data or code without repeating the details. Teach one benefit at a time. Choose the requested kind, or choose the clearest example and offer the other kind on request. Explain the work saved with a specific alternative. Do not assume a speed improvement or multiple call sites.

### Data abstraction

**Useful phrases** · groups related values · one loop can · without the list

**Sentence patterns**
- [List] groups [data] so one loop can [task].
- Without the list, I could [alternative], but [extra work].

**Your code**

`results` groups three race times so one loop can check each time against the limit. Without the list, I could store the times in three variables, but I would need a separate check for each variable.

### Procedural abstraction

**Useful phrases** · reuse the same procedure · change one line · in both places

**Sentence patterns**
- I can reuse [procedure] to [task] by [how].
- If [rule changes], I can [one edit] instead of [repeated work].

**Your code**

I can reuse `count_passes` to count passes for two classes by passing in each class’s scores. If the passing score changes, I can edit one comparison in the procedure instead of changing the rule in both places.

## Testing and Errors

A test compares what should happen with what actually happens. Use a real call or mark a new, permitted test as proposed. Confirm the intended rule before claiming a bug. If it works, explain why the result is correct. One passing test does not prove every case. A possible edit is hypothetical.

**Useful phrases** · should return · actually returns · skips a value equal to

**Sentence patterns**
- [Call] should return [expected] because [rule].
- It actually returns [actual] because [cause].

**Your code**

`qualifiers([14, 12, 10], 12)` should return 2 because both 12 and 10 meet the limit of 12 seconds. It actually returns 1 because `times[i] < limit` skips a time equal to the limit.
