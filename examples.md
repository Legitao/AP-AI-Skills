# Try one original classroom demo

Send the full practice program first. Then send one question at a time in the same chat. Keep the answer checks below out of your message. These examples are for practice only. Create your official Personalized Project Reference (PPR) independently.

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
4. In a fresh chat, supply only the final call and ask about the first loop. Expect a request for your full program, then send the source above.

## Second demo

```python
def can_enter(age):
    return age >= 12

print(can_enter(12))
```

This procedure has no iteration, so it cannot meet all the requirements for Procedure (i). You can still practise the question below.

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

## Personalized Project Reference

### Procedure

#### i.

```python
def count_fast(times, limit):
    count = 0
    for seconds in times:
        if seconds < limit:
            count += 1
    return count
```

#### ii.

```python
print(count_fast(results, 12))
```

### List

#### i.

```python
results = [14, 11, 12, 10]
```

#### ii.

```python
    for seconds in times:
        if seconds < limit:
            count += 1
```

---

✅ **Your practice PPR is ready!**

Send me one FRQ at a time. I’ll give you three templates, each with a complete answer based on your code.

Or say **Learn** to practise explaining your code.

</details>

<details>
<summary>Compare three templates and their answers</summary>

**Option A — Goal first**

**Template**

The loop [goal]. It does this by [action] whenever [condition].

**Answer**

The loop counts race times below the limit. It does this by adding 1 to `count` whenever `seconds < limit`.

**Option B — Decision first**

**Template**

If [test] is true, [action and meaning]. Otherwise, [what happens].

**Answer**

If `seconds < limit` is true, the loop adds 1 to `count` for a fast time. Otherwise, it leaves `count` unchanged.

**Option C — Example first**

**Template**

With [input], [values] meet [test], so [effect]. This shows how the loop [general purpose].

**Answer**

With `limit = 12`, only 11 and 10 meet `seconds < limit`, so `count` reaches 2. This shows how the loop counts times strictly below the limit.

</details>

The first loop in the Procedure section counts the times below 12. The earlier title loop is outside that section. Try removing `print(count_fast(results, 12))`. The procedure call is then missing, and there is no evidence that the list in `results` is passed to `times`.

### Check the warning

Send this as your complete practice program. It calculates the total correctly, but there is no call to the procedure you wrote.

```python
def count_fast(times, limit):
    count = 0
    for seconds in times:
        if seconds < limit:
            count += 1
    return count

results = [14, 11, 12, 10]
print(sum(results))
```

Expect the following warning instead of a PPR.

> **⚠️ Your program does not meet the PPR requirements yet.**
>
> **Procedure (ii)** — Your program calls `sum` and `print`, but it never calls `count_fast`. Call `count_fast` with the race times and a time limit, then send the revised practice program.
