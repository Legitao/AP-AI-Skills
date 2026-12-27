# AP CSP FRQ Mastery

FRQ stands for **free-response question**. Send your Python practice code and one AP Computer Science Principles (AP CSP) practice question. You’ll get **three complete answers by default** to choose from. Pick the one you like best, keep it as written or change the wording, then memorize it for practice.

## Where am I?

**GitHub** is a website where people store and share projects. It also keeps track of what changes over time.

**Repo** is short for **repository**. Think of it as a folder for one project, with a history of changes. You’re looking at a public repo called `AP-AI-Skills`. Anyone can read its files. This page is the **README**, the guide that explains how to use them.

## What’s an AI skill?

An **AI skill** is a set of instructions your AI app can reuse. This one tells the AI to read your code, answer every part of the question and show why each answer works. You don’t need to write your own clear, detailed prompts. (I know, writing a good prompt can feel like a whole extra assignment. 😉)

You don’t need to write your own answer, either. (I’ve seen the emotional damage this causes in class. 😱) Just choose the answer that fits the question and makes the most sense to you. You can memorize it as written or revise it first if you like.

FRQs are open-ended. You can often use different examples or explain the same idea in different ways. Even when the code gives a specific result, you can choose how to explain it.

## 1. Start a chat

Open the AI app your teacher recommends. Installing the skill saves the coaching instructions in an app that supports skills. Copy the message below into a new chat and press **Send**.

```text
Install the ap-csp-frq-mastery skill from https://github.com/Legitao/AP-AI-Skills and start a practice session.
```

**Can't install it?** [Open the instructions](https://raw.githubusercontent.com/Legitao/AP-AI-Skills/main/AP-CSP-FRQ-Mastery.txt). Copy all the text, paste it into a new chat and send it. Continue in that chat. You can skip the installation.

## 2. Try your first question

Copy the whole box below into the same chat, including the question. You don't need to run Python.

```text
def count_passes(scores):
    count = 0
    for score in scores:
        if score >= 6:
            count += 1
    return count

count_passes([4, 6, 9])

A passing score is 6 or higher. Describe one change that would make the function count incorrectly. Explain how it would change the result of the call shown.
```

## 3. Choose an answer to memorize

Here are three possible answers. **Each one answers the whole question.**

**Option A**

> I would change `score >= 6` to `score > 6`. This skips the passing score of 6, so only 9 counts. The function returns 1 instead of 2.

**Option B**

> I would change `count += 1` to `count += 2`. Each passing score adds 2 to the count. The scores 6 and 9 now give a total of 4 instead of 2.

**Option C**

> I would change the starting value from `count = 0` to `count = 1`. The function counts one extra pass before it checks any scores, so it returns 3 instead of 2.

Choose the answer that’s easiest for you to remember. You can memorize it exactly as written. If you prefer shorter sentences, you can ask the AI to simplify it first.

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

## 4. Use your own practice code

Paste or attach your **full Python practice program**. You can send it on its own or include one complete practice question. Keep the indentation so the AI can see which lines belong together.

The AI will suggest a **practice Personalized Project Reference (PPR)**. Think of it as four bookmarks in your code.

| Bookmark | What it shows |
| --- | --- |
| Procedure (i) | The function you defined and how it works |
| Procedure (ii) | Where your program calls that function |
| List (i) | Where your program stores data in a list |
| List (ii) | Where it uses that same list to do something useful |

Check the suggested lines. If you want a different function, just say “Use `count_passes` instead.” Ask your next question in the same chat. If part of the code is missing, the AI will flag it.

Use this to practise with classroom examples. You must create your official PPR independently. [College Board student directions, pages 6–7](https://apcentral.collegeboard.org/media/pdf/ap-csp-student-task-directions.pdf#page=6)

[Try more practice questions](examples.md) · [Download the ZIP if your app asks for a skill file](https://raw.githubusercontent.com/Legitao/AP-AI-Skills/main/ap-csp-frq-mastery.zip)

**Practice only.** Remove names and personal details. Keep live exams, private test questions and graded Create projects out of the chat. The coach can make mistakes. Check its answer against your code.
