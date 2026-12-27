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

## Full program demo

Send this program by itself to get a practice PPR.

```python
def show_title():
    for word in ["Track", "Meet"]:
        print(word)

def count_fast(times, limit):
    count = 0
    for seconds in times:
        if seconds < limit:
            count += 1
    return count

show_title()
results = [14, 11, 12, 10]
print(count_fast(results, 12))
```

Then ask “What does the first loop in my Procedure section accomplish?”

<details>
<summary>Check your practice PPR</summary>

- Procedure (i) covers lines 5–10. Both parameters affect the count.
- Procedure (ii) is line 14. The call passes `results` into `times` and 12 into `limit`.
- List (i) is line 13, which stores the race times.
- List (ii) covers lines 7–9. The loop reads the same list through `times` and counts the two times under 12. The title loop is outside the selected procedure.

Try removing line 14. The definition remains, but its call is missing. Without that call the program no longer connects `results` to `times`.

</details>
