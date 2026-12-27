# AP CSP FRQ Mastery

**AP CSP FRQ Mastery** is an AI skill for practising **free-response questions (FRQs)** in AP Computer Science Principles (AP CSP). An **AI skill** is a set of ready-made instructions that tells your AI how to perform a specific task. Think of it as a carefully written prompt that you can reuse without having to write it yourself every time.

## What’s a PPR, and why do I need one?

The **Personalized Project Reference (PPR)** is **Component C** of the AP CSP Create performance task. College Board requires you to create it independently and submit it as final in the AP Digital Portfolio by the deadline.

**During the written-response section of the exam, the only code from your project you can see is the code in your final PPR.** You won’t have access to your full program.

The PPR has **two sections, Procedure and List**. Each has two program code segments, labelled **i** and **ii**. A procedure in Python is a function.

| Section | (i) | (ii) |
| --- | --- | --- |
| **Procedure** | Your student-developed procedure | Where your program calls that procedure |
| **List** | How you store data in a list or other collection | How you use data from that same collection for the program’s purpose |

That’s why you should practise answering FRQs with only those four code segments in front of you. Try putting your full program aside once you’ve checked your practice PPR.

[College Board’s submission and exam-day instructions](https://apstudents.collegeboard.org/digital-portfolios/submit-ap-csp-work)

## How do I get started?

1. **Upload your full Python practice program.** You don’t need to send a question yet.
2. **Check your practice PPR.** AP CSP FRQ Mastery builds it for you. Make sure it picked the function and list you want to practise with.
3. **Ask one FRQ at a time in the same chat.** You’ll get three complete answers by default. Choose one, revise it if you like, and memorize it for practice.

[Start your first session](#1-start-a-chat)

## Where am I?

**GitHub** is a website where people store and share projects. It also keeps track of what changes over time.

**Repo** is short for **repository**. Think of it as a folder for one project, with a history of changes. You’re in `AP-AI-Skills`, the public repo where you can find **AP CSP FRQ Mastery**. This page is the **README**, the guide that explains how to use them.

## How does AP CSP FRQ Mastery help me?

AP CSP FRQ Mastery reads your code, answers each part of your question and shows why each answer works. You don’t need to write your own clear, detailed prompts. (I know, writing a good prompt can feel like a whole extra assignment. 😉)

You don’t need to write your own answer, either. (I’ve seen the emotional damage this causes in class. 😱) Just choose the answer that fits the question and makes the most sense to you. You can memorize it as written or revise it first if you like.

FRQs are open-ended. You can often use different examples or explain the same idea in different ways. Even when the code gives a specific result, you can choose how to explain it.

## 1. Start a chat

Open the AI app your teacher recommends. Copy the message below into a new chat and press **Send**.

```text
Install AP CSP FRQ Mastery (ap-csp-frq-mastery) from https://github.com/Legitao/AP-AI-Skills and start a practice session.
```

**Can't install it?** [Open the instructions](https://raw.githubusercontent.com/Legitao/AP-AI-Skills/main/AP-CSP-FRQ-Mastery.txt). Copy all the text, paste it into a new chat and send it. Continue in that chat. You can skip the installation.

## 2. Upload your full Python practice program

Attach your `.py` file in the same chat and press **Send**. If your app doesn’t accept files, paste the full code with the spaces at the start of each line. To try it now, send just this example.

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

## 3. Check your working PPR

Check that your practice PPR shows these four things.

| Part | What to look for in Python |
| --- | --- |
| **Procedure (i)** | A function you developed. Its name appears in the `def` line. At least one parameter changes what the function does. Its algorithm uses **sequencing** (steps in order), **selection** (a decision) and **iteration** (repetition). |
| **Procedure (ii)** | Code that calls that same function, such as `count_passes(marks)`. |
| **List (i)** | Code that stores data in a list or another collection. Creating an empty list alone doesn’t show data being stored. |
| **List (ii)** | Code that uses data from the same collection to help the program do its job. It might read several items or calculate something from them. |

A procedure needs a return type if the language requires one. Python doesn’t require you to write one. A built-in function like `print` doesn’t count as a procedure you developed.

Your list must help **manage complexity**. In this example, one loop can count passes for three students or thirty. Without the list, you might need a separate variable and check for each score.

**What goes in the official PPR?** Use clear screenshots of your code. College Board recommends text of at least 10 points. Each image box can hold up to three screenshots for a long segment. Leave out comments and course content everywhere in the PPR.

In chat, AP CSP FRQ Mastery shows the four code segments as text in the same order. If your full program is missing a required part, you’ll see a warning like this instead.

> **⚠️ Your program does not meet the PPR requirements yet.**
>
> **Procedure (ii)** — You defined `count_passes`, but your program never calls it. Add a call to `count_passes` and send the updated program.

Your program can run correctly and still be missing something the PPR requires. If you sent only part of your program, AP CSP FRQ Mastery may ask for more code before deciding.

<details>
<summary>See the full working PPR for the example above</summary>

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

Inside the function, `scores` refers to `marks`. It’s still the same list. The loop also appears in two parts of the PPR because it belongs to the function and uses the list.

Check the suggested lines. If you want a different function, say “Use `count_passes` instead.” AP CSP FRQ Mastery keeps using your selected code in this chat until you change it.

## 4. Ask your first FRQ

For the example above, send this question in the same chat.

```text
A passing score is 6 or higher. Describe one change that would make the function count incorrectly. Explain how it would change the result of the call shown.
```

## 5. Choose an answer to memorize

Here are three possible answers. **Each one answers the whole question.**

**Option A**

> I would change `score >= 6` to `score > 6`. This skips the passing score of 6, so only 9 counts. The function returns 1 instead of 2.

**Option B**

> I would change `count += 1` to `count += 2`. Each passing score adds 2 to the count. The scores 6 and 9 now give a total of 4 instead of 2.

**Option C**

> I would change the starting value from `count = 0` to `count = 1`. The function counts one extra pass before it checks any scores, so it returns 3 instead of 2.

Choose the answer that’s easiest for you to remember. You can memorize it exactly as written. If you prefer shorter sentences, you can ask AP CSP FRQ Mastery to simplify it first.

```text
Make Option B shorter. Keep the code change, the reason and the result.
```

Keep the question and code with your answer when you study. If the code or question changes, check whether your answer still fits.

### Want more or fewer answers?

You can ask for any whole number of answers starting at 1. Just say how many you want in the chat.

| What you want | What to type |
| --- | --- |
| One answer this time | Give me just 1 answer for this question. |
| Five answers every time | Give me 5 answers for each question in this chat. |
| Two more choices for the same question | Give me 2 more answers. |
| Back to three | Reset the answer count. |

A new chat starts with three answers. If you ask for a long list, type `Continue` to get the next batch.

## Practice and assessment

Create your official PPR independently. Check the official directions before submitting.

[Student Handouts, Component C (PDF pages 6–8)](https://apcentral.collegeboard.org/media/pdf/ap-csp-student-task-directions.pdf#page=6) · [Personalized Project Reference Tip Sheet](https://apcentral.collegeboard.org/media/pdf/ap-csp-personalized-project-reference-tip-sheet.pdf) · [AP Digital Portfolio submission instructions](https://apstudents.collegeboard.org/digital-portfolios/submit-ap-csp-work)

[Try more practice questions](examples.md) · [Download the ZIP if your app asks for a skill file](https://raw.githubusercontent.com/Legitao/AP-AI-Skills/main/ap-csp-frq-mastery.zip)

**Practice only.** Remove names and personal details. Keep live exams, private test questions and graded Create projects out of the chat. AP CSP FRQ Mastery can make mistakes. Check each answer against your code.
