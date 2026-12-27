# AP CSP FRQ Mastery

**What’s GitHub?** A website where people share projects and keep track of changes.

**What’s a repo?** It’s short for *repository*. A repo holds a project’s files and the history of changes to them. You’re in one right now.

**What’s a README?** A file that explains how to use the project. You found it. First task complete. ✅

## What’s an AI skill?

It’s a set of instructions your AI app can reuse. Someone already wrote the complicated prompt for you. (One less homework assignment. 😉)

**AP CSP FRQ Mastery** helps you practise **free-response questions (FRQs)** for AP Computer Science Principles. You’ll learn to explain your Python code in English and get sample answers you can choose from.

Ever looked at a loop and thought, *“I know what it does. How do I say it in English?”* Choose **Learn to explain my code** when you see the menu.

## 1. Say hi 👋

**Already installed?** Select **AP CSP FRQ Mastery** in your AI app, type **Hi** and press **Send**. If you already see the menu, just pick an option.

**First time?** Open the AI app your teacher recommends. Copy this message into a new chat and press **Send**.

```text
Install AP CSP FRQ Mastery (ap-csp-frq-mastery) from https://github.com/Legitao/AP-AI-Skills and start a practice session.
```

Look for this menu.

> 👋 **Hi! What would you like to do?**
>
> **1. Learn to explain my code** — Learn useful English phrases, one topic at a time.
>
> **2. Practise an FRQ** — Get three sample answers based on your code.
>
> Reply **1** or **2**, or send your Python practice program.

Forgot what to type? Send **Menu**. If your app just says “Hi” back, or you can’t find a skill selector, send **Start AP CSP FRQ Mastery**.

<details>
<summary>My app won’t install it. Can I still practise?</summary>

Yes. Start a new chat and try either option.

- **Text file** — [Open the instructions](https://raw.githubusercontent.com/Legitao/AP-AI-Skills/main/AP-CSP-FRQ-Mastery.txt). Attach the saved file or paste all the text. Then send “Follow these instructions and start a practice session.” You can use this option in the current chat without a Skills menu.
- **ZIP file** — If your app supports custom skills, [download the ZIP](https://raw.githubusercontent.com/Legitao/AP-AI-Skills/main/ap-csp-frq-mastery.zip) and upload it through the app’s Skills menu. In [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude), enable code execution and file creation first.

</details>

<details>
<summary>I installed it before. Where are the lessons?</summary>

The menu and lessons arrived in version **1.2.0**. Try these messages in your skill chat.

| Send | What it does |
| --- | --- |
| `Skill version` | Shows the version you’re using. |
| `Update skill` | Checks GitHub for a newer version and tells you the result. |

**Chat only** means the update lasts for this conversation. **Installed** means your app confirmed it saved the update for future chats.

Starting with version 1.0.0, the skill tries to check GitHub once when you first use it in a new chat. The check only requests public files. It never sends your Python code or FRQ to GitHub. If the check fails, you can keep practising with your current copy.

If your copy has no version number, send this once in a new chat.

```text
Replace my old AP CSP FRQ Mastery skill with the latest version from https://github.com/Legitao/AP-AI-Skills and tell me which version is active. If you can only use it in this chat, say so.
```

Still stuck? Try the text file or ZIP above.

</details>

## 2. Send your Python program 🐍

Attach your full `.py` file or paste the code into the chat. Keep the spaces at the start of each line. Python has strong feelings about those.

**Practice only.** Remove names and personal details. Leave out live exams, private test questions and your graded Create project.

**Want to try it now?** Copy this program. A score of 6 or higher passes. Take a guess at what it prints.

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

The skill looks for four pieces of code to build your practice **Personalized Project Reference (PPR)**. If you chose **1**, your first lesson follows the completed PPR. If you chose **2**, send one FRQ when asked.

## 3. What’s a PPR, and why do I need one?

College Board requires a PPR for the Create performance task. During the written responses on exam day, **the only code from your project you can see is what you put in your PPR**. You won’t have your full Python file.

Your practice PPR has two sections, **Procedure** and **List**. Each has two parts. Here’s how to check all four in our example.

| Part | What to look for | In our program |
| --- | --- | --- |
| **Procedure (i)** | The function you wrote | `def count_passes(scores):` and its body |
| **Procedure (ii)** | Where your program calls it | `count_passes(marks)` inside `print` |
| **List (i)** | Where you store the data | `marks = [4, 6, 9]` |
| **List (ii)** | How you use that same data | The loop checks each score and counts passes. |

**Wait, why are there two names for one list?** The call passes `marks` into the function. Inside the function, `scores` refers to that same list.

> **For the real Create task**, make your own PPR independently and submit it as final by the deadline. Keep comments and course content out of the entire PPR. Under [College Board’s rules](https://apcentral.collegeboard.org/media/pdf/ap-csp-student-task-directions.pdf#page=8), including either means a **zero on the Create task, including the written responses**.

<details>
<summary>How do I know if my function and list qualify?</summary>

**Procedure (i)** needs a function you wrote. Python’s built-in `print` doesn’t count. Name the function and use at least one **parameter** that affects what it does. Here, `scores` determines which scores the function checks. Some languages require a return type. Python doesn’t.

Look for all three inside the function.

- **Sequencing** — Set `count` to 0 before checking scores.
- **Selection** — Use `if score >= 6` to decide whether to count a score.
- **Iteration** — Repeat the check for each score with `for score in scores`.

Selection and iteration must affect what the program does. A loop that can only ever run once isn’t enough. **Procedure (ii)** must call that same function.

**List (i)** shows data going into a list or another collection. An empty list on its own isn’t enough, and neither is a list that can only ever hold one item. **List (ii)** shows how that same data helps the program do its job.

The list must **manage complexity**. Our loop handles three scores or thirty. Without the list, you might need a separate variable and check for every score.

For practice, the skill leaves out comments and docstrings and tells you if it found any. For the official PPR, check your own screen captures against the [four requirements](https://apcentral.collegeboard.org/media/pdf/ap-csp-student-task-directions.pdf#page=6). Keep required credits in your separate program code submission.

</details>

<details>
<summary>Show me the practice PPR for this program</summary>

If you send the example program by itself, look for this reply.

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

Seeing the loop twice? That’s fine. It’s part of the function in Procedure (i) and shows how the list is used in List (ii).

</details>

<details>
<summary>My program runs. Why did I get a warning?</summary>

Try leaving out the last line. Python still knows what `count_passes` means, but nothing calls it. You might see this.

> **⚠️ Your program does not meet the PPR requirements yet.**
>
> **Procedure (ii)** — You defined `count_passes`, but your program never calls it. Add a call and send the updated program.

Put `print(count_passes(marks))` back and send the program again.

If you shared only part of your code, the skill may ask for the missing lines. If it has enough code for your FRQ, it can still answer that question after the warning.

</details>

**Did the AI pick a different function or list?** Tell it which one to use. Try “Use `count_passes` instead.” It will remember your choice in this chat.

## 4. Learn the words or try an FRQ

### Want help explaining your code?

Send **Learn** or jump straight to a topic with **Teach me about loops**. You’ll get a few useful phrases, two sentence patterns and one example from your code. Type **Next** when you’re ready to move on.

<details>
<summary>What can I learn? Show me a sample lesson.</summary>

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

### Ready to try a question?

Keep your practice PPR open and put the full program aside, just like on exam day. Send one complete practice question in the same chat. For our example, try this one.

```text
A passing score is 6 or higher.
Describe one change that would make the function count incorrectly.
Explain how it would change the result of the call shown.
```

## 5. Pick the answer that clicks 💡

**Did you guess `2`?** Both 6 and 9 pass. The 6 is about to cause trouble.

The skill gives you three complete sample answers by default. You don’t have to write a draft first. (I’ve seen the emotional damage this causes in class. 😱)

The **Template** is the sentence pattern you can memorize. The **Answer** fills in the brackets with details from your code. Here’s one way to answer the question.

### Option A — Change the test

**Template**

I would replace [old test] with [new test]. This excludes [value], so [effect]. The function returns [new result] instead of [correct result].

**Answer**

I would replace `score >= 6` with `score > 6`. This excludes 6, so only 9 counts. The function returns 1 instead of 2.

One missing `=`, one missing pass.

<details>
<summary>Can I break the program two other ways? Show me B and C.</summary>

Start with the original code each time. Each option changes just one line.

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

</details>

Pick the pattern that feels easiest to remember. Check the answer against your PPR. The AI can make mistakes, too. If the question changes, check which parts of the pattern still fit.

Want a shorter version? Try this.

```text
Make Option A shorter. Keep the code change, the reason and the result.
```

<details>
<summary>Can I get fewer answers? More answers? Just the answers?</summary>

Each new chat starts with three options per FRQ. You can ask for any whole number starting at 1.

| What you want | What to type |
| --- | --- |
| One answer this time | Give me just 1 answer for this question. |
| Five each time | Give me 5 answers for each question in this chat. |
| Two extra choices | Give me 2 more answers. |
| Back to three | Reset the answer count. |
| Skip the templates | Show answers only. |
| A fresh idea | Try a different approach. |

For a long list, type **Continue** to get the next batch.

</details>

## Can I say that in fewer words?

Yes. Even a loop deserves a short sentence.

| Avoid | Prefer |
| --- | --- |
| The body of the loop works on one item at a time. | The loop processes one item at a time. |

The [Phrase Bank](references/phrase-bank.md) covers all four FRQ categories. The skill uses it automatically. You can also say “Make Option A easier to remember. Keep the Python expressions and the reason.”

## Want another round?

[Try another practice question](examples.md) or pick a topic from a past paper.

<details>
<summary>Browse practice examples by year and question</summary>

Each set has a Python demo and at least three sample answers per question. Some questions allow two kinds of answer depending on the code. When you see **Option D**, it uses a different program to show the other possibility.

These questions are based on [College Board’s released papers](https://apcentral.collegeboard.org/courses/ap-computer-science-principles/exam/past-exam-questions). The demos, templates and answers are original practice examples.

| Release | 1 | 2(a) | 2(b) | 2(c) |
| --- | --- | --- | --- | --- |
| [2024 Set 1](references/2024-set-1.md) | A valid input | What the first loop does | Two calls that take different paths | Validate every list element |
| [2024 Set 2](references/2024-set-2.md) | Users and their needs | When the first condition is false | Different argument, same outcome | Parameters and complexity |
| [2025 Set 1](references/2025-set-1.md) | Output and functionality | Make the first condition true | Introduce an error in the procedure | Append several elements |
| [2025 Set 2](references/2025-set-2.md) | Unexpected or invalid input | Make the first condition false | Introduce an error in List (ii) | Maintaining a procedure |
| [2026](references/2026.md) | Documentation for another programmer | Why the first loop stops | An accepted call that exposes a fault | Manage complexity without the list |

</details>
