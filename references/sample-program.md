# Built-in sample program

Use only when the learner explicitly asks to use the sample program. Never use it to fill in missing code. A score of 6 or higher passes.

```python
def count_passes(scores):
    count = 0
    for score in scores:
        if score >= 6:
            count += 1
    return count

marks = [4, 6, 9]
print(count_passes(marks))
```
