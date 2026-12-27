# AP CSP FRQ Mastery

**AP CSP FRQ Mastery** is an AI skill for practising **free-response questions (FRQs)** in AP Computer Science Principles (AP CSP). An **AI skill** is a set of ready-made instructions that tells your AI how to perform a specific task. Think of it as a carefully written prompt that you can reuse without having to write it yourself every time.

## What’s a PPR, and why do I need one?

College Board requires you to submit a **Personalized Project Reference (PPR)** as part of the AP CSP Create performance task.

**During the written-response section of the exam, the only code from your project you can see is the code in your final PPR.** You won’t have access to your full program.

Your PPR must include **four code excerpts in two sections**.

| Section | (i) | (ii) |
| --- | --- | --- |
| **Procedure** | The function you wrote | Where you call that same function |
| **List** | Where you store data in a list | Where you use that same list to help your program do its job |

That’s why you should practise answering FRQs with only those four excerpts in front of you. Try putting your full program aside once you’ve checked your practice PPR.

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

Your PPR has **two sections, Procedure and List**. Each section shows two pieces of code.

| Part | What to look for |
| --- | --- |
| **Procedure (i) — Definition** | A function you wrote. An input affects what it does. It runs steps in order, makes a decision and repeats steps. |
| **Procedure (ii) — Call** | A line that runs that same function. |
| **List (i) — Storage** | Where your program puts data into a list. |
| **List (ii) — Use** | Where your program uses that same list to do something useful. |

For practice, AP CSP FRQ Mastery adds **Status**, **Source** and **Why** around each **Code** excerpt. These notes help you check your choices. Leave them out of your official PPR, which must contain only code screenshots without comments.

- **Found** means the matching code is shown below.
- **Missing** means the code wasn’t there.
- **Unclear** means more information is needed to confirm the match.
- **Locator** gives you the line numbers to check when the code contains comments.

<details>
<summary>See the full working PPR for the example above</summary>

## Working practice PPR

### Procedure (i) — Definition

**Status** Found

**Source** pasted code, lines 1–6

**Code**

```python
def count_passes(scores):
    count = 0
    for score in scores:
        if score >= 6:
            count += 1
    return count
```

**Why** The function checks each score in order and counts it if it is at least 6.

### Procedure (ii) — Call

**Status** Found

**Source** pasted code, line 9

**Code**

```python
print(count_passes(marks))
```

**Why** This line calls `count_passes` and passes `marks` to the parameter `scores`.

### List (i) — Storage

**Status** Found

**Source** pasted code, line 8

**Code**

```python
marks = [4, 6, 9]
```

**Why** This line stores three scores in the list `marks`.

### List (ii) — Use

**Status** Found

**Source** pasted code, lines 3–5

**Code**

```python
    for score in scores:
        if score >= 6:
            count += 1
```

**Why** The loop reads the same list through `scores` and counts passing marks without a separate test for each student.

</details>

Notice how `marks` becomes `scores` inside the function. It’s still the same list. The loop also appears in two parts of the PPR because it belongs to the function and uses the list.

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

You must create your official PPR independently. [College Board student directions, pages 6–7](https://apcentral.collegeboard.org/media/pdf/ap-csp-student-task-directions.pdf#page=6)

[Try more practice questions](examples.md) · [Download the ZIP if your app asks for a skill file](https://raw.githubusercontent.com/Legitao/AP-AI-Skills/main/ap-csp-frq-mastery.zip)

**Practice only.** Remove names and personal details. Keep live exams, private test questions and graded Create projects out of the chat. AP CSP FRQ Mastery can make mistakes. Check each answer against your code.
