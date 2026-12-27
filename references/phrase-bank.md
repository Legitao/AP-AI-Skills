# Phrase Bank · AP CSP FRQ Mastery

Use these pairs to improve one part of a template or answer. Some **Avoid** phrases are correct but hard to remember. Others leave out evidence or describe the code incorrectly. **Prefer** shows one way to improve the wording. A single phrase may cover only part of an FRQ. The first row in each section shows a reusable template. The other rows show wording for specific programs.

Start with the question and your code. Keep useful Python expressions. Change the names, numbers and actions to match your program. If a sentence already says it clearly, keep it.

The school show, passing scores and race times examples use the 2024, 2025 and 2026 practice programs respectively. The shopping examples use a separate demo. It checks prices in order, records each affordable price in `purchases` and subtracts it from `remaining`. The first two prices are 35 and 20.

## 1 · Program Design, Function, and Purpose

For purpose, say what the user wants to do. For functionality, say how the program does it. For output, give what the user actually sees. Follow the part the question asks for.

| Avoid | Prefer |
| --- | --- |
| The purpose of [program] is to provide assistance to [user] in the process of [task]. | [Program] helps [user] [task]. |
| The purpose of the program is to run a search. | The program helps a group find the first row where everyone can sit together. |
| Anyone who likes shows could use it. | A ticket seller needs to find seats together for a group. |
| This feature helps the user a lot. | Showing the row number tells the seller which row to offer. |
| The input is the keyboard. | The user enters a positive whole number, such as 4 for four tickets. |
| It uses the input to get the result. | It compares the group size with the seats available together in each row. |
| The program does the necessary calculations for shopping. | It checks prices in order and buys each item it can still afford. |
| The program buys each price that fits. | The program buys each affordable item and records its price. |
| The output is what the function returns. | The function returns 2. The program displays `Row 2`. |
| It shows a message if it cannot do it. | If no row fits the group, the program displays `No space`. |
| It prints the answer for the class. | It displays `Class A 2` because 6 and 9 are the two passing scores. |
| An input like 11 is bad. | The score 11 exceeds the maximum of 10, so the program displays `Score out of range`. |
| I would add documentation to make the code clearer. | I would document that times are in seconds so another programmer knows which unit to use for the limit. |

## 2(a) · Algorithm Development

Describe the requested part of the algorithm. A loop’s work, its stopping rule and a value that makes a test false are different things. Use a short trace when it helps. Keep the general rule if the question asks what the code does.

| Avoid | Prefer |
| --- | --- |
| It tests whether [condition]. If [condition] is true, [action]. If [condition] is false, [other action]. | If [condition], [action]. Otherwise, [other action]. |
| The body of the loop works on one item at a time. | The loop processes one item at a time. |
| The loop goes through each and every individual element in the list of scores. | The loop checks each score in the list. |
| It checks whether `price <= remaining`. If `price <= remaining` is true, it saves the price. | If `price <= remaining`, it appends the price to `purchases`. |
| It changes the money to the money minus the price. | It subtracts `price` from `remaining` so the next check uses the new balance. |
| Otherwise, nothing happens. | Otherwise, it skips the item and leaves the balance unchanged. |
| It changes the counter to its current value plus one. | It adds one to `count` for each passing score. |
| A high enough score makes the test true. | With a score of 6, `6 >= 6` is true because equality counts. |
| The test is false for a low score. | With a score of 4, `4 >= 6` is false because 4 is less than 6. |
| When the test is false, the loop just goes on. | A score below 6 leaves `count` unchanged. The loop checks the next score if one remains. |
| It sends back the row and then keeps checking. | If `seats >= group_size`, `return row` ends the search at the first row that fits. |
| The score loop ends when the last score fails. | The `for` loop ends when there are no more scores to check. |
| The index eventually makes the loop stop. | Each pass adds 1 to `i`. When `i` reaches 3, `i < len(times)` is false. |

## 2(b) · Errors and Testing

Choose evidence for the exact test or change requested. Say what should happen and what actually happens when explaining a fault. Use a no-error explanation only if the question allows it and the reasoning covers every accepted input.

| Avoid | Prefer |
| --- | --- |
| When I test [call], it gives [result], which is wrong. | [Call] should return [expected], but it returns [actual] because [cause]. |
| I would test with a number. | I would call `find_row(4)` to test a group too large for the first row. |
| The calls run different code because the answers differ. | `find_row(2)` returns 1 before the row counter increases. `find_row(4)` runs `row += 1` and returns 2. |
| The two calls do the same thing. | `find_row(3)` and `find_row(4)` both return 2 because row 1 fits only 2 and row 2 fits 5. |
| I would try a case that is close to the limit. | I would test a time of 12 with a limit of 12 to check equality. |
| The result is wrong for these times. | `qualifiers([14, 12, 10], 12)` should return 2, but it returns 1. |
| The comparison is the problem. | The test uses `<`, so it skips 12 even though the rule allows a time equal to the limit. |
| I would fix the sign. | I would replace `times[i] < limit` with `times[i] <= limit` to include ties. |
| I would change the condition to make an error. | Replacing `score >= 6` with `score > 6` would exclude a passing score of 6. |
| This change affects the result. | With the stricter test, only 9 passes in `[4, 6, 9]`, so the count drops from 2 to 1. |
| The change would make the program crash. | If the loop used `i <= len(times)`, it would try `times[3]` on a three-item list and raise an `IndexError`. |
| I tried a few lists, so the counting procedure always works. | For any list of valid scores, the count starts at 0. Each score of 6 or more adds 1 exactly once. Lower scores add nothing. The procedure returns that total. |
| It works for one item and fails for another. | In `shop(50)`, buying the first item for 35 leaves 15. The next item costs 20, so the loop skips it and keeps 15. |

## 2(c) · Data and Procedural Abstraction

Name the data or procedure. For a complexity question, explain what work it saves. For a proposed algorithm, give steps another programmer could follow. Check the question’s constraints before changing the code.

| Avoid | Prefer |
| --- | --- |
| [Procedure] makes it easier to change things. | If [rule] changes, I can update [one place] instead of [repeated edits]. |
| The list holds a bunch of information. | Each element of `seat_blocks` gives the largest group that can sit together in one row. |
| The list is used to do the counting. | The loop reads each score in `scores` and counts those at or above 6. |
| It puts the price into the end of the list. | It appends the price to `purchases`. |
| The list makes the code easier. | One loop checks all the scores, so adding a score needs no new `if` statement. |
| Without the list, the code would be longer. | For three race times, I could use three variables and a separate check for each time. |
| I would just check them separately. | I would start at 0, add 1 for each of the three times strictly below `limit` and return the total. |
| The parameter is what goes into the function. | The parameter `group_size` tells the procedure how many seats the group needs together. |
| The list changes its name when the function runs. | In `count_passes(marks)`, the parameter `scores` refers to the list passed as `marks`. |
| The procedure helps me reuse code. | I can count passes for either class by passing its scores to the same procedure. |
| It makes maintenance simple. | If the passing score changes, I can update one comparison in `count_passes` for both classes. |
| I would use the validity check on the list. | For each seat count `seats` in `seat_blocks`, I would call `checkValidity(seats)`. |
| If one count is valid, the whole list is valid. | If any check returns false, report failure and stop. If every check passes, report success. |
