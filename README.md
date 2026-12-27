# AP CSP FRQ Mastery

**GitHub** is a website where people share projects. A **repo** (short for *repository*) is a folder for a project’s files. You’re reading the **README**, the guide to this project.

## What does AP CSP FRQ Mastery do?

**AP CSP FRQ Mastery** is an AI skill for AP Computer Science Principles (AP CSP). It helps you practise **free-response questions (FRQs)**, where you explain your code in writing.

An **AI skill** is a set of ready-made instructions your AI app can reuse. You can learn how to explain your Python program in English or get sample answers to an FRQ. You don’t need to write a complicated prompt. (I know, writing a good prompt can feel like a whole extra assignment. 😉)

## 1. Start a chat

**Already installed?** Select **AP CSP FRQ Mastery** in your AI app, type **Hi** and press **Send**. If the menu is already open, just choose an option.

**First time?** Copy this message into your teacher’s recommended AI app and press **Send**.

```text
Install AP CSP FRQ Mastery (ap-csp-frq-mastery) from https://github.com/Legitao/AP-AI-Skills and start a practice session.
```

You’ll see two choices.

> 👋 **Hi! What would you like to do?**
>
> **1. Learn to explain my code** — Learn useful English phrases, one topic at a time.
>
> **2. Practise an FRQ** — Get three sample answers based on your code.
>
> Reply **1** or **2**, or send your Python practice program.

Type **Menu** to see the choices again. If there’s no skill selector or you get a regular hello, send **Start AP CSP FRQ Mastery**.

<details>
<summary>Didn’t work? Try the text file or ZIP</summary>

Start a new chat and try one of these.

- **Use the text file.** [Open the text instructions](https://raw.githubusercontent.com/Legitao/AP-AI-Skills/main/AP-CSP-FRQ-Mastery.txt). Save the page and attach the file, or copy and paste all the text. Then send “Follow these instructions and start a practice session.”
- **Use the ZIP.** [Download the ZIP](https://raw.githubusercontent.com/Legitao/AP-AI-Skills/main/ap-csp-frq-mastery.zip) and upload it in your app’s Skills menu. In Claude, turn on code execution first. Some apps and plans don’t have a Skills menu.

</details>

<details>
<summary>Already installed? Check for updates</summary>

If the two choices are missing, send **Update skill**. The menu and lessons are available from version 1.2.0.

If you installed an older copy without a version number, send this **once** in a new chat.

```text
Replace my old AP CSP FRQ Mastery skill with the latest version from https://github.com/Legitao/AP-AI-Skills and tell me which version is active. If you can only use it in this chat, say so.
```

If that fails, use the latest text file in a new chat or import the new ZIP above.

Starting with version 1.0.0, AP CSP FRQ Mastery tries to check GitHub once when you first use it in a new chat. This check only requests public files. It never needs your Python program or your question. You can still practise offline.

| Send this message | What it does |
| --- | --- |
| `Skill version` | Shows the version this chat is using. |
| `Update skill` | Checks GitHub again and tells you what changed. |

**Chat only** means the newer version works in this conversation. **Installed** means your app confirmed it saved the update for future chats. If the check fails, you can keep using your current copy.

</details>

## 2. Send your full Python practice program

**Practice only.** Remove names and personal details. Don’t share live exams, private test questions or graded Create projects.

Attach your `.py` file or paste your code. Keep the spaces at the start of each line. AP CSP FRQ Mastery picks four code segments for your practice **Personalized Project Reference (PPR)**.

To follow along, send this example. It counts scores of 6 or higher.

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

### Want to learn how to explain your code?

If you chose **1**, your first lesson follows your PPR. You can also type **Learn** or ask **Teach me about loops**. Each lesson gives you useful phrases, two sentence patterns and one example from your code.

Type **Next** when you’re ready for another topic. You can send an FRQ at any time.

<details>
<summary>See the six topics and a sample lesson</summary>

| Ask about | You’ll learn to explain |
| --- | --- |
| Iteration | What a loop does and when it stops |
| Selection | What happens when a condition is true or false |
| Procedures | How a function uses its inputs |
| Lists | What a list stores and how your code uses it |
| Abstraction | How lists and functions save you work |
| Testing and Errors | How to check a result and explain a mistake |

**Iteration**

**Useful phrases** · processes one item at a time · adds one to the count · stops when

**Sentence patterns**

- The loop processes one [item] at a time. It [action] whenever [condition].
- It stops when [stopping rule].

**Your code**

The loop processes one score at a time. It adds one to the count whenever `score >= 6`. It stops when there are no more scores to check.

Say **Next** for Selection or **Menu** for choices.

</details>

## 3. Check your practice PPR

**Why does the PPR matter?** College Board requires a PPR for the Create performance task. During the written-response section of the exam, **the only code from your project you can see is the code in your final PPR**. You won’t have your full Python file.

**No comments in your PPR.** Remove every `#` note and every `"""description"""` from the code you show. College Board can give you a zero on the written responses if your PPR has comments. AP CSP FRQ Mastery leaves them out of your practice PPR and tells you if it found any.

Your PPR has two sections, **Procedure** and **List**. Check parts **i** and **ii** in each.

### Procedure

**i. Definition** — Find the procedure (Python function) you wrote. In `def count_passes(scores):`, the **parameter** `scores` is an input variable. At least one parameter must affect the result or behaviour of the function.

**ii. Call** — Find where your program runs that function. Here it’s `count_passes(marks)`.

Check that the function uses all three features.

- **Sequencing** — The function sets `count` to zero before checking scores.
- **Selection** — `if score >= 6` decides whether a score counts.
- **Iteration** — `for score in scores` repeats the check for each score.

Selection and iteration must change what the function does. A loop that always runs just once doesn’t count.

A built-in function like `print` doesn’t count as a function you wrote. Some languages require you to specify a return type. Python doesn’t.

### List

**i. Storage** — Find where your program stores data in a list or another collection. Here, `marks = [4, 6, 9]` stores three scores. An empty list alone isn’t enough. A list that only ever holds one item isn’t enough either.

**ii. Use** — Find where your program uses that same data. The loop checks each score and counts passes.

**Why two names?** The call `count_passes(marks)` passes `marks` to the parameter `scores`. Both names refer to the same list.

The list must **manage complexity**. Here, one loop handles three scores or thirty. Without the list, you might need a separate variable and check for each score.

<details>
<summary>See what happens when you send the program by itself</summary>

## Personalized Project Reference

### Procedure

#### i.

```python
def count_passes(scores):
    count = 0
    for score in scores:
        if score >= 6:
            count += 1
    return count
```

#### ii.

```python
print(count_passes(marks))
```

### List

#### i.

```python
marks = [4, 6, 9]
```

#### ii.

```python
    for score in scores:
        if score >= 6:
            count += 1
```

---

✅ **Your practice PPR is ready!**

Send me one FRQ at a time. I’ll give you three templates, each with a complete answer based on your code.

Or say **Learn** to practise explaining your code.

</details>

In the example PPR, the loop appears in both Procedure (i) and List (ii). It’s part of the function and shows how the list is used.

**Wrong function or list?** Say “Use `count_passes` instead.” AP CSP FRQ Mastery remembers your choice in this chat until you change it.

<details>
<summary>Why did I get a warning instead of a PPR?</summary>

A program can run correctly and still be missing a required part. If you leave out the last line of the example, you’ll see a warning like this.

> **⚠️ Your program does not meet the PPR requirements yet.**
>
> **Procedure (ii)** — You defined `count_passes`, but your program never calls it. Add a call and send the updated program.

If you sent a question too, you’ll still get answers when the code it asks about is there.

If you sent only part of your code, AP CSP FRQ Mastery may ask for more before deciding.

</details>

## 4. Ask one FRQ in the same chat

Put your full program aside and keep your practice PPR open. Send one complete question from your teacher. If you’re using the example, copy this question.

```text
A passing score is 6 or higher.
Describe one change that would make the function count incorrectly.
Explain how it would change the result of the call shown.
```

## 5. Choose a template to memorize

You don’t need to write your own answer, either. (I’ve seen the emotional damage this causes in class. 😱)

The **Template** gives you a sentence pattern. The **Answer** shows how to use it. AP CSP FRQ Mastery fills in the parts in brackets for you.

The three options depend on your question and your code. You can also say “Try a different approach” or “Show answers only.”

In this example, only 6 and 9 pass, so the original result is 2. Each option changes just one line.

**Option A — Change first**

**Template**

I would replace [old test] with [new test]. This excludes [value], so [effect]. The function returns [new result] instead of [correct result].

**Answer**

I would replace `score >= 6` with `score > 6`. This excludes 6, so only 9 counts. The function returns 1 instead of 2.

**Option B — Result first**

**Template**

The function would return [wrong result] instead of [correct result] if I changed [old update] to [new update]. Each [item] would [effect], so [calculation].

**Answer**

The function would return 4 instead of 2 if I changed `count += 1` to `count += 2`. Each passing score would add 2, so 6 and 9 would add 4 in total.

**Option C — Cause first**

**Template**

The count should start at [correct value] because [reason]. Replacing [old line] with [new line] would [error], giving [wrong result] instead of [correct result].

**Answer**

The count should start at 0 because no scores have been checked yet. Replacing `count = 0` with `count = 1` would add an extra pass, giving 3 instead of 2.

Pick the template that feels easiest to remember. Check the answer against your PPR. You can also ask for a change.

```text
Make Option B shorter. Keep the code change, the reason and the result.
```

If the question or code changes, check which template fits. Use your PPR to find the expressions and values you need.

<details>
<summary>How do I get more or fewer answers?</summary>

Each new chat starts with three answers. Ask for any whole number starting at 1.

| What you want | What to type |
| --- | --- |
| One answer this time | Give me just 1 answer for this question. |
| Five for each question | Give me 5 answers for each question in this chat. |
| Two more choices | Give me 2 more answers. |
| Back to three | Reset the answer count. |

For a long list, type `Continue` to get the next batch.

</details>

## Find simpler words (optional)

The [Phrase Bank](references/phrase-bank.md) shows how to say the same idea more clearly and fix common mistakes. It covers all four FRQ categories. AP CSP FRQ Mastery uses it automatically.

| Avoid | Prefer |
| --- | --- |
| The body of the loop works on one item at a time. | The loop processes one item at a time. |

You can also ask “Make Option A easier to remember. Keep the Python expressions and the reason.”

## Browse the examples (optional)

You can start practising without opening these files. Each link has a Python demo and at least three example answers for each of four questions. Some questions allow two kinds of answer, such as “If it is not possible, explain why.” For those, **Option D** shows the other kind with its own short program. The questions are paraphrased from [College Board’s released papers](https://apcentral.collegeboard.org/courses/ap-computer-science-principles/exam/past-exam-questions). The templates and answers are original practice examples.

| Release | 1 | 2(a) | 2(b) | 2(c) |
| --- | --- | --- | --- | --- |
| [2024 Set 1](references/2024-set-1.md) | A valid input | What the first loop does | Two calls that take different paths | Validate every list element |
| [2024 Set 2](references/2024-set-2.md) | Users and their needs | When the first condition is false | Different argument, same outcome | Parameters and complexity |
| [2025 Set 1](references/2025-set-1.md) | Output and functionality | Make the first condition true | Introduce an error in the procedure | Append several elements |
| [2025 Set 2](references/2025-set-2.md) | Unexpected or invalid input | Make the first condition false | Introduce an error in List (ii) | Maintaining a procedure |
| [2026](references/2026.md) | Documentation for another programmer | Why the first loop stops | An accepted call that exposes a fault | Manage complexity without the list |

[Try another practice question](examples.md)
