# AP CSP FRQ Mastery

FRQ stands for **free-response question**. In an FRQ, you write your own answer. This skill helps you explain how your Python code works. You can start with the example below. You don’t need a GitHub account.

## Where am I?

**GitHub** is a website where people store and share projects. It also keeps track of what changes over time.

**Repo** is short for **repository**. Think of it as a folder for one project, with a history of changes. You’re looking at a public repo called `AP-AI-Skills`. Anyone can read its files. This page is the **README**, the guide that explains how to use them.

## What’s an AI skill?

An **AI skill** is a set of instructions your AI app can reuse for a particular task. This one tells the AI how to coach you through an AP Computer Science Principles (AP CSP) practice question.

**How does that help you?** You don’t have to figure out how to ask the AI for a good explanation each time. Just send **your Python practice code and one question** in your AI chat. Keep your work off this public page.

For example, suppose a question asks why a score of 6 counts as a pass. The coach can point you to `score >= 6` and help you explain what the equals sign changes. Then you write your own answer and ask for feedback.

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

What value does the function return? Explain why the score 6 counts.
```

## 3. Write your own answer

The coach will show a short example and point to the line that explains it. If you see several answers, choose one you understand.

Hide the example. Write your own answer in English. If you're stuck, start with **“The function returns ___ because ___.”**

Send your answer back in the same chat for feedback.

## 4. Use your own practice code

Send the relevant Python code and **one complete practice question** from your teacher. Keep the spaces at the start of each line. If the question asks about a function call, include the line that calls it. If it asks about the first loop, include the start of that section.

[Try more practice questions](examples.md) · [Download the ZIP if your app asks for a skill file](https://raw.githubusercontent.com/Legitao/AP-AI-Skills/main/ap-csp-frq-mastery.zip)

**Practice only.** Remove names and personal details. Keep live exams, private test questions and graded Create projects out of the chat. The coach can make mistakes. Check its answer against your code.
