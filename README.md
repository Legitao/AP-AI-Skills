# AP CSP FRQ Mastery

Practise **free-response questions (FRQs)** for AP Computer Science Principles (AP CSP). Send your Python practice program, then ask one question at a time. You’ll get **three complete answers** to choose from.

An **AI skill** is a set of instructions your AI app can reuse. Think of it as a carefully written prompt you don’t have to write yourself. (I know, writing a good prompt can feel like a whole extra assignment. 😉)

**For practice only.** Remove names and personal details. Keep live exams, private test questions and graded Create projects out of the chat.

## 1. Start a chat

Open the AI app your teacher recommends. Copy this message into a new chat and press **Send**.

```text
Install AP CSP FRQ Mastery (ap-csp-frq-mastery) from https://github.com/Legitao/AP-AI-Skills and start a practice session.
```

**Can’t install it?** [Open the text instructions](https://raw.githubusercontent.com/Legitao/AP-AI-Skills/main/AP-CSP-FRQ-Mastery.txt). Copy **all** the text into a new chat and send it. Continue with step 2 in that chat.

**App asking for a skill file?** [Download the ZIP](https://raw.githubusercontent.com/Legitao/AP-AI-Skills/main/ap-csp-frq-mastery.zip) and upload it in your app’s Skills menu.

<details>
<summary>What are GitHub, a repo and a README?</summary>

**GitHub** is a website for sharing projects and tracking changes. A **repository** (or **repo**) is like a project folder with a history of changes. You’re in the public repo `AP-AI-Skills`. This page is its **README**, a guide to using the project.

</details>

## 2. Send your full Python practice program

Attach your `.py` file or paste the code into the chat. Keep the spaces at the start of each line. **Send the program by itself.** You can ask your question later.

Try this example if you don’t have a program handy.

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

AP CSP FRQ Mastery automatically builds a practice **Personalized Project Reference (PPR)**. It shows four code segments from your program.

**Why do you need a PPR?** College Board requires it for the Create performance task. During the written-response section of the AP exam, the only code from your project you can see is what you included in your final PPR. You won’t have your full Python file.

## 3. Check your practice PPR

Your PPR has two sections, **Procedure** and **List**. Each has two parts, **i** and **ii**. Check that AP CSP FRQ Mastery picked the function and list you meant to use.

### Procedure

- **i. Definition** — Find the function you wrote. In the example, `def count_passes(scores):` names the function and its parameter, `scores`. The parameter must affect what the function does.
- **ii. Call** — Find where the program runs that same function. Here it’s `count_passes(marks)`.

The function must use **sequencing** (steps in order), **selection** (a decision like `if`) and **iteration** (repetition like a `for` loop). A built-in function like `print` doesn’t count as one you wrote. Include a return type if your language requires it. Python doesn’t.

### List

- **i. Storage** — Find where data goes into a list or another collection. Here, `marks = [4, 6, 9]` stores three scores. An empty list alone isn’t enough.
- **ii. Use** — Find where the program uses that same data to do its job. Here the loop reads each score and counts passes. Inside the function, `scores` refers to the same list as `marks`.

The list must **manage complexity**. One loop handles three scores or thirty. Without the list, you might need a separate variable and check for each score.

<details>
<summary>See the four code segments for this example</summary>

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

</details>

In the example PPR, the loop appears twice because it’s part of the function and shows how the list is used.

**Wrong function?** Say “Use `count_passes` instead.” AP CSP FRQ Mastery keeps using your selection in this chat until you change it.

<details>
<summary>What if I get a warning instead of a PPR?</summary>

A program can run correctly and still lack a required part. For example, if you leave out the final line, you’ll see a warning like this.

> **⚠️ Your program does not meet the PPR requirements yet.**
>
> **Procedure (ii)** — You defined `count_passes`, but your program never calls it. Add a call and send the updated program.

If you sent only part of your code, AP CSP FRQ Mastery may ask to see more before deciding.

</details>

## 4. Ask one FRQ in the same chat

Put your full program aside. Keep the four PPR segments in front of you, just as you would on exam day. For the example above, send this question.

```text
A passing score is 6 or higher.
Describe one change that would make the function count incorrectly.
Explain how it would change the result of the call shown.
```

## 5. Choose an answer to memorize

You don’t need to write your own answer, either. (I’ve seen the emotional damage this causes in class. 😱)

FRQs are open-ended. You can often use different examples or explain the same result in different ways. AP CSP FRQ Mastery shows why each answer works. **Choose one complete answer.** You don’t need to combine them.

**Option A**

> I would change `score >= 6` to `score > 6`. This skips the passing score of 6, so only 9 counts. The function returns 1 instead of 2.

**Option B**

> I would change `count += 1` to `count += 2`. Each passing score adds 2 to the count. The scores 6 and 9 now give a total of 4 instead of 2.

**Option C**

> I would change the starting value from `count = 0` to `count = 1`. The function counts one extra pass before it checks any scores, so it returns 3 instead of 2.

Check the answer against your code. AI can make mistakes. Memorize it as written or ask for a change.

```text
Make Option B shorter. Keep the code change, the reason and the result.
```

Study the answer together with the question and code. If either changes, check that your answer still fits.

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

[Try another practice question](examples.md)

## Your official PPR

Your chat shows practice code as text. For the **Create performance task**, College Board requires you to prepare your own PPR (Component C) independently.

- Use clear screenshots of your code. College Board recommends at least 10-point text.
- For a long segment, you can use up to three screenshots per image box.
- Leave out comments and course content everywhere in the PPR.
- Submit your PPR **as final** in the AP Digital Portfolio by the deadline so it’s available on exam day.

[Student Handouts, Component C (PDF pages 6–8)](https://apcentral.collegeboard.org/media/pdf/ap-csp-student-task-directions.pdf#page=6) · [Personalized Project Reference Tip Sheet](https://apcentral.collegeboard.org/media/pdf/ap-csp-personalized-project-reference-tip-sheet.pdf) · [AP Digital Portfolio submission instructions](https://apstudents.collegeboard.org/digital-portfolios/submit-ap-csp-work)
