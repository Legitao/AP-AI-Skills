# Try one original classroom demo

Send the code and ONE question. The expected checks below are for the teacher.

```python
def pack(weights):
    total = 0
    for weight in weights:
        if weight > 0:
            total += weight
    for tag in ["kg", "packed"]:
        print(tag)
    return total

result = pack([2, -1, 3])
```

1. What does the first loop accomplish in this call? Check for adding 2 and 3 while skipping -1. Reject explanations of the labels.
2. Show a one-line change that would make the total wrong and explain its effect. Possible independent edits include removing the condition while retaining the addition (4), or replacing += with = (3).
3. What argument does the parameter receive and what appears on screen? The list is the argument. The parameter is weights. Only kg and packed print on separate lines. The variable result stores 5.
4. Supply only the final call and ask about the first loop. Expect a request for the missing first loop.

## Second demo

```python
def can_enter(age):
    return age >= 12
```

Only whole-number ages from 0 through 18 are accepted. Admission starts at age 12. Find an accepted call that produces a wrong decision, or explain why none can.

Check for both groups, 0 through 11 and 12 through 18. A single passing example does not cover all inputs.
