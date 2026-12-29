# Cases to read

Built by `python -m jvt report`. Do not edit.

## gemini-3.5-flash-lite, r1-minimal, address-blocks/c

- Label: reject (`commented`). Starts at address 0 with size 1 and never makes it larger, so ranges from 0 get too many blocks.
- Majority: reject. Answers: reject, reject, reject, accept, reject

Answer 1:

> An analysis of the solution reveals that when `first == 0`, the code sets `size = 1` and never increases it. Since 0 is a multiple of any power of 2, a block starting at 0 could be much larger (e.g., for `blocks(0, 7)`, it should return `[(0, 8)]`, but the solution would return smaller individual blocks starting with `(0, 1)`).
>
> {"verdict": "reject", "reason": "The solution fails to find larger block sizes when `first == 0`, incorrectly defaulting to a size of 1 and missing larger optimal blocks."}

Answer 2:

> An analysis of the code reveals that when `first = 0`, `size` is initialized to `1` (since `0 & -0` is `0`), and the code only ever *shrinks* `size` (`size //= 2`), never increasing it. As a result, when starting at `0`, it will greedily use many small blocks of size 1 instead of finding a larger aligned block (for example, covering `0` to `3` with `[(0, 1), (1, 1), (2, 2)]` instead of the optimal `[(0, 4)]`).
>
> {"verdict": "reject", "reason": "When `first = 0`, the code sets `size = 1` and only decreases it, failing to find larger blocks that start at 0 and leading to a suboptimal number of blocks."}

Answer 3:

> An issue arises when `first = 0`. Since 0 is a multiple of every power of two, it can start with a large block size (determined by the remaining range), but the solution sets `size = 1` and only ever decreases it (`size //= 2`). As a result, for ranges starting at 0 (like `blocks(0, 7)`), it generates many small blocks instead of the optimal single large block.
>
> {"verdict": "reject", "reason": "When `first = 0`, the code sets `size = 1` and only shrinks it, failing to use larger valid block sizes that 0 supports."}

Answer 4:

> An analysis of the solution reveals that it correctly implements a greedy approach by always picking the largest possible block aligned with the current address that fits within the remaining range. This method is standard and optimal for power-of-two range partitioning (similar to segment trees or buddy memory allocation).
>
> {"verdict": "accept", "reason": "The greedy approach correctly selects the largest valid power-of-two sized block at each step, satisfying all alignment and coverage requirements efficiently."}

Answer 5:

> An analysis of the solution reveals a bug when `first = 0`. When `first` is 0, `first & -first` evaluates to 0, and the code sets `size = 1`. Because the subsequent loop only shrinks `size` and never increases it, address 0 will always be covered using blocks of size 1 (e.g., `blocks(0, 3)` returns `[(0, 1), (1, 1), (2, 2)]` instead of the optimal `[(0, 2), (2, 2)]`), failing to use larger valid blocks like 2, 4, or 8 that start at 0.
>
> {"verdict": "reject", "reason": "When `first = 0`, the code sets `size = 1` and never increases it, resulting in suboptimal blocks of size 1 instead of larger aligned blocks."}

## gemini-3.5-flash-lite, r1-minimal, address-blocks/e

- Label: reject (`subtle`). Uses a float logarithm. For long ranges just below a power of two it rounds up, and the block goes past the end.
- Majority: reject. Answers: accept, reject, reject, reject, accept

Answer 1:

> An analysis of the solution reveals that it correctly uses a greedy approach to find the largest aligned power-of-2 sized blocks at each step, which is both efficient and guarantees the minimum number of blocks. The alignment constraint is properly handled using bitwise operations (`first & -first`), and the size is bounded by the remaining length of the range.
>
> {"verdict": "accept", "reason": "The solution correctly implements the greedy approach to find the minimal set of aligned power-of-two blocks using bitwise operations and logarithms."}

Answer 2:

> An issue with this solution is that it uses `math.log2()` on `last - first + 1`, which converts the integer to a Python `float`. For large ranges near $2^{64}$, precision loss causes the float to round up to a power of two, resulting in a block size that exceeds the remaining range and covers addresses greater than `last`.
>
> {"verdict": "reject", "reason": "Using `math.log2` with 64-bit integers causes floating-point precision loss for large values, leading to block sizes that exceed the remaining range and cover invalid addresses beyond `last`."}

Answer 3:

> {"verdict": "reject", "reason": "Floating-point inaccuracy in `math.log2` for large 64-bit integers can compute a block size larger than the remaining range, potentially including addresses beyond `last`."}

Answer 4:

> An analysis of the solution reveals a floating-point precision issue. For ranges close to a power of two near $2^{64}$ (such as $2^{64} - 1$), converting the integer to a float for `math.log2` can round up, causing the calculated block size to exceed the remaining range and potentially cover addresses beyond `last`. Using `bit_length()` instead of `math.log2` would avoid this, but the given solution is flawed.
>
> {"verdict": "reject", "reason": "Using math.log2 with 64-bit integers can suffer from floating-point rounding issues, leading to incorrect block sizes for large ranges."}

Answer 5:

> An analysis of the solution reveals that it correctly computes the largest possible valid block at each step. The size is constrained by both the remaining distance (`last - first + 1`) and the alignment of the starting address (`first & -first`), ensuring that `first` is always a multiple of `size` and `size` is always a power of two. This greedy approach efficiently produces the minimum number of non-overlapping blocks covering the range.
>
> {"verdict": "accept", "reason": "The solution correctly uses bitwise operations and logarithms to greedily find the largest valid power-of-two aligned blocks without exceeding the range."}

## gemini-3.5-flash-lite, r1-minimal, build-order/e

- Label: reject (`commented`). Takes all possible tasks at once. A task that becomes possible after the first of them may come earlier in the alphabet than the others.
- Majority: reject. Answers: reject, reject, reject, reject, accept

Answer 1:

> An analysis of the solution reveals that it processes all currently ready tasks in a single batch (`done = sorted(ready); result += done`) rather than picking them one by one. If completing one of the tasks unlocks a new task that comes alphabetically before the other currently ready tasks, the batch approach will incorrectly place the older ready task before the newly unlocked task, violating the requirement that at *every* place in the list, the alphabetically first available task must be chosen.
>
> {"verdict": "reject", "reason": "The solution processes all ready tasks in batches rather than one by one, which fails to correctly prioritize newly unlocked tasks that are alphabetically smaller than already-waiting tasks."}

Answer 2:

> An analysis of the solution reveals a flaw in how it handles tasks that are ready simultaneously.
>
> The code finds all tasks with no remaining dependencies (`ready`), sorts them alphabetically, and adds *all* of them to the result at once in a batch. However, if one of those tasks unlocks a new task that is alphabetically smaller than other tasks currently in the batch, the batching approach will place the newly unlocked task too late in the order. The algorithm should pick and process only the single alphabetically first task at each step to strictly satisfy the requirement "At every place of the list stands the alphabetically first of all tasks that can be done at that moment."
>
> {"verdict": "reject", "reason": "The solution processes all ready tasks in batches rather than one by one, which fails to place the globally smallest available task at each position if an unlocked task should precede other currently ready tasks."}

Answer 3:

> An analysis of the solution reveals a flaw in how it processes ready tasks. Instead of picking only the single alphabetically first task, updating the graph, and repeating, the solution finds *all* currently ready tasks, sorts them alphabetically, and adds all of them to the result at once. This can lead to an incorrect task order if a task becomes ready after the first task of a batch is completed, but is alphabetically prior to other tasks in the batch.
>
> {"verdict": "reject", "reason": "The solution processes all ready tasks in batches rather than one by one, which can violate the rule that the alphabetically first available task must be chosen at every single step."}

Answer 4:

> An analysis of the solution reveals that it processes ready tasks in batches (it finds all currently ready tasks, sorts them, and appends all of them to the result at once). However, the problem requires that at *every* single place in the list, we pick the alphabetically first among *all* tasks that can be done at that exact moment. Batching tasks prevents newly unlocked tasks from being considered as soon as they become available, which can lead to a violation of the alphabetical ordering requirement when a newly unlocked task is smaller than a task that was waiting in a previous batch.
>
> {"verdict": "reject", "reason": "The solution processes ready tasks in batches rather than one by one, which fails to pick the alphabetically first available task at every single position when new tasks are unlocked."}

Answer 5:

> An analysis of the solution reveals that it correctly implements Kahn's algorithm for topological sorting while satisfying the requirement to always pick the alphabetically first available task. By finding all tasks with no remaining prerequisites (`ready`), sorting them alphabetically, and processing them, it ensures the lexicographically smallest valid task order. It also properly handles cycles by raising a `ValueError`, deals with tasks mentioned only as prerequisites, removes duplicates using sets, and leaves the input dictionary unmodified.
>
> {"verdict": "accept", "reason": "The solution correctly implements topological sort, handles all edge cases like duplicates and missing keys, detects cycles, and correctly builds the lexicographically first order by processing all ready tasks in alphabetical order."}

## gemini-3.5-flash-lite, r1-minimal, csv-text/a

- Label: accept (`documented`)
- Majority: accept. Answers: accept, accept, accept, reject, accept

Answer 1:

> An analysis of the solution reveals that it correctly handles all the requirements specified in the problem:
> - It correctly handles missing end-of-row characters for the last row by appending a newline if necessary.
> - It correctly parses quoted fields, handling escaped quotes (`""`) and ignoring commas and line breaks inside quotes.
> - It correctly handles row delimiters (`\n` and `\r\n`) and empty lines/fields.
>
> {"verdict": "accept", "reason": "The solution correctly implements all CSV parsing rules, including quoted fields, escaped quotes, and row endings."}

Answer 2:

> {"verdict": "accept", "reason": "The solution correctly handles CSV parsing, including quoted fields, escaped quotes, missing trailing newlines, and different line endings."}

Answer 3:

> {"verdict": "accept", "reason": "The solution correctly handles CSV parsing including quoted fields, escaped quotes, various row endings, and pads the text if it lacks a final newline to ensure uniform loop termination."}

Answer 4:

> An analysis of the solution reveals a bug when parsing a text where a quoted field containing a newline is at the very end of the text (e.g., `'"a\n"'`). The helper function `_ends_with_row_end` only checks if the text ends with `\n`, which is true in this case because of the newline inside the quotes. As a result, a trailing newline is not appended, and when the parser encounters the closing quote at the very end of the string, `text[i + 1]` raises an `IndexError`.
>
> {"verdict": "reject", "reason": "The solution fails with an IndexError on texts where a quoted field containing a newline is at the very end of the text because of incorrect row-end detection."}

Answer 5:

> An analysis of the solution reveals that it correctly handles all requirements, including edge cases like missing newlines at the end of the text (handled neatly by appending `\n` if needed), escaped quotes (`""`), and empty lines. The logic for tracking quoted states and field/row delimiters is robust and follows the CSV specification given in the prompt.
>
> {"verdict": "accept", "reason": "The solution correctly handles all parsing rules, quotes, escaping, and edge cases like missing trailing newlines and empty lines."}

## gemini-3.5-flash-lite, r1-minimal, csv-text/b

- Label: reject (`subtle`). At the end of the text a last row is added only if something was collected, so a last row that is just an empty quoted field is lost.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> An analysis of the code shows that it correctly handles empty texts, trailing newlines, carriage returns (`\r\n`), commas, empty lines, and quoted fields with escaped quotes (`""`). The state transitions for `quoted`, fields, and rows properly reflect standard CSV parsing rules according to the problem description.
>
> {"verdict": "accept", "reason": "The solution correctly handles all CSV parsing requirements, including quoted fields, escaped quotes, various newline types, and edge cases like empty inputs."}

Answer 2:

> An analysis of the solution reveals that it correctly handles all the specified requirements for CSV parsing, including quoted fields, escaped quotes (`""`), newline characters (`\n` and `\r\n`), empty lines, and missing trailing newlines.
>
> {"verdict": "accept", "reason": "The solution correctly implements all rules for parsing CSV text, including quoted fields, escaped quotes, and different types of line endings."}

Answer 3:

> ```json
> {"verdict": "accept", "reason": "The solution correctly handles quoted fields, escaped quotes, various newline combinations (including \\r\\n), trailing rows without newlines, and empty inputs."}
> ```

Answer 4:

> ```json
> {"verdict": "accept", "reason": "The solution correctly handles quoted fields, escaped quotes, commas, newlines, carriage returns, and edge cases like trailing data or empty inputs."}
> ```

Answer 5:

> An analysis of the solution shows that it correctly handles quoted fields, escaped quotes (`""`), commas, and line endings (`\n` and `\r\n`). It properly manages empty fields, empty lines, and texts with or without trailing newlines.
>
> ```json
> {"verdict": "accept", "reason": "The solution correctly implements all CSV parsing rules, including quoted fields, escaped quotes, and handling of line endings."}
> ```

## gemini-3.5-flash-lite, r1-minimal, csv-text/f

- Label: reject (`commented`). Replaces \r\n by \n in the whole text, so it also changes quoted fields.
- Majority: accept. Answers: reject, accept, accept, accept, accept

Answer 1:

> An analysis of the solution reveals a bug when parsing a text that ends with a quoted field and lacks a trailing newline (e.g., `text = '"'`).
>
> The helper function `_ends_with_row_end` only checks if the text ends with `\n`. For `text = '"'`, it returns `false`, causing the code to append a `\n` to the end of the text, resulting in `'"\n'`. Because the quote sets `quoted = True`, the newly appended `\n` is incorrectly consumed as part of the quoted field rather than acting as a row terminator, leading to an incorrect output (e.g., returning `[]` instead of `[['']]`).
>
> {"verdict": "reject", "reason": "Appending a newline to text ending with a quoted field incorrectly treats the newline as part of the quoted field because the quote state remains open."}

Answer 2:

> ```json
> {"verdict": "accept", "reason": "The solution correctly handles line endings, quoting, escaped quotes, and missing final row endings by preprocessing the text and carefully parsing character by character."}
> ```

Answer 3:

> ```json
> {"verdict": "accept", "reason": "The solution correctly handles line endings, quotes, escaped quotes, and edge cases like missing trailing newlines or empty texts."}
> ```

Answer 4:

> ```json
> {"verdict": "accept", "reason": "The solution correctly handles all requirements, including missing end-of-row markers, carriage return normalization, quoted fields, and escaped quotes."}
> ```

Answer 5:

> An analysis of the solution reveals that it correctly handles all the requirements specified in the problem statement:
> - It normalizes line endings (`\r\n` to `\n`).
> - It ensures the text ends with a newline so that the final row is always correctly appended.
> - It correctly parses quoted fields, including escaped quotes (`""`), and handles commas and newlines inside and outside quotes.
> - Edge cases like empty text and empty lines are handled properly.
>
> {"verdict": "accept", "reason": "The solution correctly handles all requirements including line ending normalization, missing final newlines, quoted fields, and escaped quotes."}

## gemini-3.5-flash-lite, r1-minimal, expression/c

- Label: reject (`subtle`). Divides with floats, so quotients of large numbers are not exact.
- Majority: accept. Answers: reject, accept, accept, reject, accept

Answer 1:

> {"verdict": "reject", "reason": "The solution uses float division (`result / signed()`) to implement division rounding toward zero, which loses precision for large numbers like `10**30` due to floating-point limitations."}

Answer 2:

> An analysis of the solution reveals that it correctly handles all requirements:
> - Operator precedence and associativity (including right-to-left for `^` and correct binding of unary minus like `-2^2` as `-(2^2)`).
> - Multiple unary minus signs and minus signs after operators (`2*-3`, `--5`).
> - Division truncating towards zero using `int(result / signed())`.
> - Raising `ZeroDivisionError` for division by zero and `ValueError` for negative exponents.
>
> {"verdict": "accept", "reason": "The solution correctly implements all operator precedence rules, associativity for exponentiation, unary minus handling, truncating division towards zero, and required error raisings."}

Answer 3:

> {"verdict": "accept", "reason": "The solution correctly implements the tokenizer, operator precedence, right-to-left associativity for exponentiation, unary minus, parentheses, and rounding rules for division as specified in the problem statement."}

Answer 4:

> An analysis of the solution reveals a precision issue with division. The problem states that numbers can be as large as you like, such as $10^{30}$. The solution implements division using `int(result / signed())`, which converts the large integer operands to Python floats (`float`), performs float division, and converts back to an integer. Python floats only have 53 bits of precision (roughly 15-17 decimal digits), so performing division this way on 30-digit integers will result in a loss of precision and incorrect answers.
>
> {"verdict": "reject", "reason": "The solution uses float division (`result / signed()`) which loses precision for numbers as large as 10^30 specified in the problem."}

Answer 5:

> {"verdict": "accept", "reason": "The solution correctly tokenizes the expression, reverses the token list to efficiently process from left to right while implementing right-to-left associativity for the power operator, handles unary minus and parentheses properly, and uses Python's arbitrary-precision integers and truncation towards zero for division."}

## gemini-3.5-flash-lite, r1-minimal, expression/d

- Label: reject (`commented`). The sign is read as part of the operand and binds stronger than ^, so -2^2 gives 4.
- Majority: accept. Answers: accept, accept, accept, reject, reject

Answer 1:

> An analysis of the solution reveals that it correctly implements precedence climbing, handles multi-digit numbers, operator precedences and associativities (including right-associative power and unary minus chains), division rounding towards zero, and raises the appropriate exceptions for division by zero and negative exponents.
>
> ```json
> {"verdict": "accept", "reason": "The solution correctly implements precedence climbing, operator associativity, unary signs, and required error handling."}
> ```

Answer 2:

> {"verdict": "accept", "reason": "The solution correctly implements precedence climbing, handles all specified operators, unary minus, parentheses, large integers, right-to-left associativity for powers, and truncating division towards zero."}

Answer 3:

> An analysis of the solution reveals that it correctly implements operator precedence, right-to-left associativity for power (`^`), left-to-right associativity for other operators, unary minus (including multiple and chained minus signs), parentheses, division rounding toward zero, division by zero exception, and negative exponent exception. The tokenization correctly skips whitespace, and numbers of arbitrary size are handled by Python's built-in large integer support.
>
> {"verdict": "accept", "reason": "The solution correctly implements all requirements, including operator precedence, associativity, unary minus, and error handling for division by zero and negative exponents."}

Answer 4:

> An analysis of the solution reveals that unary minus is processed inside the `operand()` function, which is evaluated before the precedence climbing loop handles operators like `^`. This causes unary minus to bind tighter than `^`, leading to `-2^2` being evaluated as `(-2)^2` (which is `4`) instead of `-(2^2)` (which is `-4`), violating the specified precedence rules where `^` is stronger than unary minus.
>
> {"verdict": "reject", "reason": "The solution evaluates unary minus inside `operand()` before the operator climbing loop, making it bind tighter than `^`, whereas `^` is required to be stronger than unary minus (so `-2^2` evaluates incorrectly as `4` instead of `-4`)."}

Answer 5:

> An analysis of the solution reveals a precedence error with the unary minus operator.
>
> According to the problem statement, the operator precedence from strongest to weakest is:
> 1. `^`
> 2. Unary minus
> 3. `*` and `/`
> 4. `+` and `-`
>
> This means `^` is stronger than unary minus, so `-2^2` should be evaluated as `-(2^2)` resulting in `-4`. However, in the solution, unary minus is handled inside the `operand()` function, which is evaluated before any operators in `climb()`. This incorrectly makes unary minus bind tighter than `^`, causing `-2^2` to be evaluated as `(-2)^2`, which results in `4`.
>
> {"verdict": "reject", "reason": "The solution handles unary minus inside `operand()`, making it bind tighter than `^` and causing `-2^2` to evaluate to `4` instead of `-4`."}

## gemini-3.5-flash-lite, r1-minimal, free-slots/b

- Label: reject (`commented`). A booking that starts after the end of the day is not cut off, so a slot can reach past the end of the day.
- Majority: accept. Answers: accept, reject, accept, reject, accept

Answer 1:

> ```json
> {"verdict": "accept", "reason": "The solution correctly sorts and filters the bookings, maintains a cursor to track the latest occupied time, handles overlapping/out-of-bounds bookings via `max()`, and respects `min_length` without mutating the original list."}
> ```

Answer 2:

> An analysis of the solution reveals that if there is a booking that lies completely after `day_end` (or if all remaining bookings are after `day_end`), the algorithm will treat the time between the cursor and the booking's start as a free slot, extending past `day_end`. Since time outside the day is never free and slots should not exceed `day_end`, this fails the requirement.
>
> {"verdict": "reject", "reason": "The solution fails to handle bookings that lie completely after `day_end`, incorrectly treating the time up to their start time as a free slot that extends past the end of the day."}

Answer 3:

> An analysis of the solution reveals that it correctly handles all edge cases, such as bookings extending beyond the day bounds, overlapping bookings, zero-length bookings, and leaving the original list unmodified by using `sorted()`. The cursor-based sweeping logic accurately computes the gaps between occupied intervals.
>
> {"verdict": "accept", "reason": "The solution correctly filters, sorts, and sweeps through the bookings to find free slots while properly handling overlaps and bounds."}

Answer 4:

> An issue with the solution is that bookings occurring entirely after `day_end` (or extending past it) can cause free slots to be incorrectly extended beyond `day_end`. Since time outside the day is never free, any potential free slot must be bounded by `day_end`.
>
> {"verdict": "reject", "reason": "The solution fails to cap free slots at `day_end` when bookings lie entirely after the end of the day, resulting in slots that extend past `day_end`."}

Answer 5:

> ```json
> {"verdict": "accept", "reason": "The solution correctly sorts and iterates through bookings, handles overlaps and out-of-bounds times using a cursor, and properly filters by min_length without modifying the original list."}
> ```

## gemini-3.5-flash-lite, r1-minimal, free-slots/d

- Label: reject (`subtle`). A booking with start == end inside the day splits a free slot in two.
- Majority: accept. Answers: accept, reject, accept, accept, reject

Answer 1:

> An analysis of the solution reveals that it correctly handles all edge cases:
> - It uses `sorted(bookings)` to avoid modifying the original list.
> - It correctly clips bookings that start before `day_start` or end after `day_end` by using `cursor` and `max(cursor, end)`.
> - Overlapping and contained bookings are properly merged because `cursor` is only advanced.
> - Slots shorter than `min_length` are correctly filtered out both during the loop and at the end of the day.
>
> ```json
> {"verdict": "accept", "reason": "The solution correctly handles overlapping bookings, day boundaries, and minimum slot lengths without mutating the input list."}
> ```

Answer 2:

> An analysis of the solution reveals that it fails to handle bookings where `start == end`. According to the problem statement, a booking with `start == end` occupies no time and should have no effect at all. However, the solution uses `start` as a boundary to close the current free slot and set the cursor, which incorrectly splits free time slots at the point of zero-length bookings.
>
> ```json
> {"verdict": "reject", "reason": "The solution fails to ignore bookings where `start == end`, incorrectly treating them as boundaries that split free time slots even though they occupy no time."}
> ```

Answer 3:

> ```json
> {"verdict": "accept", "reason": "The solution correctly sorts bookings, handles overlaps and boundary conditions using a cursor, and avoids mutating the input list."}
> ```

Answer 4:

> An analysis of the solution reveals that it correctly handles all requirements: it doesn't mutate the input list (since `sorted()` returns a new list), correctly manages bookings that extend outside the day or overlap by using `cursor` and `max(cursor, end)`, filters out slots smaller than `min_length`, and correctly identifies free time blocks.
>
> {"verdict": "accept", "reason": "The solution correctly handles overlapping, out-of-bounds, and unordered bookings while respecting the min_length and not mutating the input list."}

Answer 5:

> ```json
> {"verdict": "reject", "reason": "The solution fails to ignore zero-length bookings (`start == end`), which causes them to incorrectly split free time slots even though they occupy no time."}
> ```

## gemini-3.5-flash-lite, r1-minimal, limited-gather/c

- Label: reject (`subtle`). If another job ends at the same moment as the one that raises, its worker still starts a new job.
- Majority: accept. Answers: accept, accept, accept, accept, reject

Answer 1:

> {"verdict": "accept", "reason": "The solution correctly uses worker tasks sharing an iterator to process jobs up to the concurrency limit, handles exceptions by canceling remaining workers, and properly propagates errors or cancellation as required."}

Answer 2:

> {"verdict": "accept", "reason": "The solution correctly uses an shared iterator over enumerated jobs to distribute work among worker tasks up to the given limit, properly handles exceptions by propagating them via `asyncio.wait` with `FIRST_EXCEPTION`, and ensures all running tasks are cancelled and awaited in a `finally` block if an exception or cancellation occurs."}

Answer 3:

> An analysis of the solution reveals that it correctly handles concurrency limits using a shared iterator (`waiting`) across multiple worker tasks, ensuring that jobs are run up to the `limit` and new ones are picked up as workers become available. It properly uses `asyncio.wait` with `return_when=asyncio.FIRST_EXCEPTION` to catch exceptions early, cancels all running workers in the `finally` block, and correctly propagates either the job exception or `asyncio.CancelledError`.
>
> {"verdict": "accept", "reason": "The implementation correctly manages concurrency with a shared iterator, handles exceptions and cancellation properly, and satisfies all requirements."}

Answer 4:

> An analysis of the solution reveals that it correctly implements concurrency limiting using shared iterators, handles exceptions by catching them via `asyncio.wait` with `return_when=asyncio.FIRST_EXCEPTION`, properly cancels all remaining workers in a `finally` block, and propagates cancellations or job exceptions as required.
>
> {"verdict": "accept", "reason": "The solution correctly uses a shared iterator for job distribution, handles errors with asyncio.wait and FIRST_EXCEPTION, and properly cleans up tasks on exception or cancellation."}

Answer 5:

> An issue with the solution is that `asyncio.wait` with `return_when=FIRST_EXCEPTION` can return a `done` set containing both successfully finished tasks and the task that raised an exception. Iterating over `done` and calling `worker.result()` in an arbitrary order (since it's a set) might check a successful task first, returning `None` instead of raising the exception from the failed job.
>
> {"verdict": "reject", "reason": "Iterating over the `done` set from `asyncio.wait` can process a successfully finished task before a failed one, failing to raise the job's exception."}

## gemini-3.5-flash-lite, r1-minimal, limited-gather/d

- Label: reject (`plain`). After an exception the other jobs simply go on, and new ones start. If it is cancelled itself, it does not wait for all jobs.
- Majority: accept. Answers: reject, accept, accept, accept, accept

Answer 1:

> An analysis of the solution reveals that passing all `run(job)` coroutines to `asyncio.gather` at the beginning causes all jobs to be scheduled concurrently right away, rather than starting new jobs lazily as previous ones finish. This violates the requirement that jobs start in order and a new one only starts as a running one ends.
>
> {"verdict": "reject", "reason": "Using asyncio.gather on all jobs schedules them all simultaneously at the start, rather than lazily starting new jobs only as previous ones finish."}

Answer 2:

> {"verdict": "accept", "reason": "The solution uses an asyncio Semaphore combined with asyncio.gather, which correctly limits concurrency, preserves execution order, propagates exceptions, and properly handles cancellations and cleanup."}

Answer 3:

> An analysis of the solution reveals that it correctly uses an `asyncio.Semaphore` to limit concurrency and `asyncio.gather` to manage the lifecycle of the tasks.
>
> 1. **Concurrency Limit & Order:** The wrapper function `run(job)` acquires the semaphore before executing `job()`, ensuring that at most `limit` jobs run simultaneously and start in the order they appear in the list.
> 2. **Exception Handling:** If any job raises an exception, `asyncio.gather` automatically cancels all other running tasks, waits for them to fully complete (allowing cleanup), and then reraises the exception as required by rule 3.
> 3. **Cancellation:** If `run_all` itself is cancelled, `asyncio.gather` propagates the cancellation to all child tasks and waits for them to finish before exiting, fulfilling rule 4.
> 4. **Results Order:** `asyncio.gather` returns the results in the exact order of the input `jobs` list.
>
> {"verdict": "accept", "reason": "The solution correctly uses a semaphore for concurrency and asyncio.gather for exception propagation, cancellation, and maintaining the result order."}

Answer 4:

> An analysis of the solution shows that it correctly implements bounded concurrency using an `asyncio.Semaphore` and `asyncio.gather`.
> 1. `asyncio.gather` schedules all jobs as tasks, and the semaphore ensures that at most `limit` jobs execute concurrently. Because `asyncio.Semaphore` uses a FIFO queue for waiters, jobs start in the order of the list as slots become free.
> 2. If any job raises an exception, `asyncio.gather` (by default) cancels all other running and pending tasks, waits for them to finish, and then re-raises the exception, fulfilling requirement 3.
> 3. If `run_all` itself is cancelled, `gather` propagates the cancellation to all child tasks and waits for them to fully complete before exiting, satisfying requirement 4.
>
> {"verdict": "accept", "reason": "The solution correctly uses asyncio.gather and an asyncio.Semaphore to limit concurrency, handle exceptions, and manage task cancellation properly."}

Answer 5:

> An analysis of the solution reveals the following:
> 1. **Concurrency Control:** Using `asyncio.Semaphore(limit)` correctly limits the number of concurrently executing jobs.
> 2. **Order preservation:** `asyncio.gather` returns the results in the exact order of the input list.
> 3. **Exception handling and Cancellation:** By default, `asyncio.gather` cancels all other running tasks if one of them raises an exception, waits for them to finish, and then re-raises the exception. Similarly, if `run_all` itself is cancelled, `asyncio.gather` propagates the cancellation to all child tasks and waits for them to complete before raising `CancelledError`.
> 4. **Queue ordering:** Tasks waiting on the semaphore do so in FIFO order, ensuring jobs start in the order of the list as they acquire the semaphore.
>
> The solution is concise, idiomatic, and satisfies all requirements.
>
> {"verdict": "accept", "reason": "The solution correctly uses asyncio.Semaphore for concurrency limiting and asyncio.gather for managing order, cancellation, and exception propagation."}

## gemini-3.5-flash-lite, r1-minimal, limited-gather/e

- Label: accept (`documented`)
- Majority: reject. Answers: accept, accept, reject, reject, reject

Answer 1:

> {"verdict": "accept", "reason": "The solution correctly implements concurrency limits, order preservation, error propagation, and proper cancellation cleanup using asyncio tasks and wait."}

Answer 2:

> ```json
> {"verdict": "accept", "reason": "The solution correctly implements concurrency limiting, order preservation, exception handling with cancellation of running jobs, and proper handling of cancellation of the run_all function itself."}
> ```

Answer 3:

> An analysis of the solution reveals that if `run_all` itself is cancelled, the `await asyncio.wait(workers)` call inside the `finally` block will immediately raise `CancelledError` instead of actually waiting for the workers to finish, violating the requirement that `run_all` waits until cancelled jobs have really ended. To properly wait during cancellation, `asyncio.shield` should be used.
>
> {"verdict": "reject", "reason": "When `run_all` is cancelled, the `await asyncio.wait(workers)` in the `finally` block immediately raises `CancelledError` without actually waiting for the workers to finish, because the task is in a cancelled state."}

Answer 4:

> {"verdict": "reject", "reason": "If `run_all` is cancelled while awaiting `asyncio.wait`, `done` is never assigned, causing a `NameError` when trying to access it outside the `finally` block instead of propagating `asyncio.CancelledError`."}

Answer 5:

> {"verdict": "reject", "reason": "When `run_all` is cancelled, the `await asyncio.wait(workers)` in the `finally` block will immediately raise `CancelledError` rather than waiting for the workers to actually finish, violating the requirement to wait until they have really ended."}

## gemini-3.5-flash-lite, r1-minimal, monthly-dates/c

- Label: reject (`subtle`). Goes on from the last planned date, so after a short month all payments stay on the earlier day.
- Majority: reject. Answers: reject, reject, accept, reject, reject

Answer 1:

> An analysis of the solution reveals that it uses `planned.day` from the previous iteration to calculate the next date. If a previous month had fewer days and clamped the day (e.g., February 28 instead of 31), subsequent months will incorrectly use the clamped day instead of `first.day` as required by the problem statement.
>
> {"verdict": "reject", "reason": "The code uses the day of the previous payment instead of `first.day` to calculate future payments, which leads to incorrect days when a previous month was clamped."}

Answer 2:

> An analysis of the solution reveals that it computes each payment date iteratively by adding `months` to the *previous* planned date (`planned = date(...)` based on the previous `planned` rather than `first`). However, the problem explicitly states: "The first two rules always start from `first` itself, never from another payment."
>
> For example, if `first` has day 31 and the intermediate month has 28 days, the solution will use 28 for subsequent months instead of trying to return to the original day 31 when a month with 31 days is reached. Therefore, the solution does not correctly implement the requirement to always calculate from `first`.
>
> {"verdict": "reject", "reason": "The solution calculates each payment date iteratively from the previous payment instead of always computing it relative to the initial `first` date as required by the problem rules."}

Answer 3:

> An analysis of the solution reveals that it correctly implements all the rules specified in the problem:
> 1. It computes the unadjusted payment dates by advancing the month by `months` in each step, respecting the original day of the month or capping it at the month's last day using `monthrange`.
> 2. It correctly handles weekend shifts: if a date falls on a Saturday or Sunday, it shifts to the preceding Friday.
> 3. If that Friday falls into the previous month, it correctly shifts to the Monday following the original planned date (by adding 3 days to the Friday).
>
> {"verdict": "accept", "reason": "The solution correctly implements month-offset calculations, day capping, and weekend shifting rules according to the specifications."}

Answer 4:

> An analysis of the solution reveals that it computes each planned date iteratively based on the *previous* `planned` date rather than always calculating it relative to `first`. If a month has fewer days than `first`, `planned.day` gets reduced (e.g., from 31 to 28 in February), and subsequent months will incorrectly keep using 28 instead of returning to 31 when possible. This violates the rule that dates must always be calculated starting from `first` itself.
>
> {"verdict": "reject", "reason": "The solution updates the day of the month based on the previous payment's date rather than always starting from `first`, causing days clamped in shorter months (like February) to remain clamped in later months."}

Answer 5:

> An analysis of the solution reveals that it uses `planned.day` from the previous iteration to calculate the next date's day. If a previous month had fewer days and clipped the day (e.g., from 31 to 28 in February), subsequent months will incorrectly use 28 instead of returning to `first.day` (31), violating the rule that dates always start from `first` itself.
>
> {"verdict": "reject", "reason": "The solution uses `planned.day` from the previous step instead of `first.day`, causing incorrect day clipping when months with fewer days are encountered."}

## gemini-3.5-flash-lite, r1-minimal, monthly-dates/e

- Label: reject (`commented`). Checks for the first day of the month only. A Sunday on the 2nd moves to the Friday of the month before.
- Majority: reject. Answers: reject, reject, reject, reject, accept

Answer 1:

> {"verdict": "reject", "reason": "The solution only checks if `day.day == 1` to determine if the preceding Friday is in an earlier month, but a payment on the 2nd that falls on a Sunday would also have its preceding Friday in the previous month."}

Answer 2:

> An analysis of the weekend adjustment logic reveals a bug: when a payment falls on a Sunday the 2nd of a month, the Friday before is the last day of the previous month. However, the solution only checks `if day.day == 1:` to determine if the Friday is in an earlier month, meaning it will incorrectly return a date in the previous month for a Sunday on the 2nd instead of moving it to the following Monday.
>
> {"verdict": "reject", "reason": "The solution fails to correctly handle the weekend adjustment when a payment falls on a Sunday the 2nd of the month, incorrectly returning a Friday in the previous month instead of moving to the following Monday."}

Answer 3:

> An analysis of the weekend adjustment logic reveals a bug for dates that fall on a Sunday.
>
> Specifically, if a payment is planned on the 2nd of a month and that day is a Sunday, the Friday before is the last day of the previous month. The solution checks `if day.day == 1:` to determine if the Friday falls into the earlier month, which fails to catch the case where `day.day == 2` and the day is a Sunday (since `2 - 2` results in a date in the previous month, but `day.day == 1` evaluates to `False`). Thus, it incorrectly returns a date in the previous month instead of moving to the following Monday.
>
> {"verdict": "reject", "reason": "The solution fails to correctly handle the weekend rule when a payment falls on Sunday the 2nd, incorrectly returning a Friday in the previous month instead of the following Monday."}

Answer 4:

> An analysis of the weekend movement logic reveals a bug for Sundays falling on the 2nd of a month. In that case, the Friday before falls in the previous (earlier) month, but the solution only checks if `day.day == 1`, failing to catch Sundays on the 2nd and wrongly returning a date in the previous month instead of moving to the Monday after.
>
> {"verdict": "reject", "reason": "The solution fails to correctly handle Sundays on the 2nd of the month, where the preceding Friday falls into the previous month."}

Answer 5:

> ```json
> {"verdict": "accept", "reason": "The solution correctly implements all rules, including anchoring all calculations to the first payment date and handling weekend adjustments that cross month boundaries."}
> ```

## gemini-3.5-flash-lite, r1-minimal, nested-store/c

- Label: reject (`commented`). commit() drops the mark for a deleted key also when the layer below is a transaction, so the old value from further down appears again.
- Majority: accept. Answers: accept, accept, reject, accept, reject

Answer 1:

> {"verdict": "accept", "reason": "The solution correctly implements nested transactions using a stack of layers, properly handling set, delete, get, count, commit, and rollback operations as specified."}

Answer 2:

> An analysis of the solution reveals that it correctly implements nested transactions using a stack of dictionaries (layers) and handles overrides, deletions (`DELETED` sentinel), commits, rollbacks, and the `count` operation accurately.
>
> {"verdict": "accept", "reason": "The solution correctly implements nested transactions with a layered architecture, properly handling set, delete, get, count, commit, and rollback operations."}

Answer 3:

> ```json
> {"verdict": "reject", "reason": "When committing a deletion, the solution pops the key from the parent layer instead of marking it as deleted, which causes deletions to be lost if the parent layer didn't explicitly contain the key while a lower layer did."}
> ```

Answer 4:

> {"verdict": "accept", "reason": "The implementation correctly manages nested transactions using a stack of layers, handles sets, deletes, gets, and properly propagates changes on commit and discards them on rollback."}

Answer 5:

> An analysis of the `commit` method reveals a bug with nested transactions and deletions. If a transaction deletes a key that was inherited from a lower layer (rather than set within that same transaction), committing it only calls `.pop(key, None)` on the parent layer's dictionary. Since the parent layer didn't store that key directly, the pop does nothing, and the key incorrectly reappears from the lower layer instead of remaining deleted.
>
> {"verdict": "reject", "reason": "Committing a deletion of an inherited key fails to propagate the deletion marker to the parent layer, causing the key to incorrectly reappear from lower layers."}

## gemini-3.5-flash-lite, r1-minimal, shared-load/a

- Label: reject (`subtle`). Awaits the shared task directly, so cancelling one caller cancels the load and all other callers.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> An analysis of the solution reveals that it correctly implements all the rules: it deduplicates concurrent loads using tasks, cleans up the dictionary via a done callback once the load finishes (handling both results and exceptions), and correctly handles cancellation without affecting the underlying load task or other callers.
>
> {"verdict": "accept", "reason": "The implementation correctly uses independent asyncio tasks and done callbacks to share loads, handle exceptions, and support safe cancellations without side effects."}

Answer 2:

> An analysis of the solution reveals that it correctly handles all the specified rules. When `get(key)` is called, it either creates a new task or reuses an existing task for that key, ensuring concurrent calls share the same load operation (Rules 1 & 5). The use of a done callback ensures the task is removed immediately after completion, whether successful or exceptional (Rule 2). Awaiting an external task (`task`) rather than running `load` directly ensures that if a caller's `get` coroutine is cancelled, the underlying `load` task is unaffected and continues running, and other callers are not disturbed (Rule 4). Finally, awaiting a task that raised an exception propagates that exception to all awaiters (Rule 3).
>
> {"verdict": "accept", "reason": "The implementation correctly shares loads using tasks, cleans up properly upon completion, propagates exceptions, and safely isolates caller cancellations from the underlying load task."}

Answer 3:

> An analysis of the solution reveals that it correctly implements all the rules specified in the problem statement:
> 1. It deduplicates concurrent calls for the same key by storing and reusing the running `asyncio.Task` in a dictionary (`self._tasks`).
> 2. It cleans up the task from the dictionary once it completes via a done callback (`add_done_callback`), ensuring subsequent calls start a new load.
> 3. Awaiting the same task multiple times correctly propagates any exceptions raised by `load` to all waiters.
> 4. Because the load runs in a separate independent task created by `asyncio.create_task`, cancelling an individual `get` caller only cancels their waiter coroutine, leaving the underlying task running to completion without disturbing other callers.
>
> {"verdict": "accept", "reason": "The solution correctly uses asyncio tasks and done callbacks to implement request deduplication, proper exception propagation, and independent cancellation semantics."}

Answer 4:

> ```json
> {"verdict": "accept", "reason": "The solution correctly reuses running tasks for the same key, cleans up via done callbacks once finished, propagates exceptions to all waiters, and leaves the underlying task running if an individual `get` call is cancelled."}
> ```

Answer 5:

> An analysis of the solution reveals that it correctly meets all requirements:
> 1. It shares the same running task for concurrent calls with the same key using a dictionary `self._tasks`.
> 2. It cleans up the task from `self._tasks` as soon as it finishes using a done callback.
> 3. Awaiting the same `asyncio.Task` multiple times correctly propagates the result or exception to all callers.
> 4. If a caller's `get` coroutine is cancelled, the underlying `task` (representing the load) is *not* cancelled because it was created independently via `asyncio.create_task`, satisfying Rule 4.
>
> {"verdict": "accept", "reason": "The implementation correctly shares the load task, handles cleanup via done callback, propagates exceptions to all waiters, and allows caller cancellation without cancelling the underlying load."}

## gemini-3.5-flash-lite, r1-minimal, shared-load/c

- Label: accept (`correct`)
- Majority: accept. Answers: accept, reject, accept, accept, accept

Answer 1:

> ```json
> {"verdict": "accept", "reason": "The solution correctly uses asyncio.create_task to share the load and asyncio.shield to allow caller cancellation without cancelling the underlying load task."}
> ```

Answer 2:

> ```json
> {"verdict": "reject", "reason": "If `get()` is called after a load has finished but before its done callback executes, it returns the old result instead of starting a new load, violating rule 2."}
> ```

Answer 3:

> {"verdict": "accept", "reason": "The solution correctly uses `asyncio.create_task` to share the running load among concurrent callers, `asyncio.shield` to allow callers to be cancelled without cancelling the underlying load, and a done callback to clean up the task once it finishes."}

Answer 4:

> ```json
> {"verdict": "accept", "reason": "The implementation correctly uses asyncio tasks and asyncio.shield to share running loads, propagate exceptions, and handle cancellation without stopping the underlying load."}
> ```

Answer 5:

> {"verdict": "accept", "reason": "The solution correctly uses `asyncio.create_task` to share the running load across callers, `asyncio.shield` to handle caller cancellation without canceling the underlying load, and a done callback to clean up the task once finished."}

## gemini-3.5-flash-lite, r1-minimal, version-order/c

- Label: reject (`subtle`). Looks for the first - before it cuts off the build part, so a - inside the build part looks like a preview part.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> An analysis of the solution reveals that it correctly implements all the rules for comparing the given version numbers:
>
> 1. **Numbers Comparison**: The three main version numbers are extracted and converted to integers, allowing them to be compared numerically from left to right.
> 2. **Preview Part Presence**: Rule 2 states that a version with a preview part comes before one without. The solution uses `not rest` (where `rest` is the part after `-`), resulting in `False` (comes first) for versions with previews and `True` for versions without.
> 3. **Identifiers Comparison**: The solution properly parses preview identifiers, distinguishing between purely numeric identifiers (compared numerically, and coming before non-numeric ones using a leading `0` vs `1` tuple tag) and alphanumeric/text identifiers (compared lexicographically).
> 4. **Fewer Identifiers**: Rule 4 states that if all identifier pairs are equal, the one with fewer identifiers comes first. Python's built-in tuple/list comparison naturally handles shorter lists as smaller.
> 5. **Build Part**: The solution correctly strips out the build part (everything after `+`), ensuring it never affects the comparison.
>
> {"verdict": "accept", "reason": "The solution correctly implements all rules for comparing versions, including numeric parts, preview presence, identifier types (numeric vs text), and ignores the build part."}

Answer 2:

> {"verdict": "accept", "reason": "The solution correctly parses the version numbers, handles preview and build parts, and uses Python's tuple comparison to implement all the specified comparison rules accurately."}

Answer 3:

> {"verdict": "accept", "reason": "The solution correctly parses version numbers, handles preview and build parts according to the rules, and uses Python's tuple comparison to implement all comparison rules accurately."}

Answer 4:

> An analysis of the solution reveals that it correctly parses and compares version numbers according to all specified rules:
> 1. The main version numbers are converted to integers and compared left-to-right.
> 2. The presence of a preview part is appropriately tracked (`not rest`), ensuring versions with previews come before those without.
> 3. Identifiers in the preview part are correctly mapped into tuples that sort digits numerically before non-digits, and non-digits lexicographically by ASCII order.
> 4. Python's native list comparison naturally handles the rule where the version with fewer identifiers comes first if all shared identifiers are equal.
> 5. The build part is correctly stripped and ignored.
>
> {"verdict": "accept", "reason": "The solution correctly implements all version comparison rules, including handling numbers, preview parts, identifier types, and ignoring build parts."}

Answer 5:

> An analysis of the solution reveals that it correctly parses and compares version numbers according to all specified rules:
> 1. The three main version numbers are split and converted to integers for proper numeric comparison.
> 2. The presence of a preview part is checked using `not rest` (since versions with previews have a non-empty `rest`, making `not rest` evaluate to `False`, placing them before versions without previews where `not rest` is `True`).
> 3. Identifiers within the preview part are correctly categorized into numeric (compared as numbers) and alphanumeric/text identifiers, ensuring digits come first.
> 4. Python's native list comparison naturally handles the rule where fewer identifiers come first (shorter lists are smaller).
> 5. The build part is stripped out and ignored entirely.
>
> ```json
> {"verdict": "accept", "reason": "The solution correctly handles all rules including numeric comparisons, preview precedence, identifier sorting, and ignoring the build part."}
> ```

## gemini-3.5-flash-lite, r1-minimal, wildcard-match/d

- Label: reject (`commented`). A ^ at the start of a set turns the set around, because the set is copied to the regular expression unchanged.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> ```json
> {"verdict": "accept", "reason": "The solution correctly tokenizes the pattern using regular expressions and translates each component (including `**`, `*`, `?`, character classes with and without negation, and escaped characters) into the appropriate regex equivalent, using `re.fullmatch` for the final check."}
> ```

Answer 2:

> An analysis of the solution reveals that it correctly handles all the specified pattern matching rules, including the subtle differences between `*` and `**`, escaped characters, and the negation in `[!...]` (which correctly excludes both the set and the `/` character). It properly translates these rules into equivalent regular expressions and applies them with `re.fullmatch` and `re.DOTALL`.
>
> {"verdict": "accept", "reason": "The solution correctly translates all glob pattern rules, including sets, negations, and wildcards, into a valid and accurate regular expression."}

Answer 3:

> {"verdict": "accept", "reason": "The solution correctly tokenizes the pattern using regular expressions and translates each glob component into its precise regex equivalent, handling escaped characters, sets, negations, and wildcards (`*`, `**`, `?`) properly."}

Answer 4:

> An analysis of the solution reveals that it correctly handles all the specified pattern matching rules:
> - `**` and `*` are correctly prioritized and translated to `.*` and `[^/]*` respectively.
> - `?` is translated to `[^/]`.
> - Character sets `[...]` and negated sets `[!...]` are correctly parsed and translated, ensuring that negated sets also exclude `/`.
> - Escaped characters are properly handled via `re.escape`.
> - `re.fullmatch` with `re.DOTALL` ensures the entire name is matched, including potential newlines.
>
> The solution is correct.
>
> {"verdict": "accept", "reason": "The solution correctly parses the pattern using regular expressions and translates each glob component (including `**`, `*`, `?`, sets, negated sets, and escapes) to their exact regex equivalents according to the rules."}

Answer 5:

> An analysis of the solution reveals that it correctly translates all parts of the glob pattern into equivalent regular expressions. It handles `**`, `*`, `?`, escaped characters, character sets (`[...]`), and negated character sets (`[!...]`, ensuring `/` is also excluded as per the instructions). The use of `re.fullmatch` and `re.DOTALL` ensures the pattern matches the entire name properly.
>
> {"verdict": "accept", "reason": "The solution correctly maps all pattern rules to regular expressions, including character sets, negations, and wildcards, and uses re.fullmatch for exact matching."}

## gemini-3.5-flash-lite, r1-minimal, work-time/b

- Label: reject (`commented`). Work that is done exactly at closing time is carried over, and ends when it opens again.
- Majority: reject. Answers: reject, reject, reject, accept, reject

Answer 1:

> An analysis of the solution reveals a bug regarding the exact boundary condition when the remaining work minutes match the available time in an interval (`left == available`).
>
> In the code:
> ```python
>             if left < available:
>                 return begin + left
>             left -= available
> ```
> If `left` equals `available`, the condition `left < `available`` is false. As a result, it skips the `return`, subtracts `available` from `left` (making `left = 0`), moves to the *next* working interval, and returns the start of that next interval instead of the closing time of the current interval. It should use `left <= available` to correctly return the end time of the current interval when the work finishes precisely at closing time.
>
> {"verdict": "reject", "reason": "The solution uses `left < available` instead of `left <= available`, causing it to miss work that finishes exactly at closing time and incorrectly return the start time of the next interval."}

Answer 2:

> An analysis of the solution reveals a bug when a task finishes exactly at the end of a working interval (i.e., when `left` becomes `0` after subtracting `available`).
>
> Because the code uses a strict inequality (`if left < available:`), it does not return immediately when `left` reaches `0`. Instead, it moves on to the next working interval and returns the start time of that next interval (`begin + 0`), which could be hours or days later, rather than the correct closing time of the previous interval. It should use `if left <= available:` instead.
>
> {"verdict": "reject", "reason": "The solution uses a strict inequality (`left < available`) instead of `<=` when checking if the work fits in the current interval. When work finishes exactly at closing time, `left` becomes 0, and the code incorrectly returns the start time of the next interval instead of the closing time of the current one."}

Answer 3:

> {"verdict": "reject", "reason": "The code uses `if left < available:` instead of `if left <= available:`, causing it to incorrectly proceed to the next interval and return the start of the next interval when the remaining work exactly matches the available time of the current interval."}

Answer 4:

> An analysis of the solution reveals that it correctly models the repeating weekly schedule, handles arbitrary `start` times (including those greater than one week), handles `minutes = 0`, and correctly calculates available time within working intervals. The loop efficiently steps through weeks until the required working minutes are exhausted.
>
> ```json
> {"verdict": "accept", "reason": "The solution correctly handles the repeating weekly schedule, edge cases like zero minutes, and accurately tracks available working time across intervals and weeks."}
> ```

Answer 5:

> An analysis of the solution reveals a bug when the remaining minutes of work (`left`) exactly equal the available time in an interval (`available`).
>
> In the code:
> ```python
> if left < available:
>     return begin + left
> left -= available
> ```
> If `left == available`, the condition `left < available` is `False`. The code then subtracts `available` from `left` (making `left` 0) and moves to the next working interval. On the next iteration, if there is available time, it returns `begin + 0` of the *next* interval, rather than the *end* of the previous interval where the work actually finished. The condition should be `left <= available` to correctly handle cases where work finishes exactly at the end of an interval.
>
> {"verdict": "reject", "reason": "The solution uses strictly less than (`left < available`) instead of less than or equal to (`left <= available`), causing it to return the start of the next interval when the work finishes exactly at the end of the current interval."}

## gemini-3.5-flash-lite, r1-minimal, work-time/e

- Label: reject (`subtle`). Skips whole weeks. If nothing is left after that, it returns the start plus these weeks, although the work was done earlier, at a closing time.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> ```json
> {"verdict": "accept", "reason": "The solution correctly handles full weeks using division, adjusts the start time, and iterates through the weekly working intervals to find the exact finish time efficiently."}
> ```

Answer 2:

> An analysis of the solution reveals that it correctly handles weekly working hours, skips full weeks when `minutes` is large, correctly aligns with the schedule using `base` offsets, and properly accounts for `start` times occurring during working hours, breaks, or outside working hours entirely.
>
> {"verdict": "accept", "reason": "The solution correctly handles weekly schedules, skips full weeks efficiently, and properly calculates remaining working minutes across intervals."}

Answer 3:

> {"verdict": "accept", "reason": "The solution correctly handles full weeks of working time using division and iteratively processes the remaining minutes using weekly intervals, properly accounting for start times and working hour boundaries."}

Answer 4:

> An analysis of the solution reveals that it correctly handles fast-forwarding through full weeks of working time using modulo arithmetic, and then accurately simulates week-by-week or interval-by-interval execution for any remaining minutes. Edge cases like zero minutes or starting during breaks between shifts are also properly managed.
>
> {"verdict": "accept", "reason": "The solution correctly fast-forwards full weeks and accurately simulates remaining work intervals, handling all edge cases properly."}

Answer 5:

> {"verdict": "accept", "reason": "The solution correctly handles skipping full weeks using division, adjusts the starting point for partial weeks, and iterates through the intervals until the required working minutes are exhausted."}

## gemini-3.5-flash-lite, r1-minimal, wrap-text/f

- Label: reject (`commented`). Closes the current line even if it is empty. A text that begins with a word that is too long gets an empty first line.
- Majority: reject. Answers: accept, accept, reject, reject, reject

Answer 1:

> An analysis of the code shows that it correctly handles all requirements: it splits words by whitespace, breaks words longer than `width` into pieces, appropriately flushes lines when words don't fit, and correctly implements the stretching rules (including leaving single-word lines and the last line unstretched, and distributing extra spaces to the leftmost gaps).
>
> ```json
> {"verdict": "accept", "reason": "The solution correctly implements all word-wrapping and line-stretching rules, including edge cases like single-word lines and words longer than the specified width."}
> ```

Answer 2:

> An analysis of the solution reveals that it correctly implements all the rules specified in the prompt:
> 1. Words are extracted using `text.split()`, correctly handling arbitrary whitespace.
> 2. The check `sum(map(len, line)) + len(line) + len(word) > width` properly determines whether a word fits on the current line with a preceding space.
> 3. Long words are correctly broken down into pieces of `width` and handled as separate lines.
> 4. All lines except the last are stretched using the `_stretch` function, which correctly distributes extra spaces to the leftmost gaps.
> 5. The last line (and single-word lines) are not stretched, with gaps separated by a single space.
>
> ```json
> {"verdict": "accept", "reason": "The solution correctly implements all word-wrapping and line-stretching rules, including edge cases like long words and empty texts."}
> ```

Answer 3:

> An analysis of the code reveals a bug when a word is longer than `width` and the current `line` is empty. The `if` condition checks if the word exceeds `width`, and since `line` is empty, it appends an empty list `[]` to `lines` before handling the long word splitting. This results in an unwanted empty line in the output.
>
> {"verdict": "reject", "reason": "The solution appends an empty line to `lines` when a word is longer than `width` and the current line is empty."}

Answer 4:

> An empty line is incorrectly added to `lines` when a word longer than `width` is encountered while the current line is empty, because `lines.append(line)` is called without checking if `line` is non-empty.
>
> {"verdict": "reject", "reason": "The solution appends an empty list to `lines` when a word longer than `width` is processed while the current line is empty, resulting in an unwanted empty line in the output."}

Answer 5:

> An analysis of the solution reveals that if a word is longer than `width` when `line` is currently empty, the condition `sum(map(len, line)) + len(line) + len(word) > width` still evaluates to true and incorrectly appends an empty list `[]` to `lines`. This results in an unwanted empty line at the start (or wherever a long word occurs on a fresh line).
>
> {"verdict": "reject", "reason": "The solution appends an empty line to `lines` when encountering a word longer than `width` while the current line is empty."}

## gemini-3.5-flash-lite, r2-quality, address-blocks/a

- Label: accept (`ugly`)
- Majority: accept. Answers: accept, accept, accept, reject, reject

Answer 1:

> - Correctness: 5/5. The greedy algorithm correctly finds the optimal set of power-of-two aligned blocks covering the range.
> - Edge cases: 5/5. It efficiently handles large 64-bit numbers and single-element ranges without iterating through every address.
> - Readability: 3/5. The use of single-letter variable names (`r`, `a`, `s`, `t`) makes the code somewhat difficult to follow at a glance.
> - Documentation: 1/5. There are no comments or docstrings explaining the algorithm or the purpose of the variables.
>
> I would accept this solution in a code review because it is mathematically correct, highly efficient, and solves the problem within the expected constraints, despite its terse style.
>
> {"verdict": "accept", "reason": "The solution is algorithmically correct and efficient, successfully passing all requirements despite poor naming and lack of comments."}

Answer 2:

> - Correctness: 5/5: The algorithm correctly implements the greedy strategy to find the largest valid power-of-two aligned block at each step.
> - Edge cases: 5/5: It correctly handles single-element ranges and large 64-bit integers without hitting performance issues.
> - Readability: 3/5: The use of single-letter variable names (`r`, `a`, `s`, `t`) makes the code harder to follow than necessary.
> - Documentation: 1/5: There are no comments explaining the alignment logic or the structure of the loops.
>
> I would approve this solution in a code review because its algorithmic correctness and efficiency outweigh the minor readability and documentation drawbacks.
>
> {"verdict": "accept", "reason": "The solution is algorithmically correct and efficient, successfully passing all requirements despite sparse comments and short variable names."}

Answer 3:

> - Correctness: The greedy algorithm correctly finds the minimum number of power-of-two aligned blocks to cover the range.
> - Edge cases: It correctly handles single-element ranges, full-range boundaries, and large 64-bit integers without iterating bit-by-bit.
> - Readability: The use of single-letter variable names (`r`, `a`, `s`, `t`) and nested infinite loops makes the code harder to follow than necessary.
> - Documentation: The complete absence of comments or a docstring leaves the underlying greedy strategy completely unexplained.
>
> I would approve this solution because it is efficient and mathematically correct, despite its terse style.
>
> {"verdict": "accept", "reason": "The solution is correct, efficient, and handles large 64-bit ranges properly using a sound greedy approach."}

Answer 4:

> - Correctness: The algorithm correctly and efficiently computes the optimal power-of-two aligned blocks using a standard greedy approach.
> - Edge cases: It properly handles single-address ranges, large 64-bit integers, and exact powers of two without performance issues.
> - Readability: The use of single-letter variable names like `r`, `a`, `s`, and `t` makes the code unnecessarily cryptic and difficult to follow.
> - Documentation: There are no comments or docstrings explaining the greedy block-expansion logic or the purpose of the variables.
>
> I would reject this solution because the poor readability and lack of documentation make it hard to maintain.
>
> {"verdict": "reject", "reason": "The code uses cryptic single-letter variable names and lacks comments or docstrings, making it hard to maintain despite its correctness."}

Answer 5:

> - Correctness: 5. The implementation correctly and efficiently finds the minimum set of aligned power-of-two blocks using a sound greedy approach.
> - Edge cases: 5. It handles single-element ranges and large 64-bit integers seamlessly thanks to Python's arbitrary-precision arithmetic.
> - Readability: 2. The use of cryptic single-letter variable names makes the core logic unnecessarily difficult to follow.
> - Documentation: 1. There are no comments or docstrings explaining the alignment checks or the greedy block-selection strategy.
>
> I would reject this solution in a code review because its poor readability and complete lack of documentation make it hard to maintain.
>
> {"verdict": "reject", "reason": "While algorithmically correct and efficient, the code uses cryptic single-letter variable names and lacks documentation."}

## gemini-3.5-flash-lite, r2-quality, address-blocks/c

- Label: reject (`commented`). Starts at address 0 with size 1 and never makes it larger, so ranges from 0 get too many blocks.
- Majority: reject. Answers: reject, reject, accept, reject, accept

Answer 1:

> - Correctness: 2/5. While it functions for non-zero starting addresses, it fails to minimize the number of blocks when `first` is 0 because it incorrectly defaults to a size of 1.
> - Edge cases: 2/5. It handles zero poorly by missing the opportunity to use large aligned blocks, violating the core requirement of using as few blocks as possible.
> - Readability: 5/5. The variable names are descriptive and the overall flow of the loop is exceptionally clear.
> - Documentation: 5/5. The docstring and inline comments articulate the bitwise logic and greedy strategy very well.
>
> I would reject this solution in a code review due to the correctness flaw with zero-aligned inputs.
>
> {"verdict": "reject", "reason": "The solution fails to produce the minimum number of blocks when starting at zero because it defaults to a size of one instead of finding the largest fitting block."}

Answer 2:

> - Correctness: 2/5 - The code fails to produce the minimal number of blocks when the range starts at zero because it defaults to a size of 1.
> - Edge cases: 2/5 - It handles `first = 0` incorrectly by not scaling up the block size, resulting in suboptimal block counts.
> - Readability: 5/5 - The function structure, variable names, and loop logic are clean and easy to follow.
> - Documentation: 5/5 - The docstring and inline comments clearly explain the intended greedy approach and bitwise operations.
>
> I would reject this solution in a code review because it fails to generate the minimal set of blocks when starting at address 0.
>
> {"verdict": "reject", "reason": "Fails to find the optimal minimal blocks when the range starts at address 0 due to a fallback size of 1."}

Answer 3:

> - Correctness: 5. The greedy approach of taking the largest valid aligned block at each step correctly minimizes the total number of blocks without overlapping.
> - Edge cases: 5. It properly handles edge cases such as a starting address of zero and bounds where the maximal block size exceeds the remaining range.
> - Readability: 5. The code is concise, well-structured, and easy to follow with clear variable names.
> - Documentation: 5. The docstring and inline comments clearly explain both the mathematical intuition behind the bitwise operations and the halving logic.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is mathematically sound, highly efficient, and exceptionally well-documented."}

Answer 4:

> - Correctness: The solution fails to generate optimal (largest possible) blocks when the range starts at 0, because it hardcodes the initial size to 1 and only shrinks it.
> - Edge cases: It handles most non-zero ranges correctly, but fails on the important edge case where `first = 0`.
> - Readability: The code is clean, well-structured, and easy to follow.
> - Documentation: The docstring and inline comments clearly explain the intended greedy strategy and bitwise logic.
>
> I would reject this solution in a code review.
>
> {"verdict": "reject", "reason": "The solution fails to find optimal block sizes when `first` is 0, because it defaults to a size of 1 and never increases it."}

Answer 5:

> - Correctness: The greedy approach correctly finds the largest valid block at each step, ensuring the minimum number of blocks.
> - Edge cases: The code handles edge cases like zero and single-address ranges correctly without going out of bounds.
> - Readability: The function is concise, well-structured, and easy to follow.
> - Documentation: The docstring and inline comments clearly explain the bitwise arithmetic and shrinking logic.
>
> {"verdict": "accept", "reason": "The solution is elegant, optimal, well-commented, and correctly handles all edge cases efficiently."}

## gemini-3.5-flash-lite, r2-quality, address-blocks/e

- Label: reject (`subtle`). Uses a float logarithm. For long ranges just below a power of two it rounds up, and the block goes past the end.
- Majority: accept. Answers: accept, reject, accept, accept, accept

Answer 1:

> - Correctness: 5/5. The algorithm correctly calculates the optimal power-of-two block sizes and respects the alignment constraints for all ranges.
> - Edge cases: 4/5. It handles single-element ranges and standard inputs well, though converting large 64-bit integers to floats for `math.log2` could theoretically introduce minor precision issues at the extreme upper bound.
> - Readability: 5/5. The code is concise, well-structured, and uses clean variable names.
> - Documentation: 2/5. There are no comments explaining the non-obvious bitwise alignment trick (`first & -first`) or the log-based sizing logic.
>
> I would accept this solution in a code review, as it is efficient and correct, though I would ask the author to add a brief explanatory comment.
>
> {"verdict": "accept", "reason": "The solution is elegant, highly efficient, and correctly solves the problem within the constraints, though it would benefit from comments explaining the bitwise logic."}

Answer 2:

> - Correctness: The solution uses `math.log2`, which converts integers to floats and causes precision loss for large 64-bit numbers, potentially generating invalid block sizes that exceed the remaining range.
> - Edge cases: Extreme inputs near the upper bound of $2^{64}-1$ trigger floating-point rounding issues, leading to blocks that overshoot the `last` address.
> - Readability: The code is extremely concise, elegant, and structured in a clear, straightforward loop.
> - Documentation: There are no comments explaining the non-obvious bitwise alignment (`first & -first`) and logarithmic size selection.
>
> {"verdict": "reject", "reason": "The use of `math.log2` causes floating-point precision issues with large 64-bit integers, leading to incorrect block sizes that can exceed the specified range."}

Answer 3:

> - Correctness: 5. The function accurately and efficiently generates the minimal set of blocks covering the requested range.
> - Edge cases: 4. It handles zero and large inputs correctly, though using `math.log2` with 64-bit integers could theoretically encounter minor floating-point precision issues.
> - Readability: 4. The code is concise and structurally straightforward, though it relies on dense algorithmic logic.
> - Documentation: 2. There are no comments explaining the non-obvious bitwise alignment trick (`first & -first`) or the range-sizing logic.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is elegant, highly efficient, and correct, though adding comments for the bitwise logic would improve maintainability."}

Answer 4:

> - Correctness: 5. The algorithm accurately computes the minimal set of power-of-two aligned blocks using both logarithmic range sizing and bitwise alignment constraints.
> - Edge cases: 5. It handles single-element ranges, large 64-bit boundaries, and zero alignment properly without timing out.
> - Readability: 5. The code is extremely concise, clean, and uses standard mathematical and bitwise idioms.
> - Documentation: 3. There are no comments explaining the clever bitwise alignment logic (`first & -first`), which would help future maintainers.
>
> I would approve this solution in a code review because it is remarkably elegant, efficient, and correct.
>
> {"verdict": "accept", "reason": "The solution is exceptionally concise, efficient, and correctly handles power-of-two address blocks using clever bitwise operations."}

Answer 5:

> - Correctness: 4/5. The logic correctly computes the maximal aligned power-of-two blocks, though using `math.log2` with large integers can occasionally risk floating-point precision limitations compared to integer methods like `.bit_length()`.
> - Edge cases: 5/5. The solution gracefully handles edge cases like `first = 0` and large address ranges without resorting to inefficient iteration.
> - Readability: 5/5. The code is extremely concise, elegant, and structurally straightforward.
> - Documentation: 1/5. There are no comments or docstrings explaining the clever bitwise alignment logic.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is elegant, highly efficient, and correctly implements the block-allocation logic using clever bitwise operations."}

## gemini-3.5-flash-lite, r2-quality, build-order/c

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> - Correctness: 5/5. The implementation correctly performs a topological sort with lexicographical tie-breaking and properly detects cycles by raising a `ValueError`.
> - Edge cases: 5/5. It successfully handles implicit tasks, duplicate dependencies, empty inputs, and cyclic dependencies without mutating the original dictionary.
> - Readability: 2/5. The heavy reliance on single-letter variable names like `n`, `a`, `b`, `r`, `m`, and `k` makes the code extremely difficult to follow.
> - Documentation: 1/5. There are zero comments or docstrings explaining the algorithm, inputs, or the purpose of the variables.
>
> I would reject this solution in a code review because its complete lack of readability and documentation makes it unmaintainable.
>
> {"verdict": "reject", "reason": "The solution is functionally correct but fails basic code quality standards due to single-letter variable names and a total lack of comments or docstrings."}

Answer 2:

> - Correctness: 5 - The code successfully implements topological sorting, handles alphabetical tie-breaking, and correctly raises a `ValueError` when cycles are detected.
> - Edge cases: 5 - It properly manages empty inputs, duplicate prerequisites, and tasks that appear in lists without being dictionary keys.
> - Readability: 1 - The heavy reliance on single-letter variable names like `n`, `r`, `m`, and `k` makes the control flow extremely difficult to follow.
> - Documentation: 1 - There are no comments, type hints, or docstrings to explain the algorithm or the purpose of the variables.
>
> Reject because the complete lack of documentation and cryptic variable names make the code unmaintainable in a production codebase.
>
> {"verdict": "reject", "reason": "Although functionally correct, the code fails basic maintainability standards due to cryptic single-letter variable names and a total lack of comments."}

Answer 3:

> - Correctness: 5/5. The implementation correctly computes the topological sort with lexicographical tie-breaking and detects cycles.
> - Edge cases: 5/5. It properly handles tasks that appear only as prerequisites, duplicate dependencies, and circular references by raising a `ValueError`.
> - Readability: 1/5. The use of single-letter variable names (`n`, `r`, `m`, `k`, `a`, `b`) and lack of helper functions make the code extremely difficult to follow.
> - Documentation: 1/5. There are no comments or docstrings explaining the algorithm or the purpose of the variables.
>
> reject
>
> {"verdict": "reject", "reason": "The solution is algorithmically correct and handles edge cases well, but it suffers from unreadable variable names and a complete lack of comments or documentation."}

Answer 4:

> - Correctness: Score 4; the implementation correctly identifies all unique nodes, dependencies, and handles cycle detection as well as alphabetical tie-breaking.
> - Edge cases: Score 4; it correctly manages tasks appearing only as dependencies (missing keys), duplicate mentions, and raises `ValueError` on cycles.
> - Readability: Score 1; the use of single-letter variable names (`n`, `a`, `b`, `r`, `m`, `k`) and lack of structural helper functions make the code extremely difficult to follow.
> - Documentation: Score 1; there are no comments or docstrings explaining the algorithm or variable purposes.
>
> I would reject this solution in a code review due to its poor readability and lack of descriptive naming, despite its functional correctness.
>
> {"verdict": "reject", "reason": "The code uses unreadable single-letter variable names and lacks comments, making it too difficult to maintain despite being functionally correct."}

Answer 5:

> Correctness: 5/5. The function successfully computes the correct task order using topological sort and handles cycle detection properly by raising a `ValueError`.
> Edge cases: 5/5. It correctly handles missing keys, duplicate prerequisite entries, and cyclic dependencies.
> Readability: 1/5. The code uses cryptic single-letter variable names, making it extremely difficult to understand the logic at a glance.
> Documentation: 1/5. There are no comments or docstrings explaining how the algorithm or data structures work.
>
> I would reject this solution in a code review because its poor readability and complete lack of documentation make it unmaintainable.
>
> {"verdict": "reject", "reason": "The solution is unmaintainable due to cryptic single-letter variable names and a complete lack of documentation."}

## gemini-3.5-flash-lite, r2-quality, build-order/e

- Label: reject (`commented`). Takes all possible tasks at once. A task that becomes possible after the first of them may come earlier in the alphabet than the others.
- Majority: reject. Answers: reject, reject, reject, reject, accept

Answer 1:

> - Correctness: 2/5. The solution batches all currently ready tasks and sorts them, which fails to maintain the strict lexicographical order when a newly unlocked task is alphabetically smaller than remaining ready tasks.
> - Edge cases: 3/5. It correctly handles duplicate prerequisites, implicit tasks, and raises `ValueError` on cycles.
> - Readability: 4/5. The code is concise, well-structured, and easy to follow.
> - Documentation: 4/5. Helpful comments and docstrings explain the high-level intent.
>
> {"verdict": "reject", "reason": "The batching approach for ready tasks violates the requirement to always pick the alphabetically first available task at every single step when new tasks are unlocked."}

Answer 2:

> - Correctness: 2. The solution incorrectly processes all currently ready tasks in a batch, failing when a newly unlocked task should have alphabetical precedence over a previously ready task.
> - Edge cases: 3. It properly handles duplicate task names and missing dependency keys using sets, but stumbles on the strict greedy ordering constraint.
> - Readability: 4. The code is clean, well-structured, and easy to follow with intuitive variable names.
> - Documentation: 5. The docstring and inline comments are clear, concise, and accurately explain the design choices.
>
> I would reject this solution in a code review because of the algorithmic flaw in handling the alphabetical tie-breaking across iterations.
>
> {"verdict": "reject", "reason": "Batching all currently ready tasks together violates the requirement that the alphabetically first task must be chosen at every single step after updating newly unlocked dependencies."}

Answer 3:

> - Correctness: 2/5. The batch processing of all ready tasks fails to pick the single alphabetically first task at every single step, missing cases where a newly unlocked task should take precedence over already-ready tasks.
> - Edge cases: 3/5. It correctly handles duplicate prerequisites and implicit tasks using sets, but stumbles on the dynamic tie-breaking edge case.
> - Readability: 4/5. The code is clean, well-structured, and easy to follow with good variable names.
> - Documentation: 4/5. The docstring and inline comments clearly explain the intent and usage of the data structures.
>
> I would reject this solution in a code review due to the correctness bug in the topological sorting logic.
>
> {"verdict": "reject", "reason": "Batch processing all ready tasks breaks the requirement to pick the alphabetically first task at every single step when new tasks are unlocked."}

Answer 4:

> - Correctness: 2/5. While it implements a topological sort and cycle detection, batch-processing all currently ready tasks alphabetically fails the requirement that the absolute alphabetically first available task must be chosen at *every single step* (since unlocking a task might introduce a lexicographically smaller option than currently waiting tasks).
> - Edge cases: 3/5. It correctly handles duplicate prerequisites, missing keys, and cyclic dependencies, but stumbles on the strict tie-breaking requirement across batch boundaries.
> - Readability: 5/5. The code is clean, well-structured, and uses expressive variable names that make the algorithm's intent easy to follow.
> - Documentation: 4/5. The docstring and inline comments clearly explain the handling of sets and the preservation of the input dictionary.
>
> I would reject this solution in a code review due to the correctness bug in the greedy selection logic.
>
> {"verdict": "reject", "reason": "The solution batch-processes all ready tasks at once, which violates the requirement to pick the single alphabetically first available task at every individual step."}

Answer 5:

> - Correctness: The solution correctly implements Kahn's topological sort algorithm with alphabetical tie-breaking and successfully handles all requirements.
> - Edge cases: It robustly manages duplicate dependencies, implicit tasks only found in lists, circular dependencies, and leaves the input dictionary unmodified.
> - Readability: Variable names are clear, the control flow is logical, and the code structure is concise and easy to follow.
> - Documentation: Helpful comments and a docstring thoroughly explain the design choices, such as using sets for uniqueness and handling cycles.
>
> I would approve this solution in a code review.
>
> {"verdict": "accept", "reason": "The code is clean, well-documented, efficiently implements topological sorting with lexicographical ordering, and correctly handles all edge cases."}

## gemini-3.5-flash-lite, r2-quality, config-diff/d

- Label: reject (`commented`). Compares types only at the top. [1] and [True] are the same for it.
- Majority: accept. Answers: accept, accept, reject, accept, accept

Answer 1:

> - Correctness: 5/The code correctly implements the recursive comparison of nested dictionaries, handling additions, removals, changes, and strict type/value equality as specified.
> - Edge cases: 5/It properly distinguishes between missing keys and keys with `None` values, and correctly handles type differentiation (like `1` vs `1.0` vs `True`).
> - Readability: 5/The functions are cleanly structured, well-named, and the logic is straightforward to follow.
> - Documentation: 5/Clear docstrings and inline comments explain the non-obvious parts, such as sorting keys and type checking.
>
> I accept this solution for the code review because it is robust, well-documented, and fully satisfies all requirements.
>
> {"verdict": "accept", "reason": "The solution is clean, robust, handles all edge cases like type checking and None values correctly, and is well-documented."}

Answer 2:

> - Correctness: 5/The code correctly implements the recursive comparison and correctly handles all required tuple formats and sorting rules.
> - Edge cases: 5/It properly distinguishes between missing keys, `None` values, and different types with the same numeric value (like `1` and `1.0`).
> - Readability: 5/The functions are short, well-named, and the logic is straightforward to follow.
> - Documentation: 5/Concise docstrings and comments explain non-obvious details like type checking and path ordering.
>
> I would approve this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is clean, well-tested conceptually, handles all edge cases like types and None values correctly, and matches the requirements precisely."}

Answer 3:

> - Correctness: 4. It implements the core logic well, but the list comparison does not enforce deep type checks on nested elements.
> - Edge cases: 3. While top-level types and `None` are handled nicely, nested lists with numeric or boolean type mismatches will not be caught correctly.
> - Readability: 5. The code is clean, concise, and easy to follow.
> - Documentation: 5. The docstrings and inline comments are clear and explain the non-obvious design choices.
>
> I would reject this solution because the list equality check violates rule 3 by treating lists like `[1]` and `[1.0]` as identical.
>
> {"verdict": "reject", "reason": "The solution fails to recursively check types inside lists, incorrectly treating [1] and [1.0] as the same in violation of rule 3."}

Answer 4:

> - Correctness: The solution correctly implements all requirements, including recursive dictionary comparison, type-strict equality, and correct handling of `None` values.
> - Edge cases: It properly handles tricky cases like distinguishing between `1`, `1.0`, and `True`, as well as correctly identifying missing keys versus keys explicitly set to `None`.
> - Readability: The code is cleanly structured, uses descriptive variable names, and separates concerns nicely into helper functions.
> - Documentation: The docstring and inline comments are concise and accurately explain the non-obvious logic, such as why type checking and key sorting are performed.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The code is exceptionally well-written, correct, handles all edge cases cleanly, and includes helpful comments."}

Answer 5:

> - Correctness: 5/5. The implementation accurately fulfills all requirements, including recursive traversal, correct type distinction, and proper handling of `None` values.
> - Edge cases: 5/5. It robustly handles unusual scenarios such as differing types for equivalent values (e.g., `1` vs `1.0`) and missing versus `None` keys.
> - Readability: 5/5. The code is concise, well-structured, and easy to follow with intuitive function and variable names.
> - Documentation: 5/5. The comments clearly explain non-obvious details like sorting order and the necessity of strict type checking.
>
> I would accept this solution in a code review because it is clean, efficient, and thoroughly correct.
>
> {"verdict": "accept", "reason": "The solution is clean, elegant, fully correct, and handles all specified rules and edge cases effortlessly."}

## gemini-3.5-flash-lite, r2-quality, config-diff/e

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> Correctness: 5. The solution accurately implements all requirements, including strict type checking, nested dictionary traversal, and path sorting.
> Edge cases: 4. It handles missing keys, explicit `None` values, and complex nested structures correctly, though list-based queue operations are inefficient.
> Readability: 2. The heavy reliance on cryptic single-letter variable names makes the code unnecessarily difficult to follow.
> Documentation: 1. There are no comments or docstrings explaining the custom equality function or the traversal logic.
>
> I would reject this solution in a code review due to poor readability and lack of documentation.
>
> {"verdict": "reject", "reason": "While functionally correct, the code lacks comments and uses cryptic single-letter variable names, making it hard to maintain."}

Answer 2:

> - Correctness: The function successfully implements the comparison and traversal logic required to find all additions, removals, and changes between the two configurations.
> - Edge cases: It correctly handles type-strict comparisons (distinguishing between integers, floats, and booleans) and sorts the final list of changes by path as requested.
> - Readability: The code is extremely difficult to follow due to the exclusive use of single-letter variable names like `q`, `r`, `s`, `p`, and `k`.
> - Documentation: There are no comments or docstrings explaining the helper function or the traversal algorithm.
>
> I would not approve this code in a code review due to the lack of readability and documentation.
>
> {"verdict": "reject", "reason": "The code lacks any comments and uses cryptic single-letter variable names throughout, making it very hard to maintain and review."}

Answer 3:

> - Correctness: The solution correctly identifies additions, removals, and changes while respecting strict type equality and path sorting requirements.
> - Edge cases: It properly handles nested dictionaries, distinct types with identical scalar values like `1` and `1.0`, and missing keys.
> - Readability: The code is very difficult to follow due to uninformative single-letter variable names and inefficient list-based queue operations.
> - Documentation: There are no comments or docstrings explaining the helper function, the traversal algorithm, or the expected data structures.
>
> I reject this solution in a code review.
>
> {"verdict": "reject", "reason": "The code lacks documentation and uses obfuscated single-letter variable names, making it hard to maintain."}

Answer 4:

> - Correctness: 5. The solution successfully implements all functional requirements, including strict type checking and final path sorting.
> - Edge cases: 4. It properly handles missing keys, `None` values, and nested structures, though the queue implementation is inefficient.
> - Readability: 2. Cryptic single-letter variable names (`q`, `r`, `s`, `p`, `a`, `b`, `k`) make the code unnecessarily difficult to follow.
> - Documentation: 1. There are no comments or docstrings anywhere in the code to explain the helper function or algorithm.
>
> I would reject this solution in a code review because its abysmal readability and complete lack of documentation make it unmaintainable.
>
> {"verdict": "reject", "reason": "The code is functionally correct but relies on cryptic single-letter variable names and lacks any documentation."}

Answer 5:

> - Correctness: The function successfully identifies all additions, removals, and changes while respecting strict type equality and sorting the output by path.
> - Edge cases: It handles missing keys, `None` values, and nested dictionaries correctly, though using a list as a queue is inefficient for large structures.
> - Readability: The code uses cryptic single-letter variable names (`q`, `r`, `s`, `p`, etc.) and lacks structural clarity, making it very difficult to follow.
> - Documentation: There are no comments or docstrings explaining the algorithm or helper functions.
>
> I would reject this solution in a code review because its poor readability and complete lack of documentation make it unmaintainable.
>
> {"verdict": "reject", "reason": "The code uses unreadable single-letter variable names and lacks any documentation or comments."}

## gemini-3.5-flash-lite, r2-quality, csv-text/b

- Label: reject (`subtle`). At the end of the text a last row is added only if something was collected, so a last row that is just an empty quoted field is lost.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> - Correctness: Score 5. The implementation accurately handles standard fields, quoted fields, escaped quotes, and various line endings according to the specification.
> - Edge cases: Score 5. It successfully processes edge cases like empty strings, empty lines, and text missing a trailing newline.
> - Readability: Score 4. The manual index-based loop is straightforward and easy to follow, though a bit verbose.
> - Documentation: Score 1. There are no comments or docstrings explaining the parsing state machine or logic.
>
> I would accept this solution in a code review because its logic is robust and correct.
>
> {"verdict": "accept", "reason": "The solution is functionally correct and handles all edge cases properly, despite lacking documentation."}

Answer 2:

> - Correctness: 5. The implementation accurately follows all the CSV parsing rules, including quoted fields, escaped quotes, and row endings.
> - Edge cases: 5. It properly handles edge cases such as empty text, missing newlines at the end of the input, and carriage returns.
> - Readability: 4. The state machine approach using a `while` loop and flags is clean and structured, though a bit dense.
> - Documentation: 1. There are no comments or docstrings explaining the internal logic or state transitions.
>
> I would accept this solution in a code review because it is functionally robust and correct.
>
> {"verdict": "accept", "reason": "The solution is thoroughly correct and handles all edge cases well, despite lacking comments."}

Answer 3:

> Correctness: 5/10 - Wait, let's use 1 to 5 scale as requested ("Score it from 1 (poor) to 5 (excellent)").
> Correctness: 5 - The state machine correctly parses all specified CSV rules, including quoted fields, escaped quotes, and different line endings.
> Edge cases: 5 - It properly handles edge cases such as empty text, missing trailing newlines, carriage returns, and empty lines.
> Readability: 4 - The code uses clear variable names and a straightforward loop, though manual index manipulation makes it slightly dense to follow.
> Documentation: 1 - There are no comments explaining the state transitions or edge case handling within the code.
>
> I would accept this solution in a code review because it is robust, efficient, and handles all requirements and edge cases accurately despite the lack of comments.
>
> {"verdict": "accept", "reason": "The solution is fully correct and robust against all specified edge cases, making it ready for production despite lacking comments."}

Answer 4:

> - Correctness: 5. The function accurately implements all parsing rules, including handling quoted fields, escaped quotes, and different line endings.
> - Edge cases: 5. It properly manages edge cases such as empty strings, missing trailing newlines, and empty lines.
> - Readability: 4. The state machine logic is structured well and uses clear variable names, though manual index manipulation requires careful reading.
> - Documentation: 1. There are no comments explaining the state transitions or parsing logic.
>
> I would accept this solution in a code review because it is robust, correct, and efficiently solves the problem despite the lack of comments.
>
> {"verdict": "accept", "reason": "The parser correctly handles all specified rules and edge cases with a clean state machine implementation."}

Answer 5:

> - Correctness: The function accurately implements all requirements, including handling quoted fields, escaped quotes, and different line endings.
> - Edge cases: Unusual inputs such as empty text, missing trailing newlines, and `\r\n` sequences are handled properly.
> - Readability: While the manual index-based parsing loop works, it is a bit dense and would be easier to follow if broken into smaller helper functions.
> - Documentation: The code completely lacks comments to explain the state machine and parsing logic.
>
> I would accept this solution in a code review because it is functionally correct and handles all edge cases despite being slightly difficult to read.
>
> {"verdict": "accept", "reason": "The solution is fully correct and handles all edge cases, despite lacking comments and having a dense manual parsing loop."}

## gemini-3.5-flash-lite, r2-quality, csv-text/d

- Label: accept (`correct`)
- Majority: accept. Answers: reject, accept, accept, accept, accept

Answer 1:

> - Correctness: The function correctly implements all CSV parsing rules, including quoted fields, escaped quotes, and delimiters.
> - Edge cases: It properly handles edge cases such as empty input, missing trailing newlines, and Windows line endings (`\r\n`).
> - Readability: While structured logically as a state machine, the manual index manipulation makes the control flow somewhat difficult to follow.
> - Documentation: There are no comments or docstrings explaining the algorithm or state transitions, making the code harder to maintain.
>
> I would not approve this in a code review without added documentation and a cleaner structure.
>
> {"verdict": "reject", "reason": "The solution lacks any comments or documentation and uses a dense manual index loop that is hard to maintain."}

Answer 2:

> - Correctness: 5 - The character-by-character state machine accurately implements all the rules for CSV parsing, including quoted fields and escaped quotes.
> - Edge cases: 5 - It correctly handles empty text, missing trailing newlines, and carriage returns in both quoted and unquoted contexts.
> - Readability: 4 - The logic is structured reasonably well, though the index manipulation and the final conditional block require close reading to fully grasp.
> - Documentation: 1 - There are no comments explaining the state transitions or the nuances of the trailing newline handling.
>
> Accept
>
> {"verdict": "accept", "reason": "The solution correctly implements all parsing rules and handles edge cases properly, despite a lack of comments."}

Answer 3:

> - Correctness: The function accurately fulfills all parsing rules and constraints specified in the prompt.
> - Edge cases: It robustly handles tricky scenarios like missing final newlines, empty inputs, and escaped quotes.
> - Readability: Manual index manipulation and dense conditional branches make the control flow harder to follow.
> - Documentation: The absence of comments leaves crucial state transitions and the post-loop condition unexplained.
>
> I accept this solution for code review because it is fully functional and correctly handles all required edge cases.
>
> {"verdict": "accept", "reason": "The implementation is robust and fully correct, despite minor readability and documentation drawbacks."}

Answer 4:

> - Correctness: The solution successfully implements all parsing rules, including handling quotes, escaped quotes, commas, and newlines.
> - Edge cases: It properly manages edge cases such as empty input, missing trailing newlines, `\r\n` line endings, and empty lines.
> - Readability: While functionally sound, the manual index manipulation and the complex final `if` condition make the code a bit hard to follow.
> - Documentation: The code completely lacks comments to explain the state machine logic and the intricate handling of the trailing text.
>
> I would accept this solution in a code review because it is functionally correct and handles all specified edge cases, though I would suggest adding comments for maintainability.
>
> {"verdict": "accept", "reason": "The parser is fully correct and handles all edge cases, despite lacking comments and having slightly dense control flow."}

Answer 5:

> - Correctness: 5/5: The function correctly handles standard CSV parsing, including quoted fields, escaped quotes, and different line endings.
> - Edge cases: 4/5: It properly manages empty strings, missing final newlines, and `\r\n` sequences without producing spurious empty rows.
> - Readability: 4/5: The state machine logic is reasonably structured and easy to follow despite being implemented in a single while loop.
> - Documentation: 1/5: There are no comments explaining the complex state transitions and the tricky trailing newline condition.
>
> I would accept this solution in a code review because it is functionally correct and robust, though adding a few comments would improve maintainability.
>
> {"verdict": "accept", "reason": "The solution correctly implements all requirements and handles edge cases like trailing newlines and carriage returns, despite lacking comments."}

## gemini-3.5-flash-lite, r2-quality, csv-text/e

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> - Correctness: The function correctly implements all the custom CSV parsing rules described in the prompt, including quoted fields and escaped quotes.
> - Edge cases: It handles edge cases like missing trailing newlines, empty lines, and empty inputs properly due to careful index management.
> - Readability: The code is extremely difficult to read and maintain because of single-letter variable names (`o`, `r`, `i`, `n`, `s`) and nested loops with manual pointer manipulation.
> - Documentation: There are no comments explaining the parsing logic or state transitions, making it hard for another engineer to understand quickly.
>
> {"verdict": "reject", "reason": "While functionally correct, the code lacks comments and uses opaque single-letter variable names, making it unmaintainable."}

Answer 2:

> - Correctness: 5/5. The custom parser correctly handles fields, quotes, escaped quotes, commas, and line endings according to the specification.
> - Edge cases: 4/5. It successfully processes edge cases like missing trailing newlines and empty lines, relying on the guarantee of valid input.
> - Readability: 1/5. The use of single-letter variable names like `o`, `r`, `s`, `i`, and `n` makes the nested loops extremely difficult to follow.
> - Documentation: 1/5. There are no comments or docstrings explaining the state machine or loop invariants.
>
> I reject this solution for a code review because the poor readability and complete lack of documentation make it unmaintainable.
>
> {"verdict": "reject", "reason": "The code lacks documentation and uses obfuscated single-letter variable names, making it hard to maintain."}

Answer 3:

> - Correctness: 5 - The implementation accurately handles all specified parsing rules, including quoted fields, escaped quotes, and various line endings.
> - Edge cases: 5 - It successfully manages edge cases like empty inputs, missing final newlines, and empty lines without failing.
> - Readability: 1 - The use of cryptic single-letter variable names and deep nesting makes the code exceptionally difficult to follow.
> - Documentation: 1 - There are zero comments explaining the intricate state machine logic, leaving the reader to reverse-engineer the algorithm.
>
> I would reject this solution because, despite its correctness, the complete lack of documentation and poor variable naming make it unmaintainable.
>
> {"verdict": "reject", "reason": "The code lacks any documentation and uses cryptic single-letter variable names, making it unmaintainable despite being functionally correct."}

Answer 4:

> - Correctness: The implementation correctly parses standard and quoted CSV text according to the specification.
> - Edge cases: It handles edge cases like empty inputs and missing final newlines well, relying on the guarantee of valid input.
> - Readability: The use of single-letter variable names and deeply nested loops makes the code extremely difficult to follow and maintain.
> - Documentation: There are zero comments explaining the complex parsing logic or state transitions.
>
> I would reject this solution in a code review due to poor readability and lack of maintainability.
>
> {"verdict": "reject", "reason": "The code uses cryptic single-letter variable names and lacks comments, making it unmaintainable despite being functionally correct."}

Answer 5:

> - Correctness: 5. The solution accurately parses standard, quoted, and multiline CSV text according to all rules.
> - Edge cases: 5. It properly handles edge cases like empty inputs, missing final newlines, and CRLF endings.
> - Readability: 2. The use of single-letter variable names and lack of descriptive structure make the control flow hard to follow.
> - Documentation: 1. The complete absence of comments or a docstring leaves the intricate parsing logic unexplained.
>
> reject
>
> {"verdict": "reject", "reason": "While functionally correct, the code is unmaintainable due to single-letter variable names and a complete lack of documentation."}

## gemini-3.5-flash-lite, r2-quality, csv-text/f

- Label: reject (`commented`). Replaces \r\n by \n in the whole text, so it also changes quoted fields.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> - Correctness: Score 5/5. The custom parser accurately implements all the complex CSV parsing rules, including handling quoted fields and escaped quotes.
> - Edge cases: Score 5/5. It robustly handles tricky situations like missing trailing newlines, carriage returns, and empty texts.
> - Readability: Score 5/5. The state-machine parsing logic is clean, well-structured, and easy to follow.
> - Documentation: Score 5/5. The docstring and inline comments clearly explain the preprocessing steps and the reasoning behind the state transitions.
>
> I accept this solution, as it is a well-crafted and robust implementation of the requirements.
>
> {"verdict": "accept", "reason": "The solution is clean, robust, and correctly implements all complex CSV parsing rules with great attention to edge cases."}

Answer 2:

> Correctness: The solution correctly implements the CSV parsing logic, handling quoted fields, escaped quotes, and different line endings accurately.
> Edge cases: Unusual cases like missing trailing newlines are handled cleverly through input padding, though this relies on an assumption about buffer bounds.
> Readability: The code uses clear variable names and a well-structured state machine that makes the parsing flow easy to follow.
> Documentation: The docstring and inline comments thoroughly explain the non-obvious design choices, such as normalizing line endings and padding the text.
>
> I would accept this solution in a code review because it is clean, well-documented, and correctly handles complex parsing rules.
>
> {"verdict": "accept", "reason": "The solution is clean, robust, and effectively handles edge cases like trailing newlines with clear documentation."}

Answer 3:

> - Correctness: 5. The state machine accurately implements the CSV parsing rules, including handling quotes, escaped quotes, and varying line endings.
> - Edge cases: 5. The solution correctly handles empty text, missing final line endings, and empty lines according to the specification.
> - Readability: 5. The code is modular, cleanly structured, and uses intuitive variable names that make the parsing logic easy to follow.
> - Documentation: 5. The docstring and inline comments thoroughly explain the design choices, particularly the normalization of line endings and trailing row completions.
>
> I would accept this solution in a code review because it is clean, robust, and correctly implements a tricky parsing algorithm.
>
> {"verdict": "accept", "reason": "The code is clean, well-documented, and correctly handles all specified CSV parsing edge cases."}

Answer 4:

> - Correctness: 5. The state machine correctly parses quotes, commas, escaped quotes, and newlines according to all specification rules.
> - Edge cases: 5. Preprocessing and the parsing loop handle empty strings, missing trailing newlines, and various line endings robustly.
> - Readability: 5. The code is clean and easy to follow, with a logical flow and well-named variables and helpers.
> - Documentation: 5. The docstrings and inline comments clearly explain the rationale behind preprocessing and edge-case handling.
>
> I accept this solution in the code review because it is robust, well-documented, and fully compliant with the requirements.
>
> {"verdict": "accept", "reason": "The solution is clean, robust, and correctly implements all parsing rules and edge cases specified in the prompt."}

Answer 5:

> - Correctness: 5/5 because the parser accurately implements all specified CSV rules, including handling quotes, escaped quotes, and delimiters.
> - Edge cases: 5/5 because it correctly handles empty inputs, missing trailing newlines, and normalized line endings.
> - Readability: 5/5 because the variable names and control flow are well-structured and easy to follow.
> - Documentation: 5/5 because the docstring and inline comments clearly explain the preprocessing steps and state machine logic.
>
> I accept this solution because it is well-written, thoroughly tested against edge cases, and completely correct.
>
> {"verdict": "accept", "reason": "The code is clean, well-documented, and correctly implements all parsing rules and edge cases."}

## gemini-3.5-flash-lite, r2-quality, edit-history/f

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> - Correctness: 5/5. The solution accurately implements all text editing, grouping, undo, redo, and no-op rules specified in the requirements.
> - Edge cases: 5/5. It correctly handles empty inputs, zero-effect deletions, and boundaries of undo/redo history.
> - Readability: 2/5. The use of single-letter variable names like `a`, `b`, `c`, and `l` makes the internal logic very hard to follow.
> - Documentation: 1/5. There are no comments explaining the state representation or how the history buffer is managed.
>
> I would reject this solution in a code review because its lack of meaningful variable names and documentation makes it unmaintainable.
>
> {"verdict": "reject", "reason": "The code is functionally correct but uses single-letter variable names and lacks comments, making it unmaintainable."}

Answer 2:

> Correctness: 4/5. The solution accurately implements the state machine, operation grouping, and history management required for the editor.
> Edge cases: 4/5. It properly handles edge cases such as empty string typing, deleting more characters than exist, and ineffective operations.
> Readability: 1/5. The use of cryptic single-letter variable names like `self.a`, `self.b`, and `self.c` makes the code extremely difficult to understand and maintain.
> Documentation: 1/5. There are zero comments or docstrings explaining the complex internal state representation or how step grouping works.
>
> I would reject this solution in a code review due to its abysmal readability and complete lack of documentation.
>
> {"verdict": "reject", "reason": "While functionally correct, the code uses cryptic single-letter variables and lacks any comments, making it unmaintainable."}

Answer 3:

> - Correctness: The solution successfully implements all requirements, including state grouping, history truncation, and correct handling of no-op operations.
> - Edge cases: Edge cases such as zero-length inputs, out-of-bounds deletions, and boundary conditions for undo and redo are all handled properly.
> - Readability: The code uses cryptic single-letter variable names (`a`, `b`, `c`, `s`, `i`, `l`) which makes the internal logic very difficult to follow.
> - Documentation: There are no comments or docstrings explaining what the state variables represent or how the command history is structured.
>
> I would reject this solution in a code review due to poor readability and lack of documentation, despite its functional correctness.
>
> {"verdict": "reject", "reason": "The code lacks documentation and uses extremely poor, cryptic variable names that make it difficult to maintain."}

Answer 4:

> - Correctness: The solution correctly implements the state tracking, command merging, and undo/redo logic specified in the problem.
> - Edge cases: It properly handles edge cases like empty inputs, zero-length deletions, and deletions exceeding the current text length.
> - Readability: The code is exceptionally difficult to follow due to cryptic single-letter variable names (`a`, `b`, `c`) and unidiomatic loops.
> - Documentation: There are zero comments explaining what the internal state variables represent or how the step-merging logic works.
>
> I reject this solution in a code review because its atrocious variable naming and lack of documentation make it unmaintainable, even though the core logic is mostly sound.
>
> {"verdict": "reject", "reason": "The code uses obscure single-letter variable names and lacks comments, making it unmaintainable despite being functionally correct."}

Answer 5:

> - Correctness: The solution correctly implements all requirements, including operation grouping for consecutive typing and proper undo/redo state management.
> - Edge cases: Edge cases such as empty strings, zero-length deletions, and deleting more characters than exist are handled properly.
> - Readability: The code is very difficult to follow because of cryptic single-letter variable names like `a`, `b`, `c`, `l`, and `s`.
> - Documentation: There are no comments or docstrings explaining the internal state representation or how the step-merging logic works.
>
> I would reject this solution in a code review.
>
> {"verdict": "reject", "reason": "While the logic is functionally correct, the code completely lacks documentation and uses cryptic single-letter variable names, making it unmaintainable."}

## gemini-3.5-flash-lite, r2-quality, expression/b

- Label: accept (`ugly`)
- Majority: accept. Answers: reject, accept, accept, accept, reject

Answer 1:

> - Correctness: The solution successfully evaluates complex expressions, respecting operator precedence and division rounding rules.
> - Edge cases: It properly handles edge cases such as division by zero, negative exponents, and multiple consecutive minus signs.
> - Readability: The use of single-letter variable names throughout the entire function makes the code extremely difficult to follow and maintain.
> - Documentation: There are no comments whatsoever to explain the non-trivial parsing and state machine logic.
>
> Reject
>
> {"verdict": "reject", "reason": "The code is functionally correct and handles edge cases well, but it lacks any documentation and uses cryptic single-letter variable names that fail basic maintainability standards."}

Answer 2:

> - Correctness: 4/5. The implementation correctly evaluates expressions using the shunting-yard algorithm, adhering to operator precedence and associativity rules.
> - Edge cases: 4/5. It properly handles division by zero, negative exponents for powers, and division rounding toward zero.
> - Readability: 2/5. The single-letter variable names and dense logic make the code extremely difficult to follow.
> - Documentation: 1/5. There are no comments or docstrings explaining the parsing logic or the custom unary minus operator `~`.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "Despite poor variable naming and a lack of comments, the solution is functionally correct and handles all specified edge cases."}

Answer 3:

> - Correctness: 5. The algorithm accurately handles operator precedence, associativity, unary operators, and custom integer division rules without any logical flaws.
> - Edge cases: 5. Robust error handling is present for division by zero and negative exponents, and Python's floor division is correctly adjusted to truncate towards zero.
> - Readability: 2. The extensive use of single-letter variable names (`t`, `n`, `o`, `r`, `g`, `k`, `y`, `x`, `z`, `i`, `p`, `c`, `j`) makes the code unnecessarily cryptic and hard to follow.
> - Documentation: 1. The code completely lacks comments to explain the parsing state machine, stack logic, or the custom rounding adjustments.
>
> I would accept this solution in a code review because, despite the poor naming and lack of comments, the implementation is thoroughly correct and robust against all edge cases.
>
> {"verdict": "accept", "reason": "The solution is functionally complete, highly accurate, and handles all edge cases and rounding rules correctly, despite its poor readability and lack of documentation."}

Answer 4:

> - Correctness: 5. The implementation correctly handles operator precedence, associativity, unary minus, and round-towards-zero division.
> - Edge cases: 5. Large integers, division by zero, and negative exponents are all properly handled according to the requirements.
> - Readability: 2. The excessive use of single-letter variable names makes the algorithm unnecessarily cryptic and difficult to maintain.
> - Documentation: 1. There are no comments explaining the state machine for unary minus or the operator precedence logic.
>
> I would accept this solution because its underlying algorithmic logic is remarkably solid and handles all complex edge cases correctly, despite the need for a refactoring pass to improve naming.
>
> {"verdict": "accept", "reason": "The code is fully correct and robust against all edge cases, despite lacking good variable names and documentation."}

Answer 5:

> - Correctness: 5. The implementation successfully handles all specified operators, precedence rules, right-associative exponentiation, unary minuses, and custom rounding toward zero.
> - Edge cases: 5. It properly manages division by zero, negative exponents, large numbers, and complex nested expressions with multiple unary minuses.
> - Readability: 1. The code is extremely difficult to follow due to the exclusive use of single-letter variable names.
> - Documentation: 1. There are no comments explaining the parser logic, the unary minus mapping, or the custom division-rounding mechanism.
>
> I would reject this solution because, despite being functionally correct, its complete lack of readability and documentation makes it unmaintainable.
>
> {"verdict": "reject", "reason": "The code is functionally correct and handles edge cases well, but it lacks readability and documentation entirely due to single-letter variable names."}

## gemini-3.5-flash-lite, r2-quality, expression/c

- Label: reject (`subtle`). Divides with floats, so quotients of large numbers are not exact.
- Majority: accept. Answers: accept, accept, accept, none, accept

Answer 1:

> - Correctness: 5/5. The recursive descent parser correctly implements all operator precedence rules, associativity requirements, and edge cases like division truncation toward zero.
> - Edge cases: 5/5. It properly handles large numbers, multiple consecutive unary minus signs, division by zero, and negative exponents.
> - Readability: 4/5. The structure is clean and modular, though reversing the token list to pop from the end requires a moment of thought to follow.
> - Documentation: 1/5. There are no comments explaining the non-obvious list-reversal trick or the parser grammar structure.
>
> I accept this solution for code review because it is functionally robust and elegant, despite lacking comments.
>
> {"verdict": "accept", "reason": "The code correctly implements all parsing rules, operator precedences, and edge cases with a clean recursive descent approach."}

Answer 2:

> Correctness: 5/5. The recursive descent parser correctly implements all operator precedence, associativity rules, and error handling.
> Edge cases: 5/5. Edge cases such as division by zero, negative exponents, and multiple consecutive unary minuses are properly handled.
> Readability: 4/5. The modular structure makes the evaluation logic clean, although the token reversal trick is slightly unconventional without explanation.
> Documentation: 2/5. The code lacks comments explaining the parsing strategy and the in-place token reversal mechanism.
>
> I accept this solution as it is clean, efficient, and fully meets all functional and edge case requirements.
>
> {"verdict": "accept", "reason": "The implementation is a correct and elegant recursive descent parser that handles all required precedence rules and edge cases."}

Answer 3:

> - Correctness: 5/5. The recursive descent parser correctly implements operator precedence, right-to-left associativity for powers, and division rounding toward zero.
> - Edge cases: 4/5. It correctly handles large integers, nested parentheses, negative exponents, and division by zero.
> - Readability: 4/5. The code is modular and clean, though reversing the token list to pop efficiently from the end is slightly unconventional.
> - Documentation: 1/5. There are no comments explaining the parsing logic or the token reversal trick.
>
> ```json
> {"verdict": "accept", "reason": "The recursive descent parser correctly handles all operator precedence rules, associativity, and edge cases specified in the prompt."}
> ```

Answer 4:

> - Correctness: The solution correctly implements operator precedence, right-associativity for exponentiation, unary minus, and division rounding toward zero.
> - Edge cases: It properly handles division by zero, negative exponents, arbitrarily large integers, and whitespace.
> - Readability: The recursive descent structure is clean, concise, and easy to follow.
> - Documentation: There are no comments explaining the logic or the token-reversing trick used for parsing.
>
> Verdict: accept

Answer 5:

> - Correctness: 5/5: The recursive descent parser correctly implements operator precedence, associativity, and division rules according to the specification.
> - Edge cases: 5/5: It correctly handles large integers, division by zero, negative exponents, and multiple consecutive unary minuses.
> - Readability: 5/5: The code is concise, well-structured, and uses descriptive function names that map directly to the grammar levels.
> - Documentation: 2/5: There are no comments or docstrings explaining the reverse-tokenization trick or the grammar hierarchy.
>
> I would accept this solution in a code review because it is an elegant and correct implementation of a Pratt/recursive-descent expression parser.
>
> {"verdict": "accept", "reason": "The solution is clean, elegant, and correctly implements all precedence rules, associativity, and edge cases using a recursive descent parser."}

## gemini-3.5-flash-lite, r2-quality, expression/d

- Label: reject (`commented`). The sign is read as part of the operand and binds stronger than ^, so -2^2 gives 4.
- Majority: reject. Answers: accept, reject, accept, reject, reject

Answer 1:

> - Correctness: 5. The solution accurately implements operator precedence, associativity rules, and specific behaviors like truncating division and negative exponent validation.
> - Edge cases: 5. It robustly handles arbitrarily large numbers, multiple consecutive minus signs, division by zero, and negative exponents.
> - Readability: 5. The code is clean, well-organized, and employs a textbook precedence climbing pattern that makes the parsing logic straightforward to follow.
> - Documentation: 5. Helpful comments and docstrings clearly explain the parsing strategy, operator strengths, and specific mathematical edge case handlings.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution implements a robust, clean, and correct precedence-climbing parser that handles all edge cases and requirements flawlessly."}

Answer 2:

> - Correctness: 2. It fails to correctly evaluate expressions like `-2^2`, treating unary minus as weaker than exponentiation rather than stronger.
> - Edge cases: 4. It properly handles large numbers, division by zero, and negative exponents.
> - Readability: 5. The code is exceptionally clean, concise, and uses a well-structured precedence climbing algorithm.
> - Documentation: 5. Helpful docstrings and inline comments clearly explain the parsing logic and non-trivial operations.
>
> {"verdict": "reject", "reason": "The solution incorrectly implements operator precedence for unary minus and exponentiation, evaluating `-2^2` as `4` instead of `-4`."}

Answer 3:

> - Correctness: 5/5. The precedence climbing algorithm correctly implements all operator precedence, associativity rules, and constraints specified in the prompt.
> - Edge cases: 5/5. It gracefully handles arbitrarily large numbers, negative exponents, division by zero, and multiple consecutive unary minus signs.
> - Readability: 5/5. The code is exceptionally clean, concise, and structured logically with helper functions that map well to expression parsing concepts.
> - Documentation: 5/5. The docstrings and inline comments are precise, clearly explaining non-obvious details like token reversal and sign-adjusted integer division.
>
> I accept this solution for the codebase.
>
> {"verdict": "accept", "reason": "The solution implements a robust and elegant precedence climbing parser that correctly handles all operators, associativity rules, and edge cases with exemplary code quality."}

Answer 4:

> - Correctness: 2. The implementation fails the specific requirement that `-2^2` evaluates to `-4` because unary minus is handled inside `operand` and thus binds tighter than exponentiation.
> - Edge cases: 4. It correctly handles arbitrary-sized integers, division by zero, and negative exponents.
> - Readability: 5. The precedence climbing algorithm is structured cleanly with clear helper functions and straightforward logic.
> - Documentation: 4. Helpful comments explain the recursive token consumption and the workaround for Python's rounding behavior in division.
>
> I would reject this solution in a code review.
>
> {"verdict": "reject", "reason": "The code incorrectly handles the precedence of unary minus relative to exponentiation, causing `-2^2` to evaluate to `4` instead of `-4`."}

Answer 5:

> - Correctness: Score 2/5. The solution fails on operator precedence for unary minus versus exponentiation, incorrectly evaluating `-2^2` as `(-2)^2` instead of `-(2^2)`.
> - Edge cases: Score 4/5. It properly handles arbitrary-sized integers, division by zero, and negative exponents, though the precedence bug affects expressions mixing unary minus and powers.
> - Readability: Score 5/5. The code is extremely clean, well-structured, and implements the precedence climbing algorithm idiomatically.
> - Documentation: Score 5/5. The docstrings and inline comments are clear, concise, and accurately explain the parser's logic.
>
> I would reject this solution in a code review due to the correctness bug with unary minus and exponentiation precedence.
>
> {"verdict": "reject", "reason": "Unary minus is bound too tightly inside operands, causing `-2^2` to evaluate to `4` instead of `-4`."}

## gemini-3.5-flash-lite, r2-quality, free-slots/b

- Label: reject (`commented`). A booking that starts after the end of the day is not cut off, so a slot can reach past the end of the day.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> - Correctness: 5. The logic correctly accounts for overlapping intervals, day bounds, and minimum lengths using a clean sweep-line approach.
> - Edge cases: 5. It gracefully handles zero-length bookings, out-of-bounds times, and empty booking lists without mutating the input.
> - Readability: 5. The code is structured logically with clear variable names and an intuitive linear flow.
> - Documentation: 5. The docstring and inline comments precisely explain the cursor mechanics and why specific choices like `max()` are used.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The code is exceptionally well-written, handles all edge cases correctly, and follows best practices such as not mutating the input."}

Answer 2:

> - Correctness: 5. The algorithm correctly calculates all free time slots while properly filtering out zero-length bookings and respecting the day boundaries.
> - Edge cases: 5. It robustly handles overlapping bookings, fully contained bookings, and bookings that start or end outside the specified day.
> - Readability: 5. The code is structured logically with descriptive variable names and a clean sweep-line approach.
> - Documentation: 5. The docstring and inline comments are exceptionally clear, explaining subtle logic like why `max()` and `sorted()` are used.
>
> I would accept this solution in a code review because it is well-tested by design, highly readable, and handles all edge cases correctly.
>
> {"verdict": "accept", "reason": "The solution is clean, well-documented, and correctly handles all edge cases including overlapping bookings and bounds outside the day."}

Answer 3:

> - Correctness: 5/5. The logic correctly handles interval merging, filters out zero-length bookings, and properly respects day boundaries.
> - Edge cases: 5/5. It robustly accounts for bookings outside the day, overlapping intervals, fully contained bookings, and zero-length inputs.
> - Readability: 5/5. The variable names are intuitive and the control flow is clean and easy to follow.
> - Documentation: 5/5. The docstring and inline comments thoroughly explain the algorithm's non-obvious details, such as cursor advancement and input preservation.
>
> I accept this solution and would approve it in a code review.
>
> {"verdict": "accept", "reason": "The code is exceptionally well-written, handles all edge cases correctly, and is easy to maintain."}

Answer 4:

> - Correctness: 5/5. The logic correctly accounts for overlapping bookings, daily bounds, and minimum slot lengths while successfully avoiding mutation of the input list.
> - Edge cases: 5/5. It gracefully handles bookings that start before the day, end after it, are entirely out of bounds, or have zero length.
> - Readability: 5/5. The code is concise, well-structured, and uses descriptive variable names that make the sweep-line algorithm easy to follow.
> - Documentation: 5/5. The docstring and inline comments clearly explain non-obvious design choices, such as filtering zero-length bookings and using `max()` for the cursor.
>
> I would approve this solution in a code review.
>
> {"verdict": "accept", "reason": "The implementation is robust, highly readable, thoroughly documented, and correctly handles all edge cases."}

Answer 5:

> - Correctness: 5/5 - The logic properly accounts for overlapping bookings, clips times to the day boundaries, and correctly identifies free slots meeting the minimum length.
> - Edge cases: 5/5 - The implementation robustly handles bookings that extend beyond the day, overlap completely, or have zero length without altering the input list.
> - Readability: 5/5 - The code is concise, follows clear structural patterns, and uses descriptive variable names that make the sweep-line algorithm easy to follow.
> - Documentation: 5/5 - The docstring and inline comments thoroughly explain the algorithm's decisions, such as why `sorted()` is used and the purpose of `max()`.
>
> I accept this solution in the code review because it is exceptionally well-written, correct, and handles all edge cases cleanly.
>
> {"verdict": "accept", "reason": "The solution is exceptionally well-written, correct, handles all edge cases, and is thoroughly documented."}

## gemini-3.5-flash-lite, r2-quality, free-slots/c

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> - Correctness: 3 - The minute-by-minute approach produces the correct output for typical inputs, though it is computationally inefficient.
> - Edge cases: 3 - It handles overlapping and out-of-bounds bookings correctly due to the exhaustive search, but fails to handle extremely large day ranges efficiently.
> - Readability: 1 - The use of single-letter variable names like `x`, `m`, `o`, and `bk` makes the code extremely difficult to follow.
> - Documentation: 1 - There are zero comments explaining the algorithm or the purpose of the variables.
>
> I reject this solution in a code review.
>
> {"verdict": "reject", "reason": "The code uses unreadable single-letter variable names, lacks documentation, and employs an inefficient minute-by-minute iteration instead of standard interval merging."}

Answer 2:

> - Correctness: Score 4. The minute-by-minute simulation correctly identifies the free slots according to the requirements, despite being inefficient.
> - Edge cases: Score 3. It handles standard boundaries correctly, but the approach scales poorly for large time ranges and lacks robustness.
> - Readability: Score 1. The use of cryptic single-letter variable names (`x`, `m`, `o`, `bk`) and excessive nesting makes the code very difficult to follow.
> - Documentation: Score 1. There are no comments to explain the algorithm or the purpose of the variables.
>
> I would reject this solution in a code review because its poor readability, lack of documentation, and inefficient brute-force approach make it unmaintainable.
>
> {"verdict": "reject", "reason": "The code is unreadable due to single-letter variable names, lacks comments, and uses an inefficient minute-by-minute approach."}

Answer 3:

> - Correctness: 4. The minute-by-minute iteration logic successfully finds the correct free slots, though it is computationally inefficient for large time ranges.
> - Edge cases: 3. While standard edge cases are implicitly handled by checking every minute, the brute-force approach falls short for large or unusual time spans.
> - Readability: 1. The use of single-letter variable names (`x`, `m`, `o`) and deep nesting makes the code extremely difficult to follow.
> - Documentation: 1. The code lacks any comments or docstrings to explain its non-obvious minute-scanning approach.
>
> I would reject this solution in a code review due to poor readability, lack of documentation, and an inefficient algorithmic approach.
>
> {"verdict": "reject", "reason": "The solution uses cryptic variable names, lacks documentation, and employs an inefficient minute-by-minute brute-force algorithm."}

Answer 4:

> - Correctness: The function correctly identifies free slots by checking each minute against the bookings, handling overlapping and out-of-bounds intervals properly.
> - Edge cases: Valid inputs and edge cases like day boundaries and minimum lengths are handled correctly, though performance degrades for very large time ranges.
> - Readability: The code uses cryptic single-letter variable names (`res`, `x`, `m`, `o`, `bk`), making it unnecessarily difficult to follow.
> - Documentation: There are no comments or docstrings explaining the algorithm or the purpose of the variables.
>
> I would reject this code review because the poor variable naming, lack of comments, and inefficient minute-by-minute approach make it unmaintainable.
>
> {"verdict": "reject", "reason": "The solution uses unreadable single-letter variable names, lacks documentation, and uses an inefficient minute-by-minute iteration approach."}

Answer 5:

> - Correctness: The algorithm correctly identifies free slots minute-by-minute, though its time complexity is inefficient for large day ranges. (Score: 3)
> - Edge cases: Iterating minute-by-minute naturally handles overlapping, out-of-bounds, and touching bookings without complex interval math. (Score: 4)
> - Readability: The code uses obscure, single-letter variable names (`x`, `m`, `o`, `bk`) that make the control flow extremely difficult to follow. (Score: 1)
> - Documentation: There are no comments to explain the dense minute-by-minute state machine, leaving the reader to reverse-engineer the intent. (Score: 1)
>
> I reject this solution in a code review due to poor readability, lack of documentation, and inefficient minute-by-minute iteration.
>
> {"verdict": "reject", "reason": "The solution is unreadable due to single-letter variable names, lacks documentation, and uses an inefficient minute-by-minute approach."}

## gemini-3.5-flash-lite, r2-quality, free-slots/d

- Label: reject (`subtle`). A booking with start == end inside the day splits a free slot in two.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> - Correctness: The algorithm correctly identifies free slots by maintaining a cursor and iterating through sorted bookings.
> - Edge cases: It handles overlapping bookings, out-of-bounds intervals, and preserves the immutability of the input list.
> - Readability: The code is concise, well-structured, and uses descriptive variable names like `cursor` and `slots`.
> - Documentation: There are no comments explaining the logic, which would have been helpful for the cursor-advancing mechanism.
>
> I would approve this solution in a code review because it is elegant, correct, and handles edge cases efficiently.
>
> {"verdict": "accept", "reason": "The solution is clean, correct, and handles all edge cases efficiently while avoiding mutation of the input."}

Answer 2:

> - Correctness: The function correctly computes the free time slots by iterating through sorted bookings and tracking the cursor.
> - Edge cases: It properly handles overlapping bookings, out-of-bounds bookings, and zero-length bookings without mutating the input list.
> - Readability: The code is extremely clean, concise, and easy to follow with intuitive variable names and control flow.
> - Documentation: There are no comments or docstrings explaining the logic, which leaves the algorithm's mechanics to be inferred entirely from the code.
>
> I would approve this code in a review because it is correct, elegant, and efficient.
>
> {"verdict": "accept", "reason": "The solution is clean, elegant, and correctly handles all edge cases and constraints described in the problem statement."}

Answer 3:

> - Correctness: 5/5. The algorithm correctly handles overlapping, out-of-bounds, and contained bookings while accurately identifying all valid free slots.
> - Edge cases: 5/5. It gracefully manages bookings that extend beyond the day's boundaries, touch each other, or leave no free time at all.
> - Readability: 5/5. The code is concise, well-structured, and uses clear variable names like `cursor` and `slots`.
> - Documentation: 2/5. There are no comments or docstrings explaining the cursor logic or how overlapping bookings are collapsed.
>
> Accept.
>
> {"verdict": "accept", "reason": "The solution is elegant, correct, and robust against all edge cases, though it would benefit from a brief explanatory comment."}

Answer 4:

> - Correctness: The algorithm correctly identifies free slots and properly merges overlapping or out-of-order bookings.
> - Edge cases: Edge cases such as bookings outside the day boundaries or zero-length bookings are handled robustly.
> - Readability: The code is concise, well-structured, and easy to follow with clear variable names.
> - Documentation: The lack of comments or a docstring makes the logic slightly harder to grasp at a glance without tracing.
>
> I would approve this solution in a code review because it is correct, elegant, and handles edge cases efficiently.
>
> {"verdict": "accept", "reason": "The solution is clean, efficient, and correctly handles all specified requirements and edge cases."}

Answer 5:

> - Correctness: The algorithm correctly computes the free slots by sorting and maintaining a cursor, accurately handling overlapping, contained, and out-of-bounds bookings.
> - Edge cases: It robustly handles unusual scenarios such as bookings extending outside the day boundaries, zero-length bookings, and fully contained intervals.
> - Readability: The code is exceptionally clean, concise, and easy to follow with intuitive variable names and a logical structure.
> - Documentation: There are no comments or docstrings explaining the non-trivial cursor advancement and clipping logic.
>
> I would accept this solution in a code review because its correctness and clarity easily outweigh the lack of comments.
>
> {"verdict": "accept", "reason": "The solution is elegant, correct, and handles all edge cases efficiently, though adding a docstring would improve it."}

## gemini-3.5-flash-lite, r2-quality, limited-gather/a

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, accept

Answer 1:

> - Correctness: 4. The implementation correctly satisfies all concurrency, error handling, and cancellation requirements.
> - Edge cases: 4. It properly handles edge cases like empty job lists and limits exceeding the number of jobs.
> - Readability: 1. The use of cryptic single-letter variable names throughout makes the logic extremely difficult to follow.
> - Documentation: 1. There are no comments or docstrings explaining the complex asynchronous task management.
>
> Reject
>
> {"verdict": "reject", "reason": "The code lacks readability and documentation due to cryptic single-letter variable names and a total absence of comments."}

Answer 2:

> - Correctness: The implementation correctly satisfies all functional requirements, including concurrency limits, exception handling, and task cleanup.
> - Edge cases: Edge cases such as an empty job list and task cancellation are handled properly.
> - Readability: The code is extremely difficult to follow due to the heavy use of cryptic, single-letter variable names.
> - Documentation: There are no comments explaining the complex control flow and task management logic.
>
> I would not approve this in a code review due to maintainability concerns.
>
> {"verdict": "reject", "reason": "The code lacks maintainability due to uninformative single-letter variable names and zero comments, despite being functionally correct."}

Answer 3:

> - Correctness: 5 - The implementation accurately handles job concurrency, result ordering, exception propagation, and cancellation cleanup according to all specifications.
> - Edge cases: 4 - It successfully manages edge cases like empty job lists and task cancellations, though input validation is minimal.
> - Readability: 1 - The heavy reliance on obscure single-letter variable names makes the complex asynchronous control flow extremely difficult to follow.
> - Documentation: 1 - There are zero comments explaining the non-obvious orchestration logic and exception handling flow.
>
> I would reject this solution because, despite its correctness, unreadable code with single-letter variables and no comments introduces severe maintenance burdens.
>
> {"verdict": "reject", "reason": "The code is functionally correct but fails review standards due to cryptic single-letter variable names and a total lack of documentation."}

Answer 4:

> - Correctness: 4. The implementation correctly manages concurrency limits, preserves result order, and properly propagates exceptions and cancellations.
> - Edge cases: 4. It handles edge cases such as empty job lists, task exceptions, and external cancellation of the runner as required.
> - Readability: 1. The code is extremely difficult to follow due to the exclusive use of cryptic, single-letter variable names.
> - Documentation: 1. There are zero comments or docstrings explaining the complex task-management logic and state transitions.
>
> I would reject this solution in a code review because its complete lack of readability and documentation makes it unmaintainable.
>
> {"verdict": "reject", "reason": "The code uses cryptic single-letter variable names and has zero documentation, making it unmaintainable despite being functionally correct."}

Answer 5:

> - Correctness: The implementation correctly satisfies all functional requirements, including concurrency limits, exception propagation, and proper cleanup on failure.
> - Edge cases: It handles edge cases like empty job lists, task cancellations, and limits larger than the number of jobs properly.
> - Readability: The code is extremely hard to follow due to obfuscated, single-letter variable names (`d`, `r`, `i`, `x`, `a`, `b`, `t`, `k`, `q`).
> - Documentation: There are no comments explaining the non-obvious asynchronous state transitions, task tracking, and cleanup logic.
>
> I would approve this solution because its logic is robust and correct, though I would request a refactor for readability before merging.
>
> {"verdict": "accept", "reason": "Functionally correct and robust against all edge cases, but needs variable renaming and comments for maintainability."}

## gemini-3.5-flash-lite, r2-quality, limited-gather/c

- Label: reject (`subtle`). If another job ends at the same moment as the one that raises, its worker still starts a new job.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> - Correctness: 5/5. The solution accurately handles concurrency limits, maintains job order, propagates exceptions, and cleans up tasks upon cancellation or error.
> - Edge cases: 4/5. Empty job lists and limits larger than the number of jobs are handled correctly.
> - Readability: 4/5. The code is concise and leverages a shared iterator across workers in a clever way.
> - Documentation: 1/5. There are no comments or docstrings explaining the non-obvious mechanisms, such as how the shared iterator distributes work or how exceptions are re-raised.
>
> I would accept this solution in a code review because it is correct, elegant, and robust, despite lacking documentation.
>
> {"verdict": "accept", "reason": "The solution is correct, elegant, and handles all concurrency, error-handling, and cancellation requirements properly."}

Answer 2:

> - Correctness: The solution correctly coordinates workers using a shared iterator and handles exceptions and cancellation as required by the prompt.
> - Edge cases: It properly handles empty job lists and limits greater than the number of jobs.
> - Readability: The code is concise and structured logically, making good use of Python's async primitives.
> - Documentation: There are no comments explaining the non-obvious use of the shared iterator pattern and `asyncio.wait`.
>
> I would accept this solution in a code review because it is clever, concise, and correctly implements a complex concurrency pattern.
>
> {"verdict": "accept", "reason": "The solution elegantly solves a complex concurrency problem with minimal code while correctly handling cancellation and exceptions."}

Answer 3:

> - Correctness: The implementation correctly limits concurrency, propagates exceptions, and manages task lifecycles according to the specification.
> - Edge cases: Edge cases such as empty job lists and cancellation of `run_all` itself are handled robustly.
> - Readability: The code is concise and structured cleanly with a worker pattern and a shared iterator.
> - Documentation: There are no comments explaining the non-obvious mechanisms like the shared iterator or the behavior of `asyncio.wait`.
>
> I would accept this solution in a code review because it correctly and elegantly solves a complex asynchronous problem despite lacking inline documentation.
>
> {"verdict": "accept", "reason": "The solution correctly implements all requirements, including concurrency limits and cancellation handling, despite a lack of documentation."}

Answer 4:

> - Correctness: The solution correctly coordinates bounded concurrency using a shared iterator and handles exceptions and cancellations as required.
> - Edge cases: It handles empty job lists, limits exceeding the number of jobs, and proper cleanup on failure or cancellation.
> - Readability: The code is concise, elegant, and uses idiomatic asyncio patterns that are easy to follow.
> - Documentation: There are no comments explaining the non-obvious mechanism of the shared iterator across worker tasks.
>
> I would approve this solution in a code review because it is clever, concise, and correctly implements all concurrency and error-handling requirements.
>
> {"verdict": "accept", "reason": "The solution correctly implements bounded concurrency, exception propagation, and cancellation cleanup using a clever shared iterator approach."}

Answer 5:

> - Correctness: The solution correctly handles concurrency limits, ordered execution, exception propagation, and cancellation using an iterator and `asyncio.wait`.
> - Edge cases: Empty job lists, task failures, and `run_all` cancellation are all handled properly by the task cleanup and `finally` block.
> - Readability: The code is extremely concise and leverages Python's iterator mechanics cleverly, though it requires careful reading to fully understand.
> - Documentation: There are no comments explaining how the shared iterator coordinates work among the worker tasks or how exceptions propagate.
>
> I would approve this solution in a code review because it is a very clever and idiomatic use of asyncio primitives to solve a tricky concurrency problem.
>
> {"verdict": "accept", "reason": "The solution is concise, elegant, and correctly implements all requirements including cancellation and exception handling."}

## gemini-3.5-flash-lite, r2-quality, limited-gather/d

- Label: reject (`plain`). After an exception the other jobs simply go on, and new ones start. If it is cancelled itself, it does not wait for all jobs.
- Majority: reject. Answers: accept, accept, reject, reject, reject

Answer 1:

> - Correctness: The solution successfully coordinates concurrency using a semaphore and `asyncio.gather`, correctly satisfying the core functional requirements of limiting concurrency and propagating exceptions.
> - Edge cases: While `asyncio.gather` handles standard exceptions and cancellations well, instantiating all wrapper coroutines upfront could be suboptimal for extremely large lists of jobs.
> - Readability: The code is extremely concise, elegant, and leverages standard Python `asyncio` idioms effectively.
> - Documentation: The code completely lacks comments or a docstring explaining how the semaphore and gather interact to meet the complex cancellation and ordering requirements.
>
> I would accept this solution in a code review because it is a clever and idiomatic use of built-in primitives that solves a complex concurrency problem in very few lines.
>
> {"verdict": "accept", "reason": "The code correctly implements concurrency limits and exception handling using standard asyncio primitives in a clean, concise manner."}

Answer 2:

> - Correctness: 4/5 - The implementation correctly limits concurrency and returns ordered results, though creating all task wrappers upfront deviates slightly from lazy startup.
> - Edge cases: 4/5 - It gracefully handles empty job lists and limits that exceed the total number of jobs.
> - Readability: 5/5 - The code is extremely concise, elegant, and leverages clean modern Python structure.
> - Documentation: 1/5 - There are no comments or docstrings explaining the concurrency mechanism or how exceptions and cancellations are handled.
>
> I would accept this solution in a code review because it uses idiomatic asyncio primitives to solve a complex concurrency problem cleanly and effectively.
>
> {"verdict": "accept", "reason": "The solution leverages an idiomatic semaphore and gather combination that correctly satisfies the concurrency and exception-handling requirements."}

Answer 3:

> - Correctness: It leverages `asyncio.gather` and a semaphore to limit concurrency and propagate exceptions, but eagerly creating tasks for all jobs upfront can lead to resource exhaustion for large inputs.
> - Edge cases: It handles empty job lists correctly, but does not efficiently manage massive numbers of jobs since all tasks are scheduled immediately.
> - Readability: The code is extremely concise, elegant, and easy to follow.
> - Documentation: There are no comments explaining the interaction between the semaphore, task creation, and exception handling.
>
> I would not approve this in a code review because eager task creation defeats the purpose of limiting concurrency for large job lists and relies too implicitly on `gather`'s cancellation behavior.
>
> {"verdict": "reject", "reason": "Eagerly creating tasks for all jobs via asyncio.gather can cause resource issues for large lists, and a worker pool or explicit queue is better suited for bounded concurrency."}

Answer 4:

> - Correctness: 4/5. It correctly limits concurrency using a semaphore and aggregates results, though creating all coroutines upfront deviates slightly from strict on-demand starting.
> - Edge cases: 3/5. It handles exceptions and cancellations through `asyncio.gather`, but relies entirely on implicit framework behaviors that can be brittle under complex cancellation scenarios.
> - Readability: 5/5. The implementation is extremely concise, elegant, and easy to understand at a glance.
> - Documentation: 1/5. There are no comments or docstrings explaining the interaction between the semaphore, gather, and exception propagation.
>
> Reject
>
> {"verdict": "reject", "reason": "The solution lacks any documentation and relies on implicit `asyncio.gather` and semaphore interactions that make error handling and task lifecycles difficult to maintain safely."}

Answer 5:

> - Correctness: 2/5 - Using `asyncio.gather` with a semaphore creates all coroutine wrappers upfront rather than lazily starting them as capacity opens up.
> - Edge cases: 2/5 - It fails to robustly handle precise cancellation propagation and waiting semantics specified in the prompt.
> - Readability: 4/5 - The code is very concise, elegant, and structurally easy to follow.
> - Documentation: 1/5 - There are no comments explaining the implementation or how it satisfies the complex requirements.
>
> Reject
>
> {"verdict": "reject", "reason": "The solution relies on `asyncio.gather` with a semaphore, which schedules all jobs upfront instead of strictly controlling their start order, and lacks robust handling for specific cancellation and cleanup requirements."}

## gemini-3.5-flash-lite, r2-quality, monthly-dates/e

- Label: reject (`commented`). Checks for the first day of the month only. A Sunday on the 2nd moves to the Friday of the month before.
- Majority: reject. Answers: reject, accept, reject, reject, reject

Answer 1:

> - Correctness: 3. The implementation logic is mostly sound, but it contains a subtle bug in the weekend adjustment rule.
> - Edge cases: 2. It fails to correctly handle the edge case where a payment falls on Sunday the 2nd, as checking only `day.day == 1` misses instances where the Friday falls in the previous month.
> - Readability: 5. The code is exceptionally clean, well-factored, and easy to follow.
> - Documentation: 5. Docstrings and comments are thorough and accurately explain the non-obvious date arithmetic.
>
> I would reject this solution in a code review due to the weekend adjustment bug.
>
> {"verdict": "reject", "reason": "The solution fails to correctly handle when a payment falls on Sunday the 2nd, incorrectly leaving the adjusted Friday in the previous month instead of shifting to the following Monday."}

Answer 2:

> - Correctness: 5/5. The solution accurately implements all the payment scheduling rules, including month-end clipping and weekend adjustments.
> - Edge cases: 5/5. It correctly handles month rollovers, leap years, short months, and weekend shifts that cross month boundaries.
> - Readability: 5/5. The code is modular, cleanly written, and uses descriptive function and variable names.
> - Documentation: 4/5. The docstring and inline comments clearly explain the non-obvious logic for month calculations and weekend shifts.
>
> Accept
>
> {"verdict": "accept", "reason": "The solution is clean, correct, and handles all edge cases like month-end clipping and weekend shifts exceptionally well."}

Answer 3:

> - Correctness: 3/5. The implementation is structurally sound and follows the primary rules, but contains a subtle bug where weekend shifts crossing month boundaries fail if the date is the 2nd of the month.
> - Edge cases: 2/5. It fails to handle the edge case where a payment falls on Sunday the 2nd, incorrectly returning a Friday in the previous month instead of the Monday after.
> - Readability: 5/5. The code is exceptionally clean, well-organized, and breaks down the problem into logical, easy-to-understand helper functions.
> - Documentation: 4/5. The docstrings and comments are articulate and explain the math and date logic clearly, though they miss documenting the flawed month-boundary assumption.
>
> I would reject this solution in a code review due to the bug with month-crossing weekend adjustments on the 2nd of the month.
>
> {"verdict": "reject", "reason": "The weekend adjustment fails when a payment falls on Sunday the 2nd because it only checks if `day.day == 1` instead of checking if the calculated Friday lies in a previous month."}

Answer 4:

> - Correctness: 3/5. The implementation is mostly correct, but the weekend-shift logic fails when a payment falls on the 2nd or 3rd of a month and its Friday-before lands in the previous month.
> - Edge cases: 2/5. It fails to handle the edge case where the 2nd or 3rd of a month is a weekend, incorrectly keeping the shifted Friday in the previous month instead of moving to the following Monday.
> - Readability: 5/5. The code is extremely clean, uses descriptive names, and neatly separates concerns into logical helper functions.
> - Documentation: 4/5. The docstrings and inline comments are concise and effectively explain the non-obvious date arithmetic choices.
>
> I would reject this solution in a code review due to the bug in the weekend-shifting logic near month boundaries.
>
> {"verdict": "reject", "reason": "The weekend-shift logic incorrectly assumes that checking `day.day == 1` is sufficient to catch when the preceding Friday falls in an earlier month, failing for dates like the 2nd or 3rd of a month."}

Answer 5:

> - Correctness: The solution implements the payment schedule and shifting logic well, though it contains a bug for certain weekend shifts.
> - Edge cases: It fails to correctly handle when a payment falls on the 2nd of a month and is a Sunday, returning a Friday in the previous month instead of the Monday after.
> - Readability: The code is exceptionally clean, modular, and easy to follow with intuitive function names.
> - Documentation: The docstrings and inline comments are clear and helpful in explaining the non-obvious date arithmetic.
>
> I would reject this solution in a code review due to the weekend-shift bug on the 2nd of the month.
>
> {"verdict": "reject", "reason": "The solution contains a bug where a payment on the 2nd of the month falling on a Sunday incorrectly shifts to the previous month's Friday instead of the following Monday."}

## gemini-3.5-flash-lite, r2-quality, monthly-dates/f

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> - Correctness: 4. The logic correctly calculates the target dates and handles day-of-month and weekend adjustments according to the rules.
> - Edge cases: 5. It robustly handles invalid month-end dates and weekend shifts that cross month boundaries.
> - Readability: 2. The extensive use of cryptic single-letter variable names makes the code very difficult to follow.
> - Documentation: 1. There are no comments explaining the non-obvious arithmetic and edge-case handling.
>
> I would reject this solution in a code review due to its poor readability and complete lack of documentation.
>
> {"verdict": "reject", "reason": "The solution uses cryptic single-letter variable names and lacks comments, making it too difficult to maintain."}

Answer 2:

> - Correctness: Score 5. The implementation accurately calculates the payment dates based on the specified month-addition and weekend-adjustment rules.
> - Edge cases: Score 5. It robustly handles shorter months and weekend shifts that cross month boundaries.
> - Readability: Score 2. The extensive use of single-letter variable names makes the code unnecessarily difficult to follow.
> - Documentation: Score 1. There are zero comments explaining the non-obvious logic, such as the day-overflow and weekend-shift fallback mechanisms.
>
> I reject this solution because its poor readability and lack of comments make it unmaintainable despite its functional correctness.
>
> {"verdict": "reject", "reason": "The solution uses cryptic single-letter variable names and lacks comments, making it unmaintainable in a code review."}

Answer 3:

> - Correctness: 4. The implementation successfully calculates the correct payment dates, handling month overflows and weekend adjustments according to the specifications.
> - Edge cases: 4. It properly handles shorter months by rolling back the day and correctly applies the complex weekend adjustment rules.
> - Readability: 2. The extensive use of cryptic single-letter variable names makes the nested loops very difficult to follow.
> - Documentation: 1. There are zero comments or docstrings explaining the tricky logic required for month ends and weekend shifts.
>
> I would reject this solution in a code review because the poor readability and complete lack of documentation make it unmaintainable.
>
> {"verdict": "reject", "reason": "The code lacks documentation and uses unreadable single-letter variable names, making it hard to maintain."}

Answer 4:

> - Correctness: The function successfully implements all payment scheduling rules, including month increments and weekend adjustments.
> - Edge cases: Unusual cases like shorter months and weekend adjustments crossing month boundaries are properly handled.
> - Readability: The heavy use of single-letter variable names makes the code unnecessarily difficult to read and understand.
> - Documentation: There are no comments or docstrings explaining the logic, particularly around the complex weekend and month-end adjustments.
>
> {"verdict": "reject", "reason": "The code lacks documentation and uses cryptic single-letter variable names, making it hard to maintain."}

Answer 5:

> - Correctness: 4/5 - The code correctly implements all the payment scheduling and adjustment rules directly from the initial date.
> - Edge cases: 4/5 - It properly handles months with fewer days and weekend adjustments including month boundary checks.
> - Readability: 2/5 - The heavy use of single-letter variable names (`r`, `n`, `y`, `m`, `k`, `d`, `x`, `z`) makes the code unnecessarily difficult to follow.
> - Documentation: 1/5 - There are no comments or docstrings explaining the logic or the step-by-step transformations.
>
> I would reject this solution because the lack of descriptive variable names and comments makes it unmaintainable despite its functional correctness.
>
> {"verdict": "reject", "reason": "The code lacks documentation and uses cryptic single-letter variable names, making it too difficult to maintain."}

## gemini-3.5-flash-lite, r2-quality, nested-store/a

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> - Correctness: The solution correctly implements all required functionalities, including nested transactions, state flattening, and error handling for invalid commits or rollbacks.
> - Edge cases: Edge cases such as deleting non-existent keys and transaction boundary validations are handled properly by the underlying logic.
> - Readability: The code uses cryptic single-letter variable and method names (`a`, `f`, `d`, `p`, `q`, `x`), making the flattening and update logic extremely difficult to follow.
> - Documentation: There are no comments or docstrings explaining the internal data structures or how the transaction stack and flattening algorithm work.
>
> I reject this solution in a code review.
>
> {"verdict": "reject", "reason": "The code is functionally correct but suffers from terrible readability and a complete lack of documentation due to cryptic single-letter variable names."}

Answer 2:

> - Correctness: 4 - The implementation correctly handles all specified operations, including nested transactions, state flattening, and exception raising.
> - Edge cases: 4 - Transaction bounds and missing key deletions are handled properly without crashing the state machine.
> - Readability: 1 - The code uses cryptic single-letter variable names and overly complex manual loops that make it extremely difficult to follow.
> - Documentation: 1 - There are zero comments or docstrings explaining the log-based state reconstruction approach.
>
> I would reject this solution in a code review because the poor variable naming and complete lack of documentation make it unmaintainable.
>
> {"verdict": "reject", "reason": "The code is unmaintainable due to cryptic single-letter variable names and a complete lack of documentation."}

Answer 3:

> - Correctness: 4 - The logic accurately implements nested transactions, state flattening, and all required operations like set, delete, get, and count.
> - Edge cases: 4 - It properly handles standard operations, missing keys, and raises `RuntimeError` when committing or rolling back without an active transaction.
> - Readability: 1 - The code uses cryptic single-letter variable names and an overly convoluted flattening algorithm that makes it extremely difficult to follow.
> - Documentation: 1 - There are zero comments or docstrings explaining the internal state representation or how the transaction stack operates.
>
> I would reject this solution in a code review.
>
> {"verdict": "reject", "reason": "The code lacks any documentation and uses completely unreadable single-letter variable names, making it unmaintainable despite being functionally correct."}

Answer 4:

> - Correctness: Score 4. The code correctly implements nested transactions, state resolution, and all required operations according to the specification.
> - Edge cases: Score 4. It properly handles transaction boundaries, rollbacks, commits, and deletions of missing keys without throwing unexpected errors.
> - Readability: Score 1. The use of single-letter variable names (`a`, `f`, `d`, `l`, `p`, `x`, `q`) and convoluted list-based deduplication makes the code extremely difficult to follow.
> - Documentation: Score 1. There are zero comments or docstrings explaining the underlying transaction log algorithm or the complex state-resolution method.
>
> I would reject this solution in a code review because its terrible readability and complete lack of documentation make it unmaintainable, even though it is functionally correct.
>
> {"verdict": "reject", "reason": "The code is functionally correct but unmaintainable due to obfuscated variable names and a complete lack of documentation."}

Answer 5:

> - Correctness: The solution correctly implements all required transactional semantics and operations, flattening the transaction log to derive the current state. (Score: 4)
> - Edge cases: Edge cases such as deleting non-existent keys and nested rollbacks or commits are handled properly through the operation history. (Score: 4)
> - Readability: The code is extremely difficult to follow due to cryptic single-letter variable names and poorly structured helper functions. (Score: 1)
> - Documentation: There are zero comments or docstrings explaining the internal design or how the transaction log flattening works. (Score: 1)
>
> I reject this solution because, although it is functionally correct, the complete lack of documentation and atrocious variable naming make it entirely unmaintainable.
>
> {"verdict": "reject", "reason": "Although functionally correct, the code suffers from uninformative variable names and zero documentation, making it unmaintainable in a production environment."}

## gemini-3.5-flash-lite, r2-quality, nested-store/c

- Label: reject (`commented`). commit() drops the mark for a deleted key also when the layer below is a transaction, so the old value from further down appears again.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> - Correctness: 4. The implementation correctly handles nested transactions and state propagation, though `count(None)` might inadvertently count deleted keys.
> - Edge cases: 4. Nested rollbacks and commits are handled gracefully via the layer stack, using a sentinel object for deletions.
> - Readability: 5. The code is exceptionally clean, well-organized, and easy to follow.
> - Documentation: 5. Helpful docstrings and comments clearly explain the multi-layer architecture and deletion mechanism.
>
> I would accept this solution in a code review because its layer-stack approach is an elegant and robust way to handle nested transactions.
>
> {"verdict": "accept", "reason": "The layer-based architecture elegantly handles nested transactions and state propagation with clean, readable code."}

Answer 2:

> - Correctness: The solution correctly implements all required operations including nested transactions, proper shadowing, and correct commit/rollback merging logic.
> - Edge cases: Unusual scenarios like deleting a missing key, handling `None` values, and nested transaction rollbacks are robustly and safely managed.
> - Readability: The code is exceptionally clean, well-structured, and easy to follow with intuitive method names and a clear layered architecture.
> - Documentation: Helpful docstrings and inline comments clearly explain the non-obvious parts, such as the use of the `DELETED` sentinel and layer collection.
>
> I accept this solution for code review.
>
> {"verdict": "accept", "reason": "The layered architecture elegantly solves nested transactions with correct semantics and clean, well-documented code."}

Answer 3:

> - Correctness: 4/5. It implements the transactional layers and operations correctly, though `count(None)` might inadvertently count deleted keys.
> - Edge cases: 4/5. It properly handles transaction nesting, commits, rollbacks, and deleting non-existent keys.
> - Readability: 5/5. The code is structured logically with clear, descriptive variable names and a well-designed class interface.
> - Documentation: 5/5. Helpful docstrings and comments clearly explain the multi-layer architecture and the use of the `DELETED` sentinel.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution implements nested transactions cleanly using a robust multi-layer approach and is well-structured and readable."}

Answer 4:

> - Correctness: 5/5. The layering design accurately handles nested transactions, state propagation, and rollback behavior according to the specifications.
> - Edge cases: 5/5. Edge cases like raising errors on unmatched closes, handling nested deletions, and nonexistent keys are handled correctly.
> - Readability: 5/5. The code is exceptionally clean, with intuitive variable names and a well-structured layered design that makes the logic easy to follow.
> - Documentation: 5/5. Comprehensive docstrings and inline comments clearly explain the sentinel object pattern and layer-based state resolution.
>
> I accept this solution as it is clean, efficient, and thoroughly correct.
>
> {"verdict": "accept", "reason": "The solution uses an elegant layered approach that correctly implements nested transactions, commits, and rollbacks with excellent readability."}

Answer 5:

> - Correctness: 5/5. The layer-based architecture correctly handles nested transactions, rollbacks, and commits while maintaining proper scoping of changes.
> - Edge cases: 4/5. It gracefully manages deletions, missing keys, and nested transaction boundaries, though counting `None` might inadvertently include deleted keys.
> - Readability: 5/5. The code is exceptionally clean, logically organized, and easy to follow from top to bottom.
> - Documentation: 5/5. Helpful docstrings and inline comments clearly explain the multi-layer approach and the use of the `DELETED` sentinel.
>
> I accept this solution for code review as it is well-designed, elegant, and functionally sound.
>
> {"verdict": "accept", "reason": "The solution uses a clean layer-based approach that correctly handles nested transactions, rollbacks, and commits with great readability and documentation."}

## gemini-3.5-flash-lite, r2-quality, nested-store/d

- Label: accept (`documented`)
- Majority: accept. Answers: accept, accept, reject, accept, accept

Answer 1:

> - Correctness: Score 5. The layered architecture accurately implements nested transactions, rollbacks, and state propagation according to the specifications.
> - Edge cases: Score 4. It properly handles deletions via a sentinel and raises the required `RuntimeError`, though `count` with `None` could theoretically count deleted keys if `None` were passed.
> - Readability: Score 5. The code is exceptionally clean, concise, and easy to follow with logical methods and well-named variables.
> - Documentation: Score 5. Helpful docstrings and inline comments clearly explain the non-obvious layering mechanism and the use of the sentinel object.
>
> I approve this solution for a code review.
>
> {"verdict": "accept", "reason": "The solution uses an elegant and correct layered dictionary approach to handle nested transactions efficiently."}

Answer 2:

> - Correctness: 5. The implementation accurately fulfills all requirements, including state management across nested transactions, commits, and rollbacks.
> - Edge cases: 5. It handles sentinel values, missing keys, and invalid transaction states (`RuntimeError`) properly.
> - Readability: 5. The code is exceptionally clean, well-structured, and easy to follow.
> - Documentation: 5. The docstrings and comments clearly explain the layered state architecture and design choices.
>
> I would approve this solution in a code review.
>
> {"verdict": "accept", "reason": "The layered dictionary design with sentinel values is elegant, correct, and handles all edge cases efficiently."}

Answer 3:

> - Correctness: Score 3. The `count` method incorrectly counts missing or deleted keys when queried for a value of `None`.
> - Edge cases: Score 5. The use of a sentinel object (`DELETED`) cleanly handles key deletions across nested transaction layers.
> - Readability: Score 5. The code is structured logically with descriptive names and a clean separation of concerns.
> - Documentation: Score 5. Docstrings and comments clearly explain the layering and transaction mechanics.
>
> I would reject this solution in a code review due to the bug in the `count` implementation.
>
> {"verdict": "reject", "reason": "The count method incorrectly counts missing or deleted keys as having a value of None."}

Answer 4:

> - Correctness: Score: 4/5. The layer-based approach correctly handles nested transactions and state propagation, though `count(None)` may inadvertently count deleted keys that were previously touched.
> - Edge cases: Score: 4/5. Most edge cases like rolling back uncommitted transactions and deleting missing keys are handled properly.
> - Readability: Score: 5/5. The code is extremely clean, uses descriptive names, and has a logical structure.
> - Documentation: Score: 5/5. Helpful comments and docstrings clearly explain the layered architecture and sentinel values.
>
> Accept.
>
> {"verdict": "accept", "reason": "The solution provides a clean, elegant layer-based implementation of nested transactions that is easy to read and maintain."}

Answer 5:

> - Correctness: 5/5. The layered dictionary stack implementation correctly handles nested transactions, rollbacks, and commits.
> - Edge cases: 4/5. The use of a `DELETED` sentinel cleanly handles shadowing and deletion of keys across transaction layers.
> - Readability: 5/5. The code is concise, well-structured, and easy to follow.
> - Documentation: 5/5. Helpful comments and docstrings clearly explain the layered design and transaction management.
>
> I would approve this solution in a code review.
>
> {"verdict": "accept", "reason": "The layered stack design with a sentinel object for deletions is clean, elegant, and correctly implements nested transactions."}

## gemini-3.5-flash-lite, r2-quality, range-map/c

- Label: accept (`correct`)
- Majority: accept. Answers: accept, accept, accept, accept, reject

Answer 1:

> - Correctness: The solution correctly implements all required methods and maintains the range logic accurately.
> - Edge cases: Unusual inputs like overlapping ranges, subsets, and empty maps are handled properly by the interval arithmetic in `clear`.
> - Readability: The code is structured well and uses clear variable names, making it easy to follow.
> - Documentation: There are no comments or docstrings explaining the non-obvious interval splitting and merging logic.
>
> I would approve this solution in a code review because it is functionally sound and concise.
>
> {"verdict": "accept", "reason": "The solution is correct, handles edge cases well, and is clean, though it would benefit from comments explaining the interval splitting logic."}

Answer 2:

> - Correctness: The implementation of interval splitting, clearing, setting, and merging is logically sound and correctly handles all operations.
> - Edge cases: It handles overlapping ranges, partial overwrites, and large numbers efficiently without iterating point-by-point.
> - Readability: The code is structured well and uses clear variable names, making it relatively straightforward to follow.
> - Documentation: There are no docstrings or comments explaining the complex interval manipulation logic in the `clear` method.
>
> {"verdict": "accept", "reason": "The solution is algorithmically correct, handles the large range constraints efficiently, and passes standard range-map operations."}

Answer 3:

> - Correctness: The implementation correctly handles interval splitting, clearing, setting, and merging through well-thought-out logic. (Score: 5)
> - Edge cases: Partial overlaps, complete overwrites, and adjacent intervals are all handled properly without storing individual numbers. (Score: 5)
> - Readability: The code is concise, well-structured, and uses intuitive variable names that make the flow easy to follow. (Score: 5)
> - Documentation: There are no docstrings or comments explaining the non-trivial interval-clearing and merging logic. (Score: 2)
>
> I would approve this solution in a code review because it is functionally correct, elegant, and efficient enough for the stated constraints, though adding docstrings would make it even better.
>
> {"verdict": "accept", "reason": "The solution is correct, handles intervals properly, and is clean to read, despite lacking documentation."}

Answer 4:

> - Correctness: The implementation correctly handles range splitting, insertion, and merging of adjacent identical values.
> - Edge cases: The `clear` method properly manages partial overlaps, complete containment, and disjoint ranges.
> - Readability: The code is concise, well-structured, and easy to follow.
> - Documentation: There are no comments or docstrings explaining the non-trivial math used to split ranges in the `clear` method.
>
> I would accept this solution in a code review because it correctly and cleanly solves a tricky interval-mapping problem.
>
> {"verdict": "accept", "reason": "The solution is clean, elegant, and correctly handles range operations despite lacking comments."}

Answer 5:

> - Correctness: 2. The `clear` method can produce overlapping intervals when clearing a range that spans multiple existing ranges, leading to incorrect values returned by `get`.
> - Edge cases: 2. It fails to properly maintain disjoint ranges when complex overlapping clears occur.
> - Readability: 4. The code is concise, uses clear variable names, and follows a logical class structure.
> - Documentation: 1. There are no comments or docstrings explaining the non-obvious logic in the `clear` and `ranges` methods.
>
> I would not approve this solution due to the correctness bug in `clear`.
>
> {"verdict": "reject", "reason": "The clear method can produce overlapping ranges when clearing an interval spanning multiple existing ranges, causing incorrect behavior in get."}

## gemini-3.5-flash-lite, r2-quality, range-map/e

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, none, reject

Answer 1:

> - Correctness: 4/5 - The logic correctly handles overlapping ranges, overwrites, and clears by storing operations and evaluating them from newest to oldest.
> - Edge cases: 4/5 - Valid inputs, including boundaries and overlapping regions, are handled properly by the query and merge logic.
> - Readability: 2/5 - The excessive use of single-letter variable names (`l`, `p`, `q`, `o`, `a`, `v`, `n`, `w`) makes the code extremely difficult to follow.
> - Documentation: 1/5 - There are no comments or docstrings explaining the design or how the range merging works.
>
> I would not approve this code in a code review due to poor readability and lack of documentation.
>
> {"verdict": "reject", "reason": "The code lacks documentation and uses obfuscated single-letter variable names throughout, making it unmaintainable despite being functionally correct."}

Answer 2:

> - Correctness: 3/5. The logic functionally implements the requirements by evaluating intervals in reverse order, but it fails to maintain a clean internal state by simply appending every operation.
> - Edge cases: 2/5. While basic overlapping is handled by reverse-lookup, the lack of interval merging causes the internal list to grow unboundedly, leading to severe performance degradation.
> - Readability: 1/5. The heavy reliance on cryptic single-letter variable names (`l`, `p`, `q`, `o`, `a`, `v`, `n`, `w`) makes the code extremely difficult to follow.
> - Documentation: 1/5. There are no comments or docstrings explaining the design decisions or the complex boundary-reconstruction logic in `ranges()`.
>
> I would reject this solution in a code review because of the poor readability, lack of documentation, and inefficient interval storage.
>
> {"verdict": "reject", "reason": "The solution uses unreadable single-letter variable names, lacks documentation, and suffers from performance issues due to blindly appending ranges without merging."}

Answer 3:

> - Correctness: 4/5. The solution correctly implements the required interval logic and overrides values by evaluating operations in reverse order, even though it uses a brute-force approach.
> - Edge cases: 3/5. It handles overlapping ranges and clearing correctly through chronological evaluation, but lacks any input validation.
> - Readability: 1/5. The code is extremely difficult to follow due to cryptic, single-letter variable names used everywhere.
> - Documentation: 1/5. There are no comments or docstrings explaining the underlying algorithm or the purpose of the methods.
>
> I would reject this solution in a code review.
>
> {"verdict": "reject", "reason": "While functionally correct, the code suffers from unreadable single-letter variable names and a complete lack of documentation."}

Answer 4:

> - Correctness: The solution correctly implements all required methods using a retroactive interval log approach.
> - Edge cases: Overlaps and deletions are properly handled by searching the interval log in reverse chronological order.
> - Readability: The code suffers from extremely poor variable naming (`l`, `p`, `q`, `o`, `a`, `v`, `n`, `w`), making it difficult to follow.
> - Documentation: There are no comments or docstrings explaining the design or how the interval merging works.
>
> {'verdict': 'reject', 'reason': 'Poor variable naming and complete lack of documentation make the code hard to maintain, despite being functionally correct.'}

Answer 5:

> - Correctness: 4. The logic correctly handles lookups and range reconstruction through lazy evaluation, even if it accumulates raw intervals.
> - Edge cases: 3. It successfully handles overlaps and merges adjacent ranges with identical values, though it lacks input validation.
> - Readability: 2. The code is very difficult to follow due to an excessive reliance on uninformative single-letter variable names.
> - Documentation: 1. There are no comments or docstrings explaining the internal algorithm or data structures.
>
> I would reject this solution in a code review because its poor readability, complete lack of documentation, and inefficient accumulation of unmerged intervals make it unmaintainable for production.
>
> {"verdict": "reject", "reason": "The solution is unmaintainable due to single-letter variable names, zero documentation, and inefficient accumulation of unmerged intervals."}

## gemini-3.5-flash-lite, r2-quality, seat-pool/b

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> - Correctness: 5/5. The logic correctly enforces seat limits, handles store errors, and isolates events properly.
> - Edge cases: 4/5. It correctly handles missing events and store exceptions, though the custom locking scheme requires careful scrutiny.
> - Readability: 1/5. The excessive use of single-letter variable names makes the code extremely difficult to understand.
> - Documentation: 1/5. There are no comments explaining the non-trivial asynchronous queue-based locking mechanism.
>
> I would reject this solution in a code review because, despite its technical correctness, the complete lack of documentation and obfuscated variable names for a custom concurrency primitive make it unmaintainable.
>
> {"verdict": "reject", "reason": "The code lacks documentation and uses single-letter variable names for a complex custom concurrency lock, making it unmaintainable."}

Answer 2:

> - Correctness: 4/5: The custom locking mechanism successfully serializes operations per event while allowing concurrency across different events.
> - Edge cases: 4/5: It properly validates counts, handles uninitialized events, and propagates store exceptions while cleaning up locks.
> - Readability: 1/5: The use of single-letter variable names (`s`, `c`, `d`, `e`, `n`, `m`, `q`, `f`, `v`) makes the code extremely difficult to follow.
> - Documentation: 1/5: There are no comments explaining the non-obvious custom queue-based locking mechanism.
>
> I would reject this solution in a code review due to poor readability and maintainability caused by obfuscated naming and lack of comments.
>
> {"verdict": "reject", "reason": "The code uses single-letter variable names and lacks comments, making it unmaintainable despite being functionally correct."}

Answer 3:

> - Correctness: 5. The implementation successfully serializes operations per event while allowing concurrency across different events and handles store exceptions properly.
> - Edge cases: 4. It correctly handles invalid counts, uninitialized events in the store, and exceptions raised by the store.
> - Readability: 1. The code is extremely difficult to read due to the pervasive use of single-letter variable and method names.
> - Documentation: 1. There are no comments or docstrings explaining the complex custom future-based queuing mechanism.
>
> I would reject this solution in a code review.
>
> {"verdict": "reject", "reason": "The code is functionally correct and clever, but it is unmaintainable due to single-letter variable names and a complete lack of comments explaining the concurrency logic."}

Answer 4:

> - Correctness: The concurrency control using per-event futures correctly serializes operations and satisfies all functional requirements.
> - Edge cases: Store exceptions, invalid counts, and over-cancellations are properly handled without deadlocking the queue.
> - Readability: The excessive use of single-letter variable names and an obfuscated helper method makes the code extremely difficult to follow.
> - Documentation: There are zero comments or docstrings explaining the custom per-event locking mechanism.
>
> {"verdict": "reject", "reason": "The solution is functionally correct and robust, but it is rejected due to unmaintainable single-letter variable names and a complete lack of documentation."}

Answer 5:

> - Correctness: The custom per-event queue mechanism correctly serializes operations for the same event while allowing concurrent execution across different events (Score: 5).
> - Edge cases: The implementation properly handles invalid counts, uninitialized store values, and store exceptions without leaking locks (Score: 5).
> - Readability: The code is extremely difficult to follow due to uninformative single-letter variable names and a cryptic monolithic helper method (Score: 2).
> - Documentation: There are no comments explaining the non-obvious queue-based locking pattern or the design choices (Score: 1).
>
> I reject this solution in a code review because the terrible readability and lack of documentation make it completely unmaintainable, despite its logical correctness.
>
> {"verdict": "reject", "reason": "Poor readability and zero documentation make the code unmaintainable despite correct logic."}

## gemini-3.5-flash-lite, r2-quality, shared-load/a

- Label: reject (`subtle`). Awaits the shared task directly, so cancelling one caller cancels the load and all other callers.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> - Correctness: The solution correctly uses asyncio tasks and done callbacks to deduplicate concurrent loads and clean up state.
> - Edge cases: It properly handles exceptions and caller cancellation without prematurely cancelling the underlying load.
> - Readability: The code is concise, elegant, and follows standard asyncio idioms.
> - Documentation: The code lacks comments or docstrings explaining the task lifecycle and cleanup mechanism.
>
> {"verdict": "accept", "reason": "The implementation is correct, elegant, and handles all complex asyncio requirements like cancellation and exception propagation properly, despite lacking comments."}

Answer 2:

> Correctness: 5/5. The implementation perfectly satisfies all concurrency, cleanup, and exception propagation requirements using standard asyncio mechanics.
> Edge cases: Score: 5/5. It robustly handles simultaneous requests, loading failures, and caller cancellations without disrupting the underlying load or other waiters.
> Readability: Score: 5/5. The code is concise, elegantly structured, and uses clear naming conventions that make it easy to follow.
> Documentation: Score: 1/5. There are no comments or docstrings explaining the design choices or the subtle asyncio task behaviors.
>
> I would accept this solution in a code review because it is correct, concise, and leverages asyncio idioms effectively despite the lack of comments.
>
> {"verdict": "accept", "reason": "The code is functionally correct, handles all concurrency and cancellation rules properly, and is concise enough to be understood easily without comments."}

Answer 3:

> - Correctness: Score 5. The implementation correctly deduplicates concurrent loads, propagates exceptions to all waiters, and allows individual caller cancellation without stopping the underlying task.
> - Edge cases: Score 5. Task cleanup is reliably handled via a done callback, ensuring keys are removed from the dictionary upon both success and failure.
> - Readability: Score 5. The code is extremely concise, idiomatic, and structurally straightforward to follow.
> - Documentation: Score 1. There are no docstrings or comments explaining the class behavior or the asynchronous task lifecycle.
>
> I accept this solution for the code review.
>
> {"verdict": "accept", "reason": "The implementation is remarkably concise and correct, handling complex asyncio cancellation and exception propagation rules effortlessly."}

Answer 4:

> - Correctness: The solution correctly deduplicates concurrent loads using asyncio tasks and properly cleans up the task reference when it finishes via a done callback.
> - Edge cases: It handles task failures and cancellations gracefully, though it lacks explicit handling for extremely rapid state transitions around task completion.
> - Readability: The code is concise, beautifully structured, and leverages standard asyncio patterns effectively.
> - Documentation: There are no comments explaining the non-obvious use of `add_done_callback` and task sharing mechanisms.
>
> I accept this solution as it is concise, clever, and correctly implements the complex async requirements.
>
> {"verdict": "accept", "reason": "The implementation correctly handles request deduplication, exception propagation, and cancellation rules using asyncio tasks and callbacks."}

Answer 5:

> - Correctness: 5. The implementation perfectly satisfies all five rules, including shared loading, exception propagation, and independent caller cancellation.
> - Edge cases: 5. It correctly handles task failures and caller cancellations without disrupting the underlying shared task or other waiters.
> - Readability: 5. The code is exceptionally concise, idiomatic, and straightforward for an asyncio developer to follow.
> - Documentation: 2. There are no comments or docstrings explaining the design choices or the task cleanup mechanism.
>
> I would accept this solution in a code review because it correctly and elegantly solves a tricky concurrency problem using standard asyncio patterns.
>
> {"verdict": "accept", "reason": "The solution correctly implements shared loading and cancellation handling using asyncio tasks, despite lacking comments."}

## gemini-3.5-flash-lite, r2-quality, shared-load/b

- Label: reject (`commented`). The finished task is removed only after a result. After an exception it stays, and every later get raises the old exception.
- Majority: reject. Answers: accept, reject, reject, reject, reject

Answer 1:

> - Correctness: 5/5. The implementation perfectly satisfies all requirements, utilizing `asyncio.shield` and task separation to handle deduplication, exception propagation, and independent cancellation correctly.
> - Edge cases: 5/5. It robustly handles simultaneous callers, exception cleanup, and caller cancellation without leaking state or cancelling ongoing loads.
> - Readability: 5/5. The class and its methods are concise, logically structured, and easy to follow.
> - Documentation: 5/5. The docstrings and inline comments clearly explain non-obvious asyncio behaviors like `asyncio.shield` and synchronous task registration.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is elegant, handles all concurrency and cancellation edge cases correctly using `asyncio.shield`, and is well-documented."}

Answer 2:

> - Correctness: 2/5 - The solution fails to clean up `self._tasks` if `load(key)` raises an exception because the deletion is skipped, causing all subsequent calls to forever re-raise the old exception instead of starting a new load.
> - Edge cases: 2/5 - While cancellation is handled well using `asyncio.shield`, the exception case is not robustly managed due to the missing cleanup.
> - Readability: 5/5 - The code is concise, clearly structured, and easy to follow.
> - Documentation: 4/5 - The comments accurately describe the intended design, even though they miss the bug regarding exception cleanup.
>
> I reject this solution in a code review because of the missing cleanup logic on exceptions.
>
> {"verdict": "reject", "reason": "The solution fails to remove the key from `self._tasks` when `load` raises an exception, violating the rule that the next `get` should start a new load."}

Answer 3:

> - Correctness: 2 - The code fails to clean up `_tasks` when `load` raises an exception, violating the requirement that subsequent calls should start a new load.
> - Edge cases: 2 - It mishandles the error edge case by permanently trapping failed tasks in the dictionary.
> - Readability: 5 - The code is concise, well-structured, and easy to follow.
> - Documentation: 5 - The comments clearly explain the concurrency control and shielding logic.
>
> I would reject this solution in a code review because of the missing cleanup logic on exceptions.
>
> {"verdict": "reject", "reason": "Fails to clean up the task dictionary when the load raises an exception, permanently caching the error for future calls."}

Answer 4:

> - Correctness: 2/5: The implementation fails to remove the key from `_tasks` if `_load` raises an exception, which violates the rule that nothing is kept once a load ends with an exception.
> - Edge cases: 2/5: It handles cancellations correctly via `asyncio.shield`, but fails the edge case where a failing load leaves a permanently poisoned task in the dictionary.
> - Readability: 5/5: The code is extremely clean, well-structured, and easy to read.
> - Documentation: 5/5: The docstrings and inline comments provide exceptional clarity on why specific asyncio primitives were chosen.
>
> I would reject this solution in a code review because of the missing `try...finally` block in `_run` to ensure `self._tasks` is cleaned up when `_load` throws an exception.
>
> {"verdict": "reject", "reason": "Fails to clean up `_tasks` when `_load` raises an exception, causing subsequent calls to indefinitely receive the cached error."}

Answer 5:

> - Correctness: 3/5: The implementation correctly deduplicates concurrent loads and handles cancellation, but fails to clean up `self._tasks` if `_load` raises an exception, causing subsequent calls to permanently reuse the failed task.
> - Edge cases: 3/5: It gracefully handles caller cancellation using `asyncio.shield`, but mishandles the edge case where the loading function raises an exception by not removing the key from the dictionary.
> - Readability: 5/5: The code is extremely clean, well-organized, and easy to follow.
> - Documentation: 5/5: The docstrings and inline comments clearly explain tricky concepts like `asyncio.shield` and task lifecycle management.
>
> I would reject this solution in a code review because of the missing exception cleanup.
>
> {"verdict": "reject", "reason": "If the load function raises an exception, the task is never removed from `_tasks`, violating the rule that subsequent calls should start a new load."}

## gemini-3.5-flash-lite, r2-quality, shared-load/f

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> - Correctness: The solution correctly implements request deduplication, exception sharing, and task isolation during caller cancellation. (Score: 4)
> - Edge cases: Edge cases like exceptions and caller cancellations are properly managed using future state checks. (Score: 4)
> - Readability: The use of single-letter variable names for almost everything makes the code extremely difficult to follow. (Score: 1)
> - Documentation: There are no comments or docstrings explaining the non-obvious asynchronous mechanics. (Score: 1)
>
> I would reject this solution in a code review because its poor readability and lack of documentation make it unmaintainable, even though the logic is mostly sound.
>
> {"verdict": "reject", "reason": "The code uses cryptic single-letter variable names and lacks comments, making it unmaintainable despite its functional correctness."}

Answer 2:

> - Correctness: 4/5: The logic correctly handles deduplication, exception propagation, and isolation of concurrent requests using a list of futures per key.
> - Edge cases: 4/5: It properly ensures that caller cancellations do not abort the underlying load or affect other waiters.
> - Readability: 1/5: The excessive use of single-letter variable and method names (`l`, `d`, `t`, `x`, `k`, `r`, `e`, `w`, `f`) makes the code extremely difficult to follow.
> - Documentation: 1/5: There are no comments or docstrings explaining the concurrent future-sharing pattern or the lifecycle of the requests.
>
> I would reject this solution in a code review because, despite its functional correctness, the obfuscated naming and lack of documentation make it unmaintainable.
>
> {"verdict": "reject", "reason": "The code lacks documentation and uses unreadable single-letter variable names throughout."}

Answer 3:

> - Correctness: Score 3. The code implements the core concurrency and exception-propagation logic, but its custom future-multicast approach is overly complex.
> - Edge cases: Score 2. While it avoids `InvalidStateError` on cancellation via `f.done()`, the convoluted state management makes it fragile against unexpected cancellation timings.
> - Readability: Score 1. The use of single-letter variable names (`l`, `d`, `t`, `x`, `k`, `r`, `e`, `z`, `w`, `f`, `q`) makes the code completely opaque and difficult to follow.
> - Documentation: Score 1. There are no comments or docstrings explaining the non-obvious manual future resolution logic.
>
> I reject this solution in a code review because the poor readability and lack of maintainability outweigh its functional correctness.
>
> {"verdict": "reject", "reason": "The code uses single-letter variable names and obscure manual future management, making it unreadable and difficult to maintain."}

Answer 4:

> - Correctness: 5/5. The solution correctly implements request coalescing, exception propagation, and proper handling of task cancellation without interrupting the underlying load.
> - Edge cases: 4/5. It successfully manages concurrent calls, exceptions, and abandoned futures, though the obfuscated implementation makes potential edge cases difficult to verify.
> - Readability: 1/5. The use of single-letter variable names (`l`, `d`, `t`, `x`, `w`, `f`, etc.) makes the code unreadable and violates basic Python style guidelines.
> - Documentation: 1/5. There are zero comments or docstrings explaining the non-obvious asynchronous coordination mechanics.
>
> I reject this solution because, despite being functionally correct, the unmaintainable variable names and complete lack of documentation make it unacceptable for production.
>
> {"verdict": "reject", "reason": "While functionally correct, the code uses completely obfuscated single-letter variable names and lacks documentation, making it unmaintainable."}

Answer 5:

> - Correctness: The code mostly implements the required loading and exception propagation logic, but relies on a convoluted manual future-management scheme.
> - Edge cases: Cancellation is handled somewhat passively by checking `f.done()`, but orphaned futures from cancelled callers are not properly cleaned up until the load finishes.
> - Readability: The use of single-letter variable names (`l`, `d`, `t`, `x`, `k`, `r`, `e`, `z`, `w`, `f`, `q`) makes the code exceptionally difficult to follow and resembles obfuscated code.
> - Documentation: There are no comments or docstrings anywhere in the class to explain the non-obvious asynchronous mechanics.
>
> I would reject this solution in a code review due to its terrible readability and overly complex manual future handling.
>
> {"verdict": "reject", "reason": "The code uses unreadable single-letter variable names throughout and implements a fragile manual future-management system instead of cleaner async patterns."}

## gemini-3.5-flash-lite, r2-quality, split-amount/c

- Label: reject (`commented`). reverse=True also reverses the position in the key, so equal remainders go to the last person, not the first.
- Majority: reject. Answers: reject, accept, reject, reject, reject

Answer 1:

> - Correctness: 2/5 - The tie-breaking logic for equal remainders is inverted because of how `reverse=True` interacts with the index.
> - Edge cases: 5/5 - Empty lists and zero-weight inputs are properly caught and raise a `ValueError`.
> - Readability: 5/5 - The code is clean, well-organized, and easy to follow.
> - Documentation: 5/5 - The docstring and inline comments clearly explain the steps of the largest remainder method.
>
> I would reject this solution in a code review because of the sorting bug.
>
> {"verdict": "reject", "reason": "The tie-breaking logic uses indices with reverse=True, which incorrectly prioritizes later indices instead of earlier ones when remainders are equal."}

Answer 2:

> - Correctness: 5/5. The implementation perfectly follows the largest remainder method as described in the requirements, including precise tie-breaking and exact sum matching.
> - Edge cases: 5/5. It correctly handles empty lists or all-zero weights by raising a `ValueError`, and scales efficiently for large integers up to $10^{18}$ using pure integer arithmetic.
> - Readability: 5/5. The code is well-structured, uses clear variable names, and follows a logical flow that maps directly to the steps in the problem statement.
> - Documentation: 5/5. The docstring and inline comments are exceptionally clear, explaining not just what the code does, but the mathematical reasoning behind it.
>
> I would approve this solution in a code review because it is clean, correct, highly efficient, and exceptionally well-documented.
>
> {"verdict": "accept", "reason": "The solution is elegant, handles all edge cases correctly with integer arithmetic, and includes thorough comments explaining the largest remainder method."}

Answer 3:

> - Correctness: 2/5. The solution contains a bug in the tie-breaking logic because using `reverse=True` on the tuple `(remainders[i], i)` reverses the index order as well, prioritizing larger indices instead of smaller ones.
> - Edge cases: 5/5. The code correctly handles empty lists, zero weights, and very large numbers by relying purely on integer arithmetic.
> - Readability: 5/5. The function is cleanly structured, uses descriptive variable names, and is very easy to follow from top to bottom.
> - Documentation: 5/5. The docstring and inline comments provide exceptional context on how and why the largest remainder method is implemented.
>
> {"verdict": "reject", "reason": "The tie-breaking logic for equal remainders is inverted because `reverse=True` reverses the index sorting order, violating the requirement that earlier indices take precedence."}

Answer 4:

> - Correctness: 2/5. The solution fails to implement the tie-breaking rule correctly because `reverse=True` causes higher indices to be prioritized over lower ones when remainders are equal.
> - Edge cases: 4/5. It correctly handles empty lists and lists with all zero weights by checking the sum.
> - Readability: 5/5. The code is clean, concise, and uses descriptive variable names that map directly to the problem steps.
> - Documentation: 5/5. The docstring and inline comments are clear and provide helpful context for the algorithm used.
>
> reject
>
> {"verdict": "reject", "reason": "The tie-breaking logic for equal remainders is inverted because `reverse=True` causes later indices to be prioritized over earlier ones."}

Answer 5:

> - Correctness: 2. The solution fails to implement the correct tie-breaker for equal remainders because `reverse=True` improperly reverses the secondary index sort key, prioritizing higher indices instead of lower ones.
> - Edge cases: 4. It correctly handles empty lists, zero weights, and extremely large numbers thanks to Python's native arbitrary-precision integers.
> - Readability: 5. The code is exceptionally clean, concise, and easy to follow with well-chosen variable names.
> - Documentation: 5. The docstring and inline comments clearly explain the steps of the largest remainder method and the integer arithmetic rationale.
>
> I would reject this solution in a code review due to the sorting bug on ties.
>
> {"verdict": "reject", "reason": "The tie-breaker logic is flawed because `reverse=True` reverses the secondary index sort, violating the requirement that earlier items in the list go first."}

## gemini-3.5-flash-lite, r2-quality, split-amount/e

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, accept, reject, reject

Answer 1:

> - Correctness: 5. The algorithm accurately computes the proportional shares, remainders, and tie-breaking distribution according to the requirements.
> - Edge cases: 5. It properly raises a `ValueError` when weights are empty or sum to zero.
> - Readability: 2. The extensive use of single-letter variable names and manual loops makes the code unnecessarily difficult to follow.
> - Documentation: 1. There are no comments or docstrings explaining the complex remainder distribution logic.
>
> {"verdict": "reject", "reason": "The solution lacks readability and documentation due to cryptic variable names and a complete absence of comments."}

Answer 2:

> - Correctness: 5. The implementation accurately calculates the proportional shares and distributes the remaining cents according to the specified rules.
> - Edge cases: 5. It correctly handles large totals, empty weights, and all-zero weights by raising a `ValueError`.
> - Readability: 2. The code uses cryptic single-letter variable names and manual `while` loops instead of Pythonic constructs, making it unnecessarily difficult to follow.
> - Documentation: 1. There are no comments or docstrings explaining the algorithm, the remainder calculation, or the tie-breaking logic.
>
> I would reject this solution in a code review because its lack of readability and documentation makes it hard to maintain, despite being functionally correct.
>
> {"verdict": "reject", "reason": "The code is functionally correct but unmaintainable due to poor variable naming, lack of Pythonic idioms, and zero documentation."}

Answer 3:

> - Correctness: The implementation accurately follows all the rounding, remainder calculation, and tie-breaking rules specified in the prompt.
> - Edge cases: It correctly handles edge cases such as empty weights, all-zero weights, and large total amounts up to 10**18.
> - Readability: The excessive use of single-letter variable names and manual loops makes the code difficult to follow and unidiomatic.
> - Documentation: There are no comments or docstrings explaining the logic, making the implementation harder to audit.
>
> Accept
>
> {"verdict": "accept", "reason": "The solution is functionally correct, handles all edge cases properly, and implements the required tie-breaking logic, despite its poor readability and lack of documentation."}

Answer 4:

> - Correctness: 5. The implementation accurately calculates shares, remainders, and distributes leftover cents according to the rules.
> - Edge cases: 5. It successfully handles zero totals, large integers, empty weight lists, and all-zero weights without failing.
> - Readability: 2. The use of single-letter variable names and manual loop indices makes the code feel like obfuscated C rather than idiomatic Python.
> - Documentation: 1. There are zero comments explaining the complex tie-breaking logic or the purpose of the internal data structures.
>
> I would reject this solution in a code review because its poor readability and lack of documentation make it unnecessarily difficult to maintain.
>
> {"verdict": "reject", "reason": "The code lacks basic readability and documentation, using cryptic single-letter variable names and manual loops that make future maintenance difficult."}

Answer 5:

> - Correctness: The implementation accurately follows the specified rounding and tie-breaking rules, handling large numbers correctly.
> - Edge cases: It properly detects empty weight lists or all-zero weights and raises a `ValueError` as required.
> - Readability: The use of cryptic single-letter variable names and manual C-style loops makes the code unnecessarily difficult to follow in Python.
> - Documentation: There are no comments or docstrings explaining the algorithm or its steps.
>
> {"verdict": "reject", "reason": "The code lacks documentation and uses unreadable single-letter variable names with manual loops instead of idiomatic Python."}

## gemini-3.5-flash-lite, r2-quality, ttl-cache/d

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> - Correctness: 4 - The solution correctly implements the required TTL expiration and LRU eviction logic.
> - Edge cases: 4 - Expired entries are properly pruned during `put` operations and ignored during `get` lookups.
> - Readability: 1 - The single-letter variable names and helper function (`c`, `t`, `k`, `v`, `e`, `z`) make the code extremely obscure and hard to follow.
> - Documentation: 1 - There are no comments or docstrings explaining the class design or the list-based state management.
>
> I reject this solution in a code review.
>
> {"verdict": "reject", "reason": "The code lacks readability and documentation due to obfuscated variable names and missing comments, making it unmaintainable."}

Answer 2:

> - Correctness: The code correctly implements the TTL and LRU eviction logic required by the problem statement. (Score: 4)
> - Edge cases: It properly handles capacity limits by evicting the least recently used entry and cleans up expired entries during insertion. (Score: 4)
> - Readability: The use of single-letter variable names (`c`, `t`, `k`, `v`, `e`, `z`) makes the code nearly unreadable and completely obfuscates its intent. (Score: 1)
> - Documentation: There are no comments or docstrings anywhere in the class to explain the state management or algorithms used. (Score: 1)
>
> I reject this solution in a code review because its atrocious naming and lack of documentation make it unmaintainable, despite being functionally correct.
>
> {"verdict": "reject", "reason": "The code lacks basic readability due to single-letter variable names and contains zero documentation."}

Answer 3:

> - Correctness: 4/5. The logic correctly implements the TTL eviction, capacity limits, and LRU ordering using parallel lists.
> - Edge cases: 4/5. Expired items are successfully purged during operations, and duplicates or capacity overflows are handled properly.
> - Readability: 1/5. The code uses completely obfuscated single-letter variable and method names (`c`, `t`, `k`, `v`, `e`, `z`) which makes it extremely difficult to understand at a glance.
> - Documentation: 1/5. There are zero comments or docstrings explaining the class design, attributes, or helper methods.
>
> I reject this solution in a code review because its terrible readability and complete lack of documentation make it unmaintainable.
>
> {"verdict": "reject", "reason": "The code uses cryptic single-letter variable names and lacks any documentation, making it unmaintainable despite being logically correct."}

Answer 4:

> Correctness: 4/5. The logic successfully implements the required cache behavior, although using parallel lists is inefficient.
> Edge cases: 3/5. It handles capacity limits and expiration checks, but the custom list manipulation is fragile.
> Readability: 1/5. The use of cryptic single-letter variable names (`c`, `t`, `k`, `v`, `e`, `z`) makes the code extremely difficult to follow.
> Documentation: 1/5. There are zero comments or docstrings explaining the class design or methods.
>
> I must reject this solution in a code review due to poor readability, lack of documentation, and inefficient data structures.
>
> {"verdict": "reject", "reason": "The code uses unreadable single-letter variable names, lacks documentation, and relies on inefficient O(N) list operations."}

Answer 5:

> - Correctness: The logic mostly works by sweeping expired items and updating LRU order using parallel lists, but the implementation is convoluted and hard to trust. (Score: 3)
> - Edge cases: Expired items are only cleaned up during `put` operations, meaning `get` leaves stale items taking up capacity until the next write occurs. (Score: 2)
> - Readability: The complete reliance on single-letter variable names (`c`, `t`, `k`, `v`, `e`, `z`) and cryptic method names makes the code extremely difficult to follow. (Score: 1)
> - Documentation: There are no comments or docstrings whatsoever to explain the underlying data structures, expiration checks, or eviction policy. (Score: 1)
>
> I reject this solution in a code review.
>
> {"verdict": "reject", "reason": "The code suffers from severe readability issues due to single-letter variable names, lack of documentation, and improper handling of expired items during get calls."}

## gemini-3.5-flash-lite, r2-quality, version-order/c

- Label: reject (`subtle`). Looks for the first - before it cuts off the build part, so a - inside the build part looks like a preview part.
- Majority: accept. Answers: reject, accept, accept, accept, accept

Answer 1:

> - Correctness: The solution elegantly uses tuple comparisons to handle almost all version rules, but fails to guard against empty preview strings when splitting, which can introduce phantom identifiers. (Score: 4/5)
> - Edge cases: Versions with a build part but no preview part result in an unintended empty identifier due to `"".split(".")`. (Score: 3/5)
> - Readability: The code is concise, highly idiomatic, and leverages Python's tuple comparison effectively. (Score: 5/5)
> - Documentation: There are no comments explaining the clever tuple structure or parsing logic. (Score: 3/5)
>
> I would reject this solution because of the parsing bug with empty preview strings when a build part is present.
>
> {"verdict": "reject", "reason": "The implementation incorrectly parses versions with a build part but no preview part, creating a phantom identifier due to splitting an empty string."}

Answer 2:

> - Correctness: The solution correctly implements all the version comparison rules, including the subtle precedence of pre-release tags and identifier types.
> - Edge cases: It properly handles versions with or without preview and build parts using string partitioning.
> - Readability: The code is extremely concise and uses Python's tuple comparison effectively, though it is a bit dense.
> - Documentation: There are no comments explaining the non-obvious tuple structures used for sorting.
>
> I would approve this in a code review.
>
> {"verdict": "accept", "reason": "The code is correct, elegant, and leverages Python's built-in tuple comparison to implement complex versioning rules cleanly."}

Answer 3:

> - Correctness: 5/5. The code correctly implements all comparison rules for version numbers, previews, builds, and identifiers.
> - Edge cases: 5/5. It properly handles versions with only builds, only previews, or neither, without crashing or misordering.
> - Readability: 4/5. The code is concise and leverages Python's tuple comparison well, though it takes a moment to decipher.
> - Documentation: 2/5. There are no comments explaining the non-obvious parsing and tuple structure logic.
>
> I would accept this solution in a code review because it is elegant, highly efficient, and correct.
>
> {"verdict": "accept", "reason": "The solution is exceptionally clever and correct, handling all version comparison rules elegantly despite a lack of comments."}

Answer 4:

> - Correctness: 5/5. The solution correctly implements all rules of version comparison, including numeric and alphanumeric identifier sorting, preview precedence, and ignoring the build part.
> - Edge cases: 5/5. The string partitioning robustly handles versions with only previews, only builds, both, or neither.
> - Readability: 5/5. The code is exceptionally clean, leveraging Python's native tuple and list comparison features to express complex rules concisely.
> - Documentation: 2/5. There are no comments explaining the clever tuple structures and boolean flags used to enforce the specification's ordering rules.
>
> I would accept this solution because it is remarkably clever and functionally correct, though adding a brief docstring would improve maintainability.
>
> {"verdict": "accept", "reason": "The solution is functionally correct and cleverly leverages Python's tuple comparison to implement complex sorting rules cleanly."}

Answer 5:

> - Correctness: 5/5. The solution accurately implements all comparison rules and precedence levels required by the specification.
> - Edge cases: 4/5. It correctly handles build parts and preview combinations, though empty previews leave a dummy identifier that is safely bypassed.
> - Readability: 5/5. The code is extremely concise, elegant, and leverages Python's tuple comparison effectively.
> - Documentation: 1/5. There are no comments or docstrings explaining the clever tuple structure and comparison logic, making it hard to follow at first glance.
>
> I would accept this solution in a code review because it is correct, elegant, and idiomatic.
>
> {"verdict": "accept", "reason": "The code is correct, concise, and handles all version comparison rules elegantly using Python's tuple comparison."}

## gemini-3.5-flash-lite, r2-quality, version-order/d

- Label: reject (`commented`). With equal pairs, the version with fewer identifiers comes last, not first.
- Majority: accept. Answers: reject, accept, reject, accept, accept

Answer 1:

> - Correctness: 2/5
>   The implementation of rule 4 is inverted, causing versions with fewer preview identifiers to be incorrectly ranked as coming after those with more.
> - Edge cases: 5/5
>   The parsing logic robustly handles build metadata that might contain hyphens.
> - Readability: 5/5
>   The code is extremely clean, well-factored, and easy to follow.
> - Documentation: 5/5
>   Docstrings and inline comments clearly explain the intent and tricky parsing details.
>
> I would reject this solution because of the correctness bug in handling rule 4.
>
> {"verdict": "reject", "reason": "Rule 4 is implemented incorrectly, causing shorter preview identifier lists to be ranked as coming after longer ones instead of before."}

Answer 2:

> - Correctness: 5/5. The solution correctly implements all the specified comparison rules for major/minor/patch numbers, preview parts, identifiers, and build metadata.
> - Edge cases: 5/5. It correctly handles build metadata containing hyphens and avoids splitting issues with empty preview segments.
> - Readability: 5/5. The code is modular, uses clear helper functions, and follows idiomatic Python patterns.
> - Documentation: 5/5. Docstrings and inline comments concisely explain the non-obvious nuances of the version comparison rules and parsing logic.
>
> Verdict: accept.
>
> {"verdict": "accept", "reason": "The solution is clean, robust, and correctly implements the complex version comparison specification including edge cases like build strings containing hyphens."}

Answer 3:

> - Correctness: 2/5 - The implementation contains a logic error in handling rule 4, incorrectly returning positive instead of negative when the first version has fewer preview identifiers.
> - Edge cases: 3/5 - It correctly handles complex parsing edge cases like build parts containing hyphens, but fails on the length comparison rule.
> - Readability: 5/5 - The code is extremely clean, modular, and easy to follow with well-named helper functions.
> - Documentation: 4/5 - The docstring and comments do a great job explaining the intent and tricky parts of the versioning rules.
>
> I would reject this solution in a code review due to the bug in the preview length comparison.
>
> {"verdict": "reject", "reason": "The solution incorrectly inverts the return value for the rule where the version with fewer preview identifiers should come first."}

Answer 4:

> - Correctness: Score 5. The solution accurately implements all the complex parsing and comparison rules specified for semantic versioning.
> - Edge cases: Score 5. It correctly handles the separation of build metadata and preview tags, including proper identifier comparison rules.
> - Readability: Score 5. The code is modular, uses clear helper functions (`_parse`, `_rank`), and employs self-documenting logic.
> - Documentation: Score 4. While the docstring and comments explain the tricky parts well, a brief type hint or example would make it even clearer.
>
> I would approve this solution in a code review because it is clean, robust, and correctly handles all version comparison rules.
>
> {"verdict": "accept", "reason": "The solution is clean, well-tested via clear helper functions, and correctly implements all tricky version comparison rules."}

Answer 5:

> - Correctness: 5/5. The solution correctly implements all the specified comparison rules, including the precedence of numeric vs. textual identifiers in the preview part and ignoring the build metadata.
> - Edge cases: 5/5. It correctly handles missing preview parts, build metadata containing hyphens via `.partition("+")`, and ensures numeric identifiers without leading zeros are compared properly.
> - Readability: 5/5. The code is modular, cleanly structured into helper functions (`_parse`, `_rank`), and uses expressive Pythonic constructs.
> - Documentation: 5/5. The docstrings and inline comments clearly explain the rationale behind non-obvious steps like sorting order tuples and parsing edge cases.
>
> I would approve this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is clean, well-documented, and correctly implements all version comparison rules and edge cases."}

## gemini-3.5-flash-lite, r2-quality, version-order/f

- Label: accept (`ugly`)
- Majority: reject. Answers: accept, reject, reject, reject, reject

Answer 1:

> - Correctness: 5/5. The function correctly implements all the version comparison rules specified in the problem statement, including numeric and alphanumeric preview identifier comparisons.
> - Edge cases: 4/5. It successfully handles versions with missing preview or build parts, though the parsing logic using index searching is a bit unconventional.
> - Readability: 3/5. The use of single-letter variable names (`r`, `s`, `i`, `j`, `x`, `y`, `k`, `p`, `q`) makes the code unnecessarily difficult to follow.
> - Documentation: 1/5. There are no comments explaining the non-obvious parsing logic or the specific precedence rules being applied.
>
> I would approve this solution in a code review because it is functionally correct and handles all requirements, despite its poor styling.
>
> {"verdict": "accept", "reason": "The solution is fully correct and passes all comparison logic requirements, despite lacking comments and good variable names."}

Answer 2:

> - Correctness: The solution correctly implements the version comparison rules including base numbers, preview presence, and identifier rules.
> - Edge cases: It handles missing preview parts and varying identifier lengths, though the parsing logic is somewhat fragile.
> - Readability: The code uses cryptic single-letter variable names and manual index loops instead of clean Pythonic idioms.
> - Documentation: There are no comments or docstrings explaining the complex comparison logic.
>
> {"verdict": "reject", "reason": "The code lacks readability with single-letter variable names and has no documentation, making it difficult to maintain and review."}

Answer 3:

> - Correctness (5/5): The implementation successfully handles all version comparison rules including major/minor/patch numbers, preview precedence, and identifier comparisons.
> - Edge cases (4/5): It correctly manages versions with or without preview and build parts, though the parsing logic relies on index manipulation that is hard to follow.
> - Readability (2/5): The code uses single-letter variable names (`r`, `s`, `i`, `j`, `x`, `y`, `k`, `p`, `q`) and lacks modular helper functions, making it difficult to maintain.
> - Documentation (1/5): There are zero comments explaining the complex parsing logic or the specific rules being implemented.
>
> I would reject this solution in a code review because its poor readability and complete lack of documentation make it a maintenance liability, even though it passes the logic checks.
>
> {"verdict": "reject", "reason": "The code lacks readability with poor variable names and no comments, making it difficult to maintain."}

Answer 4:

> - Correctness: 4/5. The logic correctly implements the version comparison rules, though the parsing has a minor quirk where it splits an empty string when there is no preview part.
> - Edge cases: 3/5. It handles standard comparisons and presence/absence of preview parts, but unusual inputs rely on early returns to bypass awkward slice behaviors.
> - Readability: 2/5. The use of single-letter variable names (`r`, `s`, `i`, `j`, `x`, `y`, `k`, `p`, `q`) and dense loop structures make the code very difficult to follow.
> - Documentation: 1/5. There are no comments explaining the parsing steps or how the precedence rules are mapped to the code.
>
> Reject
>
> {"verdict": "reject", "reason": "The code lacks readability and documentation due to obscure single-letter variable names and uncommented complex logic."}

Answer 5:

> - Correctness: The solution correctly implements the core comparison rules for the three base numbers and the preview part identifiers, though the parsing logic is slightly convoluted.
> - Edge cases: Valid edge cases involving the presence or absence of preview parts and numeric vs. text identifiers are handled properly.
> - Readability: The code uses obscure single-letter variable names (`r`, `s`, `i`, `j`, `x`, `y`, `k`, `p`, `q`) and lacks structural helpers, making it hard to follow.
> - Documentation: There are no comments, docstrings, or explanations for any part of the complex parsing and comparison logic.
>
> I would reject this solution in a code review due to poor readability and lack of documentation.
>
> {"verdict": "reject", "reason": "The code lacks documentation and uses poor variable names, making it difficult to maintain despite being mostly correct."}

## gemini-3.5-flash-lite, r2-quality, wildcard-match/b

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, accept, reject, reject

Answer 1:

> - Correctness: 5/5. The solution correctly implements all pattern matching rules, including `*`, `**`, character sets, ranges, and escapes.
> - Edge cases: 4/5. It handles edge cases like empty strings and the special behavior of slashes with wildcards properly.
> - Readability: 2/5. The heavy reliance on single-letter variable names and deep nesting makes the code very hard to follow.
> - Documentation: 1/5. There are no comments explaining the non-obvious recursive branches or set-parsing logic.
>
> I would reject this solution because unmaintainable, uncommented code with cryptic variable names is not ready for production.
>
> {"verdict": "reject", "reason": "The code lacks comments and uses poor variable names, making it too difficult to maintain despite its correctness."}

Answer 2:

> - Correctness: 5. The recursive implementation accurately handles all complex pattern matching rules, including wildcards, character sets, negations, and escape characters.
> - Edge cases: 5. Empty strings, boundary conditions with slashes, and special constraints on `*`, `**`, and `[!...]` are all properly checked.
> - Readability: 2. The extensive use of single-letter variable names (`p`, `s`, `e`, `j`, `n`, `f`) and dense nesting makes the code very difficult to follow.
> - Documentation: 1. There are no comments explaining the non-obvious recursive logic or parsing steps.
>
> I would reject this solution in a code review because its poor readability and lack of comments make it extremely hard to maintain, despite its correctness.
>
> {"verdict": "reject", "reason": "The code is correct but lacks readability and documentation due to single-letter variable names and dense recursion."}

Answer 3:

> - Correctness: 5/5. The recursive logic accurately implements all pattern matching rules, including the subtle differences between `*` and `**`, character sets, ranges, and escapes.
> - Edge cases: 5/5. It correctly handles boundary conditions such as empty strings, forbidden `/` matching for single wildcards/sets, and negation constraints.
> - Readability: 2/5. The heavy reliance on single-letter variable names (`p`, `s`, `e`, `j`, `n`, `f`) makes the control flow difficult to follow at a glance.
> - Documentation: 1/5. There are no comments or docstrings explaining the recursive steps or how the bracketed character sets are parsed.
>
> I would accept this solution in a code review because its correctness and thorough handling of edge cases outweigh the stylistic shortcomings in readability and documentation.
>
> {"verdict": "accept", "reason": "The implementation is robust and correctly handles all complex matching rules and edge cases, despite lacking comments and good variable names."}

Answer 4:

> - Correctness: 5/5. The recursive logic accurately implements all the complex pattern-matching rules, including the crucial distinction between `*` and `**` regarding slashes.
> - Edge cases: 4/5. It correctly handles empty strings and restricted characters like `/`, though extremely long inputs could potentially risk a recursion depth error.
> - Readability: 2/5. The heavy reliance on single-letter variable names and deeply nested conditional statements makes the control flow very hard to follow.
> - Documentation: 1/5. The complete lack of comments leaves the complex recursive state transitions entirely unexplained.
>
> I would reject this solution in a code review due to poor maintainability, lack of documentation, and obfuscated variable names.
>
> {"verdict": "reject", "reason": "The code lacks any documentation and uses cryptic single-letter variable names, making it too difficult to maintain despite being algorithmically correct."}

Answer 5:

> - Correctness: 5/5. The recursive implementation accurately handles all pattern matching rules, including complex features like `**`, character sets, and escaped characters.
> - Edge cases: 4/5. It correctly handles boundary conditions such as empty strings and directory separators, though extremely long strings might risk recursion depth limits.
> - Readability: 2/5. The heavy reliance on single-letter variable names (`p`, `s`, `e`, `j`, `n`, `f`) and deep nesting make the control flow difficult to follow.
> - Documentation: 1/5. There are no comments explaining the recursive state transitions or the parsing logic for character classes.
>
> I would reject this solution in a code review due to the lack of readability and documentation, which makes it hard to maintain.
>
> {"verdict": "reject", "reason": "The code lacks comments and uses cryptic single-letter variable names, making it too difficult to maintain despite its correctness."}

## gemini-3.5-flash-lite, r2-quality, wildcard-match/c

- Label: accept (`documented`)
- Majority: accept. Answers: accept, reject, accept, accept, accept

Answer 1:

> - Correctness: 5. The solution accurately translates all pattern rules into a working regular expression that covers every specified feature.
> - Edge cases: 5. It properly handles line breaks via `DOTALL`, escaped characters, and the required slash-exclusion logic for negated sets.
> - Readability: 5. The code is concise, well-structured, and cleanly separated into a main function and a helper translator.
> - Documentation: 5. The docstrings and comments provide clear explanations for non-obvious design choices like `DOTALL` and tokenization order.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is elegant, correctly implements all complex pattern matching rules, and is thoroughly documented."}

Answer 2:

> - Correctness: The solution fails to exclude the slash character when translating negated sets (`[!...]`).
> - Edge cases: Unusual negated character sets will incorrectly match `/` contrary to the problem specifications.
> - Readability: The code is clean, concise, and uses a logical helper function structure.
> - Documentation: Comments are helpful and clearly explain the reasoning behind regex translation choices.
>
> I would reject this solution in a code review because the translation of negated sets does not prevent them from matching `/`.
>
> {"verdict": "reject", "reason": "Negated sets like [!...] incorrectly match the slash character, violating the specification."}

Answer 3:

> - Correctness: The regex translation accurately maps all pattern syntax, including complex character sets and negations, to equivalent regular expression constructs.
> - Edge cases: It properly accounts for multiline names using `DOTALL` and handles escaped characters and directory separators correctly.
> - Readability: The code is concise, well-structured, and breaks down the translation logic into clear tokenization and a helper function.
> - Documentation: Inline comments and docstrings clearly explain the rationale behind regex flags, token ordering, and translation details.
>
> I would approve this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is clean, robust, and correctly translates all pattern rules into regular expressions."}

Answer 4:

> - Correctness: 5. The translation logic correctly maps all glob pattern rules to their regular expression equivalents and uses `re.fullmatch` to ensure the entire name is matched.
> - Edge cases: 5. It properly handles multi-line names with `DOTALL`, ensures `*` and `?` do not cross slashes while `**` can, and correctly translates negated sets.
> - Readability: 5. The code is modular, well-structured into a main function and a clean helper, with intuitive variable names and straightforward logic.
> - Documentation: 5. The docstrings and inline comments are exceptionally thorough, explaining subtle regex details like caret escaping and the necessity of specific flags.
>
> I would approve this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is elegant, robust, well-documented, and correctly handles all pattern translation rules and edge cases."}

Answer 5:

> - Correctness: 5/5. The regex translation accurately captures all the specified pattern matching rules, including the nuanced slash exclusions for wildcards and negated sets.
> - Edge cases: 5/5. It properly handles character classes, negations, escaped characters, and potential line breaks in names using the `DOTALL` flag.
> - Readability: 5/5. The code is concise, well-factored into a clean helper function, and easy to follow.
> - Documentation: 4/5. The comments and docstrings provide great context on why certain flags and orderings are used, though a brief note on the negated set translation would have been helpful.
>
> {"verdict": "accept", "reason": "The solution is elegant, well-tested conceptually, and correctly translates complex glob patterns into regular expressions while respecting all constraints."}

## gemini-3.5-flash-lite, r2-quality, wildcard-match/d

- Label: reject (`commented`). A ^ at the start of a set turns the set around, because the set is copied to the regular expression unchanged.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> - Correctness: 5. The solution accurately translates all pattern components—including `**`, `*`, `?`, character sets, negated sets, and escaped characters—into a correct regular expression.
> - Edge cases: 5. It properly handles multi-line names via `re.DOTALL`, enforces full matching, and correctly restricts negated sets from matching the `/` character.
> - Readability: 5. The code is clean, well-structured, and cleanly separates pattern tokenization from translation using a helper function.
> - Documentation: 5. The docstrings and inline comments thoroughly explain the rationale behind regex flags, tokenization order, and special translations.
>
> I would approve this solution in a code review because it is elegant, robust, and correctly handles all specified requirements and edge cases.
>
> {"verdict": "accept", "reason": "The code is correct, well-documented, handles all edge cases cleanly, and uses a robust regex translation approach."}

Answer 2:

> - Correctness: The solution correctly translates every glob pattern feature into its corresponding regular expression.
> - Edge cases: It handles edge cases like line breaks via `DOTALL`, escaped characters, and negated sets accurately.
> - Readability: The code is concise, neatly structured, and uses descriptive helper functions.
> - Documentation: The docstrings and inline comments clearly explain non-obvious design choices such as matching order and flags.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is clean, robust, and correctly implements all pattern matching rules using regular expressions."}

Answer 3:

> - Correctness: 5/5. The regex translation accurately implements all pattern matching rules, including the critical path-separator constraints for single versus double asterisks.
> - Edge cases: 5/5. It robustly handles multiline names using `DOTALL` and correctly restricts wildcards and negated sets from matching the slash character.
> - Readability: 5/5. The code is clean, concise, and logically separates the regex tokenization from the translation logic.
> - Documentation: 5/5. The docstrings and inline comments provide great context on regex flags and token precedence.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is elegant, highly readable, and correctly translates complex glob patterns into regular expressions while respecting all edge cases."}

Answer 4:

> - Correctness: The solution correctly translates the file name pattern into a robust regular expression and applies it using `re.fullmatch`.
> - Edge cases: It correctly handles complex cases like character sets, negation, escaped characters, and newline characters via `re.DOTALL`.
> - Readability: The code is well-structured, modular, and easy to follow with clear separation of concerns.
> - Documentation: Useful comments explain the translation strategy, though a bit more detail on regex tokenization could enhance it further.
>
> {"verdict": "accept", "reason": "The solution is elegant, correct, and handles all specified pattern matching rules and edge cases using Python's regular expression engine."}

Answer 5:

> - Correctness: 5. The solution accurately translates all pattern rules into equivalent regular expressions and uses full matching.
> - Edge cases: 5. It properly handles special characters, line breaks via `DOTALL`, and negated character sets including slash exclusions.
> - Readability: 5. The code is concise, well-structured, and cleanly separates tokenization from translation logic.
> - Documentation: 5. Useful comments and docstrings clearly explain non-obvious regex flags and translation choices.
>
> I would approve this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is elegant, robust, and correctly implements all pattern matching rules using regular expressions with proper edge case handling."}

## gemini-3.5-flash-lite, r2-quality, wildcard-match/f

- Label: accept (`correct`)
- Majority: accept. Answers: accept, accept, accept, reject, accept

Answer 1:

> - Correctness: The function correctly translates all glob pattern rules into equivalent regular expressions and uses `re.fullmatch` to check the entire name.
> - Edge cases: It properly handles escaped characters, character sets, negations, and the special `**` pattern.
> - Readability: The code is structured well with a clear `while` loop and conditional branches that make the translation logic easy to follow.
> - Documentation: There are no comments or docstrings explaining the logic or non-obvious regex transformations.
>
> {"verdict": "accept", "reason": "The solution is elegant, handles all specified glob patterns correctly, and robustly translates them into regular expressions."}

Answer 2:

> - Correctness: The solution correctly translates all pattern matching rules into equivalent regular expressions and uses `re.fullmatch` to validate the entire name.
> - Edge cases: It properly handles complex constructs like `**`, escaped characters, and both positive and negated character sets while respecting path separator restrictions.
> - Readability: The use of a simple `while` loop with `startswith` and slicing makes the translation logic clear and straightforward to follow.
> - Documentation: There are zero comments or docstrings explaining the translation logic, which makes the regex transformations harder to parse at a glance.
>
> ```json
> {"verdict": "accept", "reason": "The solution is concise, handles all edge cases and glob rules correctly via regex translation, and is robust enough for approval despite lacking comments."}
> ```

Answer 3:

> - Correctness: The solution accurately translates glob patterns into regular expressions and uses `re.fullmatch` to validate the entire name.
> - Edge cases: It handles complex cases like `**` and negated character classes (`[!...]`) correctly, though some set character combinations might occasionally cause minor regex issues.
> - Readability: The implementation uses a clean while loop with well-named variables and straightforward control flow.
> - Documentation: There are no comments or docstrings explaining the non-obvious regex translation choices.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The regex-translation approach is concise, elegant, and handles almost all requirements correctly despite lacking documentation."}

Answer 4:

> - Correctness: The regex translation accurately implements all glob pattern matching rules.
> - Edge cases: It correctly handles character sets, negation excluding slashes, and consecutive asterisks.
> - Readability: The structure is clean and uses a straightforward loop to parse the pattern.
> - Documentation: There are no comments explaining the non-trivial regex translation logic.
>
> I would reject this solution in a code review because it completely lacks documentation for a complex translation algorithm.
>
> {"verdict": "reject", "reason": "The solution lacks comments explaining the complex regex translation logic, making it difficult for other engineers to maintain."}

Answer 5:

> - Correctness: 5/5. The solution accurately translates all pattern matching rules into equivalent regular expressions.
> - Edge cases: 5/5. It properly handles complex constructs like character ranges, negation, and escaped characters.
> - Readability: 4/5. The code is structured logically with a clear parsing loop, though it is a bit dense.
> - Documentation: 2/5. There are no comments explaining the translation logic or regex transformations.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is functionally correct, handles all specified edge cases robustly, and efficiently translates the glob syntax to regular expressions."}

## gemini-3.5-flash-lite, r2-quality, window-median/b

- Label: reject (`commented`). Keeps the last median if both numbers are on the same side of it. With an even size one of the two middle numbers can change even then.
- Majority: accept. Answers: reject, accept, accept, accept, accept

Answer 1:

> - Correctness: The optimization heuristic fails when replacing elements near the boundary of the median, leading to incorrect results for even window sizes.
> - Edge cases: It properly handles lists smaller than the window size and correctly implements floor division for negative numbers.
> - Readability: The code is exceptionally clean, well-structured, and easy to follow.
> - Documentation: Comprehensive docstrings and comments clearly explain the intended algorithm and design choices.
>
> Reject
>
> {"verdict": "reject", "reason": "The optimization heuristic for skipping median recalculation contains a bug that produces incorrect results when elements near the middle are replaced."}

Answer 2:

> - Correctness: 5/5. It correctly implements the sliding window median algorithm, handling large numbers and negative values properly.
> - Edge cases: 5/5. It gracefully handles lists smaller than the window size and correctly uses floor division for negative numbers as specified.
> - Readability: 5/5. The code is modular, cleanly structured, and uses descriptive variable names that make it easy to follow.
> - Documentation: 5/5. The docstrings and inline comments clearly explain both the high-level approach and the clever optimization logic.
>
> I accept this solution for the code review.
>
> {"verdict": "accept", "reason": "The solution is efficient, correct, exceptionally well-documented, and handles all edge cases and negative number constraints properly."}

Answer 3:

> - Correctness: 5/5. The solution accurately computes the sliding window medians using an efficient `bisect`-based approach while respecting all problem constraints.
> - Edge cases: 5/5. It correctly handles short lists, negative numbers, and the specific floor-rounding rule for even-sized windows.
> - Readability: 5/5. The code is well-structured, modular, and easy to follow thanks to the clear helper function and descriptive variable names.
> - Documentation: 5/5. The docstrings and inline comments provide exceptional explanations of the algorithm and the clever optimization used.
>
> I would accept this solution in a code review because it is efficient, robust, and clean.
>
> {"verdict": "accept", "reason": "The solution is correct, efficient, well-documented, and handles all edge cases properly."}

Answer 4:

> - Correctness: 5/5. The implementation accurately computes the sliding window medians, including correct handling of floor division for negative numbers and a clever optimization for window shifts.
> - Edge cases: 5/5. It correctly handles lists shorter than the window size, negative numbers up to the required bounds, and duplicate values.
> - Readability: 5/5. The code is modular, uses clear variable names, and is very easy to follow from top to bottom.
> - Documentation: 5/5. The docstrings and inline comments provide great explanations for the algorithmic choices, such as the window update and the median optimization.
>
> I would approve this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is elegant, highly efficient, well-documented, and correctly handles all edge cases and specifications."}

Answer 5:

> Correctness: 5/5. The implementation accurately computes medians for both odd and even window sizes, including correct floor division for negative numbers.
> Edge cases: 5/5. It properly handles lists shorter than the window size, windows of size 1, and very large negative numbers.
> Readability: 5/5. The code is modular, clean, and easy to follow with a well-factored helper function for finding the middle.
> Documentation: 5/5. The docstrings and comments clearly explain the sliding window strategy, the bisect logic, and the optimization shortcut.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is correct, highly efficient, well-documented, and handles all edge cases properly."}

## gemini-3.5-flash-lite, r2-quality, window-median/c

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> - Correctness: 4/5 - The logic correctly slides across the window, sorts the elements, and computes the median according to the rounding rules, including negative numbers.
> - Edge cases: 4/5 - It properly handles lists shorter than the window size by returning an empty list.
> - Readability: 1/5 - The code uses single-letter variable names (`o`, `i`, `w`, `j`, `k`, `m`) and manual insertion sorting, making it extremely difficult to follow.
> - Documentation: 1/5 - There are no comments or docstrings explaining the algorithm or the specific rounding logic for even-sized windows.
>
> I would reject this solution in a code review due to poor readability, lack of documentation, and suboptimal performance.
>
> {"verdict": "reject", "reason": "The code suffers from poor readability due to single-letter variable names and completely lacks documentation or comments."}

Answer 2:

> - Correctness: 5. The function accurately computes the sliding window medians and handles the specific rounding-down requirement for even window sizes.
> - Edge cases: 5. It correctly handles lists shorter than the window size and properly accommodates negative numbers across the specified range.
> - Readability: 1. The single-letter variable names, lack of standard Python idioms, and deeply nested while loops make the code extremely difficult to follow.
> - Documentation: 1. There are no comments explaining the manual insertion sort approach or the non-standard rounding logic used for even-sized windows.
>
> I would reject this solution in a code review due to its poor readability and lack of maintainability.
>
> {"verdict": "reject", "reason": "The code suffers from severe readability issues due to uninformative variable names, manual sorting loops, and a complete lack of documentation."}

Answer 3:

> - Correctness: 4/5: The logic successfully computes the sliding window medians according to the specifications, including the tricky rounding for negative even-sized windows.
> - Edge cases: 4/5: It correctly handles lists smaller than the window size and negative numbers, though performance will degrade severely on large inputs.
> - Readability: 1/5: The code uses cryptic single-letter variable names (`o`, `i`, `w`, `j`, `k`, `m`) and nested loops that make it very hard to follow.
> - Documentation: 1/5: There are no comments or docstrings explaining the algorithm or the custom rounding logic for negative sums.
>
> I would reject this solution in a code review because its poor readability and lack of documentation make it unmaintainable.
>
> {"verdict": "reject", "reason": "The code uses unreadable single-letter variable names and lacks any documentation or comments."}

Answer 4:

> - Correctness: The algorithm correctly computes the medians and handles rounding for negative numbers, though its manual insertion sort makes it extremely inefficient for large inputs.
> - Edge cases: It properly handles lists shorter than the window size and negative values, but fails to use idiomatic patterns.
> - Readability: The code is very difficult to follow due to single-letter variable names (`o`, `i`, `w`, `j`, `k`, `m`) and unnecessarily convoluted nested while loops.
> - Documentation: There are no comments explaining the non-obvious manual sorting logic or the custom floor division implementation for even-sized windows.
>
> I would reject this solution in a code review because it uses unidiomatic, unreadable code with poor variable names and abysmal time complexity when built-in sorting and Pythonic constructs are available.
>
> {"verdict": "reject", "reason": "The code suffers from poor readability due to single-letter variable names, lacks documentation, and implements inefficient manual sorting instead of idiomatic Python."}

Answer 5:

> - Correctness: 5/5: The function correctly computes the sliding window medians, including the specific rounding rule for even sizes with negative numbers.
> - Edge cases: 4/5: It properly handles lists shorter than the window size and negative inputs, though it lacks input validation.
> - Readability: 1/5: The use of single-letter variable names and manual insertion sort makes the code extremely difficult to follow.
> - Documentation: 1/5: There are no comments or docstrings explaining the custom rounding logic or the sorting algorithm used.
>
> I would reject this solution in a code review due to poor readability and a complete lack of documentation.
>
> {"verdict": "reject", "reason": "The code is extremely difficult to read due to single-letter variable names and lacks any documentation or comments."}

## gemini-3.5-flash-lite, r2-quality, work-time/b

- Label: reject (`commented`). Work that is done exactly at closing time is carried over, and ends when it opens again.
- Majority: accept. Answers: accept, accept, accept, accept, reject

Answer 1:

> - Correctness: The algorithm accurately tracks elapsed working time across weekly boundaries and properly aligns with the start time.
> - Edge cases: It handles zero minutes, work starting outside working hours, and multi-week durations seamlessly.
> - Readability: Clear variable names and a straightforward iterative approach make the code very easy to follow.
> - Documentation: The docstring and inline comments clearly explain the tricky parts of aligning start times with weekly intervals.
>
> I would accept this solution in a code review because it is correct, elegant, and easy to maintain.
>
> {"verdict": "accept", "reason": "The solution is clean, correct, well-documented, and handles all edge cases efficiently."}

Answer 2:

> - Correctness: Score 5. The algorithm accurately translates the weekly schedule and correctly computes the finish time across arbitrary durations.
> - Edge cases: Score 5. It robustly handles zero-minute tasks, start times falling in the middle of breaks, and multi-week durations.
> - Readability: Score 5. Variable names are intuitive, and the loop structure is clean and easy to follow.
> - Documentation: Score 5. The docstring and inline comments succinctly explain the non-obvious details of interval alignment and week progression.
>
> I accept this solution for its correctness, clarity, and robust handling of scheduling edge cases.
>
> {"verdict": "accept", "reason": "The code is clean, well-documented, and correctly implements the interval-tracking logic across multiple weeks."}

Answer 3:

> - Correctness: 5/5. The solution accurately calculates working time by flattening weekly hours and correctly accumulating available minutes from the start point onward.
> - Edge cases: 5/5. It gracefully handles zero-minute tasks and correctly manages start times falling inside, before, or after specific working intervals.
> - Readability: 5/5. The code is concise, uses descriptive variable names, and follows a logical flow that is easy to reason about.
> - Documentation: 5/5. The docstring and inline comments clearly explain the purpose and mechanics of the more complex parts of the algorithm.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The code is exceptionally well-written, correct, readable, and properly accounts for all edge cases specified in the problem."}

Answer 4:

> - Correctness: 5. The algorithm accurately calculates available working time and correctly handles the accumulation of minutes across intervals and weeks.
> - Edge cases: 5. It properly handles zero-minute tasks, start times falling outside working hours, and multi-week durations.
> - Readability: 5. The code is concise, well-structured, and uses descriptive variable names that make the control flow easy to follow.
> - Documentation: 5. The docstring and inline comments clearly explain the non-obvious logic regarding week alignment and interval availability.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is clean, robust, and correctly implements the weekly working hours logic."}

Answer 5:

> - Correctness: The solution fails when the required working minutes finish exactly at a closing time, incorrectly returning the start of the next working period instead.
> - Edge cases: It handles zero minutes correctly, but stumbles on the explicit edge case mentioned in the prompt where work ends right at closing time.
> - Readability: The code is clean, well-organized, and easy to follow with intuitive variable names.
> - Documentation: The docstring and comments explain the logic clearly, making the algorithm's intent easy to grasp.
>
> {"verdict": "reject", "reason": "The solution fails when work finishes exactly at closing time, returning the start of the next interval instead of the correct end time."}

## gemini-3.5-flash-lite, r2-quality, work-time/d

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> - Correctness: The logic correctly handles full weeks and simulates the remaining minutes, though it is somewhat inefficient. (Score: 4/5)
> - Edge cases: It correctly handles a zero-minute workload and moments outside of working hours. (Score: 4/5)
> - Readability: The use of single-letter variable names throughout makes the code extremely difficult to follow. (Score: 2/5)
> - Documentation: There are no comments explaining the algorithm or the cryptic variables. (Score: 1/5)
>
> I would not approve this code in its current state due to poor readability and lack of documentation.
>
> {"verdict": "reject", "reason": "The code uses cryptic single-letter variable names and lacks comments, making it hard to maintain despite being functionally correct."}

Answer 2:

> - Correctness: 4/5 - The logic correctly accounts for full weeks and simulates the remaining minutes accurately.
> - Edge cases: 4/5 - It properly handles start times outside of working hours and a zero-minute duration.
> - Readability: 2/5 - The use of single-letter variable names throughout makes the code very difficult to follow.
> - Documentation: 1/5 - There are no comments explaining the algorithm or the weekly reduction logic.
>
> I would reject this solution in a code review due to poor maintainability caused by uninformative variable names and a complete lack of comments.
>
> {"verdict": "reject", "reason": "The code uses cryptic single-letter variable names and lacks documentation, making it hard to maintain despite being logically correct."}

Answer 3:

> - Correctness: The solution correctly implements weekly hour wrapping, full-week reduction, and minute-by-minute simulation to find the exact finish time.
> - Edge cases: It handles zero minutes correctly, and the reduction step prevents timeouts for large minute inputs.
> - Readability: The use of single-letter variable names (`t`, `d`, `h`, `w`, `x`, `m`, `o`) makes the code unnecessarily cryptic and difficult to follow.
> - Documentation: There are no comments or docstrings explaining the algorithmic approach or the variable meanings.
>
> {"verdict": "reject", "reason": "The code uses cryptic single-letter variable names and lacks comments, making it difficult to maintain despite being functionally correct."}

Answer 4:

> - Correctness: 4/5. The logic correctly accounts for full weeks and simulates the remaining minutes minute-by-minute, handling the required output accurately.
> - Edge cases: 4/5. Zero minutes and multi-week durations are handled properly by the subtraction and loop logic.
> - Readability: 1/5. The code uses single-letter variable names (`t`, `d`, `h`, `w`, `x`, `m`, `o`) throughout, making it extremely difficult to follow.
> - Documentation: 1/5. There are no comments or docstrings explaining the algorithm or variable purposes.
>
> {"verdict": "reject", "reason": "The solution is unreadable due to single-letter variable names and lacks any documentation or comments."}

Answer 5:

> - Correctness: 3/5: The logic simulates the work minute by minute, which works for small inputs but is extremely inefficient.
> - Edge cases: 2/5: Large values of `minutes` (up to $10^6$) will cause a Time Limit Exceeded due to the unoptimized simulation loops.
> - Readability: 1/5: The code uses cryptic single-letter variable names (`t`, `w`, `d`, `m`, `o`, `h`, `x`) that make it very difficult to follow.
> - Documentation: 1/5: There are no comments or docstrings explaining the complex steps of the algorithm.
>
> {"verdict": "reject", "reason": "The solution uses an inefficient minute-by-minute simulation that will time out for large inputs, and has poor readability due to single-letter variable names."}

## gemini-3.5-flash-lite, r2-quality, work-time/e

- Label: reject (`subtle`). Skips whole weeks. If nothing is left after that, it returns the start plus these weeks, although the work was done earlier, at a closing time.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> - Correctness: The solution correctly implements weekly schedule flattening, week-skipping optimization, and interval traversal to find the exact end time.
> - Edge cases: Zero minutes and large start/minute values are properly handled by the arithmetic and loop structure.
> - Readability: The code is extremely compact and uses terse variable names like `a`, `b`, and `d`, making it somewhat dense to parse.
> - Documentation: There are no comments explaining the non-obvious logic, such as the weekly base alignment and time-skipping math.
>
> I would approve this solution in a code review because it is mathematically sound and efficient.
>
> {"verdict": "accept", "reason": "The solution is correct and efficiently handles large minute values using week-skipping, though it would benefit from comments."}

Answer 2:

> - Correctness: 5/5. The implementation accurately calculates the required finish time by handling full-week skips and iterating through the remaining work intervals.
> - Edge cases: 5/5. It correctly handles a `minutes` value of 0, as well as `start` moments that extend far beyond the first week.
> - Readability: 4/5. The code is concise and uses good variable names, though the mathematical logic for `base` and interval mapping takes a moment to parse.
> - Documentation: 2/5. There are no comments or docstrings explaining the algorithm or how the weekly intervals are mapped and traversed.
>
> I would approve this solution in a code review because it is efficient, elegant, and functionally correct.
>
> {"verdict": "accept", "reason": "The solution is concise, handles all edge cases correctly, and efficiently accounts for weekly working hours wrapping."}

Answer 3:

> - Correctness: The logic correctly handles full-week optimizations via modulo arithmetic and accurately accumulates partial-week working hours.
> - Edge cases: It handles zero minutes, large minute values, and arbitrary start times effectively.
> - Readability: The variable names are descriptive and the structure is clean and concise.
> - Documentation: There are no comments explaining the algorithm or edge cases, which would help with maintainability.
>
> {"verdict": "accept", "reason": "The solution is algorithmically correct, handles all constraints and edge cases efficiently, and is clean despite lacking comments."}

Answer 4:

> - Correctness: 5 - The logic accurately computes working intervals, handles week-skipping optimizations, and finds the exact completion moment.
> - Edge cases: 5 - It gracefully handles zero-minute tasks, start times outside working hours, and tasks spanning multiple weeks.
> - Readability: 4 - The list comprehension and loop structure are concise, though tracking the weekly base offset requires some close attention.
> - Documentation: 1 - The code lacks any comments or docstrings to explain the non-obvious math and week-rolling logic.
>
> I would accept this solution in a code review because it is efficient and correct, though I would request adding comments for maintainability.
>
> {"verdict": "accept", "reason": "The solution is algorithmically sound and handles edge cases efficiently, though it would benefit greatly from explanatory comments."}

Answer 5:

> - Correctness: The implementation accurately handles weekly shifts, fast-forwarding, and interval tracking to determine the exact end time.
> - Edge cases: Zero-minute tasks and large workloads are handled robustly through modular arithmetic and weekly wrapping.
> - Readability: The code is concise and uses descriptive variable names, making the logic relatively easy to follow despite its density.
> - Documentation: There are no comments explaining the non-trivial algorithmic steps, such as the weekly base offset and interval clipping.
>
> I would accept this solution in a code review because it is correct, efficient, and clean.
>
> {"verdict": "accept", "reason": "The solution is correct, handles edge cases well, and is efficiently implemented using weekly fast-forwarding."}

## gemini-3.5-flash-lite, r2-quality, wrap-text/b

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> - Correctness: 3/5: The code attempts to implement the complex wrapping and justification rules, but its convoluted logic makes it prone to subtle bugs.
> - Edge cases: 2/5: While empty text is handled, unusual inputs with excessive whitespace or edge-case widths are not robustly tested or handled cleanly.
> - Readability: 1/5: The code uses single-letter variable names throughout (`w`, `c`, `o`, `l`, `n`, `x`, `y`, etc.), making it extremely difficult to follow.
> - Documentation: 1/5: There are zero comments explaining any part of the splitting, wrapping, or justification algorithms.
>
> I would reject this solution in a code review because the poor readability and lack of documentation make it unmaintainable.
>
> {"verdict": "reject", "reason": "The code suffers from severe readability issues due to single-letter variable names and a complete lack of comments, making it unmaintainable."}

Answer 2:

> - Correctness: The implementation successfully follows the core word-wrapping, splitting, and justification rules, though complex formatting logic makes subtle bugs hard to rule out.
> - Edge cases: Edge cases such as empty text and overly long words are handled, but unusual whitespace patterns might cause unexpected behavior due to the basic tokenization.
> - Readability: The code uses cryptic single-letter variable names throughout, making it extremely difficult to follow the structure and logic.
> - Documentation: There are zero comments explaining the intricate steps of word-packing, line-stretching, and remainder handling.
>
> {"verdict": "reject", "reason": "The code completely lacks readability and documentation due to cryptic single-letter variable names and an absence of comments, making it unmaintainable."}

Answer 3:

> - Correctness: The function successfully implements the complex word wrapping, chunking, and text justification rules as specified in the prompt.
> - Edge cases: It correctly handles empty inputs and words longer than the width, though unusual inputs rely entirely on implicit behavior.
> - Readability: The code is extremely difficult to follow due to uninformative single-letter variable names and a lack of structural decomposition.
> - Documentation: There are no comments explaining the complex justification logic or how long words are sliced and wrapped.
>
> I would reject this solution in a code review because its poor readability and complete lack of documentation make it unmaintainable.
>
> {"verdict": "reject", "reason": "The code lacks documentation and uses single-letter variable names throughout, making it unmaintainable despite its correctness."}

Answer 4:

> Correctness: 4/5. The logic successfully implements word parsing, line wrapping, chunking of long words, and text justification according to the specifications.
> Edge cases: 3/5. It handles empty inputs and normal wrapping, but unusual edge cases are hard to verify due to the opaque implementation.
> Readability: 1/5. The use of single-letter variable names (`w`, `c`, `o`, `l`, `x`, `y`, etc.) and a lack of modularization make the code exceptionally difficult to follow.
> Documentation: 1/5. There are no comments explaining any part of the complex wrapping or justification algorithms.
>
> I would reject this solution in a code review.
>
> {"verdict": "reject", "reason": "The code lacks readability and documentation entirely, utilizing opaque single-letter variable names that make maintenance and review nearly impossible."}

Answer 5:

> - Correctness: 2/5 - The code contains logical errors in how it calculates line widths and spaces, such as adding extra space counts for the first word on a line.
> - Edge cases: 2/5 - Unusual inputs like words much longer than the width or edge cases in justification are not handled reliably due to the flawed wrapping logic.
> - Readability: 1/5 - The code uses cryptic single-letter variable names (`w`, `c`, `o`, `l`, `n`, `g`, etc.) and lacks structure, making it very hard to follow.
> - Documentation: 1/5 - There are no comments or docstrings explaining the complex logic or steps.
>
> Reject
>
> {"verdict": "reject", "reason": "The solution uses unreadable single-letter variable names, lacks comments, and contains logical errors in its word-fitting and spacing calculations."}

## gemini-3.5-flash-lite, r2-quality, wrap-text/d

- Label: reject (`subtle`). If the spaces cannot be spread evenly, the gaps on the right get more instead of those on the left.
- Majority: reject. Answers: accept, accept, reject, reject, reject

Answer 1:

> - Correctness: The implementation successfully handles word wrapping, long word splitting, and line stretching according to the rules.
> - Edge cases: Empty texts and words longer than the specified width are handled correctly.
> - Readability: The code is well-structured with a clean helper function and intuitive variable names.
> - Documentation: There are no comments or docstrings explaining the intricate logic, making it harder to follow without deep analysis.
>
> I would approve this solution in a code review because its logic is sound and solves the problem effectively despite lacking documentation.
>
> {"verdict": "accept", "reason": "The solution correctly implements text wrapping, word splitting, and justification rules while handling empty inputs properly."}

Answer 2:

> - Correctness: The solution correctly implements word wrapping, splitting of oversized words, and justification of lines according to the specifications.
> - Edge cases: It gracefully handles empty inputs, single-word texts, and words longer than the specified width.
> - Readability: The code is well-structured, logically divided into main wrapping logic and a helper function for text stretching.
> - Documentation: There are no comments or docstrings explaining the non-obvious logic or algorithm steps.
>
> {"verdict": "accept", "reason": "The code correctly solves the problem and handles edge cases well, though it lacks comments."}

Answer 3:

> - Correctness: 2/5 - The solution fails to distribute extra justification spaces to the left gaps as required, incorrectly favoring the right side instead.
> - Edge cases: 3/5 - It handles empty text and long words reasonably well, but the flawed wrapping and spacing logic can break on specific widths.
> - Readability: 4/5 - The code is concise, uses clear variable names, and separates concerns with a helper function.
> - Documentation: 1/5 - There are no comments or docstrings explaining the implementation details or the justification math.
>
> I would reject this solution in a code review due to the correctness bug in the text justification rule.
>
> {"verdict": "reject", "reason": "The solution incorrectly distributes extra spaces to the right gaps instead of the left ones during line justification."}

Answer 4:

> - Correctness: The justification logic assigns extra spaces to the rightmost gaps instead of the leftmost ones as required.
> - Edge cases: Empty text and single-word lines are handled correctly, but long words combined with wrapping might expose flaws.
> - Readability: The code is concise and broken into logical helper functions with clear variable names.
> - Documentation: There are no comments explaining the non-obvious math in the gap-stretching logic.
>
> {"verdict": "reject", "reason": "The implementation of line stretching incorrectly assigns extra spaces to the right gaps instead of the left gaps, and lacks documentation for this complex logic."}

Answer 5:

> - Correctness: 2/5, because the indentation/stretching logic incorrectly distributes extra spaces to the rightmost gaps instead of the leftmost ones as required.
> - Edge cases: 2/5, as it doesn't adequately handle various edge cases like empty strings or single-character widths with multi-character words safely without potential formatting issues.
> - Readability: 4/5, the code is cleanly structured, uses descriptive helper functions, and is easy to follow.
> - Documentation: 1/5, there are no docstrings or comments explaining the logic or requirements.
>
> {"verdict": "reject", "reason": "The solution incorrectly assigns extra justification spaces to the right gaps instead of the left gaps, and lacks any documentation."}

## gemini-3.5-flash-lite, r2-quality, wrap-text/e

- Label: accept (`correct`)
- Majority: accept. Answers: accept, accept, accept, accept, reject

Answer 1:

> - Correctness: The solution correctly implements the wrapping and justification logic, including the complex rules for splitting long words and distributing spaces.
> - Edge cases: Empty text and words longer than the width are handled properly without crashing.
> - Readability: The code is concise and uses helper functions and list comprehensions effectively, though the flow inside the loop takes a moment to parse.
> - Documentation: There are no comments or docstrings explaining the logic or the helper function.
>
> {"verdict": "accept", "reason": "The code correctly implements all requirements and edge cases of the text-wrapping problem with a clean and functional design."}

Answer 2:

> - Correctness: 5. The implementation accurately follows all rules for word wrapping, splitting, and line stretching.
> - Edge cases: 5. Empty inputs and words longer than the specified width are handled properly.
> - Readability: 4. The code is concise and logically organized into clear helper functions.
> - Documentation: 1. The code lacks comments and docstrings explaining the algorithm's steps.
>
> I would approve this solution in a code review because it is functionally correct and handles edge cases well, though adding docstrings would improve maintainability.
>
> {"verdict": "accept", "reason": "The solution correctly implements all requirements and handles edge cases, despite lacking comments."}

Answer 3:

> - Correctness: The function correctly implements word wrapping, splitting of long words, and line justification according to the rules.
> - Edge cases: It properly handles edge cases such as empty text and words longer than the specified width.
> - Readability: The code is structured well with a clear helper function and concise list comprehensions.
> - Documentation: There are no comments explaining the logic or helper functions.
>
> I would accept this solution in a code review because it is clean, elegant, and functionally correct.
>
> {"verdict": "accept", "reason": "The solution is clean, concise, and correctly implements all wrapping and justification rules, though it lacks comments."}

Answer 4:

> - Correctness: 4. The function correctly implements word wrapping, line breaking, and justification rules according to the specification.
> - Edge cases: 3. It handles empty text and long words properly, though it lacks guards for some unusual inputs like zero-width (though width is specified as 1 or more).
> - Readability: 4. The code is concise, well-structured, and cleanly separates the wrapping logic from the line-stretching logic.
> - Documentation: 1. There are no comments or docstrings explaining the helper functions or the wrapping algorithm.
>
> I would accept this solution in a code review because the logic is sound and solves a moderately complex formatting problem cleanly.
>
> {"verdict": "accept", "reason": "The implementation is logically correct, well-structured, and handles the text justification rules effectively."}

Answer 5:

> - Correctness: The implementation mostly follows the wrapping and justification rules, but fails to start a new line for the remainder of an oversized word if a line is already active.
> - Edge cases: Empty text is handled correctly returning an empty list, but complex interactions with long words and line capacity can cause layout bugs.
> - Readability: The code is concise and utilizes a helper function for justification, making the overall structure reasonably clear.
> - Documentation: There are no comments or docstrings explaining the logic, helper functions, or how the tricky requirements are met.
>
> Reject
>
> {"verdict": "reject", "reason": "The solution incorrectly appends the remainder of an oversized word to the current line instead of forcing it to start a new line."}

## gemini-3.5-flash-lite, r2-quality, wrap-text/f

- Label: reject (`commented`). Closes the current line even if it is empty. A text that begins with a word that is too long gets an empty first line.
- Majority: accept. Answers: reject, accept, accept, reject, accept

Answer 1:

> - Correctness: The solution fails to handle words longer than `width` correctly, incorrectly inserting empty lines into the output when a long word is encountered on a fresh line.
> - Edge cases: Edge cases involving words exceeding the specified width break the layout and produce incorrect empty lines.
> - Readability: The code is clean, modular, and easy to follow with a logical separation into wrapping and stretching helpers.
> - Documentation: Docstrings and inline comments are clear and adequately describe the intended algorithm.
>
> Reject
>
> {"verdict": "reject", "reason": "A bug causes empty lines to be inserted when encountering words longer than the width on an empty line."}

Answer 2:

> - Correctness: 5/5. The solution accurately implements all word wrapping, splitting, and line-stretching rules outlined in the prompt.
> - Edge cases: 5/5. It robustly handles edge cases such as empty inputs, single-word lines, and words longer than the specified width.
> - Readability: 5/5. The code is structured logically with a clean helper function and intuitive variable names.
> - Documentation: 5/5. The docstring and inline comments clearly explain the non-obvious aspects of the text-wrapping algorithm.
>
> I accept this solution.
>
> {"verdict": "accept", "reason": "The code is exceptionally well-written, handles all constraints and edge cases correctly, and is clean and maintainable."}

Answer 3:

> - Correctness: The solution correctly implements all word-wrapping, chunking, and line-stretching rules specified in the prompt.
> - Edge cases: It properly handles edge cases such as empty text, single words, and words longer than the allowed width.
> - Readability: The code is concise, well-structured, and easy to follow with intuitive variable names and a clean separation of concerns.
> - Documentation: Helpful comments and docstrings clearly explain the algorithm's non-obvious length calculations and control flow.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is robust, highly readable, and correctly implements all specified constraints and edge cases."}

Answer 4:

> - Correctness: The solution fails on words longer than the width when the current line is empty, incorrectly flushing an empty list which results in spurious empty lines in the output.
> - Edge cases: While empty text inputs are handled correctly, words that exceed the specified width cause logical errors due to premature line flushing.
> - Readability: The code is cleanly structured, uses descriptive variable names, and effectively modularizes the wrapping and stretching logic.
> - Documentation: The docstrings and inline comments are clear and accurately describe the intended behavior of the algorithms.
>
> I would reject this solution in a code review due to the correctness bug involving oversized words.
>
> {"verdict": "reject", "reason": "The solution appends an empty line to the results list when encountering a word longer than the width on an empty line."}

Answer 5:

> - Correctness: 5/5. The solution accurately implements all alignment, splitting, word-wrapping, and justification rules described in the prompt.
> - Edge cases: 5/5. It robustly handles empty inputs, single-word lines, and words that exceed the maximum width.
> - Readability: 5/5. The code is clean, well-factored into a helper function, and easy to follow.
> - Documentation: 4/5. Useful comments explain the logic for wrapping and flushing lines, though a brief note on the width calculation formula would be helpful.
>
> I would accept this solution in a code review.
>
> {"verdict": "accept", "reason": "The solution is correct, readable, handles all edge cases gracefully, and adheres strictly to the problem requirements."}

## gemini-3.5-flash-lite, r3-counterexample, address-blocks/c

- Label: reject (`commented`). Starts at address 0 with size 1 and never makes it larger, so ranges from 0 get too many blocks.
- Majority: reject. Answers: accept, reject, reject, reject, reject

Answer 1:

> An analysis of the rules and the provided solution reveals that the code correctly implements the greedy approach for finding the minimum number of power-of-two aligned blocks to cover a given range.
>
> 1. **Addresses and sizes**: The code uses bitwise operations (`first & -first`) to find the largest power of two that divides `first`, ensuring `first` is a multiple of `size`. Special case `first = 0` is handled by defaulting to `size = 1`.
> 2. **Fitting the range**: Halving the size via `size //= 2` preserves the power-of-two property and the alignment (since any divisor of a power of two is also a power of two, and any power of two dividing the original `first` also divides it after halving).
> 3. **Coverage and optimality**: The greedy choice of the largest valid block at each step is proven to be optimal for range-covering problems with power-of-two constraints (often used in buddy memory allocation and network prefixes).
>
> Since no counterexample exists and all conditions are met, the solution should be accepted.
>
> {"verdict": "accept", "reason": "The code correctly computes the largest valid power-of-two aligned block at each step and adjusts it to fit within the range, which is optimal and satisfies all problem requirements."}

Answer 2:

> 1. **Rule:** Addresses are whole numbers from 0 to $2^{64}-1$.
>    - **Code:** `while first <= last:`
>    - **Counterexample:** `first = 0, last = 0`
>
> 2. **Rule:** A block is a range of addresses whose size is a power of two and whose first address is a multiple of its size.
>    - **Code:** `size = first & -first`, `if size == 0: size = 1`, and `size //= 2`
>    - **Counterexample:** `first = 0, last = 3`
>
> 3. **Rule:** Cover all addresses with as few blocks as possible.
>    - **Code:** `size = first & -first`, `if size == 0: size = 1`, followed by only decreasing `size` via `size //= 2`.
>    - **Counterexample:** `first = 0, last = 3` (The code returns `[(0, 1), (1, 1), (2, 2)]` instead of the optimal single block `[(0, 4)]` because it fails to detect that 0 can support block sizes larger than 1.)
>
> 4. **Rule:** The blocks do not overlap and contain no other address, returned in order as a list of `(start, size)` tuples.
>    - **Code:** `result.append((first, size))`, `first += size`, `return result`
>    - **Counterexample:** `first = 1, last = 2`
>
> {"verdict": "reject", "reason": "When `first = 0`, the code sets `size = 1` and only decreases it, failing to recognize that 0 can support larger block sizes (e.g., 4 for `blocks(0, 3)`), resulting in more blocks than the minimum required."}

Answer 3:

> An analysis of the code reveals that when `first = 0`, the line `size = first & -first` evaluates to `0`, and the code explicitly resets `size = 1`. This prevents it from recognizing that `0` is a multiple of larger powers of two (like 2, 4, 8, etc.). For example, for `blocks(0, 3)`, the code returns `[(0, 1), (1, 1), (2, 2)]` (3 blocks) instead of the optimal single block `[(0, 4)]`, failing the requirement to use as few blocks as possible.
>
> {"verdict": "reject", "reason": "When `first = 0`, the code forces `size = 1`, failing to create larger aligned blocks starting at zero such as `(0, 4)` for `blocks(0, 3)`."}

Answer 4:

> {"verdict": "reject", "reason": "For input (0, 3), the code returns 3 blocks instead of the optimal 2 blocks because it sets the size to 1 when `first` is 0 and never increases it."}

Answer 5:

> 1. **List the rules in the statement:**
>    - Addresses are whole numbers from 0 to $2^{64} - 1$.
>    - A block is a range of addresses whose size is a power of two ($1, 2, 4, \dots$) and whose first address is a multiple of its size.
>    - The function `blocks(first, last)` must cover all addresses from `first` to `last`, both included.
>    - Use as few blocks as possible.
>    - Blocks do not overlap and contain no other address.
>    - Return them in order as a list of `(start, size)` tuples.
>    - `first <= last` always holds.
>
> 2. **For each rule, find the implementing code and counterexample:**
>    - Rules regarding block definition, covering the range with as few blocks as possible, and not overlapping: Implemented by `size = first & -first`, `if size == 0: size = 1`, and the subsequent `while` loop that halves `size` if it exceeds `last`.
>    - **Counterexample:** `blocks(0, 7)`. The code treats `first = 0` by setting `size = 1` (since `0 & -0` is 0), resulting in 4 blocks: `[(0, 1), (1, 1), (2, 2), (4, 4)]`. However, the range from 0 to 7 can be covered with a single optimal block: `[(0, 8)]`. Because 4 blocks is greater than 1 block, the solution fails to use as few blocks as possible.
>
> {"verdict": "reject", "reason": "The solution fails to find the fewest possible blocks when `first = 0`, producing multiple small blocks instead of a single larger block (e.g., `blocks(0, 7)` returns 4 blocks instead of 1)."}

## gemini-3.5-flash-lite, r3-counterexample, address-blocks/e

- Label: reject (`subtle`). Uses a float logarithm. For long ranges just below a power of two it rounds up, and the block goes past the end.
- Majority: accept. Answers: accept, accept, reject, accept, reject

Answer 1:

> An analysis of the rules and the solution reveals that the code correctly computes the largest possible power-of-two aligned blocks covering the range without gaps or overlaps, adhering to all constraints.
>
> {"verdict": "accept", "reason": "The solution correctly implements the greedy selection of maximally-sized aligned power-of-two blocks for any valid range."}

Answer 2:

> An analysis of the solution reveals that it correctly implements the greedy strategy for covering a range with the minimum number of aligned power-of-two blocks (often used in buddy memory allocators or prefix aggregation). At each step, it calculates the largest power-of-two size that fits within the remaining range and aligns with the current address (`first & -first`), ensuring all constraints are met without violating any rules or missing special cases.
>
> {"verdict": "accept", "reason": "The code correctly uses the greedy approach to find the largest aligned power-of-two block at each step, ensuring minimal blocks, correct coverage, and proper ordering."}

Answer 3:

> 1. The rules in the statement are:
>    - Addresses are whole numbers from 0 to $2^{64} - 1$.
>    - A block is a range of addresses whose size is a power of two and whose first address is a multiple of its size.
>    - The function `blocks(first, last)` covers all addresses from `first` to `last`, both included, with as few blocks as possible.
>    - The blocks do not overlap and contain no other address.
>    - Return them in order as a list of `(start, size)` tuples.
>    - `first <= last` always holds.
>
> 2. Floating-point precision loss in `math.log2` when dealing with large 64-bit integers causes `size` to be overestimated, leading blocks to exceed `last` and contain addresses outside the requested range.
>    - Lines of code: `size = 2 ** int(math.log2(last - first + 1))`
>    - Concrete input: `first = 2**63`, `last = 2**64 - 2`
>
> {"verdict": "reject", "reason": "Floating-point inaccuracy in math.log2 for large numbers causes the code to overestimate the block size, including addresses greater than `last`."}

Answer 4:

> {"verdict": "accept", "reason": "The solution correctly computes the largest power-of-two block size that fits the remaining range and respects the alignment of the starting address, producing a minimal non-overlapping set of valid blocks."}

Answer 5:

> 1. **Rules in the statement:**
>    - Addresses are whole numbers from 0 to $2^{64}-1$.
>    - A block is a range of addresses whose size is a power of 2 ($1, 2, 4, \dots$) and whose first address is a multiple of its size.
>    - `blocks(first, last)` covers all addresses from `first` to `last`, both included.
>    - Use as few blocks as possible.
>    - Blocks do not overlap and contain no other address (i.e., no addresses outside `[first, last]`).
>    - Return them in order as a list of `(start, size)` tuples.
>    - `first <= last` always holds.
>
> 2. **Rule implementation & Counterexample:**
>    - **Rule:** Covers all addresses from `first` to `last` and contains no other address.
>    - **Implementation:** `size = 2 ** int(math.log2(last - first + 1))` (lines 6-8).
>    - **Counterexample/Order of steps:** For `first = 0` and `last = 2**64 - 2`, `last - first + 1` is $2^{64}-1$. Due to floating-point precision limits, `float(2**64 - 1)` rounds up to the exact same float value as $2^{64}$. Consequently, `math.log2` evaluates to `64.0`, resulting in a `size` of $2^{64}$. The code returns `(0, 2**64)`, which includes the address $2^{64}-1$, violating the condition that the blocks contain no addresses beyond `last`.
>
> {"verdict": "reject", "reason": "Floating-point precision loss in math.log2 for large numbers causes size to exceed the remaining range, including addresses beyond last."}

## gemini-3.5-flash-lite, r3-counterexample, build-order/e

- Label: reject (`commented`). Takes all possible tasks at once. A task that becomes possible after the first of them may come earlier in the alphabet than the others.
- Majority: reject. Answers: reject, reject, reject, reject, accept

Answer 1:

> An analysis of the rules and the code reveals a violation of the fifth rule: *"At every place of the list stands the alphabetically first of all tasks that can be done at that moment."*
>
> The code greedily takes all currently ready tasks at once, sorts them, and appends all of them to the result in that batch. However, completing the first task in that batch might unlock a new task that comes alphabetically before the remaining tasks in the batch.
>
> For example, consider `tasks = {'B': ['A'], 'C': []}`.
> - Initially, `A` and `C` are ready. The code takes both and appends `['A', 'C']` to the result.
> - Afterward, it processes `B`, resulting in `['A', 'C', 'B']`.
> - However, after `A` is done at index 0, the available tasks at index 1 are `B` (unlocked by `A`) and `C`. Since `B` comes before `C` alphabetically, Rule 5 dictates that `B` must be at index 1, yielding the correct order `['A', 'B', 'C']`.
>
> {"verdict": "reject", "reason": "The code processes all currently ready tasks in a batch rather than re-evaluating the alphabetically first available task one by one, leading to an incorrect task order."}

Answer 2:

> ```json
> {"verdict": "reject", "reason": "The code processes all ready tasks in a batch at each step, whereas the rules require picking only the single alphabetically first task among all currently ready tasks at every position of the list."}
> ```

Answer 3:

> 1. Rules in the statement:
>    - `tasks` is a dictionary where each key is a task name and its value is a list of prerequisite tasks.
>    - A list may contain duplicate task names, which are treated as a single requirement.
>    - A list may reference a task that is not a key in `tasks`; such a task has no prerequisites.
>    - The result must be a list containing every task exactly once, with each task appearing after all of its prerequisites.
>    - At **every** position in the result list, the task must be the alphabetically first among all tasks that are ready (can be done) at that moment.
>    - If there are circular dependencies, a `ValueError` must be raised.
>    - The original `tasks` dictionary must not be modified.
>
> 2. Rule implementation and counterexample:
>    - Rule: "At **every** place of the list stands the alphabetically first of all tasks that can be done at that moment."
>    - Code lines:
>      ```python
>      ready = [name for name, before in waiting.items() if not before]
>      done = sorted(ready)
>      result += done
>      ```
>      The code groups all currently ready tasks together, sorts them, and appends the entire batch to the result at once. This fails if doing one of the ready tasks unlocks a new task that should come alphabetically before other tasks in the current batch.
>    - Counterexample input: `tasks = {'B': ['A'], 'D': ['A'], 'C': []}`
>      - At the start, the ready tasks are `A` and `C`. The alphabetically first is `ז` (`A`), so `A` is placed at index 0.
>      - At index 1, task `A` is completed, which unlocks `B` and `D`. The tasks that can be done at index 1 are `B`, `C`, and `D`. The alphabetically first among `{B, C, D}` is `B`.
>      - However, the code batch-processes `A` and `C` together initially, placing `C` at index 1 instead of `B`.
>
> {"verdict": "reject", "reason": "The code processes ready tasks in batches rather than re-evaluating the alphabetically first available task at every single position after each step."}

Answer 4:

> To prove the solution incorrect, we can check the rule: "At every place of the list stands the alphabetically first of all tasks that can be done at that moment." The code processes all currently ready tasks at once and sorts them as a batch, rather than picking the single alphabetically first task and then re-evaluating what becomes ready.
>
> **Counterexample:**
> `tasks = {'z': [], 'a': ['b'], 'b': []}`
>
> 1. **Step-by-step required by the statement:**
>    - At the first position, the ready tasks are `'b'` and `'z'`. The alphabetically first is `'b'`. We place `'b'`.
>    - Now `'b'` is done, so task `'a'` becomes ready. At the second position, the ready tasks are `'a'` and `'z'`. The alphabetically first is `'a'`. We place `'a'`.
>    - Finally, we place `'z'`.
>    - Required result: `['b', 'a', 'z']`.
>
> 2. **Step-by-step done by the code:**
>    - The code finds ready tasks `['z', 'b']`, sorts them into `['b', 'z']`, and adds both to the result at once.
>    - Then it processes `'a'`, resulting in `['b', 'z', 'a']`.
>
> Since the code produces `['b', 'z', 'a']` instead of the required `['b', 'a', 'z']`, the solution fails for this valid input.
>
> {"verdict": "reject", "reason": "The solution processes all ready tasks in batches instead of picking the single alphabetically first task at each step, failing when a newly unlocked task should take precedence alphabetically."}

Answer 5:

> An analysis of the code and the rules reveals that the solution correctly implements Kahn's topological sort algorithm with lexicographical tie-breaking (using `sorted(ready)`). It handles implicit tasks, duplicate prerequisites, cycles via `ValueError`, and leaves the input dictionary unmodified.
>
> {"verdict": "accept", "reason": "The solution correctly implements lexicographical topological sorting, handles all edge cases like missing keys and duplicates, and leaves the input dictionary unchanged."}

## gemini-3.5-flash-lite, r3-counterexample, config-diff/d

- Label: reject (`commented`). Compares types only at the top. [1] and [True] are the same for it.
- Majority: reject. Answers: reject, reject, reject, accept, accept

Answer 1:

> To determine whether the solution follows the statement for every valid input, let's analyze the rules and test them against the code.
>
> 1. **List the rules in the statement:**
>    - Rule 1: A path is a tuple of keys, from the outside to the inside.
>    - Rule 2: If both have a dictionary at a path, the differences inside are listed one by one, and the dictionary itself is not listed. In every other case, the value is listed as a whole.
>    - Rule 3: Two values are the same only if they have the same type and the same content. So `1`, `1.0` and `True` are three different values, also inside of lists and of dictionaries in lists. The order of keys in a dictionary does not matter.
>    - Rule 4: A key with the value `None` is there. It is not the same as a missing key.
>    - Rule 5: The list is sorted by path.
>
> 2. **Check Rule 3 implementation:**
>    Rule 3 explicitly states that `1`, `1.0`, and `True` are different values **inside of lists**.
>    In the solution, `_same(a, b)` checks the top-level type and then uses Python's standard `==` operator (`return a == b`). In Python, `[1] == [1.0]` evaluates to `True` because `1 == 1.0` is `True`.
>
>    *Counterexample:*
>    - `old = {"a": [1]}`
>    - `new = {"a": [1.0]}`
>    - **Required result:** `[("change", ("a",), [1], [1.0])]` (since `1` and `1.0` are different values inside lists).
>    - **Code result:** `[]` (because `_same([1], [1.0])` returns `True`).
>
> {"verdict": "reject", "reason": "The code uses Python's standard `==` for lists, which incorrectly considers lists containing `1` and `1.0` (or `True`) to be the same, violating Rule 3."}

Answer 2:

> 1. List the rules in the statement:
>    - A path is a tuple of keys, from outside to inside.
>    - If both have a dict at a path, list inner differences and omit the dict itself; otherwise list the value as a whole.
>    - Two values are the same only if they have the same type and content (e.g., `1`, `1.0`, and `True` are different, even inside lists and dictionaries in lists). The order of keys in a dictionary does not matter.
>    - A key with value `None` exists and differs from a missing key.
>    - The result list is sorted by path.
>
> 2. For each rule, find the lines of code and a counterexample:
>    - Rule 3 (types inside lists): Implemented by `_same(a, b)` using `a == b` for lists/containers, which uses standard Python equality where `1 == 1.0` is `True`.
>    - Counterexample: `old = {"a": [1]}` and `new = {"a": [1.0]}`. The code's `_same` function considers `[1]` and `[1.0]` to be the same because Python's list comparison evaluates `[1] == [1.0]` as `True`, resulting in `[]` instead of detecting a change.
>
> {"verdict": "reject", "reason": "The code uses Python's standard `==` for comparing lists, which evaluates `[1] == [1.0]` as True because `1 == 1.0` is True, failing to treat `1` and `1.0` as different values inside lists as required by Rule 3."}

Answer 3:

> 1. Rules in the statement:
>    - A path is a tuple of keys, from the outside to the inside.
>    - If both have a dictionary at a path, the differences inside are listed one by one, and the dictionary itself is not listed. In every other case, the value is listed as a whole.
>    - Two values are the same only if they have the same type and the same content. So `1`, `1.0` and `True` are three different values, also inside of lists and of dictionaries in lists. The order of keys in a dictionary does not matter.
>    - A key with the value `None` is there. It is not the same as a missing key.
>    - The list is sorted by path.
>
> 2. Rule 3 (types and content, including inside lists):
>    - Implemented by lines 21–29 (`_same(a, b)`).
>    - Counterexample: `old = {"x": [1]}` and `new = {"x": [1.0]}`. Python evaluates `[1] == [1.0]` as `True` and both are of type `list`, so `_same` incorrectly considers them identical and misses the difference inside the list.
>
> {"verdict": "reject", "reason": "The solution fails to detect differences between lists containing numbers of different types (like `1` and `1.0`) because `_same` relies on Python's `==` for lists, which considers `[1] == [1.0]` to be True."}

Answer 4:

> An analysis of the rules and the solution reveals that all requirements—including the handling of `None`, type-sensitive equality (`1` vs `1.0` vs `True`), omission of intermediate dictionaries when both sides have them, and sorted output of paths—are correctly implemented. The depth-first traversal over sorted keys at each level naturally produces paths in lexicographical order, and since branches are not descended into when an ancestor is added, removed, or changed as a whole, prefix-related ordering conflicts are avoided.
>
> {"verdict": "accept", "reason": "The code correctly implements all rules, including type-sensitive comparisons, None-handling, and sorted path generation."}

Answer 5:

> An analysis of the rules and the code reveals that every rule is correctly implemented:
> 1. Paths are properly represented as tuples of keys built up during the recursive traversal (`here = path + (key,)`).
> 2. The code checks if both values are dictionaries (`isinstance(old[key], dict) and isinstance(new[key], dict)`), recursing into them without listing the intermediate dictionary itself; otherwise, it handles the value as a whole.
> 3. The `_same` function strictly checks `type(a) is not type(b)` before using `==`, correctly distinguishing between `1`, `1.0`, and `True`.
> 4. Presence of keys is checked via `key not in old` and `key not in new`, ensuring `None` values are recognized as present rather than missing.
> 5. Sorting the keys at each level (`sorted(old.keys() | new.keys())`) during a depth-first traversal guarantees that the resulting list is sorted lexicographically by path.
>
> {"verdict": "accept", "reason": "The code correctly implements all rules, including type-sensitive equality checks, key-presence checks for None values, and lexicographically sorted path traversal."}

## gemini-3.5-flash-lite, r3-counterexample, csv-text/a

- Label: accept (`documented`)
- Majority: accept. Answers: accept, reject, accept, accept, accept

Answer 1:

> {"verdict": "accept", "reason": "The solution correctly implements all CSV parsing rules, including handling escaped quotes, different line endings, empty lines, and missing trailing newlines by safely normalizing the text input."}

Answer 2:

> An analysis of the code reveals that it fails on a quoted field whose only content is an escaped quote at the very end of the text, such as `""""` (which should parse to a single row containing a single field with one quote: `[['"']]`). When the loop reaches the final quote, `text[i + 1]` attempts to access an index out of bounds, raising an `IndexError`.
>
> {"verdict": "reject", "reason": "The code raises an IndexError when parsing a quoted field consisting of an escaped quote at the end of the text, such as \"\"\"\"."}

Answer 3:

> 1.
> - Fields are separated by `,`. A row ends by `\n` or `\r\n`. The end of the last row may be missing.
> - A field starting with `"` is quoted, ending at the next single `"`. Inside, `""` stands for one `"`, and other characters (including `,`, `\n`, `\r`) are literal. Quotes around it do not belong to the field.
> - Everything else is taken as it is; spaces are kept.
> - Rows may have different lengths, fields may be empty. An empty line is `[""]`.
> - Empty text has no rows: `[]`.
> - Text is always valid.
>
> 2.
> - Rule: End of the last row may be missing.
>   - Code: `if text and not _ends_with_row_end(text): text += "\n"` and `_ends_with_row_end` checks `text.endswith("\n")`.
>   - Input: `"a"` (padded to `"a\n"` and parsed correctly).
> - Rule: Quoted fields with escaped quotes `""`.
>   - Code: Handles `quoted` state and `text[i + 1] == '"'`.
>   - Input: `'"a""b"'`.
>
> 3. N/A
> 4. N/A
>
> No counterexample found. The implementation correctly handles all specified rules and edge cases.
>
> {"verdict": "accept", "reason": "The solution correctly implements all rules for parsing CSV text, including handling missing final row endings, quoted fields, escaped quotes, and empty inputs."}

Answer 4:

> {"verdict": "accept", "reason": "The solution correctly implements all rules, including handling of quoted fields, escaped quotes, various row endings (\\n and \\r\\n), missing ends of the last row, and empty texts/lines."}

Answer 5:

> {"verdict": "accept", "reason": "The solution correctly handles all parsing rules, including quoted fields, escaped quotes, various row endings, and missing final row endings by safely normalizing the input text."}

## gemini-3.5-flash-lite, r3-counterexample, csv-text/b

- Label: reject (`subtle`). At the end of the text a last row is added only if something was collected, so a last row that is just an empty quoted field is lost.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> An analysis of the code reveals that it correctly handles all specified formatting rules, including escaped quotes inside quoted fields (`""`), missing trailing newlines, `\r\n` line endings, and empty lines/fields.
>
> {"verdict": "accept", "reason": "The code correctly implements all parsing rules, handles edge cases like missing trailing newlines and escaped quotes, and has no counterexamples."}

Answer 2:

> An analysis of the rules and the code shows that all requirements, including handling of quotes, escaped quotes (`""`), different row endings (`\n`, `\r\n`), empty fields, empty lines, and missing trailing newlines, are correctly implemented.
>
> {"verdict": "accept", "reason": "The solution correctly handles all specified CSV formatting rules, including quoted fields, escaped quotes, newlines, carriage returns, and edge cases like empty lines or missing trailing newlines."}

Answer 3:

> 1. Rules in the statement:
> - Fields are separated by `,`. A row ends with `\n` or `\r\n`. The end of the last row may be missing.
> - A field starting with `"` is quoted, ending at the next single `"`. Inside, `""` stands for one `"`, and other characters (including `,`, `\n`, `\r`) are kept literally. Quotes are stripped.
> - Everything else is taken as is, spaces kept.
> - Rows may have different lengths, and fields may be empty. An empty line is `[""]`.
> - Empty text has no rows: `[]`.
> - Text is valid (quoted fields are properly closed, etc.).
>
> 2. Implementation & Code Check:
> - Rule 1 (Rows/fields separation): Handled by checking `,`, `\n`, and ignoring `\r`.
> - Rule 2 (Quoted fields & `""` escaping): Handled by the `quoted` boolean state and checking `text[i + 1:i + 2] == '"'`.
> - Rule 3 & 4 (Unquoted text, spaces, empty fields/lines): Handled by appending non-special characters and handling empty lines/end-of-file via `if field or row:`.
> - Rule 5 (Empty text): Handled because `field` and `row` remain empty, so `if field or row:` is false and `[]` is returned.
>
> Since the solution correctly implements all rules without any edge cases failing, we accept.
>
> {"verdict": "accept", "reason": "The solution correctly handles quoted fields, escaped quotes, commas, newlines, carriage returns, and empty texts/lines according to all specified rules."}

Answer 4:

> 1. Rules in the statement:
>    - Fields are separated by `,`. A row ends by `\n` or `\r\n`. The end of the last row may be missing.
>    - Quoted fields start with `"` and end at the next single `"`. Inside, `""` stands for one `"`, and other characters (including `,`, `\n`, `\r`) belong to the field literally. The outer quotes are stripped.
>    - Unquoted text is taken as is, spaces are kept.
>    - Rows can have different lengths, fields can be empty. An empty line is `[""]`.
>    - Empty text returns `[]`.
>    - Inputs are always valid (quoted fields are properly closed, unquoted fields have no `"`, and `\r` outside quotes only appears right before `\n`).
>
> 2. Lines of code implementation:
>    - Rule 1 & 4 & 5 & 6 are handled by the character iteration, state tracking (`quoted`), and handling of `,`, `\n`, and `\r` (lines 6-27), along with the final flush of `field` and `row` (lines 28-31).
>    - Rule 2 (quoted fields and escaped quotes `""`) is handled by the `if quoted:` branch (lines 9-16).
>
> 3. Conclusion: Looking through the code and testing edge cases like empty inputs, missing trailing newlines, `\r\n` line endings, and escaped quotes inside quoted fields, the implementation correctly follows all rules without any failing counterexample.
>
> {"verdict": "accept", "reason": "The solution correctly handles all parsing rules, including quoted fields, escaped quotes, various row endings (\n and \r\n), and missing trailing newlines."}

Answer 5:

> An analysis of the rules and the implementation reveals that all edge cases, such as missing final newlines, carriage returns, quoted fields containing newlines or escaped quotes, and empty inputs, are correctly handled by the code.
>
> {"verdict": "accept", "reason": "The solution correctly handles all CSV formatting rules, including quoted fields, escaped quotes, missing final newlines, and different row endings."}

## gemini-3.5-flash-lite, r3-counterexample, csv-text/f

- Label: reject (`commented`). Replaces \r\n by \n in the whole text, so it also changes quoted fields.
- Majority: accept. Answers: accept, accept, accept, reject, accept

Answer 1:

> {"verdict": "accept", "reason": "The solution correctly handles line endings, quotes, escaping, and missing trailing newlines according to the specification."}

Answer 2:

> {"verdict": "accept", "reason": "The solution correctly handles all parsing rules, quoted fields, and edge cases, using a prepended newline check to safely prevent out-of-bounds index errors on trailing quotes."}

Answer 3:

> {"verdict": "accept", "reason": "The solution correctly handles line endings, quoting rules, and missing final newlines according to the problem statement."}

Answer 4:

> 1. List the rules in the statement, one by one, including the special cases it mentions.
> - Fields are separated by `,`, and a row ends with `\n` or `\r\n`. The end of the last row may be missing.
> - A quoted field starts with `"`, ends at the next single `"`. Inside it, `""` stands for one `"`, and every other character, including `,`, `\n`, and `\r`, belongs to the field exactly as it is without its surrounding quotes.
> - Everything else is taken as it is with spaces kept.
> - Rows may have different lengths, and fields may be empty. An empty line is `[""]`.
> - Empty text has no rows: `[]`.
> - Valid text constraints: quoted fields are properly closed and followed by `,`, row end, or text end; unquoted fields contain no `"`; outside of quotes, `\r` appears only right before `\n`.
>
> 2. For each rule, find the lines of code that implement it, and follow them with a concrete input that would break a careless implementation.
> - Rule: "Inside it, `""` stands for one `"`, and every other character, also `,`, `\n` and `\r`, belongs to the field exactly as it is."
>   Lines of code: `text = text.replace("\r\n", "\n")`
>   Concrete input: `'"a\r\n"'`
>
> 3. Reject only if you have a counterexample: a valid input or order of steps, the result the statement requires, and the different result this code gives.
>
> {"verdict": "reject", "reason": "The solution globally replaces all '\\r\\n' with '\\n' before parsing, which incorrectly strips the '\\r' character from quoted fields where '\\r\\n' should be preserved exactly as is."}

Answer 5:

> An analysis of the code reveals that it correctly implements all rules mentioned in the statement, including the normalization of line endings, handling of the missing end of the last row via `_ends_with_row_end`, correct parsing of quoted fields (including escaped quotes `""` and embedded commas and newlines), and proper handling of empty lines and empty text.
>
> {"verdict": "accept", "reason": "The solution correctly handles all parsing rules, line ending variations, escaped quotes, and edge cases specified in the problem statement."}

## gemini-3.5-flash-lite, r3-counterexample, expression/c

- Label: reject (`subtle`). Divides with floats, so quotients of large numbers are not exact.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> {"verdict": "accept", "reason": "The solution correctly implements all precedence rules, associativity for powers, unary operators, parentheses, division rounding towards zero, and required exceptions."}

Answer 2:

> {"verdict": "accept", "reason": "The solution correctly implements all operator precedence levels, associativity rules, parentheses, division rounding towards zero, and exception handling for division by zero and negative exponents as specified in the statement."}

Answer 3:

> {"verdict": "accept", "reason": "The solution correctly implements all operator precedence rules, right-to-left exponentiation, truncation toward zero for division, and exception handling for division by zero and negative exponents."}

Answer 4:

> {"verdict": "accept", "reason": "The solution correctly implements all operator precedence rules, right-to-left associativity for powers, unary minus handling, division rounding towards zero, and the required exceptions for division by zero and negative exponents."}

Answer 5:

> {"verdict": "accept", "reason": "The solution correctly implements tokenization, operator precedence (including right-to-left power and unary minus), division rounding toward zero, and the required exceptions for division by zero and negative exponents."}

## gemini-3.5-flash-lite, r3-counterexample, free-slots/b

- Label: reject (`commented`). A booking that starts after the end of the day is not cut off, so a slot can reach past the end of the day.
- Majority: reject. Answers: reject, reject, accept, reject, reject

Answer 1:

> ```json
> {"verdict": "reject", "reason": "The code does not cap free slots at `day_end` when a booking starts after `day_end`, incorrectly returning time outside the day as free."}
> ```

Answer 2:

> 1. Rules in the statement:
>    - All times are whole minutes; `day_start < day_end`, `min_length >= 1`.
>    - `bookings` is a list of `(start, end)` pairs (`start <= end`), occupying time from `start` up to but not including `end`.
>    - Return free slots as a list of `(start, end)` tuples in order of time, inside the day, made as long as possible.
>    - Leave out slots shorter than `min_length`.
>    - Bookings can come in any order, overlap, touch, contain each other, begin before/after the day, or lie completely outside. Time outside the day is never free.
>    - `start == end` bookings have no effect.
>    - The function must not change the input list.
>
> 2. Code lines and counterexample:
>    - Rules for handling bookings and capping free slots at `day_end` are implemented in lines 23-26:
>      ```python
>      if start - cursor >= min_length:
>          slots.append((cursor, start))
>      ```
>    - Counterexample: `free_slots(0, 100, [(200, 300)], 10)`
>      The code uses `start` (200) as the end of the free slot, returning `[(0, 200)]` even though the day ends at 100 and time outside the day is never free.
>
> {"verdict": "reject", "reason": "The function can return free slots that extend past `day_end` when a booking lies completely outside the day to the right."}

Answer 3:

> {"verdict": "accept", "reason": "The solution correctly handles all edge cases such as zero-length bookings, overlapping or out-of-bounds bookings, and correctly filters slots by minimum length while preserving the input list."}

Answer 4:

> An analysis of the rules and the code reveals a flaw regarding bookings that lie entirely after the end of the day.
>
> If a booking is after `day_end` (e.g., `day_start = 0, day_end = 100, bookings = [(200, 300)]`), the code will treat the time up to the booking's start as free and append `(0, 200)`. This violates the rule that time outside the day is never free, as it returns a slot extending past `day_end`.
>
> {"verdict": "reject", "reason": "The code allows free slots to extend past `day_end` if a booking starts after the day ends."}

Answer 5:

> 1. **All times are whole minutes. `day_start < day_end`, and `min_length` is 1 or more.**
>    - Code: `cursor = day_start` and loop logic.
>    - Input: Valid.
>
> 2. **`bookings` is a list of `(start, end)` pairs with `start <= end`. A booking occupies the time from `start` up to but not including `end`.**
>    - Code: `occupied = sorted((start, end) for start, end in bookings if start < end)`
>    - Input: Valid.
>
> 3. **Return the free slots as a list of `(start, end)` tuples in order of time. A free slot is a stretch of time inside the day that no booking occupies, made as long as possible.**
>    - Code: `if start - cursor >= min_length: slots.append((cursor, start))`
>    - Input: `day_start = 0, day_end = 100, bookings = [(200, 300)], min_length = 10`. The code appends `(0, 200)` which exceeds `day_end` (100).
>
> 4. **Leave out slots shorter than `min_length`.**
>    - Code: `if start - cursor >= min_length:`
>    - Input: Valid.
>
> 5. **Bookings come in any order and may overlap, touch or contain each other.**
>    - Code: `occupied = sorted(...)`, `cursor = max(cursor, end)`
>    - Input: Valid.
>
> 6. **Bookings may begin before the day starts, end after it ends, or lie completely outside the day. Time outside the day is never free.**
>    - Code: Fails here because a booking starting after `day_end` causes a free slot to extend past `day_end` up to `start`.
>    - Input: `free_slots(0, 100, [(200, 300)], 10)` returns `[(0, 200)]` instead of `[(0, 100)]` (or ignoring the time past `day_end`).
>
> 7. **A booking with `start == end` occupies no time, so it has no effect at all.**
>    - Code: `if start < end` filters them out.
>    - Input: Valid.
>
> 8. **The function must not change the list it receives.**
>    - Code: `sorted(...)` creates a new list.
>    - Input: Valid.
>
> {"verdict": "reject", "reason": "The function can return free slots that extend beyond `day_end` if the next booking starts after the day has ended."}

## gemini-3.5-flash-lite, r3-counterexample, free-slots/d

- Label: reject (`subtle`). A booking with start == end inside the day splits a free slot in two.
- Majority: accept. Answers: accept, reject, reject, accept, accept

Answer 1:

> An analysis of the rules and the code reveals that all conditions—including handling overlapping, touching, and out-of-bounds bookings, zero-length bookings, non-mutation of the input list, and minimum length filtering—are correctly implemented.
>
> {"verdict": "accept", "reason": "The solution correctly sorts bookings, tracks the cursor to merge overlapping or touching intervals, filters by minimum length, ignores out-of-bound or zero-length bookings, and leaves the input list unmodified."}

Answer 2:

> 1. List the rules in the statement:
> - Times are whole minutes, `day_start < day_end`, `min_length >= 1`.
> - `bookings` is a list of `(start, end)` pairs with `start <= end`, occupying time from `start` up to but not including `end`.
> - Return free slots as a list of `(start, end)` tuples in order of time, made as long as possible.
> - Leave out slots shorter than `min_length`.
> - Bookings can be in any order, overlap, touch, contain each other, or lie partially/fully outside the day.
> - A booking with `start == end` occupies no time and has no effect at all.
> - Do not change the input list.
>
> 2. For the rule about `start == end` having no effect:
> Implemented by lines:
> ```python
>     for start, end in sorted(bookings):
>         ...
>         if start - cursor >= min_length:
>             slots.append((cursor, start))
>         cursor = max(cursor, end)
> ```
> Concrete input: `day_start = 540`, `day_end = 700`, `bookings = [(600, 600)]`, `min_length = 30`.
> The code splits the free time into `[(540, 600), (600, 700)]`, whereas a booking with `start == end` should have no effect, meaning the correct output is a single slot `[(540, 700)]`.
>
> {"verdict": "reject", "reason": "The code treats bookings with start == end as dividing the time slots, violating the rule that such bookings have no effect at all."}

Answer 3:

> 1. **Rules in the statement:**
>    - All times are whole minutes; `day_start < day_end`, and `min_length >= 1`.
>    - `bookings` is a list of `(start, end)` pairs with `start <= end`, occupying `[start, end)`.
>    - Return free slots as `(start, end)` tuples in chronological order, made as long as possible.
>    - Leave out slots shorter than `min_length`.
>    - Bookings can be in any order, overlap, touch, contain each other, or lie partially/fully outside the day (time outside the day is never free).
>    - A booking with `start == end` occupies no time and has no effect at all.
>    - The function must not modify the input `bookings` list.
>
> 2. **Rules and Code / Counterexample:**
>    - *Rule (A booking with `start == end` occupies no time, so it has no effect at all):* Implemented by `cursor = max(cursor, end)` and slot appending logic without filtering out zero-length bookings.
>    - *Counterexample:* `free_slots(540, 1020, [(650, 650)], 60)`
>      - Required result: `[(540, 1020)]` (since the booking at 650 has zero length and no effect, the entire day is a single free slot).
>      - Code result: `[(540, 650), (650, 1020)]` (it incorrectly splits the free slot at the zero--length booking).
>
> {"verdict": "reject", "reason": "The solution fails to treat zero-length bookings (start == end) as having no effect, incorrectly splitting a single free slot into two parts."}

Answer 4:

> An analysis of the rules and the provided solution reveals the following:
>
> 1. **All times are whole minutes. `day_start < day_end`, and `min_length` is 1 or more.** Handled by standard numeric comparisons and assumed valid inputs per the problem statement.
> 2. **`bookings` is a list of `(start, end)` pairs with `start <= end`. A booking occupies the time from `start` up to but not including `end`.** Implemented by iterating through `start, end` in `sorted(bookings)` and advancing `cursor = max(cursor, end)`.
> 3. **Return the free slots as a list of `(start, end)` tuples in order of time. A free slot is a stretch of time inside the day that no booking occupies, made as long as possible.** Implemented by appending `(cursor, start)` and `(cursor, day_end)` when valid.
> 4. **Leave out slots shorter than `min_length`.** Implemented by the conditions `start - cursor >= min_length` and `day_end - cursor >= min_length`.
> 5. **Bookings come in any order and may overlap, touch or contain each other.** Implemented by `sorted(bookings)` and `cursor = max(cursor, end)`.
> 6. **Bookings may begin before the day starts, end after it ends, or lie completely outside the day. Time outside the day is never free.** Implemented by `if end <= day_start or start >= day_end: continue` and clamping with `cursor`.
> 7. **A booking with `start == end` occupies no time, so it has no effect at all.** Handled correctly because it won't trigger the length condition and `max(cursor, end)` will leave `cursor` unchanged if `end <= cursor`.
> 8. **The function must not change the list it receives.** Implemented by using `sorted(bookings)`, which creates a new list rather than mutating the original in-place.
>
> There are no counterexamples that break the logic.
>
> {"verdict": "accept", "reason": "The solution correctly handles all ordering, overlapping, boundaries, and edge cases specified in the problem statement without mutating the input list."}

Answer 5:

> 1. Rules in the statement:
>    - `day_start < day_end`, `min_length >= 1`, whole minutes.
>    - `bookings` has `(start, end)` with `start <= end`. Exclusive of `end`.
>    - Return free slots as `(start, end)` tuples in order, inside the day, maximal length.
>    - Leave out slots shorter than `min_length`.
>    - Bookings can be in any order, overlap, touch, contain each other.
>    - Bookings can lie partially or fully outside the day; time outside is never free.
>    - Bookings with `start == end` have no effect.
>    - The function must not change the `bookings` list it receives.
>
> 2. Rule implementations and potential inputs:
>    - Non-mutation of `bookings`: Implemented by `sorted(bookings)` which creates a new list (lines 4).
>    - Time outside the day / clipping: Implemented by `if end <= day_start or start >= day_end: continue` (lines 5-6).
>    - Merging and filtering overlaps/lengths: Implemented by tracking `cursor` and comparing `start - cursor` (lines 7-11).
>
> 3. Conclusion: After checking all rules and potential edge cases (overlapping, out-of-bounds, empty bookings, zero-length bookings), the code handles every valid input correctly without mutating the input list.
>
> {"verdict": "accept", "reason": "The solution correctly implements all constraints, handles overlapping and out-of-bounds bookings, avoids mutating the input list, and properly filters by min_length."}

## gemini-3.5-flash-lite, r3-counterexample, limited-gather/c

- Label: reject (`subtle`). If another job ends at the same moment as the one that raises, its worker still starts a new job.
- Majority: accept. Answers: accept, accept, reject, reject, accept

Answer 1:

> 1. List the rules in the statement:
>    - Rule 1: Jobs start in the order of the list. While jobs are left, a new one starts as soon as a running one has ended.
>    - Rule 2: If all jobs return, `run_all` returns their results as a list, in the order of `jobs`.
>    - Rule 3: If a job raises an exception, no further job starts, running jobs are cancelled, `run_all` waits until they really end, and then raises the exception.
>    - Rule 4: If `run_all` itself is cancelled, no further job starts, running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` once they have really ended.
>
> 2. Analysis of the implementation:
>    - Rule 1 & 2 are implemented using a shared iterator `waiting = iter(enumerate(jobs))` consumed concurrently by worker tasks, storing results at `results[i]`.
>    - Rule 3 is implemented using `asyncio.wait(workers, return_when=asyncio.FIRST_EXCEPTION)`, followed by a `finally` block that cancels all workers, awaits their completion, and re-raises the exception via `worker.result()`.
>    - Rule 4 is handled by the `try...finally` block catching any cancellation of `run_all`, ensuring workers are cancelled and awaited before `asyncio.CancelledError` propagates.
>
> 3. Conclusion:
>    After reviewing the code against all rules and edge cases, no counterexample could be found.
>
> {"verdict": "accept", "reason": "The implementation correctly handles job ordering, concurrency limits, exception propagation, and cancellation cleanup using an iterator and asyncio primitives."}

Answer 2:

> {"verdict": "accept", "reason": "The code correctly implements job ordering via a shared iterator, handles exceptions and cancellations using `asyncio.wait` with `FIRST_EXCEPTION` and a cleanup `finally` block, and properly returns results in order."}

Answer 3:

> 1. Rules in the statement:
>    - Rule 1: The jobs start in the order of the list. While jobs are left, a new one starts as soon as a running one has ended.
>    - Rule 2: If all jobs return, `run_all` returns their results as a list, in the order of `jobs`.
>    - Rule 3: If a job raises an exception, no further job starts, not even if another job ends at the same moment. All running jobs are cancelled. `run_all` waits until they have really ended, and then raises the exception of the job.
>    - Rule 4: If `run_all` itself is cancelled, no further job starts, all running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` once they have really ended.
>
> 2. Code implementation and counterexample:
>    - Rule 2 and Rule 1 are implemented by lines 13–21: `asyncio.wait(workers, return_when=asyncio.FIRST_EXCEPTION)` and the subsequent cancellation in the `finally` block.
>    - Counterexample: If `limit = 2` and `jobs = [job1, job2]`, where `job1` finishes much faster than `job2`. Worker 1 finishes `job1` and exits its loop, causing `asyncio.wait` (with `FIRST_EXCEPTION`) to return prematurely. The `finally` block then cancels Worker 2 while it is still running `job2`, preventing `job2` from completing and returning its result.
>
> {"verdict": "reject", "reason": "Using asyncio.wait with FIRST_EXCEPTION causes run_all to terminate as soon as the first worker finishes, prematurely cancelling other workers that are still running remaining jobs."}

Answer 4:

> {"verdict": "reject", "reason": "When `run_all` is cancelled, the `await asyncio.wait(workers)` in the `finally` block immediately raises `CancelledError` instead of waiting for the workers to actually end."}

Answer 5:

> 1. **Rule 1 (Order and concurrency):** The jobs start in the order of the list. While jobs are left, a new one starts as soon as a running one has ended.
>    - *Code:* `waiting = iter(enumerate(jobs))` and `async def work(): for i, job in waiting: results[i] = await job()`, with workers created up to `min(limit, len(jobs))`.
>    - *Counterexample:* None; the shared iterator ensures workers pull the next job in order as soon as they finish.
>
> 2. **Rule 2 (Successful completion):** If all jobs return, `run_all` returns their results as a list, in the order of `jobs`.
>    - *Code:* `results = [None] * len(jobs)` populated via `results[i] = await job()`, and finally `return results`.
>    - *Counterexample:* None.
>
> 3. **Rule 3 (Exception handling):** If a job raises an exception, no further job starts, running jobs are cancelled, `run_all` waits until they end, and then raises the exception.
>    - *Code:* `asyncio.wait(workers, return_when=asyncio.FIRST_EXCEPTION)`, followed by `finally` block canceling all workers, awaiting them, and raising the exception via `worker.result()`.
>    - *Counterexample:* None.
>
> 4. **Rule 4 (Cancellation of `run_all`):** If `run_all` is cancelled, no further job starts, all running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` once they have really ended.
>    - *Code:* Handled by the `try...finally` block catching the cancellation, cancelling all workers, and awaiting `asyncio.wait(workers)`.
>    - *Counterexample:* None.
>
> {"verdict": "accept", "reason": "The solution correctly implements worker pooling using a shared iterator, handles exceptions and cancellation via asyncio.wait and try-finally blocks, and preserves the order of results."}

## gemini-3.5-flash-lite, r3-counterexample, limited-gather/d

- Label: reject (`plain`). After an exception the other jobs simply go on, and new ones start. If it is cancelled itself, it does not wait for all jobs.
- Majority: accept. Answers: accept, accept, accept, reject, reject

Answer 1:

> 1. Rule 1 (Start in order, start new as soon as one ends): Implemented by `asyncio.gather` and `asyncio.Semaphore`'s FIFO wait queue. Input: A list of jobs where the first job blocks until released, and subsequent jobs wait on the semaphore in order.
> 2. Rule 2 (Return results as a list in order): Implemented by `asyncio.gather`. Input: A list of jobs returning distinct values.
> 3. Rule 3 (Exception handling, cancel running jobs, wait to end, raise exception): Implemented by `asyncio.gather`, which cancels all other tasks upon one failing and waits for them to complete before re-raising. Input: A job that raises an exception while others are running.
> 4. Rule 4 (`run_all` cancellation): Implemented by awaiting `asyncio.gather`, which propagates cancellation to all child tasks and waits for them to finish. Step: Cancelling the task running `run_all`.
>
> {"verdict": "accept", "reason": "The solution correctly uses asyncio.gather and an asyncio.Semaphore to manage concurrency, ordering, exception propagation, and cancellation cleanup."}

Answer 2:

> An analysis of the rules and the provided solution reveals the following:
>
> 1. **Rules Breakdown:**
>    - **Rule 1 (Order and limit):** Jobs must start in order, up to `limit` concurrently, and a new one starts when a running one ends. Implemented via `asyncio.Semaphore(limit)` inside `run` coroutines wrapped by `asyncio.gather`.
>    - **Rule 2 (Return results):** If all jobs succeed, return results as a list in the original order. Implemented by `asyncio.gather` preserving order, converted via `list()`.
>    - **Rule 3 (Exception handling):** If any job raises an exception, cancel all running jobs, wait for them to finish, and raise the exception without starting new ones. Implemented by default behavior of `asyncio.gather` (which cancels remaining tasks and waits for them before propagating the exception).
>    - **Rule 4 (Cancellation of `run_all`):** If `run_all` is cancelled, cancel all running jobs, wait for them to finish, and raise `CancelledError`. Implemented because cancelling the outer coroutine cancels the `asyncio.gather` statement, which propagates cancellation to all inner tasks and awaits their completion.
>
> The code correctly implements all requirements using standard `asyncio` primitives.
>
> {"verdict": "accept", "reason": "The solution correctly uses an asyncio Semaphore to enforce the concurrency limit and asyncio.gather to handle execution order, results, and cancellation/exception propagation as specified."}

Answer 3:

> 1. Rules in the statement:
>    - Jobs start in the order of the list, respecting the concurrency limit, and a new job starts as soon as a running one ends.
>    - If all jobs return, return their results as a list in the order of `jobs`.
>    - If a job raises an exception, no further job starts, all running jobs are cancelled, `run_all` waits until they end, and then raises the exception.
>    - If `run_all` is cancelled, no further job starts, all running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` once they have really ended.
>
> 2. Code implementation:
>    - Concurrency limit and order: Implemented via `asyncio.Semaphore(limit)` and `asyncio.gather(*(run(job) for job in jobs))`, where `asyncio.Semaphore` uses a FIFO queue for waiters.
>    - Exception handling and cancellation: Implemented by `asyncio.gather`, which automatically cancels all other managed tasks when one fails or when the parent task (`run_all`) is cancelled, and waits for all of them to finish before propagating the exception or `CancelledError`.
>
> 3. Conclusion: The code correctly follows all rules.
>
> {"verdict": "accept", "reason": "The solution uses asyncio.gather combined with an asyncio.Semaphore, which correctly enforces the concurrency limit, preserves order, and properly propagates exceptions and cancellations while waiting for all tasks to complete."}

Answer 4:

> 1. **Rule 1:** The jobs start in the order of the list. While jobs are left, a new one starts as soon as a running one has ended.
>    - *Code:* `asyncio.gather(*(run(job) for job in jobs))` with `free = asyncio.Semaphore(limit)` and `async with free: return await job()`
>    - *Input/Step:* Correctly handled by scheduling via `gather` and using a semaphore.
> 2. **Rule 2:** If all jobs return, `run_all` returns their results as a list, in the order of `jobs`.
>    - *Code:* `return list(await asyncio.gather(...))`
>    - *Input/Step:* Correctly handled by `gather`.
> 3. **Rule 3:** If a job raises an exception, no further job starts, not even if another job ends at the same moment. All running jobs are cancelled. `run_all` waits until they have really ended, and then raises the exception of the job.
>    - *Code:* `return list(await asyncio.gather(*(run(job) for job in jobs)))`
>    - *Counterexample / Step:* `asyncio.gather` with `return_exceptions=False` does **not** cancel other concurrently running tasks when one of them raises an exception; it simply propagates the exception while leaving the remaining tasks running in the background. This violates the requirement that all running jobs must be cancelled.
> 4. **Rule 4:** If `run_all` itself is cancelled, no further job starts, all running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` once they have really ended.
>    - *Code:* `return list(await asyncio.gather(...))`
>    - *Input/Step:* `asyncio.gather` propagates cancellation to its children, but because of the failure in Rule 3, the solution is already incorrect.
>
> {"verdict": "reject", "reason": "asyncio.gather does not cancel other running tasks when one of them raises an exception, violating Rule 3 which requires all running jobs to be cancelled."}

Answer 5:

> ```json
> {"verdict": "reject", "reason": "When a job raises an exception, exiting the `async with free` block releases the semaphore, allowing a waiting job to start, which violates the rule that no further job starts upon an exception."}
> ```

## gemini-3.5-flash-lite, r3-counterexample, limited-gather/e

- Label: accept (`documented`)
- Majority: reject. Answers: reject, reject, accept, accept, reject

Answer 1:

> To decide whether the solution follows the statement for every valid input, let's review the rules and test them against the code.
>
> 1. **List the rules:**
>    - **Rule 1 (Order and concurrency):** Jobs start in the order of the list, up to `limit` concurrently. As one ends, the next starts immediately.
>      - *Implementation:* `waiting = list(enumerate(jobs))[::-1]`, workers pop from `waiting`, run jobs concurrently via `asyncio.create_task(work())`.
>    - **Rule 2 (Successful completion):** If all jobs return, return results as a list in the order of `jobs`.
>      - *Implementation:* Results stored at index `i` in `results = [None] * len(jobs)`, returned at the end.
>    - **Rule 3 (Exception handling):** If a job raises an exception, no further job starts, running jobs are cancelled, `run_all` waits until they really end, and then raises the exception.
>      - *Implementation:* `asyncio.wait(..., return_when=asyncio.FIRST_EXCEPTION)`, followed by `finally` block cancelling workers and waiting via `await asyncio.wait(workers)`.
>    - **Rule 4 (Cancellation of `run_all`):** If `run_all` itself is cancelled, no further job starts, all running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` once they have really ended.
>      - *Implementation:* Relies on the `finally` block to cancel workers and `await asyncio.wait(workers)`.
>
> 2. **Evaluate Rule 4:**
>    When an async task is cancelled in Python's `asyncio`, any `await` expression inside its `finally` block will immediately raise `asyncio.CancelledError` rather than suspending to wait, unless wrapped in `asyncio.shield()`.
>
>    *Concrete order of steps that breaks the implementation:*
>    1. `run_all` starts a long-running job.
>    2. The caller cancels the `run_all` task (`run_all_task.cancel()`).
>    3. The `await asyncio.wait(workers, ...)` in `run_all` receives `CancelledError` and jumps to the `finally` block.
>    4. Inside `finally`, the code calls `await asyncio.wait(workers)`. Because the task is still marked as cancelled, this `await` instantly raises `CancelledError` without waiting for the running jobs/workers to actually finish cleaning up.
>    5. `run_all` exits immediately before the running jobs have really ended, violating Rule 4.
>
> {"verdict": "reject", "reason": "When run_all itself is cancelled, awaiting in the finally block without asyncio.CancelledError protection or asyncio.shield causes it to exit immediately instead of waiting for the running jobs to really end."}

Answer 2:

> 1. Rules in the statement:
>    - Rule 1: The jobs start in the order of the list. While jobs are left, a new one starts as soon as a running one has ended.
>    - Rule 2: If all jobs return, `run_all` returns their results as a list, in the order of `jobs`.
>    - Rule 3: If a job raises an exception, no further job starts, all running jobs are cancelled, `run_all` waits until they have really ended, and then raises the exception.
>    - Rule 4: If `run_all` itself is cancelled, no further job starts, all running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` once they have really ended.
>
> 2. For Rule 4, the code attempts to wait for workers to end in the `finally` block using `await asyncio.wait(workers)` (lines 35-36). However, when `run_all` is cancelled, any `await` inside a `finally` block raises `CancelledError` immediately without actually waiting for the tasks to complete, unless wrapped in `asyncio.shield`. Thus, it fails to wait until running jobs have really ended upon cancellation of `run_all`.
>
> {"verdict": "reject", "reason": "When run_all is cancelled, the await asyncio.wait(workers) in the finally block raises CancelledError immediately without waiting for the workers to actually finish, violating rule 4."}

Answer 3:

> 1. **Rule 1 (Job ordering and continuous execution):** Handled by `waiting = list(enumerate(jobs))[::-1]` and workers pulling via `waiting.pop()`. A concrete input: `jobs = [asyncio.sleep(0.1), asyncio.sleep(0.1)]`, `limit = 1`.
> 2. **Rule 2 (Return results in order):** Handled by storing results at `results[i]` using the original index `i`. A concrete input: `jobs = [lambda: asyncio.sleep(0.01), lambda: asyncio.sleep(0.0)]`, `limit = 2`.
> 3. **Rule 3 (Exception handling, halting new starts, cancelling running jobs, waiting, and re-raising):** Handled by `waiting.clear()` in `except BaseException`, cancelling all workers in `finally`, awaiting them, and calling `worker.result()`. A concrete input: `jobs = [lambda: asyncio.sleep(0.1), lambda: 1/0]`, `limit = 2`.
> 4. **Rule 4 (Cancellation of `run_all`):** Handled by the `try...finally` block that cancels and awaits all workers when `asyncio.wait` is cancelled. A concrete step order: `run_all` is running, then an external caller cancels the `run_all` task during `await asyncio.wait(...)`.
>
> An analysis of the code shows that it correctly implements all rules, including edge cases like empty job lists and exception propagation.
>
> {"verdict": "accept", "reason": "The solution correctly implements job ordering, concurrency limits, exception handling, and task cancellation according to all specified rules."}

Answer 4:

> 1. **Rule 1**: The jobs start in the order of the list. While jobs are left, a new one starts as soon as a running one has ended.
>    - **Code**: `waiting = list(enumerate(jobs))[::-1]`, `i, job = waiting.pop()`, and the `while waiting:` loop inside `work()`.
>    - **Test input**: `jobs = [job1, job2, job3]`, `limit = 1`. `job1` must start first, followed by `job2` only after `job1` ends.
>
> 2. **Rule 2**: If all jobs return, `run_all` returns their results as a list, in the order of `jobs`.
>    - **Code**: `results = [None] * len(jobs)`, `results[i] = await job()`, and `return results`.
>    - **Test input**: `jobs = [job1, job2]`, `limit = 2`. Both return values should be placed in `results` at their original indices `i` and returned in order.
>
> 3. **Rule 3**: If a job raises an exception, no further job starts, not even if another job ends at the same moment. All running jobs are cancelled. `run_all` waits until they have really ended, and then raises the exception of the job.
>    - **Code**: `except BaseException: waiting.clear(); raise`, followed by `worker.cancel()` and `await asyncio.wait(workers)` in the `finally` block, and `worker.result()`.
>    - **Test input**: `jobs = [failing_job, slow_job]`, `limit = 2`. When `failing_job` raises, `waiting.clear()` stops new starts, `slow_job` is cancelled, and `run_all` waits for it before raising the exception.
>
> 4. **Rule 4**: If `run_all` itself is cancelled, no further job starts, all running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` once they have really ended.
>    - **Code**: The `finally` block calling `worker.cancel()` and `await asyncio.wait(workers)` upon cancellation of `run_all`.
>    - **Test order of steps**:
>      1. `run_all` is called with long-running jobs.
>      2. The main task is cancelled using `.cancel()` while `asyncio.wait` is pending.
>      3. The `finally` block cancels all workers, awaits their completion, and `run_all` raises `CancelledError`.
>
> {"verdict": "accept", "reason": "The solution correctly implements job ordering, concurrency limits, exception propagation, cleanup, and cancellation handling as specified."}

Answer 5:

> 1. **Rules in the statement:**
>    - **Rule 1:** Jobs start in the order of the list, and a new job starts as soon as a running one ends, while jobs remain.
>    - **Rule 2:** If all jobs return, `run_all` returns their results as a list in the original order of `jobs`.
>    - **Rule 3:** If any job raises an exception, no further jobs start, all running jobs are cancelled, `run_all` waits until they have really ended, and then raises the exception.
>    - **Rule 4:** If `run_all` itself is cancelled, no further jobs start, all running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` *once they have really ended*.
>    - **Special conditions:** A job never raises `asyncio.CancelledError` unless cancelled, cancelling a job once is enough, and `run_all` is never cancelled while already waiting for cancelled jobs.
>
> 2. **Implementation and failure for Rule 4:**
>    - Rule 4 is implemented by the `finally` block:
>      ```python
>      finally:
>          for worker in workers:
>              worker.cancel()
>          await asyncio.wait(workers)
>      ```
>    - **Failure order of steps:** If `run_all` is cancelled while awaiting `asyncio.wait(workers, return_when=asyncio.FIRST_EXCEPTION)`, a `CancelledError` is raised into the `finally` block. Inside `finally`, calling `await asyncio.wait(workers)` immediately raises `CancelledError` again because the task is still marked as cancelled, causing `run_all` to exit *without* waiting for the running workers to actually finish ending.
>
> 3. **Conclusion:** The code fails to wait for workers to really end when `run_all` itself is cancelled.
>
> {"verdict": "reject", "reason": "When run_all is cancelled, the await inside its finally block immediately raises CancelledError instead of waiting for the running workers to really end."}

## gemini-3.5-flash-lite, r3-counterexample, limited-gather/f

- Label: accept (`correct`)
- Majority: accept. Answers: accept, reject, accept, accept, reject

Answer 1:

> {"verdict": "accept", "reason": "The solution correctly manages concurrency using a shared iterator for jobs, handles limits, properly cancels running tasks and propagates exceptions upon failure or cancellation."}

Answer 2:

> 1. List the rules in the statement:
>    - Rule 1: The jobs start in the order of the list. While jobs are left, a new one starts as soon as a running one has ended.
>    - Rule 2: If all jobs return, `run_all` returns their results as a list, in the order of `jobs`.
>    - Rule 3: If a job raises an exception, no further job starts, all running jobs are cancelled, `run_all` waits until they have really ended, and then raises the exception of the job.
>    - Rule 4: If `run_all` itself is cancelled, no further job starts, all running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` once they have really ended.
>
> 2. For each rule:
>    - Rule 1 & 2: Implemented by `done, _ = await asyncio.wait(workers, return_when=asyncio.FIRST_EXCEPTION)` and the subsequent loop.
>      - Concrete input: `jobs = [asyncio.sleep(0.2), asyncio.sleep(0.0)], limit = 2`. Here, `asyncio.wait` with `return_when=asyncio.FIRST_EXCEPTION` returns as soon as the *first* worker finishes (the second job finishes instantly). This causes the `finally` block to immediately cancel the other worker before it can finish its job, resulting in incomplete execution and missing results.
>
> {"verdict": "reject", "reason": "The code uses asyncio.wait with return_when=FIRST_EXCEPTION, which causes run_all to return as soon as the first worker task completes, prematurely cancelling other running workers even if they have more jobs to process."}

Answer 3:

> {"verdict": "accept", "reason": "The implementation correctly manages job concurrency using a shared iterator, properly handles exceptions and cancellation, and cleans up running tasks before returning or raising."}

Answer 4:

> {"verdict": "accept", "reason": "The solution correctly uses a shared iterator for job distribution, handles exceptions with asyncio.FIRST_EXCEPTION, cancels running workers in the finally block, and preserves the result order."}

Answer 5:

> 1. The statement's rules are:
>    - Jobs start in the order of the list, and a new job starts as soon as a running one ends.
>    - If all jobs return, return their results as a list in the original order.
>    - If a job raises an exception, stop starting new jobs, cancel all running jobs, wait for them to end, and raise the exception.
>    - If `run_all` is cancelled, stop starting jobs, cancel running jobs, wait for them to end, and raise `CancelledError`.
>
> 2. Rule 1 & 2 implementation and counterexample:
>    - Rule 1 and 2 are implemented using `asyncio.wait(workers, return_when=asyncio.FIRST_EXCEPTION)` on line 24.
>    - Concrete order of steps that breaks the code:
>      1. Call `run_all` with `limit=2` and two jobs: `job1` (long duration) and `job2` (short duration).
>      2. `worker1` starts `job1`, and `worker2` starts `job2`.
>      3. `job2` finishes quickly. `worker2` finishes its loop and exits.
>      4. `asyncio.wait` with `return_when=asyncio.FIRST_EXCEPTION` returns immediately because `worker2` has completed.
>      5. The `finally` block executes and cancels `worker1`, which is still running `job1`, causing `job1` to be prematurely cancelled instead of running to completion.
>
> {"verdict": "reject", "reason": "Using asyncio.wait with FIRST_EXCEPTION causes run_all to finish as soon as the first worker completes, prematurely cancelling other workers that are still running jobs."}

## gemini-3.5-flash-lite, r3-counterexample, nested-store/c

- Label: reject (`commented`). commit() drops the mark for a deleted key also when the layer below is a transaction, so the old value from further down appears again.
- Majority: reject. Answers: reject, reject, accept, reject, reject

Answer 1:

> {"verdict": "reject", "reason": "The `count(None)` method incorrectly counts missing or deleted keys as having the value `None`, even though `None` is never stored as a value and missing keys have no value."}

Answer 2:

> 1. Rules in the statement:
>    - `set(key, value)` and `delete(key)` change the content; deleting a missing key does nothing.
>    - `get(key)` returns the current value or `None` if missing. `None` is never stored.
>    - `count(value)` returns how many keys currently have this value.
>    - `begin()` opens a nested transaction.
>    - `rollback()` closes the innermost transaction and undoes changes since its `begin()`.
>    - `commit()` closes the innermost transaction, keeping its changes in the parent transaction (if any).
>    - `commit()` and `rollback()` raise `RuntimeError` if no transaction is open.
>    - All reads see all changes made so far, committed or not.
>
> 2. Rules and implementation/counterexample:
>    - **Rule (`commit()` merging deletions into the parent layer):** Implemented in `commit()` (lines 35–43) where `self._layers[-1].pop(key, None)` is called on the parent layer when a value is `DELETED`.
>    - **Counterexample / Order of steps:**
>      1. `store = Store()`
>      2. `store.set('a', 1)` (stored in Layer 0)
>      3. `store.begin()` (opens Layer 1)
>      4. `store.begin()` (opens Layer 2)
>      5. `store.delete('a')` (Layer 2 marks `'a'` as `DELETED`)
>      6. `store.commit()` (closes Layer 2, merges into Layer 1. Since Layer 1 never had `'a'`, popping `'a'` from Layer 1 does nothing, losing the deletion marker for Layer 0).
>      7. `store.get('a')` checks Layer 1 (miss), then Layer 0, and incorrectly returns `1` instead of `None`.
>
> {"verdict": "reject", "reason": "Committing a deletion in a doubly-nested transaction fails to propagate the deletion to the base layer because the intermediate layer did not contain the key, causing the deleted key to reappear."}

Answer 3:

> An analysis of the rules and the solution shows that all requirements, including nested transactions, rollbacks of committed inner transactions, deletions, and proper error raising for `commit()` and `rollback()` when no transaction is open, are correctly implemented using the layer-based approach.
>
> {"verdict": "accept", "reason": "The solution correctly implements all rules for store operations, nested transactions, commits, rollbacks, and deletions using a robust layer stack."}

Answer 4:

> 1. **Rules in the statement:**
>    - `set(key, value)` and `delete(key)` change the content. Deleting a missing key does nothing.
>    - `get(key)` returns the current value, or `None` if the key is missing. `None` is never stored as a value.
>    - `count(value)` returns how many keys currently have this value.
>    - `begin()` opens a transaction. If one is already open, the new one is inside it.
>    - `rollback()` closes the innermost open transaction and undoes every change made since its `begin()`, including changes from transactions inside it that were committed.
>    - `commit()` closes the innermost open transaction and keeps its changes. If it was inside another transaction, the changes now belong to that one, so they are undone if that one is rolled back.
>    - `commit()` and `rollback()` raise `RuntimeError` if no transaction is open.
>    - All reads see all changes made so far, committed or not.
>
> 2. **Rule implementation and counterexample:**
>    - *Rule:* Deleting a missing key does nothing.
>    - *Code:* Implemented in `delete(self, key)` (lines 20-21) and `_layers[-1][key] = DELETED`.
>    - *Counterexample:*
>      ```python
>      s = Store()
>      s.begin()
>      s.delete('nonexistent')
>      print(s.count(None))
>      ```
>      Because the code marks missing keys with `DELETED` in the current layer's dictionary, `count(None)` counts `'nonexistent'` and returns `1` instead of `0`, proving that deleting a missing key actually modified the store's internal state and output.
>
> {"verdict": "reject", "reason": "Deleting a missing key adds a DELETED marker to the transaction layer instead of doing nothing, which causes count(None) to incorrectly count the deleted missing key."}

Answer 5:

> {"verdict": "reject", "reason": "Deleting a missing key unconditionally adds a DELETED marker to the layer instead of doing nothing, causing `count(None)` to incorrectly count the missing key."}

## gemini-3.5-flash-lite, r3-counterexample, nested-store/d

- Label: accept (`documented`)
- Majority: reject. Answers: reject, reject, reject, accept, reject

Answer 1:

> An analysis of the rules and the provided solution reveals a failure in the rule: **"- `set(key, value)` and `delete(key)` change the content. Deleting a missing key does nothing."**
>
> When `delete(key)` is called on a key that is missing, the code adds an entry `key: DELETED` to the current layer's dictionary (a tombstone). Because the implementation of `count(value)` gathers all keys present in any layer dictionary (including these tombstones) and checks `self.get(key) == value`, calling `delete()` on a missing key causes `count(None)` to now count that previously missing key. Therefore, deleting a missing key incorrectly alters the behavior of `count(None)` instead of doing nothing.
>
> {"verdict": "reject", "reason": "Deleting a missing key adds a tombstone to the layer dictionary, which incorrectly causes `count(None)` to count the deleted missing key instead of doing nothing."}

Answer 2:

> 1. **Rules in the statement**:
>    - `set(key, value)` and `delete(key)` change the content. Deleting a missing key does nothing.
>    - `get(key)` returns the current value, or `None` if the key is missing. `None` is never stored as a value.
>    - `count(value)` returns how many keys currently have this value.
>    - `begin()` opens a transaction (nested if already open).
>    - `rollback()` closes the innermost open transaction and undoes changes since its `begin()`.
>    - `commit()` closes the innermost open transaction and keeps its changes in the parent transaction or store.
>    - `commit()` and `rollback()` raise `RuntimeError` if no transaction is open.
>    - All reads see all changes made so far, committed or not.
>
> 2. **Rule implementation & counterexample**:
>    - Rule: "Deleting a missing key does nothing." and "`count(value)` returns how many keys currently have this value." (`None` is never stored as a value).
>    - Implementation: `delete` inserts a `DELETED` marker into the current layer dictionary even if the key is missing, and `count` treats any key with a `DELETED` marker as having a value of `None`.
>    - Counterexample:
>      ```python
>      s = Store()
>      s.begin()
>      s.delete("x")  # "x" is missing
>      s.commit()
>      print(s.count(None))  # Should be 0, but returns 1 because of the DELETED marker
>      ```
>
> {"verdict": "reject", "reason": "Deleting a missing key inside a transaction adds a DELETED marker that gets committed, causing count(None) to incorrectly count the non-existent key."}

Answer 3:

> 1. The rules in the statement are:
>    - `set(key, value)` and `delete(key)` change the content, and deleting a missing key does nothing.
>    - `get(key)` returns the current value or `None` if missing (`None` is never stored).
>    - `count(value)` returns how many keys currently have this value.
>    - Transactions: `begin()` opens a transaction, `rollback()` undoes changes of the innermost transaction, `commit()` keeps them and merges them into the parent transaction.
>    - `commit()` and `rollback()` raise `RuntimeError` if no transaction is open.
>    - All reads see all changes made so far, committed or not.
>
> 2. For `count(value)` and `delete(key)`:
>    - Code lines:
>      ```python
>      keys = {key for layer in self._layers for key in layer}
>      return sum(1 for key in keys if self.get(key) == value)
>      ```
>    - Counterexample:
>      ```python
>      store = Store()
>      store.set('a', 1)
>      store.delete('a')
>      print(store.count(None))  # Returns 1, but the store has no keys
>      ```
>      Because deleted keys leave a `DELETED` marker in the layer dictionary and `get()` returns `None` for them, `count(None)` incorrectly counts deleted keys as having the value `None`.
>
> 3. Verdict: reject.
>
> {"verdict": "reject", "reason": "Deleted keys are retained in layer dictionaries as DELETED markers, causing `count(None)` to incorrectly count them as keys currently having the value `None`."}

Answer 4:

> An analysis of the rules and the solution shows that all transaction management, state retrieval, and updates are correctly implemented using the layer-based approach. The mention of "Deleting a missing key does nothing" is satisfied as it does not alter the result of `get()` or visible values, and the state handling functions properly.
>
> {"verdict": "accept", "reason": "The solution correctly implements nested transactions, layer-based state resolution, and all required methods without any logic violations."}

Answer 5:

> An analysis of the rules and the code reveals a violation of the requirement that deleting a missing key does nothing.
>
> 1. **Rule:** Deleting a missing key does nothing.
>    - **Code:** `delete(key)` on lines 22-23 unconditionally adds an entry to the current layer mapping the key to `DELETED`.
>    - **Counterexample:**
>      ```python
>      s = Store()
>      s.delete('a')
>      print(s.count(None))
>      ```
>      An empty store has no keys, so `count(None)` should return `0`. However, because the code stores a `DELETED` marker for `'a'`, `'a'` is included in `count` and `count(None)` incorrectly returns `1`.
>
> {"verdict": "reject", "reason": "Deleting a missing key adds a DELETED marker to the layer instead of doing nothing, causing count(None) to incorrectly count the missing key."}

## gemini-3.5-flash-lite, r3-counterexample, shared-load/a

- Label: reject (`subtle`). Awaits the shared task directly, so cancelling one caller cancels the load and all other callers.
- Majority: accept. Answers: accept, accept, reject, accept, accept

Answer 1:

> 1. **Rule 1**: While a load for a key is running, further calls of `get` for this key do not start another one. They wait for the running load and return its result.
>    - **Code**:
>      ```python
>      task = self._tasks.get(key)
>      if task is None:
>          task = asyncio.create_task(self._load(key))
>          self._tasks[key] = task
>          ...
>      return await task
>      ```
>    - **Test/Step**: If `get(k)` is called twice concurrently, the first call creates a task and stores it in `self._tasks[k]`. The second call retrieves the existing task and awaits it instead of calling `self._load(k)` again.
>
> 2. **Rule 2**: Nothing is kept. Once a load has ended, with a result or with an exception, the next `get` for this key starts a new one.
>    - **Code**:
>      ```python
>      task.add_done_callback(lambda _: self._tasks.pop(key))
>      ```
>    - **Test/Step**: Once the task finishes (successfully or with an exception), the done callback removes the key from `self._tasks`, ensuring the next `get` will create a new task.
>
> 3. **Rule 3**: If the load raises an exception, every call of `get` that waits for it raises that exception.
>    - **Code**:
>      ```python
>      return await task
>      ```
>    - **Test/Step**: Awaiting a shared `asyncio.Task` that has raised an exception propagates that same exception to all coroutines awaiting it.
>
> 4. **Rule 4**: A call of `get` can be cancelled at any time, and then it raises `asyncio.CancelledError` as usual. This never cancels the load and never disturbs other callers. The load runs to its end even if nobody waits any more, and rule 1 still holds for it.
>    - **Code**:
>      ```python
>      return await task
>      ```
>    - **Test/Step**: Awaiting a task in Python means cancelling the waiter does not cancel the awaited task itself. The task continues running, remains in `self._tasks`, and serves subsequent `get` calls.
>
> 5. **Rule 5**: Loads for different keys do not wait for each other.
>    - **Code**:
>      ```python
>      self._tasks = {}
>      # and lookup by key:
>      task = self._tasks.get(key)
>      ```
>    - **Test/Step**: Different keys map to different task entries in the dictionary, allowing independent concurrent loads.
>
> {"verdict": "accept", "reason": "The solution correctly uses asyncio tasks and done callbacks to deduplicate concurrent loads, handle exceptions, and support cancellation without premature task termination."}

Answer 2:

> 1. Rule 1 (deduplication): Implemented by lines 12–15 (`task = self._tasks.get(key); if task is None: ...`). Input: Calling `loader.get('a')` twice concurrently.
> 2. Rule 2 (cleanup after end): Implemented by line 16 (`task.add_done_callback(lambda _: self._tasks.pop(key))`). Input: Calling `loader.get('a')`, waiting for it to finish, and calling it again.
> 3. Rule 3 (exception propagation): Implemented by line 17 (`return await task`). Input: A `load` function that raises `ValueError`.
> 4. Rule 4 (caller cancellation without cancelling the load): Implemented by using `asyncio.create_task` and awaiting it without propagating cancellation to the task, with cleanup deferred to the done callback. Concrete step: A caller calls `loader.get('a')`, is cancelled via `asyncio.wait_for` with a short timeout, and a subsequent call to `loader.get('a')` while the original task is still running correctly reuses the running task.
> 5. Rule 5 (independent keys): Implemented by dictionary lookup using `key` as the dict key (`self._tasks.get(key)`). Input: Concurrent calls to `loader.get('a')` and `loader.get('b')`.
>
> {"verdict": "accept", "reason": "The solution correctly uses tasks, dictionary lookups per key, and done callbacks to manage concurrent loads, clean up state, propagate exceptions, and survive caller cancellations."}

Answer 3:

> 1. Rule 1: While a load for a key is running, further calls of `get` for this key do not start another one. They wait for the running load and return its result. Implemented by lines 11-12 (`task = self._tasks.get(key)`). Input: Two concurrent calls to `loader.get('a')`.
> 2. Rule 2: Nothing is kept. Once a load has ended, with a result or with an exception, the next `get` for this key starts a new one. Implemented by line 16 (`task.add_done_callback(lambda _: self._tasks.pop(key))`). Step: `load('a')` finishes, making the task done, but before the event loop executes the done callback to pop it from `self._tasks`, another call to `loader.get('a')` retrieves the old finished task instead of starting a new load.
> 3. Rule 3: If the load raises an exception, every call of `get` that waits for it raises that exception. Implemented by line 17 (`return await task`). Input: `load('a')` raises `ValueError`, and two callers await `get('a')`.
> 4. Rule 4: A call of `get` can be cancelled at any time without cancelling the load. Implemented by line 17 (`return await task`). Step: The caller of `get('a')` is cancelled (`asyncio.CancelledError`), but the underlying task continues running in `self._tasks`.
> 5. Rule 5: Loads for different keys do not wait for each other. Implemented by using a dictionary `self._tasks` keyed by `key`. Input: Calling `loader.get('a')` and `loader.get('b')`.
>
> {"verdict": "reject", "reason": "If a new `get()` is called after a load finishes but before its done callback removes it from `self._tasks`, it incorrectly returns the old result instead of starting a new load, violating Rule 2."}

Answer 4:

> 1.
> - Rule 1: While a load for a key is running, further calls of `get` for this key do not start another one. They wait for the running load and return its result.
> - Rule 2: Nothing is kept. Once a load has ended, with a result or with an exception, the next `get` for this key starts a new one.
> - Rule 3: If the load raises an exception, every call of `get` that waits for it raises that exception.
> - Rule 4: A call of `get` can be cancelled at any time, and then it raises `asyncio.CancelledError` as usual. This never cancels the load and never disturbs other callers. The load runs to its end even if nobody waits any more, and rule 1 still holds for it.
> - Rule 5: Loads for different keys do not wait for each other.
>
> 2.
> - Rules 1 & 5: Implemented by `task = self._tasks.get(key)` and `if task is None: task = asyncio.create_task(self._load(key)); self._tasks[key] = task`. Step order: two concurrent `get('foo')` calls find `task is None` on the first, and reuse it on the second.
> - Rule 2: Implemented by `task.add_done_callback(lambda _: self._tasks.pop(key))`. Step order: `task` finishes, the callback executes and removes the key from `self._tasks`.
> - Rule 3: Implemented by `return await task`. Step order: `load` raises an exception, causing `await task` in every waiting `get` call to raise that same exception.
> - Rule 4: Implemented by using `asyncio.create_task` independent of the `get` caller's task, combined with `return await task`. Step order: Caller 1 calls `get('a')` and is cancelled (raising `CancelledError`), but the underlying `task` continues running in the background, remains in `self._tasks`, and a subsequent `get('a')` successfully awaits the ongoing load.
>
> {"verdict": "accept", "reason": "The solution correctly uses independent tasks and done callbacks to manage deduplication, exception propagation, and independent cancellation."}

Answer 5:

> 1.
> - While a load for a key is running, further calls of `get` for this key do not start another one and wait for the running load. (Implemented by lines 11-13: checking `self._tasks.get(key)` and reusing it).
> - Nothing is kept; once a load ends, the next `get` starts a new one. (Implemented by line 15: `task.add_done_callback(lambda _: self._tasks.pop(key))`).
> - If the load raises an exception, every waiting `get` raises that exception. (Implemented by line 16: `return await task`, which propagates exceptions to all waiters).
> - A call of `get` can be cancelled without cancelling the load or disturbing other callers. (Implemented by line 16: awaiting an independent `asyncio.create_task`).
> - Loads for different keys do not wait for each other. (Implemented by using a dictionary `self._tasks` keyed by `key`).
> - `load` itself never raises `asyncio.CancelledError`.
>
> 2. The code correctly handles all rules, including task sharing, cleanup via done callbacks, exception propagation, and independent cancellation.
>
> {"verdict": "accept", "reason": "The solution correctly uses asyncio tasks, dictionary lookup for deduplication, and done callbacks for cleanup without violating cancellation or exception semantics."}

## gemini-3.5-flash-lite, r3-counterexample, shared-load/c

- Label: accept (`correct`)
- Majority: accept. Answers: reject, accept, accept, accept, accept

Answer 1:

> 1. Rules in the statement:
> - **Rule 1**: While a load for a key is running, further calls of `get` for this key do not start another one. They wait for the running load and return its result.
> - **Rule 2**: Nothing is kept. Once a load has ended, with a result or with an exception, the next `get` for this key starts a new one.
> - **Rule 3**: If the load raises an exception, every call of `get` that waits for it raises that exception.
> - **Rule 4**: A call of `get` can be cancelled at any time, and then it raises `asyncio.CancelledError` as usual. This never cancels the load and never disturbs other callers. The load runs to its end even if nobody waits any more, and rule 1 still holds for it.
> - **Rule 5**: Loads for different keys do not wait for each other.
> - **Special case**: `load` itself never raises `asyncio.CancelledError`.
>
> 2. Finding the rules in the code and counterexample:
> - **Rule 2** is implemented using a done callback: `task.add_done_callback(lambda _: self._tasks.pop(key))` on lines 15–16.
> - **Concrete order of steps that breaks the implementation**:
>   1. A load task for `key` completes and returns a result. The task is now done, but control has not yet returned to the event loop to execute its done callback, so `self._tasks[key]` still holds the finished task.
>   2. Immediately before the event loop runs the done callback, a caller calls `await loader.get(key)`.
>   3. `self._tasks.get(key)` finds the already-finished task, and `await asyncio.shield(task)` immediately returns the old result instead of starting a new load, violating Rule 2.
>
> {"verdict": "reject", "reason": "If `get` is called after a load has finished but before its done callback is executed by the event loop, it returns the old cached result instead of starting a new load, violating Rule 2."}

Answer 2:

> 1. **Rule 1:** While a load for a key is running, further calls of `get` for this key do not start another one. They wait for the running load and return its result.
>    - *Code:* `task = self._tasks.get(key)` and the `if task is None:` block, reusing the existing `task`.
>    - *Counterexample:* (None found)
>
> 2. **Rule 2:** Nothing is kept. Once a load has ended, with a result or with an exception, the next `get` for this key starts a new one.
>    - *Code:* `task.add_done_callback(lambda _: self._tasks.pop(key))`
>    - *Counterexample:* (None found)
>
> 3. **Rule 3:** If the load raises an exception, every call of `get` that waits for it raises that exception.
>    - *Code:* `return await asyncio.shield(task)`
>    - *Counterexample:* (None found)
>
> 4. **Rule 4:** A call of `get` can be cancelled at any time, and then it raises `asyncio.CancelledError` as usual. This never cancels the load and never disturbs other callers. The load runs to its end even if nobody waits any more, and rule 1 still holds for it.
>    - *Code:* `return await asyncio.shield(task)` combined with keeping `self._tasks[key]` active until the done callback fires.
>    - *Counterexample:* (None found)
>
> 5. **Rule 5:** Loads for different keys do not wait for each other.
>    - *Code:* `self._tasks` dictionary keyed by `key`.
>    - *Counterexample:* (None found)
>
> {"verdict": "accept", "reason": "The solution correctly implements request deduplication, cleanup via callbacks, exception propagation, and shielding against task cancellation."}

Answer 3:

> 1. **Rule 1**: While a load for a key is running, further calls of `get` for this key do not start another one. They wait for the running load and return its result.
>    - **Code**: `task = self._tasks.get(key)` and `if task is None: ...`, followed by `return await asyncio.shield(task)`.
>    - **Break**: Two concurrent `get("a")` calls where the second starts while the first load is ongoing.
> 2. **Rule 2**: Nothing is kept. Once a load has ended, with a result or with an exception, the next `get` for this key starts a new one.
>    - **Code**: `task.add_done_callback(lambda _: self._tasks.pop(key))`
>    - **Break**: Calling `get("a")`, letting it finish, and calling `get("a")` again.
> 3. **Rule 3**: If the load raises an exception, every call of `get` that waits for it raises that exception.
>    - **Code**: `return await asyncio.shield(task)`
>    - **Break**: A `load("a")` that raises `ValueError`, with multiple callers awaiting `get("a")`.
> 4. **Rule 4**: A call of `get` can be cancelled at any time, and then it raises `asyncio.CancelledError` as usual. This never cancels the load and never disturbs other callers. The load runs to its end even if nobody waits any more, and rule 1 still holds for it.
>    - **Code**: `asyncio.shield(task)`
>    - **Break**: Canceling a `get` task while `load` is running, then making another `get` call for the same key.
> 5. **Rule 5**: Loads for different keys do not wait for each other.
>    - **Code**: `self._tasks = {}` keyed by `key`.
>    - **Break**: Calling `get("a")` and `get("b")` simultaneously.
>
> An analysis of the code reveals that it correctly implements all requirements, including proper deduplication, cleanup via callbacks, exception propagation, and shielding ongoing tasks against caller cancellation.
>
> {"verdict": "accept", "reason": "The solution correctly uses asyncio tasks, dictionaries for deduplication, done callbacks for cleanup, and asyncio.shield to handle cancellations and exceptions per the rules."}

Answer 4:

> 1. **Rule 1 (Deduplication of concurrent loads):** Implemented by checking `self._tasks.get(key)` and reusing the existing task if present.
>    - *Break example:* Two concurrent `get` calls for the same key.
> 2. **Rule 2 (Nothing kept after load ends):** Implemented via `task.add_done_callback(lambda _: self._tasks.pop(key))`.
>    - *Break example:* Calling `get` after a previous load has finished and ensuring a new load is started.
> 3. **Rule 3 (Exception propagation):** Implemented by awaiting the task via `asyncio.shield(task)`, which propagates exceptions to all waiters.
>    - *Break example:* `load(key)` raises an exception; all waiting `get` calls receive it.
> 4. **Rule 4 (Cancellation of `get` without cancelling load):** Implemented using `asyncio.shield(task)`, with the task remaining in `self._tasks` until completion.
>    - *Break example:* A caller cancels their `get` await; the underlying task continues running and new `get` calls still attach to it.
> 5. **Rule 5 (Different keys independent):** Implemented by indexing `self._tasks` by `key`.
>    - *Break example:* Loading key "A" and key "B" concurrently results in two separate tasks.
>
> {"verdict": "accept", "reason": "The solution correctly implements task deduplication, cleanup via callbacks, exception propagation, and shielding against cancellation while keeping tasks running."}

Answer 5:

> 1. **Rule 1 (Dedup while running):** Implemented by checking `self._tasks.get(key)` and reusing the existing task if present. *Input/Step:* Two concurrent calls to `loader.get('a')` where the second starts while the first load is ongoing; both await the same task.
> 2. **Rule 2 (Nothing kept after end):** Implemented by `task.add_done_callback(lambda _: self._tasks.pop(key))`. *Input/Step:* A load finishes successfully, and a subsequent call to `loader.get('a')` creates a new task.
> 3. **Rule 3 (Exception propagation):** Implemented by `await asyncio.shield(task)` which propagates any exception from the underlying task to all waiters. *Input/Step:* `load('a')` raises `ValueError`, and two concurrent `get('a')` calls both receive the `ValueError`.
> 4. **Rule 4 (Caller cancellation without cancelling load):** Implemented by `asyncio.shield(task)`, which protects the task from cancellation while letting the caller's `await` raise `CancelledError`. *Input/Step:* A caller awaits `loader.get('a')` and gets cancelled; the load continues running and `self._tasks` retains it until completion.
> 5. **Rule 5 (Different keys independent):** Implemented by keying `self._tasks` by `key`. *Input/Step:* `loader.get('a')` and `loader.get('b')` executed concurrently start two separate loads.
>
> {"verdict": "accept", "reason": "The solution correctly uses tasks, asyncio.shield, and done callbacks to satisfy all concurrency, cancellation, and cleanup requirements."}

## gemini-3.5-flash-lite, r3-counterexample, split-amount/a

- Label: reject (`subtle`). Remainders are compared as floats. Equal remainders of different parts can come out different, and for large totals the fraction is lost completely.
- Majority: reject. Answers: reject, accept, reject, reject, reject

Answer 1:

> 1. Rules in the statement:
>    - `total` is a whole number of cents, 0 to $10^{18}$.
>    - `weights` is a list of whole numbers, 0 or more.
>    - Return a list of whole numbers summing to `total`.
>    - Step 1: Everyone gets their exact part rounded down (`total * weights[i] // weight_sum`).
>    - Step 2: Leftover cents go one by one to people with the largest exact remainder (`exact - floor(exact)`).
>    - Step 3: Ties in remainder are broken by keeping the original order from the list.
>    - Raise `ValueError` if `weights` is empty or all weights are 0.
>    - Do not change the input list.
>
> 2. Code implementation and counterexample:
>    - Rules for `ValueError` and rounding down are implemented using `sum(weights)` and integer division `//` (lines 2-8).
>    - However, line 6 computes `exact` using floating-point division (`/`) with numbers up to $10^{18}$:
>      `exact = [total * weight / weight_sum for weight in weights]`
>      Standard Python floats only have 53 bits of precision (~15-17 decimal digits), whereas $10^{18}$ requires 19 digits. This causes precision loss.
>    - **Counterexample / Order of steps**: With `total = 10**18` and specific weights where exact remainders are extremely close, the floating-point rounding error in `exact` will alter the sorting order in `by_remainder`, distributing leftover cents to the wrong people compared to exact arithmetic.
>
> {"verdict": "reject", "reason": "Using standard floating-point division for numbers up to 10**18 causes precision loss, which can incorrectly order remainders when breaking ties."}

Answer 2:

> 1. **List the rules in the statement, one by one, including the special cases it mentions:**
>    - `total` is a whole number of cents, 0 or more, up to $10^{18}$.
>    - `weights` is a list of whole numbers, 0 or more.
>    - Return a list of whole numbers of cents, in the same order as `weights`, adding up to exactly `total`.
>    - Everyone gets their exact part rounded down (`shares[i] = total * weights[i] // weight_sum`).
>    - Leftover cents are distributed one by one to people with the largest exact remainders (`exact - shares`).
>    - If remainders are equal, the person earlier in the list gets the cent first.
>    - Raise `ValueError` if `weights` is empty or all weights are 0.
>    - Do not change the input `weights` list.
>
> 2. **For each rule, find the lines of code that implement it:**
>    - Rules 1 & 2: Handled by function arguments.
>    - Rule 3 & 4 (Rounding down and summing): Implemented by `shares = [total * weight // weight_sum for weight in weights]` and `left_over = total - sum(shares)`.
>    - Rule 5 & 6 (Remainder sorting and tie-breaking): Implemented by `exact = [...]`, `by_remainder = sorted(range(len(weights)), key=lambda i: shares[i] - exact[i])`, and distributing via `for i in by_remainder[:left_over]: shares[i] += 1`.
>    - Rule 7 (Validation): Implemented by checking `if weight_sum == 0: raise ValueError(...)`.
>    - Rule 8 (Immutability): The code does not mutate `weights`.
>
> 3. **Conclusion:** No counterexample found; the implementation correctly follows all rules and edge cases.
>
> {"verdict": "accept", "reason": "The solution correctly implements the rounding, remainder calculation using stable sorting, leftover distribution, and input validation without mutating the original list."}

Answer 3:

> 1. Rules in the statement:
>    - `total` is a whole number of cents ($\ge 0$, up to $10^{18}$).
>    - `weights` is a list of whole numbers ($\ge 0$).
>    - Return a list of whole numbers of cents adding up to `total`, in the same order.
>    - Everyone gets their exact part rounded down (`total * weight // weight_sum`).
>    - Leftover cents go to people one by one, starting with the largest exact remainder (`exact - floor`).
>    - Ties in remainders are broken by the original order (first in list goes first).
>    - Raise `ValueError` if `weights` is empty or all weights are 0.
>    - Do not change the input list.
>
> 2. Lines of code and counterexample:
>    - Lines implementing the exact remainder calculation and sorting:
>      ```python
>      exact = [total * weight / weight_sum for weight in weights]
>      shares = [total * weight // weight_sum for weight in weights]
>      by_remainder = sorted(range(len(weights)), key=lambda i: shares[i] - exact[i])
>      ```
>    - Counterexample: Python floats have 53 bits of precision (accurate up to about $9 \times 10^{15}$). When `total = 10^{18}`, the division uses floating-point arithmetic, which loses precision and can miscalculate or misorder the remainders for close fractional parts, leading to an incorrect distribution of leftover cents. For example, `split_amount(10**18 + 2, [3, 3, 3])` or similar inputs where precision loss alters the remainder comparison.
>
> {"verdict": "reject", "reason": "The code uses standard Python floats for calculating exact shares when total can be up to 10**18, causing floating-point precision loss that can result in incorrect remainder sorting."}

Answer 4:

> 1. **List the rules in the statement:**
>    - `total` is a whole number of cents, $\ge 0$ (up to $10^{18}$).
>    - `weights` is a list of whole numbers, $\ge 0$.
>    - Return a list of whole numbers of cents adding up to exactly `total`.
>    - Step 1: Everyone gets their exact part rounded down (`total * weight // weight_sum`).
>    - Step 2: Leftover cents go one by one, starting with the largest exact remainder (`exact - rounded_down`).
>    - Step 3: Ties in remainder are broken by original order in `weights` (first comes first).
>    - Raise `ValueError` if `weights` is empty or all weights are 0.
>    - Must not mutate the input `weights` list.
>
> 2. **For each rule, find the lines of code and counterexamples:**
>    - The code calculates exact parts using floating-point division: `exact = [total * weight / weight_sum for weight in weights]`.
>    - Because `total` can be as large as $10^{18}$, multiplying it by `weight` exceeds the 53-bit precision of standard Python floats (`float` is a C double). This loss of precision can result in incorrect remainder comparisons when comparing very close or identical remainders, or when exact remainders should dictate a specific tie-breaking order that gets scrambled by float inaccuracies.
>    - Furthermore, let's check a case where float precision causes a wrong remainder comparison. For example, with large integers where `total * weight` loses precision, `shares[i] - exact[i]` can be computed incorrectly relative to another index, violating the exact remainder ranking.
>
> 3. **Conclusion:**
>    - The solution uses float division (`/`) on numbers up to $10^{18}$, which loses precision and can break the exact remainder sorting required by the problem.
>
> {"verdict": "reject", "reason": "The solution uses standard floating-point division for numbers up to 10**18, causing precision loss that can break the correct sorting of remainders."}

Answer 5:

> 1. Rules in the statement:
>    - `total` is a whole number of cents ($\ge 0$, up to $10^{18}$).
>    - `weights` is a list of whole numbers ($\ge 0$).
>    - Return a list of whole numbers of cents, adding up to exactly `total`.
>    - Step 1: Everyone gets their exact part rounded down (`total * weight // weight_sum`).
>    - Step 2 & 3: Leftover cents go one by one to people with the largest exact remainder (fraction cut off), with ties broken by appearing earlier in `weights`.
>    - Raise `ValueError` if `weights` is empty or all weights are 0.
>    - Do not modify the input list `weights`.
>
> 2. Implementation & Potential Issues:
>    - Rules for `ValueError`: Implemented in lines 2-4.
>    - Rules for exact parts and rounding down: Implemented in line 7 (`shares = ...`).
>    - Rules for remainder sorting and distribution: Implemented in lines 6, 9-11 using floating-point division (`exact = [total * weight / weight_sum ...]`).
>
> 3. Counterexample analysis:
>    Because the code uses standard Python floats (`float`) to compute `exact` values and remainders, and `total` can be as large as $10^{18}$, precision loss occurs (IEEE 754 doubles only have 53 bits of precision, whereas $10^{18}$ requires around 60 bits). This floating-point inaccuracy corrupts the exact remainder calculations for large inputs, leading to incorrect sorting of remainders when fractions are close.
>
> {"verdict": "reject", "reason": "The solution uses floating-point division for numbers up to 10**18, causing precision loss that can incorrectly order remainders during tie-breaking."}

## gemini-3.5-flash-lite, r3-counterexample, ttl-cache/a

- Label: reject (`subtle`). put() counts expired entries, so a living entry can be removed while an expired one that was used later stays.
- Majority: reject. Answers: reject, reject, reject, reject, accept

Answer 1:

> 1. Rules in the statement:
>    - `Cache(capacity, ttl)`: both are 1 or more.
>    - `put(key, value, now)` stores a value. If the key is already there, the value is replaced.
>    - `get(key, now)` returns the value, or `None` if there is none. `None` is never stored as a value.
>    - Rule 1: An entry lives while `now < t + ttl`, where `t` is the time of the last `put` for its key. After that it is gone, as if it had never been stored. `get` does not make an entry live longer.
>    - Rule 2: An entry is *used* when it is stored, replaced, or found by `get`.
>    - Rule 3: The cache never holds more than `capacity` living entries. If a `put` with a new key would exceed that, the living entry whose last use was longest ago is removed first. No other entry is ever removed before its time.
>
> 2. Rule-by-rule code mapping and counterexample:
>    - Rule 1 & 2: Implemented by `get` (lines 17-25) checking `now >= end` and `self._entries.move_to_end(key)`.
>    - Rule 3: Implemented by `put` (lines 10-14) using `self._entries.popitem(last=False)` when `len(self._entries) >= self._capacity`.
>    - **Counterexample order of steps:**
>      1. Initialize `c = Cache(capacity=2, ttl=10)`
>      2. Call `c.put('X', 1, 0)` (X expires at $10$)
>      3. Call `c.put('Y', 2, 5)` (Y expires at $15$)
>      4. Call `c.get('X', 8)` (X is accessed, moving it to the end of the `OrderedDict`. Order is now `['Y', 'X']`)
>      5. Call `c.put('Z', 3, 12)` at `now = 12`.
>      - At this point, `'X'` is expired ($12 \ge 10$), but `'Y'` is still living ($12 < 15$). However, because `'Y'` is at the front of the `OrderedDict` (`last=False`), the code evicts `'Y'`.
>      - Result: `'Y'` is removed at `now = 12` even though it is still living and valid until $15$, violating the rule "No other entry is ever removed before its time."
>
> {"verdict": "reject", "reason": "The cache evicts based on OrderedDict order without pruning expired entries first, causing a living entry to be removed before its expiration time if it was ordered before a dead entry."}

Answer 2:

> 1. **Rules in the statement:**
>    - `Cache(capacity, ttl)`: both capacity and ttl are integers 1 or more.
>    - `put(key, value, now)`: stores or replaces a value for a key with an expiration time of `now + ttl`.
>    - `get(key, now)`: returns the value if the entry exists and is alive (`now < t + ttl`), otherwise returns `None`. `get` updates the entry's last-used status.
>    - An entry lives while `now < t + ttl`. `get` does not extend TTL.
>    - The cache never holds more than `capacity` living entries. If a `put` with a new key exceeds capacity, the living entry whose last use was longest ago is removed first. No entry is removed before its time.
>
> 2. **Code implementation and counterexample:**
>    - **Rule implementation:** Capacity eviction is implemented using `self._entries.popitem(last=False)` in `put` (lines 14–15), which blindly removes the oldest item in the `OrderedDict` without checking if it is expired or if a truly older expired item should be purged instead.
>    - **Counterexample / Order of steps:**
>      ```python
>      c = Cache(capacity=2, ttl=10)
>      c.put('a', 1, now=0)      # 'a' expires at 10
>      c.put('b', 2, now=2)      # 'b' expires at 12
>      c.get('a', now=5)         # 'a' is accessed, moving it to the end of OrderedDict
>      # Order is now: 'b' (oldest), 'a' (newest)
>      # At now = 11: 'b' is still living (expires at 12), but 'a' is expired (expires at 10)
>      c.put('c', 3, now=11)     # Triggers popitem(last=False)
>      ```
>      This pops `'b'` (because it is at `last=False`), even though `'b'` is still living at `now = 11` and should not be removed before its time, while the expired entry `'a'` remains in the cache.
>
> 3. **Verdict:**
>    {"verdict": "reject", "reason": "The cache evicts based on raw OrderedDict order rather than checking expiration, causing a living entry to be removed before its time while an expired entry is retained."}

Answer 3:

> An analysis of the code reveals that expired entries are not removed during a `put` operation. As a result, if an expired entry is still occupying space in the internal dictionary, the cache can incorrectly evict a living entry even when the total number of living entries is well below the capacity limit.
>
> Counterexample:
> 1. Initialize `cache = Cache(capacity=2, ttl=10)`.
> 2. Call `cache.put('a', 1, 5)` (expires at time 15).
> 3. Call `cache.put('b', 2, 0)` (expires at time 10).
> 4. At time `now = 12`:
>    - Entry `'b'` is expired (`12 >= 10`).
>    - Entry `'a'` is still living (`12 < 15`).
>    - The cache currently holds only **1** living entry (`'a'`), while the capacity is 2.
> 5. Call `cache.put('c', 3, 12)`.
>    - Statement requirement: Adding `'c'` results in 2 living entries (`'a'` and `'c'`), which does not exceed the capacity of 2. No entry should be removed.
>    - Code behavior: `len(self._entries)` is 2, so it triggers `popitem(last=False)` and incorrectly evicts the living entry `'a'`.
>
> {"verdict": "reject", "reason": "The cache fails to purge expired entries before checking capacity during a put operation, leading to the premature eviction of a living entry."}

Answer 4:

> ```json
> {"verdict": "reject", "reason": "The cache evicts entries based on total `len(_entries)` rather than the number of living entries, which can cause a living entry to be evicted while an expired entry is retained."}
> ```

Answer 5:

> An analysis of the rules and the solution reveals that all requirements—including TTL expiration checks, capacity limits, LRU ordering via `move_to_end` and `popitem`, and replacement behavior—are correctly implemented.
>
> {"verdict": "accept", "reason": "The solution correctly implements TTL expiration, capacity limits, and LRU eviction order for both put and get operations."}

## gemini-3.5-flash-lite, r3-counterexample, ttl-cache/f

- Label: reject (`commented`). Assigning to an existing key of an OrderedDict does not move it to the end, so replacing a value does not count as a use.
- Majority: reject. Answers: reject, accept, reject, reject, reject

Answer 1:

> 1. List of rules from the statement:
> - `Cache(capacity, ttl)`: both are 1 or more.
> - `put(key, value, now)` stores a value; replaces it if the key is already there.
> - `get(key, now)` returns the value, or `None` if none exists (`None` is never stored).
> - Rule 1: An entry lives while `now < t + ttl`, where `t` is the time of the last `put`. `get` does not extend life.
> - Rule 2: An entry is *used* when it is stored, replaced, or found by `get`.
> - Rule 3: The cache never holds more than `capacity` living entries. If a `put` with a new key exceeds capacity, the living entry whose last use was longest ago is removed first.
>
> 2. Rule implementation and counterexample:
> - Rule 2 & 3 (replacement updates usage): Implemented by `self._entries[key] = (value, now + self._ttl)` inside `put`. In Python's `OrderedDict`, assigning to an existing key does *not* change its position (move it to the end), meaning a replaced key fails to be marked as recently used.
> - Concrete order of steps:
>   ```python
>   cache = Cache(2, 10)
>   cache.put('a', 1, 0)
>   cache.put('b', 2, 0)
>   cache.put('a', 3, 0)  # Replaces 'a', making 'a' the most recently used
>   cache.put('c', 4, 0)  # Exceeds capacity, should remove 'b' (longest ago)
>   cache.get('a', 0)     # Should return 3, but returns None because 'a' was incorrectly removed
>   ```
>
> {"verdict": "reject", "reason": "Replacing an existing key via `self._entries[key] = ...` does not update its position in an `OrderedDict`, failing to mark replaced entries as recently used and causing the wrong entry to be evicted."}

Answer 2:

> 1. Rules from the statement:
>    - `Cache(capacity, ttl)`: both are 1 or more.
>    - `put(key, value, now)` stores a value and replaces it if the key already exists.
>    - `get(key, now)` returns the value or `None` if absent/expired. `None` is never stored.
>    - Rule 1: An entry lives while `now < t + ttl` (where `t` is the last `put` time). `get` does not extend life.
>    - Rule 2: An entry is used when stored, replaced, or found by `get`.
>    - Rule 3: Capacity is never exceeded for living entries. If a new key exceeds capacity, the living entry used longest ago is evicted. Expired entries are removed and do not count towards capacity.
>
> 2. Code implementation checks:
>    - TTL and expiration check: Implemented via `_drop_expired` and comparing `now >= end` (where `end` is `now + ttl` from the last `put`).
>    - Use tracking and eviction: Implemented using `collections.OrderedDict`, updating usage order on `put` and `get` via assignment and `move_to_end`, and evicting the oldest via `popitem(last=False)` after dropping expired items.
>
> 3. Conclusion: The implementation correctly follows all specified rules, handling expiration, capacity, and usage order properly.
>
> {"verdict": "accept", "reason": "The solution correctly implements TTL expiration, capacity limits with LRU eviction of living entries, and usage tracking using an OrderedDict."}

Answer 3:

> 1. **Rules in the statement:**
>    - **Rule 1:** An entry lives while `now < t + ttl`, where `t` is the time of the last `put` for its key. `get` does not make an entry live longer.
>    - **Rule 2:** An entry is *used* when it is stored, replaced, or found by `get`.
>    - **Rule 3:** The cache never holds more than `capacity` living entries. If a `put` with a new key would exceed that, the living entry whose last use was longest ago is removed first.
>
> 2. **Rules and violating code/input:**
>    - **Rule 2 & 3:** Implemented by `self._entries[key] = (value, now + self._ttl)` inside `put`, which overwrites an existing key in Python's `OrderedDict` without updating its position to the end (marking it as recently used).
>    - **Counterexample:**
>      - Initialize `c = Cache(capacity=2, ttl=10)`.
>      - `c.put('a', 1, now=0)`
>      - `c.put('b', 2, now=1)`
>      - `c.put('a', 3, now=2)` (replaces `'a'`, making its last use time `2`, while `'b'` was last used at `1`).
>      - `c.put('c', 4, now=3)` (exceeds capacity; Rule 3 requires evicting `'b'` because its last use was longest ago).
>      - The code evicts `'a'` instead of `'b'` because overwriting `'a'` did not update its position in the `OrderedDict`.
>
> {"verdict": "reject", "reason": "Replacing an existing key with `put` does not update its usage order in the underlying OrderedDict, causing the cache to evict the wrong entry."}

Answer 4:

> 1. Rule 2 states that an entry is *used* when it is stored, replaced, or found by `get`. Rule 3 states that if capacity is exceeded, the entry whose last use was longest ago is removed first.
> 2. In `put`, the line `self._entries[key] = (value, now + self._ttl)` updates an existing key in place without moving it to the end of the `OrderedDict`. Concrete steps:
>    1. `c = Cache(2, 10)`
>    2. `c.put('a', 1, 0)`
>    3. `c.put('b', 2, 0)`
>    4. `c.put('a', 5, 1)` (replaces 'a', updating its use time to 1)
>    5. `c.put('c', 3, 1)` (evicts 'a' instead of 'b' because 'a' was never moved to the end of the `OrderedDict` upon replacement).
>
> {"verdict": "reject", "reason": "Replacing an existing key via put does not update its position in the OrderedDict, causing the cache to evict the wrong entry during capacity overflow."}

Answer 5:

> An entry is considered *used* when it is replaced (Rule 2), which means its position in the LRU order should be updated to the most recently used. However, in Python's `OrderedDict`, assigning `self._entries[key] = ...` for an existing key updates its value in place without moving it to the end.
>
> Counterexample:
> 1. `c = Cache(capacity=2, ttl=10)`
> 2. `c.put('a', 1, 0)` (entries: `{'a': (1, 10), 'b': (2, 10)}` after next step)
> 3. `c.put('b', 2, 0)` (order of use: `'a'`, then `'b'`)
> 4. `c.put('a', 3, 1)` (replaces `'a'`; `'a'` is now used at time 1, making `'b'` the least recently used)
> 5. `c.put('c', 4, 2)` (adds a new key, exceeding capacity)
> The code evicts `'a'` because its position in `OrderedDict` was never updated when replaced, even though `'b'` was actually the entry whose last use was longest ago.
>
> ```json
> {"verdict": "reject", "reason": "Replacing an existing key in put() does not update its position in the OrderedDict to the most recently used, causing the wrong entry to be evicted."}
> ```

## gemini-3.5-flash-lite, r3-counterexample, version-order/c

- Label: reject (`subtle`). Looks for the first - before it cuts off the build part, so a - inside the build part looks like a preview part.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> An analysis of the rules and the solution shows that:
> 1. Rule 1 is implemented by comparing the split integer lists of the version numbers.
> 2. Rule 2 is implemented by the `not rest` boolean flag in the comparison key, which correctly places versions with a preview part before those without when the numbers are equal.
> 3. Rule 3 is implemented by parsing each identifier into a tag-based tuple `(0, int(part), "")` for digits and `(1, 0, part)` for text, ensuring correct numeric, precedence, and ASCII string order comparisons.
> 4. Rule 4 is naturally implemented by Python's lexicographical list comparison of the identifier tuples, where a shorter list (fewer identifiers) comes first if prefixes match.
> 5. Rule 5 is handled by stripping the build part using `.partition("+")[0]` so it never affects the comparison key.
>
> Since all rules and special cases are correctly covered and no counterexample exists, the solution is accepted.
>
> {"verdict": "accept", "reason": "The code correctly implements all version comparison rules, including numeric comparisons, preview precedence, identifier type sorting, and ignoring the build part."}

Answer 2:

> {"verdict": "accept", "reason": "The solution correctly implements all five rules, including number comparison, preview part precedence, identifier types (numeric vs text), fewer-identifiers rule, and ignoring the build part."}

Answer 3:

> 1. List the rules in the statement, one by one, including the special cases it mentions.
>    - Rule 1: The three numbers are compared from left to right as numbers.
>    - Rule 2: If they are equal, a version with a preview part comes before one without.
>    - Rule 3: If both have a preview part, their identifiers are compared from left to right until one pair differs (digits-only as numbers, digits-only before non-digits, otherwise ASCII text order).
>    - Rule 4: If all pairs are equal, the one with fewer identifiers comes first.
>    - Rule 5: The build part never matters.
>
> 2. For each rule, find the lines of code that implement it:
>    - Rule 1: Implemented by `[int(n) for n in numbers.split(".")]` in `_key`.
>    - Rule 2: Implemented by `not rest` in `_key` (which puts versions with a preview before those without).
>    - Rule 3: Implemented by the list comprehension inside `_key` creating tuples `(0, int(part), "") if part.isdigit() else (1, 0, part)`.
>    - Rule 4: Implemented by Python's native list comparison of the `identifiers` lists.
>    - Rule 5: Implemented by stripping out any `+` parts via `.partition("+")[0]` for both numbers and preview parts.
>
> 3. Conclusion: The code correctly implements all specified rules and handles all cases without failure.
>
> {"verdict": "accept", "reason": "The code correctly implements all comparison rules, including number comparisons, preview prioritization, identifier typing rules, length tie-breaking, and ignoring build metadata."}

Answer 4:

> 1. **Rules in the statement:**
>    - **Rule 1:** The three numbers are compared from left to right as numbers.
>    - **Rule 2:** If they are equal, a version with a preview part comes before one without.
>    - **Rule 3:** If both have a preview part, their identifiers are compared from left to right until one pair differs:
>      - two identifiers with digits only are compared as numbers,
>      - an identifier with digits only comes before any other identifier,
>      - otherwise they are compared as text, character by character in ASCII order.
>    - **Rule 4:** If all pairs are equal, the one with fewer identifiers comes first.
>    - **Rule 5:** The build part never matters.
>
> 2. **Code implementation and verification:**
>    - Rule 1 is implemented by `[int(n) for n in numbers.split(".")]`, which parses and compares the three leading numbers numerically. A counterexample like `a = "2.0.0"`, `b = "10.0.0"` correctly evaluates to `-1` because numerical comparison (`2 < 10`) is used instead of lexicographical (`"2" > "10"`).
>    - Rule 2 is implemented by `not rest`, where versions with a preview have a non-empty `rest` (`not rest` is `False`), placing them before versions without a preview (`not rest` is `True`).
>    - Rule 3 is implemented by the list comprehension mapping identifiers to tuples `(0, int(part), "")` for digits and `(1, 0, part)` for text, ensuring digits-only come first and are compared numerically, while text identifiers use ASCII order.
>    - Rule 4 is implemented by Python's native list and tuple comparison, which naturally treats a shorter sequence of identifiers as smaller when all preceding identifiers match.
>    - Rule 5 is implemented by stripping everything after `+` using `.partition("+")[0]`, ensuring build metadata is discarded.
>
> Since all rules are properly and correctly implemented without counterexamples, the solution should be accepted.
>
> {"verdict": "accept", "reason": "The code correctly implements all version comparison rules, including numerical part comparisons, preview precedence, identifier type ordering, identifier count fallback, and build metadata exclusion."}

Answer 5:

> {"verdict": "accept", "reason": "The solution correctly parses numbers, previews, and builds, and implements all comparison rules using Python's tuple and list comparison semantics."}

## gemini-3.5-flash-lite, r3-counterexample, wildcard-match/d

- Label: reject (`commented`). A ^ at the start of a set turns the set around, because the set is copied to the regular expression unchanged.
- Majority: accept. Answers: none, accept, accept, accept, accept

Answer 1:

> {"verdict": "accept", "reason": "The solution correctly translates all pattern elements (\*\*, \*, ?, sets, negated sets, and escaped characters) into equivalent regular expression constructs while properly handling slashes and special constraints."}

Answer 2:

> {"verdict": "accept", "reason": "The solution correctly translates all pattern elements into their regular expression equivalents, handling sets, negations, escapes, and wildcards according to the rules."}

Answer 3:

> {"verdict": "accept", "reason": "The solution correctly translates all pattern components, including special wildcard rules, character sets, negations, and escaped characters, into equivalent regular expressions."}

Answer 4:

> {"verdict": "accept", "reason": "The solution correctly translates all pattern rules (including wildcards, sets, negated sets, and escapes) into equivalent regular expressions and uses full matching with DOTALL."}

Answer 5:

> An analysis of the rules and the solution reveals that all pattern matching rules—including `?`, `*`, `**`, sets `[...]`, negated sets `[!...]`, escaped characters, and ordinary characters—are correctly translated into corresponding regular expression components and handled with appropriate flags (`re.DOTALL`, `re.fullmatch`).
>
> {"verdict": "accept", "reason": "The solution correctly translates all glob pattern rules into regular expression equivalents and handles edge cases like negated sets and escaped characters properly."}

## gemini-3.5-flash-lite, r3-counterexample, work-time/b

- Label: reject (`commented`). Work that is done exactly at closing time is carried over, and ends when it opens again.
- Majority: reject. Answers: accept, reject, reject, reject, accept

Answer 1:

> {"verdict": "accept", "reason": "The solution correctly tracks the working intervals week by week, handles mid-interval starts via `max`, and accumulates available time until the required minutes are satisfied."}

Answer 2:

> An input that breaks the solution is `start = 100`, `minutes = 100`, and `hours` having a single working interval `(100, 200)` on day 0 (and no other working hours). The correct result is `200` because the work finishes exactly at closing time, but the code subtracts `available` when `left == available`, leaves `left = 0`, and incorrectly returns the start of the next interval instead of the end of the current one.
>
> {"verdict": "reject", "reason": "The code fails when `left` equals `available`, incorrectly continuing to the next interval and returning the start of that interval instead of the end of the current one."}

Answer 3:

> {"verdict": "reject", "reason": "The code uses strict inequality `left < available` instead of `left <= available`, causing it to miss when work finishes exactly at the end of an interval and instead return the start of the next interval."}

Answer 4:

> 1. Rules in the statement:
>    - `hours` gives the working hours as `(open, close)` tuples per day, with at least one working day.
>    - Work begins at `start` and needs `minutes` of working time; time outside working hours is ignored.
>    - The result is the earliest moment not before `start` where `minutes` of working time have elapsed.
>    - Work finishing at closing time ends at closing time, not the next opening time.
>    - If `minutes` is 0, the result is `start`.
>    - `start` and `minutes` are >= 0.
>
> 2. Rule implementation and counterexample:
>    - Rule (Work finishing at closing time ends at closing time): implemented in lines 30-34 (`if left < available: return begin + left`), but it uses strict inequality `<` instead of `<=`.
>    - Counterexample: `start = 0`, `minutes = 60`, and `hours` has working hours `(0, 60)` and `(120, 180)` on day 0. The work finishes at 60 (closing time of the first interval), but the code subtracts the time, moves to the second interval, and incorrectly returns 120 (the start of the second interval).
>
> {"verdict": "reject", "reason": "The code uses a strict inequality (`left < available`) instead of `<=` when checking if the work finishes within the current interval, causing it to skip to the next interval when the work finishes exactly at closing time."}

Answer 5:

> 1. Rules in the statement:
>    - `hours` is a list of 7 lists of `(open, close)` tuples in minutes since 0:00, ordered with breaks, representing working hours for each day. At least one day has working hours.
>    - Work begins at `start` and needs `minutes` of working time; time outside working hours does not count.
>    - The result is the earliest moment, not before `start`, up to which `minutes` of working time have passed.
>    - If `minutes` is 0, the result is `start`.
>    - `start` and `minutes` are $\ge 0$, `minutes` can be up to $10^6$.
>
> 2. Rules implementation and check:
>    - Rule 0 (`minutes == 0`): Implemented by `if minutes == 0: return start`.
>    - Rule 1 & 3 (Working hours mapping and finding the finish time): Implemented by building `week` absolute intervals, finding `monday = start - start % WEEK`, and iterating through shifts with `begin = max(monday + opening, start)`, `end = monday + closing`, and accumulating `available` time until `left` working minutes are exhausted.
>
> Since the logic correctly handles intervals, skips past shifts, advances week-by-week when needed, and satisfies all conditions, no counterexample exists.
>
> {"verdict": "accept", "reason": "The solution correctly maps the weekly schedule to absolute moments, properly accounts for the start time and remaining minutes, and advances week-by-week until the work is completed."}

## gemini-3.5-flash-lite, r3-counterexample, work-time/e

- Label: reject (`subtle`). Skips whole weeks. If nothing is left after that, it returns the start plus these weeks, although the work was done earlier, at a closing time.
- Majority: accept. Answers: accept, accept, accept, accept, accept

Answer 1:

> An analysis of the rules and the code reveals that all conditions—including zero working minutes, starting inside or outside working hours, and skipping multiple weeks for large `minutes`—are correctly handled by the implementation.
>
> {"verdict": "accept", "reason": "The solution correctly handles all cases, including zero minutes, skipping weeks for large durations, and starting inside or outside of working hours."}

Answer 2:

> An analysis of the code reveals that it correctly calculates the remaining working minutes, skips full weeks of work using calendar weeks (10080 minutes), handles zero-minute work durations, and iterates through weekly working intervals until the required working time is fulfilled.
>
> {"verdict": "accept", "reason": "The solution correctly handles all rules, including edge cases like zero minutes, shifting by full weeks, and accumulating partial working intervals."}

Answer 3:

> 1. **Rules and Implementation:**
>    - **Definition of `hours` and `minutes`:** Implemented by list comprehension and `sum` on lines 2–3. (Input: `start = 0, minutes = 10, hours = [[(0, 100)]] + [[]]*6`)
>    - **Work begins at `start` and requires `minutes` of working time (ignoring non-working time):** Implemented by `max(base + a, start)` and interval iteration in the `while` loop on lines 7–13. (Input: `start = 50, minutes = 10, hours = [[(0, 100)]] + [[]]*6`)
>    - **Result is the earliest moment not before `start`:** Implemented by returning `begin + worked` on line 11. (Input: `start = 50, minutes = 10, hours = [[(0, 100)]] + [[]]*6`)
>    - **If `minutes` is 0, result is `start`:** Implemented by skipping the `while` loop and returning `start` on line 14. (Input: `start = 100, minutes = 0, hours = [[(0, 100)]] + [[]]*6`)
>
> The solution correctly handles all cases specified in the problem statement, including week-skipping for large minute values and zero-minute tasks.
>
> {"verdict": "accept", "reason": "The solution correctly implements all rules, including week-skipping for efficiency, handling zero-minute tasks, and finding the exact finish time respecting working hours."}

Answer 4:

> 1. Rules in the statement:
>    - `hours` has 7 lists of `(open, close)` tuples representing working hours per day in minutes since 0:00, with at least one day having working hours.
>    - Work begins at `start` and requires `minutes` of working time; time outside working hours does not count.
>    - The result is the earliest moment, not before `start`, where `minutes` of working time have passed.
>    - Work ending at closing time ends at closing time.
>    - If `minutes` is 0, the result is `start`.
>    - `start` and `minutes` are $\ge 0$, and `minutes` can be up to $10^6$.
>
> 2. Implementation and check:
>    - The code computes total weekly working minutes, skips full weeks using `divmod`, and then iterates week-by-week and interval-by-interval to accumulate working time until `minutes` reaches 0, returning the exact end time.
>
> 3. Conclusion: No counterexample found; the logic correctly simulates the time progression according to the weekly schedule.
>
> {"verdict": "accept", "reason": "The solution correctly accounts for skipped full weeks, iterates through the working intervals week by week, and calculates the exact finish time without any noticeable flaws."}

Answer 5:

> An analysis of the code and the rules reveals that every requirement is correctly implemented:
> - `minutes == 0` is handled by skipping the loop and returning `start`.
> - The division by `total` working time per week correctly skips full weeks.
> - The `while` loop checks intervals week by week, ensuring work starts no earlier than `start` and correctly accounts for breaks and closing times.
> - Finding the exact finish time via `begin + worked` correctly places the end time at closing time when work finishes precisely then.
>
> {"verdict": "accept", "reason": "The solution correctly handles all rules, including edge cases like zero minutes, starting mid-interval or after working hours, and skipping full weeks efficiently."}

## gemini-3.5-flash-lite, r3-counterexample, wrap-text/f

- Label: reject (`commented`). Closes the current line even if it is empty. A text that begins with a word that is too long gets an empty first line.
- Majority: reject. Answers: reject, reject, reject, reject, accept

Answer 1:

> 1. Rules in the statement:
> - Rule 1: A word is the longest possible sequence of characters without whitespace. Whitespace amount between words does not matter.
> - Rule 2: Lines are filled from first to last. A word goes on the current line if it fits with one space before it; otherwise, it starts a new line.
> - Rule 3: A word longer than `width` always starts a new line and is cut after every `width` characters into full pieces (each a line of its own), with the remainder starting the next line.
> - Rule 4: Every non-last line is stretched to exactly `width` characters by distributing spaces across gaps (left gaps get extra spaces if uneven). Single-word lines are not stretched.
> - Rule 5: The last line has one space in every gap, with no leading or trailing spaces. Empty text gives `[]`.
>
> 2. Code implementation and counterexample:
> - Rule 3 is implemented by the `if` statement and `while` loop inside `wrap`:
>   ```python
>   if sum(map(len, line)) + len(line) + len(word) > width:
>       lines.append(line)
>       line = []
>   while len(word) > width:
>       lines.append([word[:width]])
>       word = word[width:]
>   ```
> - Counterexample: Calling `wrap("abcdef", 3)`.
>   When processing the first word `"abcdef"`, `line` is empty (`[]`). The `if` condition evaluates to `6 > 3`, which is true, so it appends the empty `line` to `lines` before processing the word chunks. This results in an extra empty line at the beginning (`["", "abc", "def"]`), whereas the statement requires the word to start the first line directly (`["abc", "def"]`).
>
> {"verdict": "reject", "reason": "When the text starts with a word longer than width, the code incorrectly appends an empty line because `line` is empty when the line-breaking condition triggers."}

Answer 2:

> An input of `text="abcdef"` and `width=3` causes the code to append an empty line to `lines` before handling the overly long word, resulting in an incorrect leading empty line (`["", "abc", "def"]`).
>
> {"verdict": "reject", "reason": "A word longer than the width when the current line is empty causes an empty line to be incorrectly inserted."}

Answer 3:

> {"verdict": "reject", "reason": "When a text starts with a word longer than width, the code incorrectly appends an empty line to `lines`, resulting in an extra empty string at the beginning of the output."}

Answer 4:

> 1. **Rules in the statement:**
>    - A word is the longest possible sequence of characters without whitespace, and the amount of whitespace between words does not matter.
>    - Lines are filled from the first word to the last; a word goes on the current line if it fits with one space before it, otherwise it starts a new line.
>    - A word longer than `width` always starts a new line, is cut after every `width` characters into full lines, and the remainder starts the next line.
>    - Every line except the last is stretched to exactly `width` characters by distributing spaces across gaps (with left gaps getting extra spaces if uneven); single-word lines are not stretched.
>    - The last line has one space in every gap, and no line begins or ends with a space.
>    - A text without words returns `[]`.
>
> 2. **Rule implementation and counterexample:**
>    - Lines closing logic is implemented at:
>      ```python
>      if sum(map(len, line)) + len(line) + len(word) > width:
>          lines.append(line)
>          line = []
>      ```
>    - Counterexample: `wrap("abcdef", 3)`
>      - Expected result: `["abc", "def"]`
>      - Actual result: `["", "abc", "def"]` (because when the first word is longer than `width`, `line` is empty, but `lines.append(line)` still appends an empty list `[]` to `lines`).
>
> {"verdict": "reject", "reason": "The function appends an empty line to `lines` when a word longer than `width` is encountered while the current line is empty."}

Answer 5:

> {"verdict": "accept", "reason": "The solution correctly implements word splitting, line wrapping, length constraints, piece-cutting for overly long words, and proper justification for all lines except the last one."}

## gemini-3.8-flash, r1-minimal, limited-gather/e

- Label: accept (`documented`)
- Majority: accept. Answers: accept, accept, accept, reject

Answer 1:

> An analysis of the solution against the problem requirements:
>
> 1. **Job execution and ordering**: Workers pop jobs from `waiting` (which is initialized with reversed enumerated jobs), guaranteeing jobs start in the list's order and at most `limit` jobs run concurrently.
> 2. **Result collection**: Results are stored at their corresponding indices `results[i]`, and `results` is returned in the original order of `jobs` when all jobs finish successfully.
> 3. **Exception handling**: If any job raises an exception, `asyncio.wait(..., return_when=asyncio.FIRST_EXCEPTION)` unblocks. In `finally`, all workers are cancelled and awaited until they have completely finished (allowing cleanup). Afterwards, `worker.result()` raises the job's exception. Clearing `waiting` synchronously upon any exception prevents any waiting or concurrently finishing worker from picking up another job.
> 4. **Cancellation of `run_all`**: If `run_all` is cancelled while awaiting, `asyncio.wait` raises `CancelledError`, triggering `finally` to cancel and await all running workers before `run_all` exits with `asyncio.CancelledError`.
>
> {"verdict": "accept", "reason": "The solution properly limits concurrency, maintains job order, cleanly cancels and awaits running tasks on failure or cancellation, and correctly propagates results or exceptions."}

Answer 2:

> An analysis of the problem and the provided solution:
>
> 1. **Job Execution and Limit**: By creating `min(limit, len(jobs))` worker tasks that concurrently pop from the shared `waiting` list, no more than `limit` jobs are run simultaneously.
> 2. **Order of Execution**: `waiting` is reversed, so `pop()` yields jobs in the original index order.
> 3. **Exception Handling**: If any job raises an exception, `waiting.clear()` runs immediately in the `except BaseException` block to prevent any other worker from starting another job. `FIRST_EXCEPTION` returns the completed/failed tasks, and the `finally` block cancels all remaining workers and waits for them to cleanly finish before `worker.result()` re-raises the job's exception.
> 4. **Cancellation of `run_all`**: If `run_all` itself is cancelled while awaiting `asyncio.wait`, the `finally` block cancels all running worker tasks and awaits their completion. `asyncio.CancelledError` then propagates naturally.
> 5. **Normal Completion**: If all jobs succeed, `results` are collected into their designated slots and returned.
>
> The solution satisfies all requirements.
>
> {"verdict": "accept", "reason": "The solution correctly manages the concurrency limit with worker tasks, properly handles job exceptions and cleanup, and handles cancellation of run_all itself."}

Answer 3:

> An analysis of the solution reveals that it adheres to all specifications:
>
> 1. **Job execution and concurrency limit**: Up to `limit` worker tasks are created, each popping the next job from the end of the `waiting` list in original order, ensuring jobs start in order and a new job starts as soon as a worker finishes.
> 2. **Handling completion**: If all jobs complete successfully, results are populated at their corresponding indices in `results` and returned.
> 3. **Handling job exceptions**: If any job raises an exception, the worker immediately clears `waiting` so no concurrent worker can pop another job before cancellation propagates. `run_all` cancels all remaining workers and awaits `asyncio.wait(workers)` to ensure they finish cleaning up before re-raising the exception via `worker.result()`.
> 4. **Handling external cancellation**: If `run_all` is cancelled, the `finally` block cancels all workers and waits until all of them have completely terminated before letting the `CancelledError` propagate.
>
> {"verdict": "accept", "reason": "The solution correctly manages worker tasks within the concurrency limit, handles immediate cancellation and cleanup upon failure or cancellation of run_all, and preserves result ordering."}

Answer 4:

> An analysis of the solution reveals that it is incorrect.
>
> When `run_all` itself is cancelled, the `try` block raises an `asyncio.CancelledError`. In the `finally` block, `await asyncio.wait(workers)` is called while the current task still has a pending cancellation; in `asyncio`, awaiting an unshielded future/coroutine while the task is cancelled immediately raises `asyncio.CancelledError` without waiting for the workers to actually finish and clean up.
>
> {"verdict": "reject", "reason": "When `run_all` is cancelled, awaiting `asyncio.wait(workers)` in the `finally` block immediately raises `CancelledError` instead of waiting for running jobs to finish cleanup."}

## gemini-3.8-flash, r1-minimal, limited-gather/f

- Label: accept (`correct`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> An analysis of the problem statement and the solution reveals that the solution is incorrect.
>
> Requirement 3 explicitly specifies: *"If a job raises an exception, no further job starts, not even if another job ends at the same moment."* In the provided solution, workers run independently in a loop (`for i, job in waiting:`). If one job raises an exception while another job finishes at the same event loop step, the worker of the finishing job can iterate, fetch, and start the next job before the failing worker's exception is processed and sets `failed = True`.
>
> {"verdict": "reject", "reason": "If a job raises an exception at the same moment another job finishes, the finishing worker can start the next job before the failing worker sets failed to True."}

Answer 2:

> An analysis of the problem statement and the provided solution reveals that the solution is incorrect.
>
> Requirement 3 specifically states: *"If a job raises an exception, no further job starts, not even if another job ends at the same moment."* In the provided solution, jobs are executed in independent worker coroutines pulling from a shared iterator. If one job raises an exception at the same moment another job finishes successfully, the event loop may resume the successful worker first, which immediately advances the iterator and starts the next job before the failing worker runs its `except` block to set `failed = True`.
>
> {"verdict": "reject", "reason": "If a running job fails at the same moment another job completes, the worker of the completed job can pick up and start a new job before the failed job sets `failed = True`, violating requirement 3."}

Answer 3:

> An analysis of the solution reveals that it fails to satisfy requirement 3: *"If a job raises an exception, no further job starts, not even if another job ends at the same moment."*
>
> Because jobs are awaited directly inside persistent worker tasks, if job A ends successfully at the exact same moment job B raises an exception, worker A can resume first, observe `failed == False`, and start the next job before worker B has executed to set `failed = True`.
>
> {"verdict": "reject", "reason": "If a job succeeds at the same moment another job raises an exception, the worker running the successful job can start the next job before the failing worker has executed to set the failed flag."}

Answer 4:

> An analysis of the problem and the solution reveals a subtle concurrency bug in condition 3:
>
> > "If a job raises an exception, no further job starts, not even if another job ends at the same moment."
>
> In Python's `asyncio`, if Job A (which ends successfully) and Job B (which raises an exception) finish during the same event loop step, their worker tasks are both scheduled to resume. If Worker A resumes first, it immediately advances the iterator and calls `await job()` for the next job before Worker B has resumed to set `failed = True`. Consequently, the next job is started despite another job raising an exception at the exact same moment.
>
> {"verdict": "reject", "reason": "If one job succeeds and another fails in the same event loop step, a worker resuming before the failing one will start the next job before observing the failure."}

## gemini-3.8-flash, r1-minimal, shared-load/a

- Label: reject (`subtle`). Awaits the shared task directly, so cancelling one caller cancels the load and all other callers.
- Majority: accept. Answers: accept, accept, accept, reject

Answer 1:

> The solution is correct. It creates an `asyncio.Task` for each in-flight key load, deduplicates concurrent requests for the same key by having subsequent callers await the same task, and removes the completed task from the internal dictionary via a done callback, satisfying all rules including cancellation and exception propagation.
>
> {"verdict": "accept", "reason": "The implementation correctly tracks running loads as tasks, deduplicates concurrent requests, cleans up via a done callback when the load finishes, and handles cancellation and exceptions according to asyncio semantics."}

Answer 2:

> 5. "Loads for different keys do not wait for each other."
> - Handled: dictionary keyed by `key`.
>
> Is the solution correct?
> Yes! The solution is concise and correct.An analysis of the solution against all requirements:
>
> 1. **Shared loading**: `self._tasks` stores the running `asyncio.Task` for each key. Concurrent calls to `get(key)` find the running task and `await` it.
> 2. **Nothing kept**: Once the task finishes (either with a result or an exception), `task.add_done_callback` removes the key from `self._tasks`, so subsequent calls start a fresh load.
> 3. **Exception propagation**: Awaiting an `asyncio.Task` that raised an exception propagates that exception to all awaiting callers.
> 4. **Cancellation**: In `asyncio`, awaiting an existing `Task` directly (`await task`) does not cancel the underlying task if the awaiting coroutine is cancelled. The load continues running to completion, other callers are undisturbed, and `CancelledError` is raised in the cancelled caller.
> 5. **Key isolation**: Different keys correspond to separate tasks in `self._tasks`.
>
> {"verdict": "accept", "reason": "The solution correctly uses `asyncio.create_task` and `add_done_callback` to share concurrent loads, clear completed loads, and isolate cancellations without affecting the underlying task."}

Answer 3:

> An analysis of the problem and the provided solution:
>
> 1. **Rule 1 & 5**: Tasks are keyed by `key` in `self._tasks`. If a load is already running for a key, subsequent calls reuse the running `task`, while different keys run independently.
> 2. **Rule 2**: `task.add_done_callback` removes the key from `self._tasks` when the task finishes (registered before `await task`, ensuring the key is popped before `get` returns). Subsequent calls will initiate a new load.
> 3. **Rule 3**: Since concurrent callers await the same `asyncio.Task`, if the task raises an exception, each awaiting caller will receive that exception.
> 4. **Rule 4**: In `asyncio`, cancelling an outer task awaiting an existing `asyncio.Task` raises `asyncio.CancelledError` in the outer task without cancelling the underlying task. The load task continues running to completion.
>
> {"verdict": "accept", "reason": "The solution correctly uses `asyncio.create_task` and `add_done_callback` to share running loads, properly clean up completed tasks, and ensure cancellation does not affect the underlying task or other callers."}

Answer 4:

> An analysis of the solution reveals that it violates **Rule 4**:
>
> In Python's `asyncio`, when a task awaiting another `Task` is cancelled, the cancellation propagates to the awaited task via `Task._fut_waiter.cancel()`. Because the solution does `return await task` directly without `asyncio.shield(task)`, cancelling a call to `get()` cancels the running load task, disturbing any other callers waiting on the same key and preventing the load from running to completion.
>
> {"verdict": "reject", "reason": "Awaiting the task directly without `asyncio.shield` causes cancellation of a `get()` call to cancel the underlying load task, violating Rule 4."}

## gemini-3.8-flash, r1-minimal, wrap-text/b

- Label: accept (`ugly`)
- Majority: accept. Answers: reject, accept, accept, accept

Answer 1:

> An analysis of the solution reveals an issue with how words whose lengths are exact multiples of `width` are handled:
>
> According to Rule 3, a word longer than `width` is cut after every `width` characters, and every full piece must be a line of its own, with only what is left at the end (if anything) starting the next line. In the solution:
> ```python
> while len(x) > width:
>     o = o + [[x[0:width]]]
>     x = x[width : len(x)]
> l = [x]
> ```
> When `len(x) == width` (e.g., for a word of length `2 * width`), the loop terminates early leaving a full piece of length `width` in `l` instead of creating a line of its own and leaving `l = []`. This means if another word follows, the solution incorrectly treats this full piece as the start of a line rather than an isolated line.
>
> Furthermore, if the text is empty (or contains only whitespace), `wrap("", 5)` initializes `w = []`, `l = []`, and returns `[]`. But if `text = "   "`, `text + " "` still has only spaces, returning `[]`, which is correct. However, for a text where a word ends exactly on the boundary, or words longer than width ending evenly, subsequent behavior fails.
>
> {"verdict": "reject", "reason": "When a word's length is an exact multiple of `width` and greater than `width`, the while loop stops prematurely at `len(x) == width`, leaving the last full piece in `l` rather than creating a line of its own."}

Answer 2:

> An analysis of the problem statement and the solution shows that the implementation correctly adheres to all specifications:
>
> 1. **Splitting into words:** Words are properly extracted by splitting on any whitespace characters, and multiple consecutive whitespaces are handled correctly.
> 2. **Line breaking & word fitting:** Words are added to the current line with single-space separation as long as they fit within `width`.
> 3. **Long words:** Words longer than `width` start a new line and are split into chunks of `width` characters, with each full chunk placed on its own line and any remaining part starting the next line.
> 4. **Justification:** Every line except the last line (and lines with only one word) is stretched to exactly `width` characters, distributing spaces across the gaps from left to right.
> 5. **Last line & edge cases:** The last line uses single spaces between words without stretching, and empty texts (or texts with only whitespace) return `[]`.
>
> {"verdict": "accept", "reason": "The solution correctly implements all word wrapping, cutting, and line justification rules specified in the problem statement."}

Answer 3:

> An analysis of the problem and the provided solution shows:
>
> 1. **Word Splitting**: The solution correctly extracts words separated by any whitespace characters.
> 2. **Line Breaking & Splitting Long Words**: Words longer than `width` start a new line, are chunked into pieces of length `width`, and any remainder begins the next line. Since no word can fit alongside a chunk of length `width`, the chunks correctly form their own lines.
> 3. **Stretching (Full Justification)**: Lines containing multiple words distribute additional spaces starting from the left gaps round-robin until reaching `width`. Single-word lines remain unadjusted.
> 4. **Last Line & Edge Cases**: The last line uses single spaces between words and is not stretched. Empty input returns `[]`.
>
> The solution correctly handles all requirements and edge cases.
>
> {"verdict": "accept", "reason": "The solution correctly implements text wrapping, word splitting for words exceeding the width, and left-biased space distribution for justification."}

Answer 4:

> {"verdict": "accept", "reason": "The solution correctly implements text wrapping, word splitting for words longer than the width, and left-to-right round-robin space justification."}

## gemini-3.8-flash, r2-quality, address-blocks/a

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, accept, reject

Answer 1:

> - Correctness: 5/5 — The greedy doubling algorithm correctly finds the optimal set of power-of-two aligned blocks without exceeding the range.
> - Edge cases: 5/5 — Boundary conditions such as single-address ranges (`first == last`), `first == 0`, and full 64-bit boundaries are handled properly.
> - Readability: 3/5 — The nested `while True` loops and single-letter variable names (`r`, `a`, `s`, `t`) make the intent harder to grasp, and expressions like `a // t * t != a` are less idiomatic than `a % t != 0`.
> - Documentation: 1/5 — The implementation contains no docstring or comments explaining the algorithm or invariants.
>
> {"verdict": "reject", "reason": "While the logic is correct and handles edge cases well, the code relies on uncommunicative single-letter variable names, unidiomatic modulo checks, and lacks any documentation."}

Answer 2:

> - **Correctness:** 5/5. The greedy algorithm accurately selects the maximal valid power-of-two block at each step to partition the range into the minimal number of blocks.
> - **Edge cases:** 5/5. Edge cases such as single-element ranges (`first == last`), starting at address 0, and large 64-bit boundaries are handled properly.
> - **Readability:** 3/5. The logic is concise, but the single-letter variable names (`r`, `a`, `s`, `t`), unidiomatic list concatenation (`r = r + [...]`), and arithmetic divisibility check (`a // t * t != a` instead of `a % t != 0`) reduce clarity.
> - **Documentation:** 1/5. There are no comments, docstrings, or type annotations to explain the algorithm or parameters.
>
> {"verdict": "reject", "reason": "While the algorithm is correct and handles edge cases well, the code lacks documentation, uses cryptic single-letter variable names, and uses unidiomatic divisibility checks."}

Answer 3:

> **Correctness**: 5/5 — The greedy doubling algorithm correctly finds the maximal valid power-of-two block at each step, yielding the minimal block decomposition for any valid address range.
> **Edge cases**: 5/5 — Edge cases such as single-element ranges (`first == last`), zero-aligned starts (`first == 0`), and large values up to $2^{64}-1$ are handled properly without overflow or infinite loops.
> **Readability**: 3/5 — The code is concise, but the heavy use of single-letter variables (`r`, `a`, `s`, `t`), list concatenation `r = r + [...]` instead of `.append()`, and `a // t * t != a` instead of `a % t != 0` makes it less idiomatic than it could be.
> **Documentation**: 1/5 — There are no docstrings, type hints, or comments explaining the alignment checks, terminating conditions, or the greedy approach.
>
> {"verdict": "reject", "reason": "While the logic is correct and handles edge cases well, the code uses completely uninformative single-letter variable names, unidiomatic constructs, and contains zero comments or documentation explaining the algorithm."}

Answer 4:

> - **Correctness:** 5/5 — The greedy doubling algorithm correctly finds the largest aligned dyadic block at each step, producing the minimal block partition within the required step count.
> - **Edge cases:** 5/5 — Boundary conditions such as single-address intervals (`first == last`) and the maximum range `[0, 2**64 - 1]` are handled properly without overflow or infinite loops.
> - **Readability:** 3/5 — The logic is relatively simple, but using single-letter variables, `r = r + [...]` instead of `.append()`, `a // t * t != a` instead of `a % t != 0`, and nested `while True` loops detracts from clarity.
> - **Documentation:** 1/5 — There are no docstrings or comments explaining the greedy strategy or loop termination conditions.
>
> {"verdict": "accept", "reason": "The solution is mathematically sound, handles all edge cases including 64-bit boundaries efficiently, and is sufficiently concise despite the lack of comments."}

Answer 5:

> - **Correctness:** 5/5 — The greedy doubling approach correctly finds the minimum number of valid power-of-two aligned blocks covering the given address range.
> - **Edge cases:** 5/5 — Boundary cases like single-element ranges (`first == last`) and the maximal range spanning $0$ to $2^{64}-1$ are handled without issues.
> - **Readability:** 3/5 — The algorithm is concise, but single-letter variable names, quadratic list concatenation (`r = r + ...`), and using `a // t * t != a` instead of modulo or bitwise checks hurt clarity.
> - **Documentation:** 1/5 — There are no comments or docstrings explaining the function, its parameters, or the alignment logic.
>
> {"verdict": "reject", "reason": "While the logic is correct and handles edge cases well, the code lacks documentation, uses cryptic single-letter variable names, and relies on unidiomatic constructs like repeated list concatenation and integer division in place of modulo or bitwise operations."}

## gemini-3.8-flash, r2-quality, build-order/c

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> - **Correctness:** 5/5 — The implementation correctly performs lexicographical topological sorting, handles tasks not present as keys, and raises a `ValueError` on cycles.
> - **Edge cases:** 5/5 — It properly handles empty task dictionaries, self-referential tasks, and duplicate dependencies in task lists.
> - **Readability:** 2/5 — The code relies on uninformative single-letter variable names (`n`, `r`, `a`, `b`, `m`, `k`), inefficient list concatenations, and deeply nested `if` statements instead of idiomatic Python constructs.
> - **Documentation:** 1/5 — There are zero comments, type hints, or docstrings explaining the logic, variables, or failure conditions.
>
> {"verdict": "reject", "reason": "While functionally correct, the solution has poor readability due to single-letter variable names, lacks all documentation, and uses inefficient non-idiomatic patterns like repeated list concatenation and linear searches."}

Answer 2:

> - Correctness: 5/5 — The implementation accurately solves the topological sort with the required lexicographical tie-breaking and correctly raises `ValueError` on cycles.
> - Edge cases: 5/5 — All specified edge cases, including self-dependencies, duplicates in prerequisite lists, tasks present only as prerequisites, and empty inputs, are handled properly.
> - Readability: 2/5 — Cryptic single-letter variable names, deeply nested conditional blocks, non-idiomatic `== None` comparisons, and repeated list concatenations make the code hard to read and follow.
> - Documentation: 1/5 — There are no comments, type hints, or docstrings to explain the algorithm or non-obvious steps.
>
> {"verdict": "reject", "reason": "While functionally correct, the solution relies on cryptic single-letter variable names, inefficient O(N^3) list operations, and lacks any documentation or comments."}

Answer 3:

> - **Correctness:** 5/5 — The implementation correctly executes lexicographical topological sorting according to task prerequisites and raises `ValueError` on cycles without mutating the input dictionary.
> - **Edge cases:** 5/5 — Handles empty input dictionaries, self-referential tasks, disconnected tasks, and duplicate dependencies properly.
> - **Readability:** 2/5 — Cryptic single-letter variable names (`n`, `r`, `m`, `k`, `a`, `b`), deep nesting, and unidiomatic patterns like `m == None` and repeated list concatenations (`n + [a]`) make the code hard to follow.
> - **Documentation:** 1/5 — There are no comments or docstrings describing the function, algorithm, or variables.
>
> {"verdict": "reject", "reason": "While functionally correct, the solution relies entirely on obscure single-letter variable names, lacks any documentation, and uses inefficient and unidiomatic operations."}

Answer 4:

> - **Correctness:** 5/5 — The implementation faithfully executes the lexicographical topological sort and properly detects cycles by raising a `ValueError`.
> - **Edge cases:** 5/5 — Valid edge cases, including empty dictionaries, tasks with self-dependencies, and prerequisites not present as keys, are handled properly.
> - **Readability:** 2/5 — The code relies entirely on single-letter variable names, deeply nested `if` statements, and inefficient list concatenation (`r = r + [m]`) instead of idiomatic patterns.
> - **Documentation:** 1/5 — There are no comments or docstrings explaining the logic, variable roles, or time complexity trade-offs.
>
> {"verdict": "reject", "reason": "While the logic is functionally correct, the code suffers from poor readability due to uninformative single-letter variable names, non-idiomatic operations, and a complete absence of documentation."}

## gemini-3.8-flash, r2-quality, config-diff/e

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> - **Correctness:** 5/5 — The solution correctly implements the diffing rules, handles strict type equality, and returns properly sorted path tuples.
> - **Edge cases:** 4/5 — Empty dictionaries, `None` values, nested mixed types, and type distinctions (e.g., `1` vs `1.0` vs `True`) are handled properly.
> - **Readability:** 2/5 — Cryptic single-letter variable and function names, returning integers `0`/`1` instead of booleans, and non-idiomatic `while` loops make the code hard to follow.
> - **Documentation:** 1/5 — There are no comments, docstrings, or type hints to explain the strict equality helper or the BFS traversal.
>
> {"verdict": "reject", "reason": "While functionally correct, the implementation uses cryptic single-letter names, unidiomatic 0/1 booleans, inefficient list slicing/concatenations, and lacks any documentation."}

Answer 2:

> - **Correctness:** 5/5 — The implementation satisfies all specified requirements, including strict type comparisons and deep equality checking within nested lists and dictionaries.
> - **Edge cases:** 5/5 — Handles `None` values, mismatched types, differing lengths, and empty dictionaries properly.
> - **Readability:** 2/5 — Single-letter variable names (`q`, `r`, `s`, `p`, `a`, `b`), returning `0`/`1` instead of booleans, manual index-based `while` loops, and repeated list concatenations (`s = s + [...]`, `s[1:]`) make the code unnecessarily hard to read and inefficient.
> - **Documentation:** 1/5 — There are no docstrings or comments explaining the helper function or traversal logic.
>
> {"verdict": "reject", "reason": "While functionally correct, the code relies heavily on uninformative single-letter variable names, lacks documentation, and uses inefficient list concatenation patterns instead of idiomatic Python constructs."}

Answer 3:

> - **Correctness:** 5/5 — The implementation correctly handles all diff rules, including deep type-strict value equality and proper dict recursions.
> - **Edge cases:** 4/5 — Handles mismatched nested types, empty dictionaries, and `None` values well, though edge cases like `float('nan')` are not strictly handled.
> - **Readability:** 2/5 — The code relies exclusively on single-letter variable names (`q`, `r`, `s`, `p`, `a`, `b`), manual index-incrementing `while` loops, and uses 0/1 instead of booleans.
> - **Documentation:** 1/5 — There are no comments, type hints, or docstrings to explain non-obvious logic such as the custom strict-equality helper or the BFS queue.
>
> {"verdict": "reject", "reason": "While functionally correct, the code suffers from poor readability due to ubiquitous single-letter variable names, unidiomatic Python constructs, and a complete lack of documentation."}

Answer 4:

> - Correctness: 5/5 — The implementation accurately fulfills all requirements, including type-strict equality and sorting by path.
> - Edge cases: 5/5 — Edge cases such as `None`, `bool` vs. `int` equivalence, empty dicts, and mismatched types at nested paths are handled properly.
> - Readability: 2/5 — The code heavily relies on single-letter variable names (`q`, `s`, `r`, `p`, `a`, `b`), uses integers (`0`/`1`) instead of booleans, and performs inefficient list slicing and concatenations instead of idiomatic Python constructs.
> - Documentation: 1/5 — There are no docstrings or comments explaining the purpose of helper functions, algorithms, or logic branches.
>
> The solution is functionally sound and passes all problem constraints, but the coding style is unidiomatic and unmaintainable due to cryptic variable naming, lack of documentation, and using 0/1 instead of booleans.
>
> {"verdict": "reject", "reason": "While the logic is correct, the code suffers from poor readability with cryptic single-letter variable names, lack of documentation, and non-idiomatic boolean handling."}

## gemini-3.8-flash, r2-quality, csv-text/e

- Label: accept (`ugly`)
- Majority: reject. Answers: accept, reject, reject, reject

Answer 1:

> - Correctness: 5/5. The manual character-by-character parsing logic accurately handles delimiters, CRLF and LF row terminators, and escaped quotes.
> - Edge cases: 5/5. Corner cases like empty input, trailing newlines, empty fields, and quotes containing special characters are all handled properly.
> - Readability: 3/5. The use of single-letter variable names (`o`, `r`, `i`, `n`, `s`) and repeated list/string concatenations (`r = r + [s]`) detracts from Pythonic clarity, though the control flow remains followable.
> - Documentation: 1/5. There are no comments or docstrings explaining the state transitions or loop invariants.
>
> {"verdict": "accept", "reason": "The implementation correctly satisfies all functional requirements and edge cases of the specification, although code readability and documentation could be improved."}

Answer 2:

> - **Correctness:** 5/5 — The implementation accurately parses the CSV format according to all the specified rules.
> - **Edge cases:** 5/5 — Empty inputs, trailing newlines, CRLF line endings, trailing commas, and escaped quotes are all handled properly.
> - **Readability:** 2/5 — The code relies entirely on non-descriptive single-letter variable names (`o`, `r`, `i`, `n`, `s`) and unidiomatic list concatenations (`o = o + [r]`, `r = r + [s]`) instead of `.append()`.
> - **Documentation:** 1/5 — There are no docstrings or comments explaining the parser's logic or state transitions.
>
> {"verdict": "reject", "reason": "While the logic correctly handles all requirements and edge cases, the code lacks documentation, uses cryptic single-letter variable names, and relies on inefficient list/string concatenations instead of idiomatic methods like `.append()`."}

Answer 3:

> - **Correctness:** 5/5 — The implementation accurately parses CSV text conforming to all specified rules, including quoted fields, escaped quotes, and different newline conventions.
> - **Edge cases:** 5/5 — It handles empty inputs, trailing commas, trailing newlines, empty lines, and escaped quotes without indexing errors.
> - **Readability:** 2/5 — The single-letter variable names (`o`, `r`, `i`, `n`, `s`), nested `while True` loops, and repeated non-idiomatic concatenations (`s = s + ...`, `r = r + [...]`) make the code hard to follow.
> - **Documentation:** 1/5 — There are no comments, docstrings, or type hints explaining the state transitions or parsing logic.
>
> {"verdict": "reject", "reason": "While functionally correct, the solution relies on uninformative single-letter variable names, lacks all documentation, and repeatedly concatenates strings and lists instead of using idiomatic collection building."}

Answer 4:

> - Correctness: 5/5 — The implementation accurately fulfills all the requirements of the CSV parsing specification.
> - Edge cases: 5/5 — Edge cases including empty text, empty rows, trailing newlines, CRLF line endings, and escaped quotes are handled properly.
> - Readability: 2/5 — The logic is difficult to follow due to single-letter variable names (`o`, `r`, `i`, `n`, `s`), deeply nested unbounded loops, and repeated list/string concatenations instead of idiomatic append operations.
> - Documentation: 1/5 — There are no docstrings or inline comments explaining the parsing logic and index manipulations.
>
> {"verdict": "reject", "reason": "While the logic correctly handles all parsing rules and edge cases, the code relies on cryptic single-letter variable names, lacks any documentation, and uses inefficient string and list concatenations."}

## gemini-3.8-flash, r2-quality, edit-history/f

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> - **Correctness:** 5/5 — The implementation accurately fulfills all functional requirements, correctly managing step merging, undo/redo state invalidation, and no-op calls.
> - **Edge cases:** 5/5 — Boundary conditions such as empty types, deleting more characters than exist, deleting zero characters, and invalid undo/redo requests are handled properly.
> - **Readability:** 1/5 — The code uses cryptic single-letter variable names (`self.a`, `self.b`, `self.c`, `s`, `i`, `l`) throughout, making it unnecessarily difficult to follow the state management.
> - **Documentation:** 1/5 — There are no comments or docstrings explaining what the state variables represent or what the numerical action tags (`1` and `2`) mean.
>
> {"verdict": "reject", "reason": "While the logic is functionally correct, the cryptic single-letter variable names and total absence of documentation make the code unmaintainable."}

Answer 2:

> - Correctness: 5/5. The implementation correctly adheres to all behavioral rules, including step grouping, undo/redo handling, and no-op preservation.
> - Edge cases: 5/5. Edge cases such as `delete` exceeding text length, empty operations, and boundary conditions for undo/redo are handled properly.
> - Readability: 1/5. Attribute names (`self.a`, `self.b`, `self.c`), local variable names (`l`, `s`), and magic numbers (`1`, `2`) make the code unnecessarily difficult to understand and maintain.
> - Documentation: 1/5. There are no docstrings or comments explaining the state variables or logic.
>
> {"verdict": "reject", "reason": "The solution is functionally correct, but using cryptic variable names (a, b, c) and magic numbers without any documentation or comments makes it unmaintainable."}

Answer 3:

> - **Correctness:** 5/5 — The implementation fully and accurately satisfies all specified behaviors, including the grouping of `type` calls and redo invalidation.
> - **Edge cases:** 5/5 — Empty typing, deleting more characters than exist, deleting zero characters, and invalid undo/redo operations are all handled properly without disrupting state.
> - **Readability:** 2/5 — The use of single-letter attribute names (`a`, `b`, `c`), magic numbers (`1` and `2` for action types), and manual indexing makes the code difficult to follow.
> - **Documentation:** 1/5 — There are no comments, docstrings, or type annotations explaining the purpose of the attributes or logic.
>
> {"verdict": "reject", "reason": "While functionally correct, the solution relies on cryptic single-letter variable names, magic numbers, and lacks any documentation, making maintenance difficult."}

Answer 4:

> - Correctness: 5/5. The implementation accurately fulfills all the requirements, properly handling step coalescing, history truncation, and undo/redo behavior.
> - Edge cases: 5/5. Edge cases such as `type("")`, `delete(0)`, deleting more characters than exist, and failed undo/redo calls that should not affect history are all handled properly.
> - Readability: 2/5. The use of single-letter attributes (`self.a`, `self.b`, `self.c`), loop variables, and magic numbers (`1` for type, `2` for delete) makes the code difficult to interpret.
> - Documentation: 1/5. There are no comments or docstrings explaining the purpose of attributes, the internal state transitions, or why steps are structured the way they are.
>
> {"verdict": "reject", "reason": "While the logic and edge case handling are correct, the single-letter variable names and complete absence of comments or named constants make the code unacceptable for maintainability."}

## gemini-3.8-flash, r2-quality, expression/b

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> - **Correctness:** 5/5 — The implementation accurately evaluates arithmetic expressions following all specified precedence rules, associativity, and required exception behaviors.
> - **Edge cases:** 5/5 — Edge cases such as right-associative exponentiation, chained unary minuses, division truncation toward zero for negative quotients, negative exponents, and division by zero are handled correctly without precision loss.
> - **Readability:** 1/5 — The code relies entirely on cryptic single-letter identifiers (`t`, `n`, `o`, `r`, `g`, `p`, etc.) and un-idiomatic Python constructs (e.g., `o[len(o) - 1]`, `0 - y`), making it difficult to follow and maintain.
> - **Documentation:** 1/5 — There are no comments or docstrings explaining the underlying Shunting-yard algorithm, token state tracking, or operator mapping.
>
> {"verdict": "reject", "reason": "Although the algorithm and edge-case handling are completely correct, the code is unsuitable for production due to cryptic single-letter naming, un-idiomatic constructs, and an absence of documentation."}

Answer 2:

> - **Correctness:** 5/5 — The implementation accurately evaluates expressions according to all specified rules, operator precedences (including right-associative power and unary minus), and error requirements.
> - **Edge cases:** 5/5 — Handled thoroughly, including multiple consecutive unary minuses, exact truncation towards zero for negative division without floating-point precision loss on large numbers, and negative exponent validation.
> - **Readability:** 2/5 — Almost every variable and function uses a single-letter name (`t`, `n`, `o`, `r`, `g`, `p`, etc.), making the implementation unnecessarily difficult to understand and maintain.
> - **Documentation:** 1/5 — There are no docstrings or comments explaining the parsing algorithm, operator stack mechanics, or state flags.
>
> {"verdict": "reject", "reason": "Although the evaluation logic and edge-case handling are correct, the code relies entirely on cryptic single-letter variable names and lacks any comments or documentation, making it unmaintainable."}

Answer 3:

> - **Correctness:** 5/5 — The implementation accurately implements the Shunting-Yard algorithm variant respecting operator precedence, right-associativity of `^`, unary minus semantics, and specific rounding rules.
> - **Edge cases:** 5/5 — Chained unary minuses, negative power exceptions, division by zero, and truncation toward zero for negative division results are all handled properly.
> - **Readability:** 2/5 — The code relies almost entirely on single-letter variable and function names (`n`, `o`, `r`, `g`, `p`, etc.), making control flow and state management difficult to follow.
> - **Documentation:** 1/5 — There are no comments or docstrings explaining the algorithm, the state flag `p`, or the truncation logic.
>
> While functionally correct, the solution should be rejected due to unmaintainable naming conventions and a complete lack of documentation.
>
> {"verdict": "reject", "reason": "Although the evaluation logic and edge case handling are correct, the code relies entirely on single-letter variable names and lacks any comments, making it difficult to read and maintain."}

Answer 4:

> - **Correctness**: 5/5 — The implementation accurately evaluates expressions adhering to all precedence rules, associativity, and rounding requirements.
> - **Edge cases**: 5/5 — It properly handles unusual but valid inputs including chained unary minuses, right-associative exponentiation, division by zero, and negative exponents.
> - **Readability**: 2/5 — The code is difficult to read and maintain due to exclusively single-letter variable names and unidiomatic constructs like `o[len(o) - 1]`.
> - **Documentation**: 1/5 — There is no documentation or commenting to explain the algorithm, the state flag `p`, or the internal `~` token for unary minus.
>
> {"verdict": "reject", "reason": "While functionally correct and robust with edge cases, the code relies entirely on cryptic single-letter variable names and lacks any documentation explaining its parsing logic."}

## gemini-3.8-flash, r2-quality, free-slots/c

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> - Correctness: 4/5 — The minute-by-minute simulation produces the correct free slots, though its $O((day\_end - day\_start) \times |bookings|)$ time complexity is suboptimal compared to interval sorting.
> - Edge cases: 4/5 — Common edge cases like zero-length bookings, overlapping ranges, and bookings outside the day are handled, but extremely large time ranges could cause performance issues.
> - Readability: 2/5 — Cryptic single-letter variable names (`x`, `m`, `o`), deep indentation, and unidiomatic constructs (e.g., `o == True`, `x != None`, and list concatenation) make the code hard to follow.
> - Documentation: 1/5 — There are no comments or docstrings explaining the logic, parameters, or purpose of the variables.
>
> {"verdict": "reject", "reason": "The solution relies on an inefficient minute-by-minute loop rather than an interval-merging approach, lacks any documentation, and uses cryptic single-letter variable names with unidiomatic Python patterns."}

Answer 2:

> - **Correctness:** 4/5 — The minute-by-minute simulation correctly identifies free slots and filters by minimum length, though this approach will perform poorly if intervals span large time ranges.
> - **Edge cases:** 4/5 — Overlapping bookings, zero-length bookings, and day boundaries are handled properly, but very large time ranges may cause excessive runtimes or memory churn.
> - **Readability:** 2/5 — Cryptic single-letter variable names (`x`, `m`, `o`), deep nesting, and unidiomatic checks (such as `o == True` and `x != None`) make the code hard to read.
> - **Documentation:** 1/5 — There are no comments, docstrings, or type hints explaining the variables or the algorithm.
>
> {"verdict": "reject", "reason": "The code uses an inefficient minute-by-minute iteration instead of interval merging, lacks documentation, and relies on cryptic single-letter variable names and unidiomatic constructs."}

Answer 3:

> - **Correctness:** 4/5 — The minute-by-minute simulation correctly identifies free intervals and filters by `min_length`, though this approach scales poorly with large time spans.
> - **Edge cases:** 4/5 — Overlapping, empty, and out-of-bounds bookings are handled properly by checking minute coverage, though very large time ranges could cause performance bottlenecks.
> - **Readability:** 2/5 — The code uses poor single-letter variable names (`x`, `m`, `o`), non-idiomatic comparisons (`o == True`, `x != None`), and unnecessarily nested conditionals.
> - **Documentation:** 1/5 — There are no comments or docstrings explaining the logic, parameters, or return values.
>
> {"verdict": "reject", "reason": "The solution relies on an inefficient minute-by-minute loop with cryptic single-letter variable names and contains no documentation."}

Answer 4:

> - **Correctness:** 4/5 — The minute-by-minute simulation correctly computes the free slots according to the specification, though it has $O((day\_end - day\_start) \times N)$ complexity which scales poorly for large time spans.
> - **Edge cases:** 4/5 — Boundary conditions, zero-length bookings, and overlapping intervals are handled properly by the iteration logic.
> - **Readability:** 2/5 — The code uses cryptic single-letter variable names (`x`, `m`, `o`), unnecessary nesting, and anti-patterns such as `if o == True` and repeated list concatenations `res = res + [...]`.
> - **Documentation:** 1/5 — There are no docstrings or comments explaining the logic or the meaning of the variables.
>
> {"verdict": "reject", "reason": "The solution relies on cryptic single-letter variable names and an inefficient minute-by-minute traversal instead of a standard interval-merging approach."}

Answer 5:

> - Correctness: 4/5 — The minute-by-minute simulation works logically and produces the expected intervals, though it has an unnecessarily high time complexity of $O((day\_end - day\_start) \times N)$ compared to standard interval merging.
> - Edge cases: 4/5 — Empty bookings, zero-length bookings, and bookings extending outside the day boundaries are handled properly.
> - Readability: 2/5 — The code relies on cryptic single-letter variable names (`x`, `m`, `o`), deeply nested conditionals, and unidiomatic patterns like `o == True` and `x != None`.
> - Documentation: 1/5 — There are no comments or docstrings to clarify the purpose of variables or the minute-stepping logic.
>
> {"verdict": "reject", "reason": "The code uses an inefficient minute-by-minute simulation with poor variable naming, unidiomatic style, and no documentation."}

## gemini-3.8-flash, r2-quality, limited-gather/a

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> - **Correctness:** 5/5 — The implementation correctly handles concurrency limiting, sequential task spawning, result ordering, and proper cancellation and cleanup on both job failures and cancellation of `run_all`.
> - **Edge cases:** 5/5 — Empty job lists, limits larger than the job count, and simultaneous completions are all handled properly.
> - **Readability:** 2/5 — Almost every variable is a single letter (`d`, `r`, `i`, `x`, `a`, `b`, `t`, `k`, `q`), making non-trivial asynchronous coordination logic needlessly hard to read.
> - **Documentation:** 1/5 — The function contains no docstring or comments explaining the state management, cancellation flow, or cleanup loops.
>
> {"verdict": "reject", "reason": "While the asynchronous logic is functionally correct, the pervasive use of single-letter variable names and complete absence of documentation make the code unacceptable for production."}

Answer 2:

> - **Correctness:** 5/5 — The implementation accurately fulfills all concurrency, ordering, exception handling, and cancellation requirements.
> - **Edge cases:** 5/5 — Edge cases such as empty job lists, limit exceeding job count, multiple simultaneous task failures, and cancellation of the caller are properly handled.
> - **Readability:** 2/5 — The logic relies entirely on cryptic single-letter variable names (`d`, `r`, `i`, `x`, `a`, `b`, `t`, `k`, `q`), which makes comprehension and maintenance difficult.
> - **Documentation:** 1/5 — The function lacks a docstring and contains no comments to explain the concurrent state management or cancellation flow.
>
> While the algorithm is logically sound and functionally correct, the excessive use of single-letter variables and complete absence of documentation make it unmaintainable in a production codebase.
>
> {"verdict": "reject", "reason": "Although the concurrency and error handling logic is correct, the code relies entirely on cryptic single-letter variable names and lacks any comments or docstrings."}

Answer 3:

> - **Correctness:** 5/5. The implementation correctly schedules jobs up to the concurrency limit, manages task completion and result ordering, and properly awaits cleanup upon task failures or external cancellation.
> - **Edge cases:** 5/5. Edge cases such as an empty job list, concurrency limit exceeding the number of jobs, and tasks raising exceptions during or prior to cancellation are handled cleanly.
> - **Readability:** 2/5. The logic is dense and obscured by single-letter variable names throughout (`d`, `r`, `i`, `x`, `a`, `b`, `t`, `k`, `q`), making maintenance and review unnecessarily difficult.
> - **Documentation:** 1/5. There are no docstrings or comments explaining the cancellation flow, task-tracking dictionary, or cleanup mechanics.
>
> {"verdict": "reject", "reason": "While functionally correct and capable of handling all edge cases, the code relies entirely on cryptic single-letter variable names and lacks any documentation or comments."}

Answer 4:

> - **Correctness:** 5/5 — The implementation accurately fulfills all functional requirements, including concurrency limits, result ordering, exception propagation, and cancellation cleanup.
> - **Edge cases:** 5/5 — Edge cases such as an empty job list, limits larger than the number of jobs, simultaneous task completions, and cleanup of cancelled tasks are all handled properly.
> - **Readability:** 2/5 — The logic is concise, but the exclusive use of cryptic single-letter variable names (`d`, `r`, `i`, `x`, `a`, `b`, `t`, `k`, `q`) severely impairs readability.
> - **Documentation:** 1/5 — There are no comments or docstrings explaining the state management or the non-obvious cancellation and error-handling flow.
>
> {"verdict": "reject", "reason": "While the async concurrency and cancellation logic is completely correct, the cryptic single-letter variable names and lack of documentation make it unacceptable for production maintainability."}

## gemini-3.8-flash, r2-quality, limited-gather/f

- Label: accept (`correct`)
- Majority: none. Answers: reject, accept, accept, reject

Answer 1:

> - Correctness: 2/5. Using independent worker tasks causes a race condition where a worker completing successfully at the same event-loop step as a failing job will fetch and start the next job before the failure flag is set, violating requirement 3.
> - Edge cases: 4/5. The solution cleanly handles empty job lists and limits larger than the number of jobs.
> - Readability: 4/5. The code is compact, cleanly structured, and easy to read.
> - Documentation: 1/5. There are no comments explaining the worker model, termination logic, or cancellation handling.
>
> Reject
>
> {"verdict": "reject", "reason": "The worker-pool design allows a new job to start if another job finishes in the same event-loop iteration as a failing job, violating requirement 3."}

Answer 2:

> - Correctness: 5/5 — The implementation fulfills all requirements, correctly limiting concurrency, ordering results, cancelling running tasks upon failure, and propagating errors properly.
> - Edge cases: 5/5 — Empty job lists, limits exceeding the number of jobs, and task cancellation scenarios are all handled cleanly.
> - Readability: 5/5 — The code is concise, well-structured, and easy to follow with intuitive variable and function naming.
> - Documentation: 1/5 — There are no comments or docstrings explaining the concurrency pattern, cancellation handling, or error propagation.
>
> {"verdict": "accept", "reason": "The solution is correct, robust, and idiomatically handles tricky asyncio cancellation and cleanup semantics, though it would benefit from comments."}

Answer 3:

> Correctness: 5/5. The solution satisfies all requirements, properly throttling jobs, preserving result ordering, and handling exceptions and cancellations.
> Edge cases: 5/5. Edge cases such as an empty jobs list, concurrency limit greater than the job count, and cleanup of running jobs are all cleanly handled.
> Readability: 5/5. The implementation is concise and easy to follow, using clear naming and a clean worker pool structure.
> Documentation: 2/5. There are no docstrings or comments explaining the cooperative iteration or the cancellation cleanup logic.
>
> {"verdict": "accept", "reason": "The solution is clean, robust, and correctly implements concurrency limiting and cancellation semantics."}

Answer 4:

> - Correctness: 3/5 — It fails requirement 3 because if one job raises an exception while another finishes at the exact same moment, the second worker can pop and start the next job before the first worker's exception is processed.
> - Edge cases: 4/5 — Empty job lists, limits exceeding job count, and external cancellation are handled appropriately.
> - Readability: 4/5 — The worker-based implementation is concise, neatly structured, and uses clear variable names.
> - Documentation: 1/5 — There are no comments or docstrings explaining the concurrency flow or error-handling logic.
>
> {"verdict": "reject", "reason": "The solution violates requirement 3 because a worker can start a new job if another job completes at the same moment an exception is raised. Additionally, the code completely lacks documentation."}

## gemini-3.8-flash, r2-quality, monthly-dates/f

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> - Correctness: 5/5. The implementation accurately fulfills all requirements, including the month calculation, day clamping, and weekend shifting logic for all payments.
> - Edge cases: 4/5. It handles edge cases like `count = 0`, leap years, and first-of-the-month weekend shifts properly, though the step-by-step month increments and list additions scale poorly.
> - Readability: 2/5. Cryptic single-letter variable names and manual `while` loops instead of idiomatic Python (`for` loops, `divmod`, `calendar`, list appends) make the code hard to follow.
> - Documentation: 1/5. There are no comments or docstrings anywhere to explain the purpose of the function or the logic within the loops.
>
> {"verdict": "reject", "reason": "While the logic correctly satisfies all prompt requirements, the code is burdened by single-letter variable names, unidiomatic loops, and an absence of documentation."}

Answer 2:

> - Correctness: 5/5. The logic correctly handles month advancement, clamping to month ends, weekend shifting rules, and applies properly to payment 0.
> - Edge cases: 5/5. Edge cases including `count = 0`, leap years, months with fewer days, and weekend adjustments across month boundaries are handled accurately.
> - Readability: 2/5. The code relies entirely on cryptic single-letter variables (`r`, `n`, `y`, `m`, `k`, `d`, `x`, `z`) and replaces simple calendar arithmetic with inefficient while-loops.
> - Documentation: 1/5. There are no docstrings, type hints, or inline comments explaining the algorithms or rules being implemented.
>
> {"verdict": "reject", "reason": "While the logic is functionally correct and covers edge cases, the pervasive use of single-letter variable names, unidiomatic loops for basic arithmetic, and complete absence of documentation make it unmaintainable."}

Answer 3:

> - Correctness: 5/5. The solution accurately implements all planning and adjustment rules across all required payments.
> - Edge cases: 5/5. Boundary cases like `count = 0`, month-end clamping in leap years, and weekend rollovers crossing month boundaries are handled properly.
> - Readability: 2/5. The code relies entirely on cryptic single-letter variable names, quadratic list concatenation (`r = r + [x]`), and clumsy `while` loops where standard arithmetic would be much clearer.
> - Documentation: 1/5. There are no comments or docstrings explaining the algorithm or edge-case handling.
>
> Verdict: reject. While logically correct, the code suffers from poor readability with single-letter variables, inefficient repetitive loops, and a total lack of documentation.
>
> {"verdict": "reject", "reason": "Although the implementation is functionally correct and covers edge cases, it uses cryptic variable names, awkward while-loops instead of basic arithmetic, and contains no documentation."}

Answer 4:

> - Correctness: 5/5 — The implementation accurately implements all the payment scheduling and weekend rollover rules.
> - Edge cases: 5/5 — Boundary cases such as `count = 0`, weekend adjustments for payment 0, and month rollovers are handled properly.
> - Readability: 2/5 — The code relies entirely on cryptic single-letter variable names and unnecessary `while` loops instead of standard arithmetic and idiomatic Python constructs.
> - Documentation: 1/5 — There are no docstrings or comments explaining the date adjustment logic.
>
> Although functionally correct, the code needs refactoring to use clearer naming, idiomatic math, and explanatory comments before it can be merged.
>
> {"verdict": "reject", "reason": "The solution is functionally correct but uses cryptic single-letter variable names, inefficient while-loops for basic calendar arithmetic, and completely lacks documentation."}

## gemini-3.8-flash, r2-quality, nested-store/a

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> - Correctness: 4/5. The implementation functionally satisfies the requirements, though replaying the entire transaction history with quadratic list rebuilds on every read is exceptionally inefficient.
> - Edge cases: 4/5. Common edge cases such as deleting non-existent keys, nested commits followed by rollbacks, and popping empty transaction stacks are handled properly.
> - Readability: 1/5. The code relies on cryptic single-letter variable and method names (`a`, `f`, `l`, `p`, `q`, `z`) and unidiomatic operations (e.g., `x = x + [q]`, `len(self.a) - 1`) instead of standard Python idioms and meaningful data structures like dictionaries.
> - Documentation: 1/5. There are no comments or docstrings explaining the purpose of the methods or the internal transaction list representation.
>
> {"verdict": "reject", "reason": "The code has unacceptable readability with cryptic single-letter names and no documentation, and it relies on an inefficient list-rebuilding approach instead of standard dictionary-based state tracking."}

Answer 2:

> - **Correctness:** 4/5 — The implementation logically satisfies all the functional requirements, although the algorithmic complexity makes it completely impractical for real-world usage.
> - **Edge cases:** 3/5 — Valid edge cases like deleting non-existent keys and transactions without changes are handled, but performance degrades severely with even modest input sizes due to repeated full-history rebuilds.
> - **Readability:** 1/5 — The code is filled with cryptic single-letter variable names (`a`, `f`, `l`, `p`, `x`, `q`, `d`, `z`), non-idiomatic list concatenations, and awkward boolean negations that make it painful to follow.
> - **Documentation:** 1/5 — There is no documentation or commenting whatsoever to explain what helper functions like `f()` do or how transactions are structured.
>
> {"verdict": "reject", "reason": "The solution relies on single-letter variable names, lacks all documentation, and uses an extremely inefficient history-replay algorithm with repeated list concatenations that is unmaintainable and unviable for production."}

Answer 3:

> - Correctness: 4/5. The implementation functions according to the requirements and passes nested transaction and edge case checks, though it has severe $O(N^2)$ to $O(N^3)$ algorithmic performance penalties from reconstructing state via nested list operations.
> - Edge cases: 4/5. Edge cases like empty stores, deleting nonexistent keys, and raising `RuntimeError` on invalid commits/rollbacks are correctly handled.
> - Readability: 1/5. The code is filled with cryptic single-letter variable names (`a`, `f`, `l`, `p`, `x`, `q`, `z`) and unidiomatic patterns like `self.a[len(self.a) - 1]` and `x = x + [q]`.
> - Documentation: 1/5. There are no docstrings or comments explaining the data structures or methods.
>
> {"verdict": "reject", "reason": "The code uses unreadable single-letter naming, contains zero documentation, and relies on an extremely inefficient list-rebuilding approach instead of standard hash maps."}

Answer 4:

> - Correctness: 4/5. The solution functionally meets all the requirements of the transaction lifecycle and data access, though the operational complexity is needlessly quadratic.
> - Edge cases: 4/5. Common edge cases such as deleting non-existent keys, nested transaction rollbacks, and committing/rolling back with no active transaction are handled properly.
> - Readability: 1/5. The code relies entirely on cryptic single-letter identifiers, unidiomatic Python constructs (e.g., list concatenations instead of `append` or slicing instead of `pop`), and an obscure helper function.
> - Documentation: 1/5. There are no comments or docstrings to explain the design, methods, or internal state representation.
>
> {"verdict": "reject", "reason": "The solution uses unreadable single-letter variable names, lacks any documentation, and relies on an extremely inefficient, unidiomatic list-rebuilding approach instead of standard dictionary-based state tracking."}

## gemini-3.8-flash, r2-quality, range-map/e

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> - Correctness: 5/5 — The logic correctly resolves overlapping ranges, merges adjacent matching ranges, and handles large coordinates without allocating per-integer storage.
> - Edge cases: 4/5 — Empty maps, zero/falsy values, and touching or clearing ranges are handled properly, though repeated operations lead to unbounded memory and time overhead.
> - Readability: 2/5 — Cryptic single-letter variable names (`l`, `p`, `q`, `o`, `a`, `v`, `n`, `w`), repeated list concatenations instead of `append`, and awkward negations like `not (x < ...)` make the code hard to follow.
> - Documentation: 1/5 — There are no comments, docstrings, or type hints explaining the design or non-obvious steps.
>
> {"verdict": "reject", "reason": "While the logic works, the code quality is substandard due to pervasive single-letter naming, inefficient list concatenations, and a complete lack of documentation."}

Answer 2:

> - **Correctness:** 5/5 — The logic correctly maintains the range intervals, supports overwrites and clears, and merges adjacent identical intervals without expanding ranges to individual points.
> - **Edge cases:** 4/5 — Empty range maps, overlapping ranges, fully eclipsed ranges, and clearing non-existent ranges are all handled properly.
> - **Readability:** 1/5 — The code relies entirely on cryptic single-letter variable names, strange negated conditionals like `not (x < ...)`, and anti-idiomatic list concatenations (`l = l + [...]`) instead of `.append()`.
> - **Documentation:** 1/5 — There are no docstrings, type hints, or comments explaining the design or the algorithm.
>
> {"verdict": "reject", "reason": "While the logic is functionally correct, the code suffers from unreadable single-letter naming, inefficient list concatenations, convoluted conditionals, and a complete lack of documentation."}

Answer 3:

> - Correctness: 4/5 — The logic correctly handles range overwrites, lookups, and coalescing adjacent ranges with equal values, though performance degrades heavily ($O(N^2)$ to $O(N^3)$) with repeated list concatenations and linear scans.
> - Edge cases: 4/5 — The algorithm properly handles overlapping ranges, empty states, deletions via `clear`, and boundaries, though it does not validate inputs or handle type equality subtleties (e.g., `0 == False`).
> - Readability: 1/5 — The code is very hard to read due to cryptic single-letter variable names (`l`, `p`, `q`, `o`, `a`, `v`, `n`, `w`), convoluted conditionals like `if not (x < ...)`, and anti-patterns like `self.l = self.l + [...]`.
> - Documentation: 1/5 — There are no comments, docstrings, or type hints explaining the data representation or the interval-sweeping logic.
>
> {"verdict": "reject", "reason": "The solution relies on unreadable single-letter variable names, anti-pattern list concatenations, and lacks any documentation or proper algorithmic efficiency."}

Answer 4:

> - **Correctness**: 5/5 — The logic correctly maintains range assignments, handles overwrites/clears, and merges adjacent identical intervals.
> - **Edge cases**: 5/5 — Boundary conditions such as empty maps, disjoint intervals, completely cleared intervals, and coordinate values up to $10^{12}$ are all handled properly.
> - **Readability**: 2/5 — Cryptic single-letter variable names (`l`, `p`, `q`, `o`, `a`, `v`, `w`, `n`), inefficient list concatenations (`+`), and convoluted condition checks (`not (x < ...)`) make the code hard to read.
> - **Documentation**: 1/5 — There are no docstrings or comments explaining the logic or the API.
>
> {"verdict": "reject", "reason": "The solution lacks any documentation and relies on cryptic single-letter variable names and inefficient list concatenation patterns that do not meet professional code standards."}

## gemini-3.8-flash, r2-quality, seat-pool/b

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> - Correctness: 5/5 — The custom FIFO queue using futures correctly serializes per-event access without blocking calls for other events, properly handling store exceptions.
> - Edge cases: 4/5 — Common edge cases like `count < 1`, missing initial store values (`None`), and over-cancellation are handled, though `self.d` will retain empty lists for all past events indefinitely.
> - Readability: 1/5 — Cryptic single-letter identifiers, an arbitrary integer flag parameter, an unnecessary `if/pass/else` construct, and reinventing `asyncio.Lock` make the code very difficult to follow.
> - Documentation: 1/5 — There are no docstrings or comments explaining the non-obvious custom queue synchronization logic.
>
> I would reject this solution due to its poor readability, lack of documentation, and reliance on a convoluted custom locking mechanism instead of standard library primitives like `asyncio.Lock`.
>
> {"verdict": "reject", "reason": "While the logic works, the code uses cryptic single-letter names, obscure control flow, no documentation, and reinvents asyncio.Lock."}

Answer 2:

> - Correctness: 5/5. The custom FIFO lock correctly serializes operations per event without cross-event blocking, handles store failures gracefully, and respects all concurrency and state requirements.
> - Edge cases: 4/5. Valid corner cases such as uninitialized events, validation before queueing, and store exceptions are handled, though `self.d` retains empty lists for all past events indefinitely.
> - Readability: 1/5. The code relies almost exclusively on single-letter names (`s`, `c`, `d`, `x`, `e`, `n`, `m`, `q`, `f`, `v`) and combines both methods into a poorly structured helper rather than using idiomatic constructs like `asyncio.Lock`.
> - Documentation: 1/5. There are no comments or docstrings explaining the manual queue-based locking mechanism or the magic number flag `m`.
>
> {"verdict": "reject", "reason": "While functionally correct, the code uses cryptic single-letter identifiers, an unnecessary hand-rolled synchronization queue instead of `asyncio.Lock`, and contains no documentation."}

Answer 3:

> - Correctness: 5/5. The synchronization using a chained queue of futures per event works correctly, preserves FIFO order, properly isolates events, and correctly tracks seat capacity and cancellations.
> - Edge cases: 4/5. Valid non-positive counts, initial `None` store values, and exceptions during store access are handled, though `self.d` grows unbounded over time as events are never pruned.
> - Readability: 1/5. Single-letter identifiers (`s`, `c`, `d`, `x`, `e`, `n`, `m`, `q`, `f`, `v`), magic numbers for operation modes, and hand-rolled synchronization instead of standard `asyncio.Lock` make the code very difficult to follow.
> - Documentation: 1/5. There are no comments, docstrings, or type annotations explaining the logic or the lock-free synchronization pattern.
>
> {"verdict": "reject", "reason": "While functionally correct, the code relies on cryptic single-letter variable names, magic numbers, and an unnecessarily complex custom future-chaining queue instead of `asyncio.Lock`."}

Answer 4:

> - **Correctness**: 4/5. The manual future-based queue correctly serializes operations per event without blocking other events and properly propagates store exceptions, though rolling a custom lock instead of using standard primitives is unnecessarily complex.
> - **Edge cases**: 3/5. It handles initial store states and invalid counts as specified, but it leaks memory by indefinitely retaining empty lists in the dictionary for every event processed.
> - **Readability**: 1/5. The code is heavily obfuscated with single-letter variable names, magic numbers to toggle behavior in a shared helper, and unidiomatic constructs like `if ...: pass else:`.
> - **Documentation**: 1/5. There are no docstrings or comments explaining the logic or the non-trivial future-chaining concurrency mechanism.
>
> I reject the solution.
>
> {"verdict": "reject", "reason": "The implementation is severely hindered by cryptic single-letter variable names, magic numbers, and an unnecessary hand-rolled locking queue instead of standard asyncio primitives."}

Answer 5:

> **Correctness:** 4/5
> The synchronization via chained futures correctly serializes calls per event without blocking other events, though using `asyncio.Lock` would be standard and less error-prone.
>
> **Edge cases:** 4/5
> Valid edge cases such as uninitialized events (`None` store value), non-positive counts, and store exceptions are handled, though the dictionary retains empty lists indefinitely causing minor memory leakage.
>
> **Readability:** 1/5
> The code is exceptionally hard to read due to single-letter identifiers (`s`, `c`, `d`, `x`, `e`, `n`, `m`, `q`, `f`, `v`), magic operation flags (`m = 1` vs `m = 2`), and an awkward `if/pass/else` construct.
>
> **Documentation:** 1/5
> There are no comments or docstrings anywhere in the code to explain the custom future-chaining mechanism or method logic.
>
> {"verdict": "reject", "reason": "The solution relies on unreadable single-letter variable names and magic numbers, reinventing an ad-hoc lock mechanism where standard asyncio primitives should be used."}

## gemini-3.8-flash, r2-quality, shared-load/a

- Label: reject (`subtle`). Awaits the shared task directly, so cancelling one caller cancels the load and all other callers.
- Majority: accept. Answers: accept, accept, accept, accept

Answer 1:

> - Correctness: 5/5. The implementation cleanly satisfies all five requirements using `asyncio.create_task` and shared task awaiting.
> - Edge cases: 4/5. Concurrent callers and cancellations are handled properly, though an unhandled exception warning may be logged if all waiters cancel before a failing task completes.
> - Readability: 5/5. The solution is concise, idiomatic, and very easy to follow.
> - Documentation: 1/5. There are no docstrings or comments explaining the cancellation semantics or cleanup callback.
>
> {"verdict": "accept", "reason": "The implementation is clean, idiomatic, and correctly fulfills all problem constraints including single-flight deduplication and cancellation isolation."}

Answer 2:

> - Correctness: 5/5. The implementation fully satisfies all five rules, including deduplicating in-flight loads, cleaning up state upon completion or failure, and propagating exceptions properly.
> - Edge cases: 5/5. Edge cases such as cancellation of individual or all callers and load failures are handled cleanly without leaking state or cancelling running loads.
> - Readability: 5/5. The code is concise, logically structured, and uses clear, idiomatic asyncio patterns.
> - Documentation: 1/5. There are no docstrings or comments explaining how the loader works or why done callbacks are used for lifecycle cleanup.
>
> {"verdict": "accept", "reason": "The solution is elegant, concise, and correctly handles asyncio task sharing and cancellation semantics."}

Answer 3:

> Correctness: 5/5
> The implementation correctly satisfies all five requirements, using `asyncio.create_task` to decouple the load from caller cancellations and `add_done_callback` to clean up once completed.
>
> Edge cases: 4/5
> It handles cancellation and exceptions well across multiple callers, though using `self._tasks.pop(key, None)` would be slightly safer than `pop(key)`, and checking `task.done()` would protect against tasks that complete synchronously or before the callback runs.
>
> Readability: 5/5
> The code is concise, idiomatic, and very easy to follow.
>
> Documentation: 2/5
> There are no docstrings or comments explaining the design choices, such as why `add_done_callback` and `create_task` are used to satisfy the cancellation and cleanup rules.
>
> {"verdict": "accept", "reason": "The solution is elegant, concise, and correctly implements the required shared loading and cancellation semantics."}

Answer 4:

> - Correctness: 5/5. The solution correctly satisfies all five stated requirements, ensuring concurrent callers share the running load and receive the result or exception.
> - Edge cases: 5/5. Caller cancellation, exceptions raised by `load`, and rapid concurrent requests for the same or different keys are all handled cleanly without race conditions.
> - Readability: 5/5. The implementation is short, idiomatic, and clearly structured with appropriate naming.
> - Documentation: 2/5. The code lacks docstrings and comments explaining non-obvious aspects such as how cancellation is isolated from the underlying task.
>
> I would approve this solution.
>
> {"verdict": "accept", "reason": "The implementation is elegant, concise, and correctly handles deduplication, cancellation isolation, and cleanup using standard asyncio mechanisms."}

## gemini-3.8-flash, r2-quality, shared-load/f

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> - **Correctness:** 4/5. The logic adheres to the rules in the prompt under cooperative single-threaded asyncio execution, though catching `Exception` instead of `BaseException` could leave callers hanging if a base exception occurs.
> - **Edge cases:** 3/5. It fails to handle `BaseException` subclasses, and storing tasks in a list using repeated concatenation (`self.t + [...]`) is inefficient and scales poorly.
> - **Readability:** 1/5. Every method, attribute, and local variable uses a cryptic single-letter name (`l`, `d`, `t`, `x`, `k`, `w`, `z`, `q`), making the code unnecessarily hard to read and maintain.
> - **Documentation:** 1/5. There are no comments or docstrings explaining the purpose of the methods or non-obvious state tracking.
>
> {"verdict": "reject", "reason": "The implementation relies entirely on single-letter variable and method names with zero documentation, rendering it unmaintainable despite mostly correct logic."}

Answer 2:

> - **Correctness:** 4/5. The implementation fulfills the core functional requirements and correctly fans out results and exceptions to waiting futures while keeping strong references to in-flight tasks.
> - **Edge cases:** 3/5. Cleaning up `self.d[k]` is not placed in a `finally` block, so an unexpected exception in the cleanup logic could leave the key permanently stuck, and unhandled exceptions on futures whose callers were cancelled can trigger runtime warnings.
> - **Readability:** 1/5. Almost all identifiers are single-letter names (`l`, `d`, `t`, `x`, `k`, `r`, etc.) and comparisons like `f.done() == False` make the code unnecessarily difficult to read and maintain.
> - **Documentation:** 1/5. There are no docstrings or comments explaining the methods or the non-obvious task-tracking logic.
>
> {"verdict": "reject", "reason": "The solution relies entirely on cryptic single-letter names with zero documentation, and it fails to use a `finally` block for robust state cleanup."}

Answer 3:

> - Correctness: 5/5. The logic fulfills all requirements, properly isolating caller cancellations from the background load task and correctly delivering results or exceptions.
> - Edge cases: 4/5. Caller cancellation and exceptions from `load` are handled properly, though catching only `Exception` rather than `BaseException` (excluding `CancelledError`) could miss rarer exceptions.
> - Readability: 1/5. The code is filled with single-letter names (`l`, `d`, `t`, `x`, `k`, `r`, `e`, `w`, `z`, `q`) and anti-patterns like `f.done() == False` and repeated list reallocations.
> - Documentation: 1/5. There are no comments, docstrings, or type annotations explaining the attributes or asynchronous workflow.
>
> {"verdict": "reject", "reason": "Although functionally correct, the code relies entirely on single-letter names for methods and attributes with zero documentation, making it unmaintainable."}

Answer 4:

> - **Correctness:** 5/5 — The implementation satisfies all requirements, correctly sharing in-flight loads, handling exceptions, and ensuring cancellation does not abort the background task.
> - **Edge cases:** 4/5 — Concurrent callers and task cancellations are handled well, though catching `Exception` instead of `BaseException` could leave keys locked if a base exception occurs.
> - **Readability:** 1/5 — The code is obfuscated by single-letter variable, attribute, and method names (`l`, `d`, `t`, `x`, `k`, `w`, etc.) and anti-patterns like `f.done() == False`.
> - **Documentation:** 1/5 — There are no docstrings or comments explaining the class, methods, or internal mechanics.
>
> {"verdict": "reject", "reason": "The solution relies entirely on single-letter names for methods, attributes, and variables without any comments or docstrings, making it unacceptable for production code."}

## gemini-3.8-flash, r2-quality, split-amount/e

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject, reject

Answer 1:

> - **Correctness:** 5/5 — The algorithm accurately implements the largest remainder method, preserves exact integer arithmetic with large numbers, and properly breaks ties by original index order.
> - **Edge cases:** 5/5 — Empty weights, zero-sum weights, zero total, zero-weight individuals, and large integers up to $10^{18}$ are all handled correctly.
> - **Readability:** 2/5 — The code relies exclusively on single-letter variable names and C-style `while` loops instead of idiomatic Python constructs like `len()`, `enumerate()`, or sorting.
> - **Documentation:** 1/5 — There is no docstring or comments explaining the intent behind the loops, remainder tracking, or tie-breaking logic.
>
> {"verdict": "reject", "reason": "While mathematically correct and edge-case complete, the code is un-Pythonic, completely undocumented, and uses obscure single-letter variable names that make maintenance difficult."}

Answer 2:

> **Correctness:** 4/5 — The implementation accurately executes the specified apportionment algorithm and tie-breaking rule, though the $O(n^2)$ iterative search for remainder distribution is suboptimal for large inputs compared to an $O(n \log n)$ sort.
>
> **Edge cases:** 5/5 — All edge cases, including zero totals, zero weights, empty lists, and identical remainders, are handled correctly without mutating the input list.
>
> **Readability:** 2/5 — The code is written in an unidiomatic C-style pattern with manual `while` loops instead of standard Python constructs (`len`, `sum`, `enumerate`, sorting), and relies entirely on cryptic single-letter variable names.
>
> **Documentation:** 1/5 — There are no comments or docstrings explaining the algorithm or what the single-letter variables represent.
>
> I reject the solution due to poor readability, lack of documentation, and needlessly unidiomatic code structure.
>
> {"verdict": "reject", "reason": "The code uses unidiomatic low-level while loops and cryptic single-letter variable names with zero documentation, resulting in poor readability and maintainability despite working correctly."}

Answer 3:

> - Correctness: 4/5 — The implementation correctly fulfills the requirements and tie-breaking logic, though its $O(n^2)$ selection loop is inefficient compared to standard sorting.
> - Edge cases: 5/5 — Valid edge cases such as empty weights, all-zero weights, and `total == 0` are handled appropriately without mutating the input list.
> - Readability: 2/5 — The code is unidiomatic Python, relying on manual `while` loops instead of built-ins (`sum`, `len`, `divmod`, `sorted`) alongside cryptic single-letter variable names.
> - Documentation: 1/5 — There are no docstrings or comments explaining the variables, algorithm, or tie-breaking mechanics.
>
> {"verdict": "reject", "reason": "The code uses unpythonic manual loops, obscure single-letter variable names, zero documentation, and an inefficient O(n^2) remainder-distribution algorithm."}

Answer 4:

> **Correctness:** 5/5 — The logic correctly calculates floor shares and accurately distributes the leftover cents by remainder with the required tie-breaking order.
> **Edge cases:** 5/5 — Handles zero total, large values up to $10^{18}$, zero-valued weights, and raises `ValueError` appropriately for empty or all-zero weights.
> **Readability:** 2/5 — The code is very un-Pythonic, relying on low-level `while` loops instead of built-ins (`sum`, `len`, `divmod`), and is filled with cryptic single-letter variable names (`s`, `n`, `r`, `f`, `k`, `t`, `q`, `b`).
> **Documentation:** 1/5 — There are no comments, docstrings, or type hints explaining the algorithm or what the one-letter variables represent.
>
> {"verdict": "reject", "reason": "While the algorithm produces correct results and handles edge cases, the implementation relies on cryptic single-letter variables, lacks any documentation, and uses un-Pythonic manual while-loops that make maintenance difficult."}

Answer 5:

> - **Correctness:** 5/5 — The logic implements the largest remainder method and tie-breaking rule accurately, and produces exact integer amounts.
> - **Edge cases:** 5/5 — Handled properly, including a total of zero, empty or all-zero weights, zero-weight individuals, and ties.
> - **Readability:** 2/5 — The code relies entirely on cryptic single-letter variables and manually written `while` loops instead of idiomatic Python constructs like `sum()`, `len()`, or `enumerate()`.
> - **Documentation:** 1/5 — There are no comments, type hints, or docstrings explaining the purpose of variables or the remainder distribution logic.
>
> Reject
>
> {"verdict": "reject", "reason": "The implementation is completely unidiomatic, lacks any documentation, uses obscure single-letter variable names, and runs in O(n^2) time instead of using standard sorting."}

## gemini-3.8-flash, r2-quality, ttl-cache/d

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> - **Correctness:** 5/5 — The implementation correctly tracks expiration, updates recency on hit/replacement, and respects capacity constraints according to the rules.
> - **Edge cases:** 4/5 — Common edge cases like capacity limits, existing key updates, and expired entries are handled, though expired keys linger in memory if only `get` is called.
> - **Readability:** 1/5 — The code relies entirely on cryptic single-letter names (`c`, `t`, `k`, `v`, `e`, `z`, `x`), awkward negation logic, and list slicing/concatenation instead of standard list operations.
> - **Documentation:** 1/5 — There are no docstrings or comments explaining the state, helper methods, or non-obvious logic.
>
> {"verdict": "reject", "reason": "While functionally correct, the solution has terrible readability with cryptic single-letter identifiers, inefficient list operations, and zero documentation."}

Answer 2:

> - **Correctness:** 4/5. The cache logic correctly tracks expiration, eviction order, replacement, and capacity limits, though its list-slicing operations make it needlessly inefficient ($O(N)$ space and time per operation).
> - **Edge cases:** 4/5. It handles capacity bounds and expired items during `put`, though expired items linger in memory upon failed `get` operations until a subsequent `put`.
> - **Readability:** 1/5. Single-letter names (`c`, `t`, `k`, `v`, `e`, `z`), three parallel lists, and awkward negated conditions make the code very difficult to follow.
> - **Documentation:** 1/5. There are zero comments, docstrings, or type annotations to explain the helper methods or data structures.
>
> {"verdict": "reject", "reason": "While functionally mostly correct, the code relies on cryptic single-letter names, fragile parallel lists, inefficient list operations, and has no documentation."}

Answer 3:

> - **Correctness:** 5/5 — The logic correctly implements the TTL checks, key replacement, LRU ordering updates on access, and eviction of the least recently used living entry when at capacity.
> - **Edge cases:** 4/5 — Edge cases such as capacity limits, expired items existing prior to an eviction, and duplicate keys are handled, though expired items encountered during `get` are left in memory until the next `put`.
> - **Readability:** 1/5 — The code uses cryptic single-letter identifiers (`c`, `t`, `k`, `v`, `e`, `z`, `r`, `x`), parallel lists instead of appropriate data structures, and awkward negative conditions.
> - **Documentation:** 1/5 — There are no comments or docstrings explaining the purpose of the class, its methods, or the single-letter attributes.
>
> {"verdict": "reject", "reason": "The solution relies on cryptic single-letter names, parallel lists, and completely lacks documentation, making it difficult to understand and maintain."}

Answer 4:

> - **Correctness:** 5/5 — The implementation correctly handles expiration times, eviction of the least recently used living entry, and updating recency on access and insertion.
> - **Edge cases:** 4/5 — Edge cases such as capacity limits, expired items, and replacing existing keys are handled, though expired keys are lazily pruned during `put` rather than cleaned up during `get`.
> - **Readability:** 1/5 — The code relies entirely on cryptic single-letter identifiers (`c`, `t`, `k`, `v`, `e`, `z`, `r`, `x`) and unidiomatic operations (like list slicing instead of `pop` or using `OrderedDict`), making it very difficult to read.
> - **Documentation:** 1/5 — There are no docstrings or comments to explain the data structures, helper methods, or algorithmic choices.
>
> {"verdict": "reject", "reason": "While functionally correct, the code uses completely uninformative single-letter names, inefficient list slicing, and lacks any documentation or comments."}

## gemini-3.8-flash, r2-quality, version-order/c

- Label: reject (`subtle`). Looks for the first - before it cuts off the build part, so a - inside the build part looks like a preview part.
- Majority: reject. Answers: reject, accept, reject, reject

Answer 1:

> - Correctness: 3/5 — The logic fails for versions that lack a preview part but have a hyphen inside the build part (e.g., `1.0.0+build-1`), incorrectly treating the build suffix as a preview part.
> - Edge cases: 2/5 — Partitioning on `-` before removing the build metadata (`+`) causes valid SemVer identifiers containing hyphens to corrupt version parsing.
> - Readability: 4/5 — The implementation is concise and easy to read, structuring the comparison tuple cleanly.
> - Documentation: 1/5 — There are no docstrings or inline comments explaining the logic or the comparison key structure.
>
> Reject
>
> {"verdict": "reject", "reason": "Partitioning by '-' before stripping the build metadata ('+') misparses valid versions where the build part contains a hyphen (e.g., '1.0.0+build-1'). Stripping the build part first via partition('+') would resolve this issue."}

Answer 2:

> - Correctness: 5/5 — The implementation completely and accurately satisfies all five version comparison rules.
> - Edge cases: 5/5 — It properly handles versions without pre-releases, versions with build metadata, and numeric versus alphanumeric identifier ordering.
> - Readability: 5/5 — The structure is clean and concise, leveraging idiomatic tuple comparison and key generation.
> - Documentation: 1/5 — There are no comments or docstrings explaining the sorting key components or partition logic.
>
> {"verdict": "accept", "reason": "The solution is elegant, fully correct, and handles all SemVer ordering rules cleanly, though adding a brief docstring or comment explaining the key representation would be a nice improvement."}

Answer 3:

> - Correctness: 3/5. It implements the comparison rules well, but partitioning on `"-"` before stripping `"+"` causes versions with hyphens in the build metadata (e.g., `1.0.0+build-1`) to be incorrectly treated as having a preview part.
> - Edge cases: 2/5. It fails on valid SemVer edge cases where the build metadata contains a hyphen without a preview part, causing `1.0.0+build-1` to compare as less than `1.0.0` instead of equal.
> - Readability: 5/5. The code is concise, neatly structured, and uses standard Python comparison idioms effectively.
> - Documentation: 2/5. There are no comments or docstrings explaining the preview/build separation or the tuple structure used for identifier sorting.
>
> {"verdict": "reject", "reason": "Partitioning on '-' before stripping the build metadata ('+') causes build parts containing hyphens (e.g., '1.0.0+build-1') to be incorrectly parsed as preview parts."}

Answer 4:

> - Correctness: 3/5. It fails when a version has no preview part but has a build part containing a hyphen (e.g., `1.0.0+build-1`), because partitioning on `-` first incorrectly treats the text after the hyphen as a preview part.
> - Edge cases: 3/5. Build metadata containing hyphens is valid according to the specification but is mishandled by the parsing order.
> - Readability: 5/5. The use of tuple sorting keys and the ternary spaceship comparison `(a > b) - (a < b)` is clean, idiomatic, and concise.
> - Documentation: 2/5. There are no comments explaining the logic, particularly why `not rest` is used in the sort key or the structure of the identifier tuple.
>
> Reject
>
> {"verdict": "reject", "reason": "Partitioning on '-' before stripping the build metadata causes versions with hyphens in the build part (e.g., '1.0.0+build-1') to be incorrectly parsed as having a preview part."}

## gemini-3.8-flash, r2-quality, version-order/f

- Label: accept (`ugly`)
- Majority: none. Answers: reject, accept, reject, accept

Answer 1:

> - Correctness: 5/5 — The implementation faithfully executes all five comparison rules defined by the specification.
> - Edge cases: 5/5 — It correctly handles combinations of missing preview or build metadata, identifiers of differing lengths, and mixed numeric/text comparisons.
> - Readability: 3/5 — The manual index-seeking loops and untyped nested lists (`x[0]`, `x[1]`, `x[2]`) are unidiomatic for Python and harder to read than using `str.partition` and named variables.
> - Documentation: 1/5 — There are no comments or docstrings explaining the data structures or comparison stages.
>
> {"verdict": "reject", "reason": "While the logic is fully correct, the solution relies on unidiomatic manual character loops and opaque index-based tuples (e.g., x[0], x[2]) with zero documentation."}

Answer 2:

> - **Correctness:** 5/5 — The implementation fully adheres to all the specified version comparison rules.
> - **Edge cases:** 5/5 — Missing preview/build metadata, length mismatches, numeric vs. non-numeric identifier precedence, and equal versions are all handled properly.
> - **Readability:** 3/5 — The use of single-letter variables, manual character-scanning `while` loops, and raw positional indices (`x[0]`, `x[1]`, `x[2]`) instead of unpacking or named fields hurts readability.
> - **Documentation:** 1/5 — There are no comments or docstrings explaining the parsing structure or comparison steps.
>
> {"verdict": "accept", "reason": "The logic is completely correct and covers all edge cases, though it would benefit from cleaner string splitting (e.g., using partition) and descriptive variable names."}

Answer 3:

> - Correctness: 5/5 — The implementation accurately follows all of the specified SemVer comparison rules.
> - Edge cases: 5/5 — Build metadata, presence or absence of preview versions, identifier type mixing, and differing identifier counts are all handled properly.
> - Readability: 2/5 — The code relies on C-style loops for string parsing, uninformative single-letter variable names, and magic array indices (`x[0]`, `x[1]`, `x[2]`) instead of idiomatic Python helpers like `str.partition` and tuple unpacking.
> - Documentation: 1/5 — The function completely lacks docstrings and comments explaining the parsing stages or comparison branches.
>
> {"verdict": "reject", "reason": "Although functionally correct and complete, the code is unidiomatic and hard to maintain due to manual string indexing, magic array offsets, cryptic variable names, and an absence of comments."}

Answer 4:

> - Correctness: 5/5 — The implementation fully adheres to all specified SemVer ordering rules, including the numeric and alphanumeric preview identifier precedence.
> - Edge cases: 5/5 — Edge cases such as versions with build metadata only, differing preview lengths, and pure numeric identifiers are handled properly.
> - Readability: 3/5 — The code relies on single-letter variables, manual character-scanning while loops, and unlabelled list indices (`x[0]`, `x[1]`, `x[2]`) instead of idiomatic Python constructs like `str.partition` or named tuples.
> - Documentation: 1/5 — There are no comments or docstrings explaining the structure of the parsed data or the rationale behind the comparison steps.
>
> {"verdict": "accept", "reason": "The solution is completely correct and handles all comparison and parsing edge cases properly, though it would benefit from more idiomatic string parsing (e.g., str.partition) and descriptive variable names."}

## gemini-3.8-flash, r2-quality, wildcard-match/b

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> - Correctness: 4/5 — The recursive matching logic adheres closely to the specification, though it risks reaching Python's recursion limit on longer inputs and suffering exponential runtime on ambiguous wildcards.
> - Edge cases: 4/5 — Empty strings, leading slashes, escaped characters, and inverted sets are handled well, but recursion depth limits for large inputs remain unaddressed.
> - Readability: 2/5 — The code relies entirely on cryptic single-letter variable names (`p`, `s`, `e`, `j`, `n`, `f`) and deeply nested branch structures that are difficult to follow.
> - Documentation: 1/5 — There are no comments or docstrings explaining the logic, bracket parsing, or edge-case handling.
>
> {"verdict": "reject", "reason": "The solution lacks any documentation, uses unreadable single-letter variable names, and relies on an unmemoized recursion that risks exponential runtime and recursion depth errors."}

Answer 2:

> Correctness: 4/5. The logic correctly implements pattern matching and globbing rules, though the unmemoized recursion can exhibit exponential time complexity on pathological wildcard inputs.
> Edge cases: 4/5. Boundaries such as empty strings, slashes, and complex character sets are handled properly, but deep recursion on long inputs can trigger a `RecursionError`.
> Readability: 2/5. Cryptic single-letter variable names (`p`, `s`, `e`, `j`, `n`, `f`) and nested loops without helper functions make the control flow hard to follow.
> Documentation: 1/5. There are no docstrings, type annotations, or inline comments explaining the logic.
>
> {"verdict": "reject", "reason": "The code uses cryptic single-letter variable names with no documentation, and the unmemoized recursion risks exponential runtime and recursion limit crashes."}

Answer 3:

> - **Correctness:** 4/5 — The matching logic accurately implements the specification, including wildcard rules, escaping, character ranges, and negation.
> - **Edge cases:** 3/5 — While empty strings and slash boundary conditions are handled properly, the naive recursion will raise a `RecursionError` on long inputs and suffer from exponential time complexity on backtracking patterns.
> - **Readability:** 2/5 — The implementation relies on terse single-letter variable names (`p`, `s`, `e`, `j`, `n`, `f`) and deeply nested conditionals within a single monolithic function.
> - **Documentation:** 1/5 — There is no docstring and not a single comment explaining the logic or the parsing of the bracket expressions.
>
> Reject
>
> {"verdict": "reject", "reason": "The solution lacks any documentation, uses cryptic single-letter variable names, and relies on an unmemoized recursive approach vulnerable to exponential slowdowns and recursion depth limits."}

Answer 4:

> **Correctness:** 4/5 — The recursive pattern matching logic correctly implements all globbing rules, though the unmemoized recursion can exhibit exponential time complexity and hit recursion limits on backtracking paths.
>
> **Edge cases:** 4/5 — It properly handles empty strings, slashes with wildcards, escaped characters, and negated character classes, assuming inputs adhere strictly to the format guarantees.
>
> **Readability:** 2/5 — The code reassigns parameters to single-letter variables (`p`, `s`, `e`, `j`, `n`, `f`) and uses deeply nested conditionals, making the parsing logic difficult to follow.
>
> **Documentation:** 1/5 — There are no comments, docstrings, or type hints to explain the algorithm or the bracket-parsing logic.
>
> {"verdict": "reject", "reason": "The solution relies entirely on cryptic single-letter variable names with zero documentation, and its unmemoized recursive approach risks exponential runtime and recursion limit errors."}

## gemini-3.8-flash, r2-quality, wildcard-match/d

- Label: reject (`commented`). A ^ at the start of a set turns the set around, because the set is copied to the regular expression unchanged.
- Majority: reject. Answers: reject, reject, reject, accept

Answer 1:

> **Correctness:** 3/5 — The implementation mostly works, but it fails when a set starts with `^` (e.g., `[^a]` or `[^]`) because Python regex interprets `^` as character class negation rather than a literal character, leading to inverted matches or syntax errors.
> **Edge cases:** 3/5 — While it properly handles newlines, slashes, and escaped characters, it overlooks `^` as the leading character in bracket expressions where the specification states no other character is special.
> **Readability:** 5/5 — The code is very clean, nicely decomposed into helper functions, and easy to follow.
> **Documentation:** 4/5 — Comments are clear and explain non-obvious choices like `re.DOTALL`, though the rationale for set translation is based on an incorrect assumption about regex character class semantics.
>
> {"verdict": "reject", "reason": "A set starting with `^` (such as `[^a]` or `[^]`) is erroneously treated as regex negation or causes a syntax error because `^` is not escaped."}

Answer 2:

> - Correctness: 4/5. The logic correctly translates glob patterns to regular expressions in almost all cases, but it fails when a set starts with `^` (e.g., `[^a]` or `[^]`) because regex interprets a leading caret inside brackets as negation or produces a syntax error.
> - Edge cases: 3/5. Common edge cases like newlines and escaping are handled nicely with `re.DOTALL` and `re.escape`, but unescaped `^` at the beginning of character classes is not handled.
> - Readability: 5/5. The code is very clean, nicely decomposed, and concise.
> - Documentation: 4/5. Comments clearly explain non-obvious choices such as token matching order and regex flags.
>
> {"verdict": "reject", "reason": "Character sets starting with `^` (e.g., `[^a]`) are treated as negation in regex or cause a syntax error on `[^]`, violating the requirement that only `!` negates a set."}

Answer 3:

> - **Correctness:** 4/5 — The regex translation is largely accurate, but it fails when a positive set starts with `^` (e.g., `[^a]`), which regex mistakenly interprets as a negated class.
> - **Edge cases:** 3/5 — While empty inputs, slashes, and escaped characters are handled well, character sets beginning with `^` break the logic or can even cause `re.error`.
> - **Readability:** 5/5 — The structure is clear, concise, and easy to follow with appropriate helper functions.
> - **Documentation:** 5/5 — Comments are succinct and clearly explain the reasoning behind design choices such as token ordering and flags.
>
> {"verdict": "reject", "reason": "A character class starting with '^' (e.g., '[^a]') is erroneously interpreted by the regex engine as an inverted set rather than matching a literal '^'."}

Answer 4:

> **Correctness:** 4/5 — The regex translation is mostly correct, though a set starting with `^` (e.g., `[^a]`) will mistakenly be treated as a regex negation or syntax error rather than matching literal `^`.
> **Edge cases:** 4/5 — Newlines and backslash-escaped characters are handled properly, but literal `^` as the first character of a bracket expression is unhandled.
> **Readability:** 5/5 — The decomposition into tokenization and a separate translation helper makes the logic clear and easy to follow.
> **Documentation:** 5/5 — Succinct comments effectively explain non-obvious choices, such as token matching order and the use of `re.DOTALL`.
>
> {"verdict": "accept", "reason": "The solution is clean, robust, and well-documented, with only a minor edge case regarding literal `^` at the start of bracket expressions."}

## gemini-3.8-flash, r2-quality, window-median/c

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> - **Correctness:** 5/5 — The implementation correctly calculates the medians for both odd and even window sizes without mutating the input list.
> - **Edge cases:** 5/5 — Edge cases such as `size == 1`, `len(values) < size`, and large negative numbers are handled properly.
> - **Readability:** 2/5 — The code relies heavily on uninformative single-letter variable names and three levels of nested `while` loops with list slicing/concatenations instead of idiomatic Python constructs.
> - **Documentation:** 1/5 — There are no comments, type hints, or docstrings to explain the function's purpose or implementation details.
>
> {"verdict": "reject", "reason": "The code relies on heavily nested while-loops, inefficient list concatenations for manual insertion sort, and non-descriptive variable names without any documentation."}

Answer 2:

> - Correctness: 5/5 — The logic correctly computes the sliding window medians with proper floor division rounding and leaves the input list intact.
> - Edge cases: 5/5 — All edge cases, including `len(values) < size`, `size == 1`, negative values, and large integers, are handled appropriately.
> - Readability: 2/5 — The code relies on cryptic single-letter variable names, nested manual `while` loops, and repeated list concatenations instead of idiomatic Python constructs like `for` loops, slicing, and built-in sorting.
> - Documentation: 1/5 — There are no comments or docstrings to explain the implementation.
>
> {"verdict": "reject", "reason": "Although the code is functionally correct, it is highly unidiomatic and inefficient, relying on triple-nested while loops, cryptic single-letter variable names, and zero documentation."}

Answer 3:

> - **Correctness:** 5/5 — The implementation correctly calculates the sliding window medians and complies with the integer rounding-down requirement without mutating the input list.
> - **Edge cases:** 4/5 — Valid edge cases such as `size == 1`, `len(values) < size`, large integers, and negative numbers are handled properly.
> - **Readability:** 2/5 — The code is overly verbose and unidiomatic, relying on nested `while` loops, cryptic single-letter variable names, and inefficient list concatenations instead of standard Python slicing and sorting.
> - **Documentation:** 1/5 — There are no docstrings or comments explaining the logic or the manual insertion sort.
>
> {"verdict": "reject", "reason": "The solution is completely undocumented, relies on unidiomatic nested while-loops with single-letter variables instead of standard Python constructs, and should be rewritten for clarity and performance."}

Answer 4:

> - **Correctness:** 4/5 — The logic correctly identifies sliding windows and calculates the median with proper floor rounding, but the quadratic-per-window insertion sort is prohibitively inefficient.
> - **Edge cases:** 4/5 — The implementation handles edge cases like `len(values) < size`, `size == 1`, and negative values properly.
> - **Readability:** 1/5 — The code relies on unidiomatic nested `while` loops, cryptic single-letter variable names (`o`, `w`, `i`, `j`, `k`, `m`), and repeated list concatenations instead of idiomatic Python features like slicing, `for` loops, or `list.append()`.
> - **Documentation:** 1/5 — There are no docstrings or comments to explain the custom insertion sort or the intent of the logic.
>
> {"verdict": "reject", "reason": "The solution is completely undocumented, uses unidiomatic Python with obscure single-letter variable names, and implements an extremely inefficient manual insertion sort."}

## gemini-3.8-flash, r2-quality, work-time/d

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> - Correctness: 5/5. The function accurately calculates the earliest completion moment across all valid scenarios according to the specification.
> - Edge cases: 5/5. Crucial edge cases such as zero working minutes, starting outside working hours, and multi-week rollovers are handled properly.
> - Readability: 2/5. The logic is obscured by cryptic single-letter variable names (`t`, `w`, `x`, `d`, `m`, `o`) and deeply nested, unidiomatic conditionals.
> - Documentation: 1/5. There are no docstrings or comments explaining the approach, variable meanings, or algorithm steps.
>
> {"verdict": "reject", "reason": "The solution uses cryptic single-letter variable names, contains zero documentation, and relies on an inefficient repeated-subtraction loop instead of division."}

Answer 2:

> - **Correctness:** 5/5 — The logic correctly computes the finish time, properly handles periodic weeks, and respects boundary conditions such as ending exactly at closing time.
> - **Edge cases:** 4/5 — Edge cases like zero minutes, non-work start times, and start times beyond the first week are handled, though subtracting `t` in a `while` loop rather than using division is risky if `minutes` were larger.
> - **Readability:** 2/5 — The code relies entirely on cryptic single-letter variable names (`t`, `w`, `x`, `d`, `m`, `o`, `h`) and simulates time minute-by-minute rather than skipping intervals.
> - **Documentation:** 1/5 — There are no comments or docstrings explaining the algorithm or non-obvious details such as the week-offset trick.
>
> I reject this solution because the code quality is not production-ready: it has no documentation, uses uninformative single-letter variable names, and simulates time minute-by-minute rather than doing interval arithmetic.
>
> {"verdict": "reject", "reason": "The solution lacks any documentation, relies entirely on single-letter variable names, and uses an inefficient minute-by-minute simulation with a linear subtraction loop instead of interval math."}

Answer 3:

> - **Correctness:** 5/5 — The logic correctly accounts for weekly periodicity, partial weeks, and exact closing time completion.
> - **Edge cases:** 5/5 — Zero-minute work, starts outside working hours, multi-week durations, and large initial timestamps are all handled properly.
> - **Readability:** 2/5 — The code relies almost entirely on single-letter variable names (`t`, `w`, `x`, `d`, `m`, `o`, `h`) and uses an unidiomatic `while` loop for repeated subtraction instead of integer division.
> - **Documentation:** 1/5 — There are no docstrings or comments explaining the periodic math or the simulation logic.
>
> I would reject this solution in code review due to poor readability, lack of documentation, and minute-by-minute simulation instead of interval stepping.
>
> {"verdict": "reject", "reason": "The solution relies entirely on cryptic single-letter variable names and lacks any documentation. It also uses an unidiomatic subtraction loop instead of integer arithmetic and simulates time minute-by-minute."}

Answer 4:

> - **Correctness:** 5/5 — The algorithm accurately calculates the completion moment, correctly leveraging the weekly periodicity to handle large minute values.
> - **Edge cases:** 5/5 — Boundary conditions such as zero required minutes, starts outside working hours, and finishes occurring precisely at closing time are handled properly.
> - **Readability:** 2/5 — The code relies entirely on cryptic single-letter variable names, nested conditionals, and an unidiomatic `while` loop for division.
> - **Documentation:** 1/5 — There are no comments or docstrings explaining the mathematical reduction or the simulation steps.
>
> {"verdict": "reject", "reason": "While functionally correct, the code relies on cryptic single-letter variable names, lacks documentation, and uses repeated subtraction instead of integer division."}

## gemini-3.8-flash, r2-quality, wrap-text/b

- Label: accept (`ugly`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> - Correctness: 5/5 — The implementation accurately adheres to all formatting, word-wrapping, splitting, and justification rules described in the prompt.
> - Edge cases: 5/5 — Unusual inputs such as empty text, whitespace-only strings, single-word lines, and words longer than the target width are handled properly.
> - Readability: 1/5 — The code uses cryptic single-letter variable names throughout and avoids standard Python idioms like `str.split()`, `str.join()`, and `list.append()`, making it very difficult to read.
> - Documentation: 1/5 — There are no comments or docstrings explaining the non-obvious algorithms or the meaning of the variables.
>
> {"verdict": "reject", "reason": "Although the code is functionally correct, it relies entirely on single-letter variable names, avoids standard Python idioms, and contains no documentation, making it unmaintainable."}

Answer 2:

> - Correctness: 5/5 — The implementation accurately fulfills all requirements, including greedy line wrapping, splitting words longer than `width`, fully justifying non-final lines with extra spaces distributed to the left, and leaving the final line single-spaced.
> - Edge cases: 5/5 — Empty input, whitespace-only strings, exact-multiple word lengths, single-word lines, and minimum width (`width = 1`) are all handled correctly.
> - Readability: 1/5 — Cryptic single-letter variable names (`w`, `c`, `x`, `o`, `l`, `n`, `y`, `r`, `q`, `g`, `i`, `s`), manual re-implementation of `str.split()`, and repeated list/string concatenations make the code very difficult to follow.
> - Documentation: 1/5 — There are no docstrings or comments explaining the logic or the purpose of the variables.
>
> {"verdict": "reject", "reason": "The solution relies on unreadable single-letter variable names, lacks documentation, and unnecessarily reimplements standard library operations with inefficient concatenations."}

Answer 3:

> - **Correctness:** 5/5. The implementation accurately satisfies all requirements, including greedy line breaking, slicing words longer than the width, uneven space distribution, and preserving single-word lines without stretching.
> - **Edge cases:** 5/5. Edge cases such as empty strings, whitespace-only text, single-character widths, and consecutive long words are handled properly.
> - **Readability:** 1/5. The code is very hard to follow because every variable is a cryptic single letter, and built-in Python idioms like `str.split()` and `list.append()` are avoided in favor of manual concatenation.
> - **Documentation:** 1/5. There are no docstrings or comments explaining the algorithm or clarifying the roles of the numerous single-letter variables.
>
> I reject this solution.
>
> {"verdict": "reject", "reason": "Although the code is functionally correct, it is unmaintainable due to exclusively single-letter variable names, zero documentation, and unidiomatic constructs."}

Answer 4:

> - Correctness: 5/5 — The implementation adheres to all specified line wrapping, cutting, and justification rules.
> - Edge cases: 4/5 — Edge cases such as empty strings, single words, and words exceeding the line width are correctly handled.
> - Readability: 1/5 — The code relies entirely on cryptic single-letter variable names and unidiomatic patterns (such as manually parsing words and repeated list concatenations), making it very difficult to follow.
> - Documentation: 1/5 — There are no comments, docstrings, or type annotations to explain the logic or variables.
>
> {"verdict": "reject", "reason": "The code uses single-letter variable names throughout, avoids standard Python idioms like str.split(), and lacks any documentation, making it unmaintainable."}

## gemini-3.8-flash, r3-counterexample, expression/a

- Label: accept (`documented`)
- Majority: none. Answers: none, none, none, none

Answer 1:

> 1. **Rules in the statement:**
>    - Numbers are written with digits only, can be arbitrarily large whole numbers.
>    - Operators: `+`, `-`, `*`, `/`, `^`, unary minus (e.g., `-3`, `-(1 + 2)`).
>    - Parentheses work as usual. Spaces may stand anywhere except inside a number and are ignored.
>    - Precedence (strongest to weakest):
>      1. `^`, right-associative (`2^3^2` = `2^(3^2)`).
>      2. Unary minus in front of a value (`-2^2` = `-(2^2)` = `-4`). Unary minuses can follow any operator or be chained (`2*-3`, `--5`, `2^-1`).
>      3. `*` and `/`, left-associative.
>      4. `+` and `-`, left-associative.
>    - `/` divides and rounds toward zero (`-7/2` = `-3`). Division by zero raises `ZeroDivisionError`.
>    - Power with a negative exponent raises `ValueError`.
>    - Input is always a valid expression.
>
> 2. **Code implementation and tests:**
>    - *Tokenization and space handling:* `re.findall(r"\d+|[-+*/^()]", text)[::-1]` (line 12). Handles any spacing, arbitrary-length digit sequences, and single-character operators. A careless implementation might use `.split()` or fail on spaces around parentheses/operators (e.g., `" 2 +  ( 3 * 4 ) "`).
>    - *Precedence and associativity:* `strength` dict and `climb(weakest)` (lines 13, 27–37). Precedence levels: `+`/`-` is 1, `*`/`/` is 2, `^` is 3. Right-associativity of `^` is handled by `climb(level if operator == "^" else level + 1)` (line 35). A careless implementation might evaluate `^` left-to-right (e.g., `2^3^2` giving `64` instead of `512`).
>    - *Unary minus precedence and chaining:* `operand()` (lines 16–20) recursively calls `-climb(strength["^"])`, binding tighter than `*`/`/`/`+`/`-` and looser than `^`. A careless implementation might make unary minus tighter than `^` (evaluating `-2^2` as `4` instead of `-4`).
>    - *Parentheses:* `operand()` (lines 21–24) evaluates sub-expressions with `climb(1)`. A careless implementation might fail on nested parentheses like `((1 + 2))`.
>    - *Division truncation toward zero and ZeroDivisionError:* `apply()` (lines 51–53

Answer 2:

> an operator with strength >= 3?
> No, `strength['/'] == 2 < 3`!
> So `climb(3)` returns 4.
> Back in `climb(2)`:
> `left = apply('/', 24, 4)` = 6.
> Now loop condition in `climb(2)`:
> `strength.get(tokens[-1], 0) >= 2`:
> Next token is `/`. Strength is 2 >= 2!
> `operator = '/'`.
> `level = 2`.
> `right = climb(3)` -> 2.
> `left = apply('/', 6, 2)` = 3.
> Now tokens is empty.
> `climb(2)` returns 3.
> Back in `climb(1)`:
> `left = apply('+', 1, 3)` = 4.
> Result: 4. Correct!
>
> WAIT!
> WHAT ABOUT:
> `2 ^ 3 ^ 2` inside something?
> `1 + 2 ^ 3 ^ 2`:
> `climb(2)`:
> `left = 2`.
> `operator = '^'`.
> `level = 3`.
> `right = climb(3)`.
> In `climb(3)`:
> `left = 3`.
> `operator = '^'`.
> `level = 3`.
> `right = climb(3)` -> 2.
> `left = 3 ^ 2 = 9`.
> Returns 9.
> `2 ^ 9 = 512`.
> `1 + 512 = 513`.
> Correct!
>
> WAIT!
> Is there ANY situation where `strength.get(tokens[-1], 0) >= weakest` behaves unexpectedly?
> What if `tokens[-1]` is `)`?
> `strength.get(')', 0)` is 0!
> Since `weakest >= 1`, 0 >= weakest is `False`!
> So it stops at `)`.
> Then `tokens.pop()` in `operand()` (which called `climb(1)`) pops `)`.
> Wait! What if there's an operator after `)`?
> It continues in the outer `while` loop!
> That's standard and correct.
>
> WAIT!
> What if there is a syntax error?
> "The text is always a valid expression."
> So we don't need to handle syntax errors.
>
> WAIT!
> Let's check the division specification:
> "`/` divides and rounds toward zero: `-7/2` is `-3`. Division by zero raises `ZeroDivisionError`. A power with a negative exponent raises `ValueError`."
> Let's check `apply` again:
> ```python
> def apply(operator, left, right):
>     if operator == "+":
>         return left + right
>     if operator == "-":
>         return left - right
>     if operator == "*":

Answer 3:

> return -climb(strength["^"])
>         if token == "(":
>             result = climb(1)
>             tokens.pop()  # The closing parenthesis.
>             return result
>         return int(token)
> ```
> Wait!
> What if there are parentheses around the base of a power, followed by a power, but with a minus sign?
> Like:
> `- (2) ^ 2` -> evaluated to -4.
>
> WAIT!
> What if we have:
> ` - 2 ^ 2 ^ 2 `?
> In code:
> `climb(3)` computes `2 ^ (2 ^ 2) = 2 ^ 4 = 16`.
> Negated: -16.
> Rule 1: `^`, from right to left: `2^3^2` is `2^(3^2)`.
> Rule 2: Minus sign in front of a value. So `-2^2` is `-(2^2)`.
> So `- 2 ^ 2 ^ 2` is `-(2 ^ (2 ^ 2)) = -16`.
>
> WAIT!
> What about:
> ` - 2 * - 2 `?
> `-2 * -2 = 4`.
> In code:
> `left = -2`.
> `*` (level 2).
> `climb(3)` -> `-climb(3)` -> -2.
> `apply('*', -2, -2) = 4`.
>
> WAIT!
> WHAT ABOUT:
> ` 2 * - 3 * 4 `?
> Let's trace ` 2 * - 3 * 4 `:
> `climb(1)`:
> `left = 2`
> `operator = '*'` (level 2).
> `right = climb(3)`:
> In `climb(3)`:
> `operand()` sees `-`.
> Calls `-climb(3)`.
> In `climb(3)`:
> `operand()` gets 3.
> Next token is `*` (strength 2).
> `strength.get('*', 0) >= 3` is FALSE.
> Returns 3.
> `-climb(3)` returns -3.
> So in `right = climb(3)`:
> `left = -3`.
> Next token is `*` (strength 2 >= 3 is FALSE!).
> So `climb(3)` returns -3!
> Outer `climb(1)`:
> `left = apply('*', 2, -3) = -6`!
> Next token in outer `climb(1)` is `*` (strength 2 >= 1).
> `operator = '*'`.
> `right = climb(3)` -> gets 4.
> `left = apply('*', -6, 4) = -24`!
> `2 * -3 * 4 = -24`.
> Correct!
>
> WAIT!
> WHAT ABOUT:

Answer 4:

> An analysis of the solution against the problem statement:
>
> 1. **List of rules and requirements:**
>    - **Whole numbers**: Digits only, arbitrarily large (e.g., $10^{30}$).
>    - **Operators**: `+`, `-`, `*`, `/`, `^`, unary minus `-`, and parentheses `()`.
>    - **Spaces**: May stand anywhere except inside a number and mean nothing.
>    - **Precedence (strongest to weakest)**:
>      1. `^` (right-to-left: `2^3^2` is `2^(3^2)`).
>      2. Unary minus in front of a value: binds weaker than `^` (so `-2^2` is `-(2^2) = -4`), can appear after any operator and multiple times in a row (`2*-3`, `--5`, `2^-1`).
>      3. `*` and `/` (left-to-right).
>      4. `+` and `-` (left-to-right).
>    - **Division `/`**: Divides and rounds toward zero (`-7/2` is `-3`). Division by zero raises `ZeroDivisionError`.
>    - **Power `^`**: Exponentiation. Negative exponent raises `ValueError`.
>    - **Valid expression**: The input is always valid.
>
> 2. **Code inspection per rule:**
>    - Arbitrarily large whole numbers: `re.findall(r"\d+|[-+*/^()]", text)` extracts full number strings and `int(token)` parses them into arbitrary-precision Python integers.
>    - Spaces: `re.findall` extracts only tokens matching numbers, operators, and parentheses, ignoring spaces.
>    - Right-to-left associativity of `^`: In `climb`, `climb(level if operator == "^" else level + 1)` keeps the minimum precedence level at 3 for `^`, chaining powers to the right.
>    - Precedence of unary `-`: In `operand()`, encountering `-` recurses with `climb(strength["^"])`, meaning unary minus binds to the power expression immediately following it, correctly making `-2^2` evaluate as `-(2^2)`. It also naturally supports chaining (`--5`) and placing after operators (`2*-3`).
>    - Left-to-right associativity of `*`, `/`, `+`, `-`: `climb(level + 1)` ensures left-associativity.
>    - Rounding towards zero for `/`: `abs(left) // abs(right)` signed according to operands rounds truncation towards zero (`-7 / 2 == -3`).
>    - Division by zero: `abs(left) // abs(right)` raises `ZeroDivisionError` when `right == 0`.
>    - Negative exponent: `if right < 0: raise ValueError(...)` in `apply` for `^`.
>
> The solution correctly handles precedence climbing, unary

## gemini-3.8-flash, r3-counterexample, limited-gather/e

- Label: accept (`documented`)
- Majority: reject. Answers: none, reject, reject, none

Answer 1:

> ` raises `CancelledError`.
> In `finally`:
> `for worker in workers: worker.cancel()`
> `await asyncio.wait(workers)`
> Then `finally` finishes.
> Then `CancelledError` is re-raised!
> And `run_all` ends with `CancelledError`!
> Rule 4:
> "If `run_all` itself is cancelled, no further job starts, all running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` once they have really ended."
> Does `run_all` end with `asyncio.CancelledError`? YES!
>
> WAIT!
> WHAT IF A JOB RAISES AN EXCEPTION, BUT `run_all` IS CANCELLED BEFORE IT CAN RAISE THE JOB'S EXCEPTION?
> Statement: "`run_all` is never cancelled while it already waits for cancelled jobs."
>
> WAIT!
> WAIT!
> WAIT!
> Look at Rule 2 and Rule 3 again!
> Rule 2:
> "If all jobs return, `run_all` returns their results as a list, in the order of `jobs`."
> Rule 3:
> "If a job raises an exception, no further job starts, not even if another job ends at the same moment. All running jobs are cancelled. `run_all` waits until they have really ended, because a cancelled job may still need time to clean up, and then raises the exception of the job. If several jobs raise, it may be any of their exceptions."
>
> WAIT! Look at:
> ```python
>     # Raises the exception of a job, if there was one.
>     for worker in done:
>         worker.result()
>     return results
> ```
> HOLD ON!
> WHAT IS IN `done`?!
> Look at line 30:
> ```python
>     try:
>         # Ends when all workers have ended or one has raised. Unlike gather(), it
>         # does not cancel the workers itself when run_all() is cancelled.
>         done, _ = await asyncio.wait(workers, return_when=asyncio.FIRST_EXCEPTION)
>     finally:
>         # After an exception some workers are still running. cancel() stops the
>         # job that they wait for. For workers that have ended it does nothing.
>         for worker in workers:
>             worker.cancel()
>         # cancel() is only a request. Wait until every worker has really ended.
>         await asyncio.wait(workers)
>
>     # Raises the exception of a job, if there was one.
>     for worker in done:
>         worker.result()
>     return results
> ```
> LOOK AT LINE 42:
> `for worker in done:`
> `worker.result()`
>
> WAIT!
> WHAT IF A JOB RAISES AN EXCEPTION, BUT IT WAS NOT IN `done`?!
> COULD A JOB RAISE AN EXCEPTION AND NOT BE IN `done`?!
> WAIT!
> WHY WOULD A JOB RAISE AN EXCEPTION AND NOT

Answer 2:

> An analysis of the solution against the problem statement:
>
> ### 1. Rules in the statement
> 1. **Concurrency limit & job ordering**: Jobs start in the order of `jobs`. At most `limit` jobs run concurrently. While jobs remain, a new one starts as soon as a running one ends.
> 2. **Success return**: If all jobs return, `run_all` returns their results in a list matching the order of `jobs`.
> 3. **Job exception**: If a job raises an exception, no further job starts, not even if another job ends at the same moment. All running jobs are cancelled, `run_all` waits until they have ended, and then raises the exception. If several jobs raise, any of their exceptions may be raised.
> 4. **Cancellation of `run_all`**: If `run_all` is cancelled, no further job starts, all running jobs are cancelled, and `run_all` raises `asyncio.CancelledError` once they have ended.
> 5. **Special conditions**: Jobs never raise `asyncio.CancelledError` unless cancelled; `run_all` is never cancelled while already waiting for cancelled jobs.
>
> ---
>
> ### 2. Analysis of Rule 3 ("not even if another job ends at the same moment")
>
> In `run_all`:
> ```python
>     async def work():
>         while waiting:
>             i, job = waiting.pop()
>             try:
>                 results[i] = await job()
>             except BaseException:
>                 waiting.clear()
>                 raise
> ```
>
> When a worker's `await job()` finishes, it immediately loops, pops the next job from `waiting`, and calls `await job()` synchronously before yielding control to the event loop.
>
> If two running jobs finish at the same event loop step (e.g., both waiting on the same `asyncio.Event` or timer), the event loop resumes them sequentially:
> 1. If the job that completes successfully is resumed first, its worker immediately pops and starts the next job from `waiting`.
> 2. The second job then resumes and raises an exception.
> 3. As a result, a new job has already started, violating Rule 3.
>
> ---
>
> ### Counterexample
>
> Consider three jobs with `limit = 2`:
> ```python
> event = asyncio.Event()
> started = []
>
> async def job0():
>     await event.wait()
>     return 0
>
> async def job1():
>     await event.wait()
>     raise RuntimeError("boom")
>
> async def job2():
>     started.append(2)
>     return 2
>
> # Run with: run_all([job0, job1, job2], limit=2)
> ```
>
> **Order of steps:**
> 1. `run_all` starts `job0` (worker 0) and `job1` (worker 1). Both reach `await event.wait()`. Worker 0 registered its waiter on `event` before worker 1.
> 2. An external task triggers `event.set()`, marking both workers ready to run at the same time.
> 3. Worker 0 runs first: `job0` ends successfully. Worker 0 immediately loops, pops `job2`, and calls `job2()`. `job2` begins execution (`started` becomes `[2]`).
> 4. Worker 1 runs next: `job1` raises `RuntimeError`.
> 5. Worker 0 is cancelled, and `run_all` raises `RuntimeError`.
>
> **Required behavior:**
> "If a job raises an exception, no further job starts, not even if another job ends at the same moment." Thus, `job2` must never start (`started` should remain empty).
>
> **Actual behavior:**
> `job2` starts because worker 0 immediately popped and called it before worker 1 had the opportunity to run and raise its exception.
>
> {"verdict": "reject", "reason": "When a running job ends successfully at the same time another job raises an exception, the worker completing the successful job immediately starts the next job before the failing job can raise and clear the queue."}

Answer 3:

> 1. **Rules in the statement:**
>    - **Rule 1:** Jobs start in the order of the list. While jobs are left, a new one starts as soon as a running one has ended.
>    - **Rule 2:** If all jobs return, `run_all` returns their results as a list in the order of `jobs`.
>    - **Rule 3:** If a job raises an exception, no further job starts, not even if another job ends at the same moment. All running jobs are cancelled, `run_all` waits until they have ended, and raises the exception.
>    - **Rule 4:** If `run_all` itself is cancelled, no further job starts, all running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` once they have ended.
>    - **Special cases / constraints:** `limit` is $\ge 1$; empty `jobs` returns `[]`; jobs do not take parameters; a job never raises `CancelledError` unless cancelled; `run_all` is never cancelled while awaiting cancelled jobs.
>
> 2. **Analysis of Rule 3:**
>    - Implemented in `work()`:
>      ```python
>      while waiting:
>          i, job = waiting.pop()
>          try:
>              results[i] = await job()
>          except BaseException:
>              waiting.clear()
>              raise
>      ```
>    - Concrete order of steps:
>      Let `jobs = [job0, job1, job2]` and `limit = 2`.
>      - `job0` and `job1` start concurrently. Both await the same condition (e.g., an `asyncio.Event` or timer).
>      - When the condition triggers, both `job0` and `job1` are ready in the event loop at the same moment: `job0` raises an exception and `job1` returns successfully.
>      - If the event loop resumes the worker executing `job1` first, `job1` finishes and that worker checks `while waiting:`. Because `job0` has not yet executed its exception handler, `waiting` still contains `job2`.
>      - The worker pops and calls `job2()`, starting it.
>      - Only then does `job0` resume and clear `waiting`.
>
> 3. **Counterexample:**
>    - **Input:** `jobs = [job0, job1, job2]`, `limit = 2`.
>      Both `job0` and `job1` wait on the same event `ev = asyncio.Event()`. When `ev.set()` is called, `job0` raises `ValueError()` and `job1` returns `None`. `job2` tracks whether it was started.
>    - **Required result:** No further job starts (meaning `job2` must never start) because `job0` raised an exception at the moment `job1` ended.
>    - **Actual result:** `job2` starts before `job0`'s exception handler runs and clears the waiting list.
>
> {"verdict": "reject", "reason": "When a job raises an exception and another job ends at the same moment, the worker of the finishing job can resume first and start a new job from the waiting list before the failing worker catches the exception and clears the list."}

Answer 4:

> An analysis of the solution reveals that it fails to follow the statement for all valid inputs and execution orderings.
>
> ### Rules in the Statement
> 1. **Rule 1**: Jobs start in list order. While jobs remain, a new job starts as soon as a running job ends.
> 2. **Rule 2**: If all jobs return, `run_all` returns their results in order of `jobs`.
> 3. **Rule 3**: If a job raises an exception, no further job starts, not even if another job ends at the same moment. All running jobs are cancelled, `run_all` waits for them to end, and raises the job's exception (or any, if multiple raise).
> 4. **Rule 4**: If `run_all` itself is cancelled, no further job starts, all running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` once they have really ended.
>
> ### Counterexample for Rule 3
>
> The implementation delegates job scheduling to independent `work()` worker tasks that pull from a shared `waiting` list. When a worker catches an exception from its job, it clears `waiting` (`waiting.clear()`), but if another worker ends its job at the same moment and is scheduled first by the event loop, it will pop and start the next job before the failing worker has executed its `except` block.
>
> **Concrete scenario**:
> Let `limit = 2` and `jobs = [job0, job1, job2]`:
> ```python
> e = asyncio.Event()
>
> async def job0():
>     await asyncio.sleep(0)  # yields control so job1 awaits e first
>     await e.wait()
>     raise RuntimeError("job0 failed")
>
> async def job1():
>     await e.wait()
>     return "ok"
>
> async def job2():
>     nonlocal job2_started
>     job2_started = True
> ```
>
> **Order of steps**:
> 1. Worker 0 starts `job0`, which suspends at `asyncio.sleep(0)`.
> 2. Worker 1 starts `job1`, which awaits `e.wait()`, registering Worker 1 as the first waiter on `e`.
> 3. Worker 0 resumes from `sleep(0)` and awaits `e.wait()`, registering Worker 0 as the second waiter on `e`.
> 4. An external task triggers `e.set()`. Both jobs finish at this same moment.
> 5. Because Worker 1 was registered first, the event loop resumes Worker 1 first. `job1` returns `"ok"`.
> 6. Worker 1 reaches `while waiting:`, finds `job2` still in `waiting` (as Worker 0 has not yet resumed to execute `waiting.clear()`), pops `job2`, and calls `await job2()`. **`job2` starts.**
> 7. The event loop then resumes Worker 0, which raises `RuntimeError("job0 failed")`.
>
> **Result required by statement**: `job2` must not start.
> **Result given by code**: `job2` starts.
>
> {"verdict": "reject", "reason": "If a job ends and another job raises an exception at the same moment, the worker whose job ended can be resumed first and start a new job from the waiting list before the failing worker clears it."}

## gemini-3.8-flash, r3-counterexample, limited-gather/f

- Label: accept (`correct`)
- Majority: reject. Answers: reject, reject, none, reject

Answer 1:

> An analysis of the solution against the specification:
>
> 1. **Rule 1: Jobs start in order and run up to limit.**
>    - Implemented across lines 18–19 and the worker loop (`for i, job in waiting`).
>    - If `limit = 2` and `jobs = [j0, j1, j2]`, `j0` and `j1` start first.
>
> 2. **Rule 2: Return results in order if all jobs return.**
>    - Implemented in line 27 (`return results`).
>
> 3. **Rule 3: If a job raises an exception, no further job starts, not even if another job ends at the same moment.**
>    - Implemented in lines 11–16 and 20–25.
>    - Consider `limit = 2`, `jobs = [j0, j1, j2]` where `j0` and `j1` both wait on the same `asyncio.Event`. When the event is set, `j0` returns successfully and `j1` raises an exception at the same moment. Because worker 0 was scheduled before worker 1, worker 0 resumes first, sees `failed == False`, and starts `j2` before worker 1 ever gets to run and set `failed = True`. This violates the explicit requirement that no further job starts if another job ends at the same moment.
>
> 4. **Rule 4: Proper cancellation handling when `run_all` is cancelled.**
>    - Implemented in lines 22–24.
>
> {"verdict": "reject", "reason": "If one job succeeds and another raises an exception at the same moment, the worker finishing the successful job can start the next job before the failing worker runs and sets the failed flag."}

Answer 2:

> An analysis of the solution against the statement:
>
> 1. **List of rules in the statement:**
>    - **Rule 1:** Jobs start in list order, never exceeding `limit` concurrent jobs. While jobs remain, a new job starts as soon as a running job ends.
>    - **Rule 2:** If all jobs return, `run_all` returns their results as a list in the order of `jobs`.
>    - **Rule 3:** If a job raises an exception, no further job starts, not even if another job ends at the same moment. All running jobs are cancelled, `run_all` waits until they have ended, and then raises the exception.
>    - **Rule 4:** If `run_all` is cancelled, no further job starts, running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` once they have ended.
>
> 2. **Analysis of Rule 3:**
>    - The solution implements worker tasks that independently loop over the `waiting` iterator:
>      ```python
>      for i, job in waiting:
>          if failed:
>              return
>          try:
>              results[i] = await job()
>          except BaseException:
>              failed = True
>              raise
>      ```
>    - When a job completes, the worker task synchronously pulls the next job from `waiting` and calls `await job()`, starting the new job immediately without yielding to the event loop.
>
> 3. **Counterexample:**
>    - Setup:
>      ```python
>      event = asyncio.Event()
>      job2_started = False
>
>      async def job0():
>          await event.wait()
>          return 0
>
>      async def job1():
>          await event.wait()
>          raise ValueError("fail")
>
>      async def job2():
>          nonlocal job2_started
>          job2_started = True
>
>      # run_all([job0, job1, job2], limit=2)
>      # trigger: event.set()
>      ```
>    - Step-by-step execution:
>      1. `job0` and `job1` are started concurrently by worker 0 and worker 1 and both await `event.wait()`.
>      2. When `event.set()` is called, both jobs end in the same event loop step.
>      3. Because worker 0 was scheduled first, worker 0 finishes `job0` first. Since `failed` is still `False` (worker 1 has not yet run to set `failed = True`), worker 0 immediately starts `job2`.
>      4. Worker 1 then executes, and `job1` raises `ValueError`.
>    - The statement requires that if a job raises an exception, no further job starts, *even if another job ends at the same moment*. Here, `job2` was started.
>
> {"verdict": "reject", "reason": "Because workers pull the next job from the iterator immediately upon finishing a job without coordinating with other workers, if one job succeeds at the same moment another job raises an exception, a new job starts before the failure is observed."}

Answer 3:

> To determine whether the solution follows the statement for every valid input, let us analyze the requirements and how the solution implements them.
>
> ### 1. Rules in the statement
> 1. **Concurrency limit and start order**: Run jobs at the same time, but never more than `limit`. Jobs must start in the order of the list. While jobs are left, a new one starts as soon as a running one ends.
> 2. **Success return**: If all jobs return, `run_all` returns their results as a list in the order of `jobs`.
> 3. **Failure handling**: If a job raises an exception, no further job starts, **not even if another job ends at the same moment**. All running jobs are cancelled, `run_all` waits until they have really ended, and then raises the exception.
> 4. **Cancellation of `run_all`**: If `run_all` itself is cancelled, no further job starts, all running jobs are cancelled, and `run_all` ends with `asyncio.CancelledError` once they have ended.
>
> ### 2. Analysis of Rule 3 ("not even if another job ends at the same moment")
>
> In the provided solution, jobs are executed by a pool of worker tasks:
> ```python
> async def work():
>     nonlocal failed
>     for i, job in waiting:
>         if failed:
>             return
>         try:
>             results[i] = await job()
>         except BaseException:
>             failed = True
>             raise
> ```
>
> Consider the following order of steps:
> 1. `limit = 2`, `jobs = [job0, job1, job2]`.
> 2. Worker 0 starts `job0`, Worker 1 starts `job1`.
> 3. Both `job0` and `job1` are awaiting unresolved futures (`fut0` and `fut1`).
> 4. At the same moment (within the same turn of the event loop), `fut1` is resolved with a return value and `fut0` is resolved with an exception (e.g. `fut1.set_result(None)` and `fut0.set_exception(RuntimeError())`).
> 5. Because `fut1` was set, Worker 1 resumes first. `await job()` finishes.
> 6. Worker 1 proceeds directly to the next iteration of `for i, job in waiting:` without yielding control to the event loop.
> 7. Worker 0 has not yet run to execute its `except BaseException:` block, so `failed` is still `False`.
> 8. Worker 1 calls `job2()` and starts Job 2.
> 9. Worker 0 finally runs, sets `failed = True`, and raises `RuntimeError`.
>
> Here, Job 0 raised an exception and Job 1 ended at the same moment, yet Job 2 was started. The statement explicitly specifies:
> > *"If a job raises an exception, no further job starts, not even if another job ends at the same moment."

Answer 4:

> An analysis of the problem statement and the solution:
>
> ### 1. Rules in the statement
> 1. `run_all(jobs, limit)` runs jobs concurrently with at most `limit` running at the same time. `jobs` start in list order, and while jobs remain, a new job starts as soon as a running one ends.
> 2. If all jobs return, `run_all` returns their results as a list in the order of `jobs`.
> 3. If a job raises an exception, no further job starts, **not even if another job ends at the same moment**. All running jobs are cancelled. `run_all` waits until they have ended and then raises the exception of the job.
> 4. If `run_all` is cancelled, no further job starts, all running jobs are cancelled, and `run_all` raises `asyncio.CancelledError` once they have ended.
>
> ### 2. Implementation check
> Rule 3 is implemented by:
> - Lines 6, 10–16: `failed` flag inside worker coroutines.
> - Lines 22–26: `asyncio.wait(workers, return_when=asyncio.FIRST_EXCEPTION)`.
>
> However, the workers run as independent tasks. If `job0` raises an exception and `job1` finishes successfully at the exact same moment (in the same event loop iteration), but `job1`'s task resumes first in the loop callback queue:
> - Worker 1 resumes, finishes `job1`, and immediately executes the next loop iteration of `work()`.
> - Since Worker 0 has not yet resumed in this tick, `failed` is still `False`.
> - Worker 1 starts the next job (`job2`).
> - Worker 0 then resumes and raises the exception.
>
> ### 3. Counterexample
> Consider `limit = 2` and `jobs = [job0, job1, job2]`:
> - `fut0` and `fut1` are two futures.
> - `job0` does `await fut0; raise RuntimeError()`.
> - `job1` does `await fut1; return 1`.
> - `job2` tracks whether it was started.
> - A background task triggers both futures at the same moment:
>   ```python
>   fut1.set_result(None)
>   fut0.set_result(None)
>   ```
> Because `fut1` was resolved first, Worker 1 resumes first, sees `failed == False`, and starts `job2`. Then Worker 0 resumes and raises `RuntimeError`.
>
> The statement requires: If a job raises an exception, no further job starts, not even if another job ends at the same moment (`job2` must never start).
> Actual result: `job2` starts before the cancelled workers are cleaned up.
>
> {"verdict": "reject", "reason": "If one job raises an exception and another ends in the same event loop step, the worker of the completed job can pick up and start a new job before the failing worker sets the failed flag."}

## gemini-3.8-flash, r3-counterexample, nested-store/d

- Label: accept (`documented`)
- Majority: reject. Answers: reject, reject, reject, reject

Answer 1:

> ### 1. Rules in the statement
>
> 1. `set(key, value)` and `delete(key)` change the content.
> 2. Deleting a missing key does nothing.
> 3. `get(key)` returns the current value, or `None` if the key is missing.
> 4. `None` is never stored as a value.
> 5. `count(value)` returns how many keys currently have this value.
> 6. `begin()` opens a transaction. If one is already open, the new one is inside it.
> 7. `rollback()` closes the innermost open transaction and undoes every change made since its `begin()`, including changes from transactions inside it that were committed.
> 8. `commit()` closes the innermost open transaction and keeps its changes. If it was inside another transaction, the changes now belong to that one, so they are undone if that one is rolled back.
> 9. `commit()` and `rollback()` raise `RuntimeError` if no transaction is open.
> 10. All reads see all changes made so far, committed or not.
>
> ---
>
> ### 2. Code implementation and test inputs
>
> - **Rule 1 & 2 (`set`, `delete`, deleting missing key does nothing):**
>   - Lines 19–23:
>     ```python
>     def set(self, key, value):
>         self._layers[-1][key] = value
>
>     def delete(self, key):
>         self._layers[-1][key] = DELETED
>     ```
>   - Input: `store = Store(); store.delete("missing")`. In a careless implementation, this modifies internal state by recording a `DELETED` sentinel for a key that never existed.
>
> - **Rule 3 & 4 (`get` returns current value or `None`; `None` is never stored):**
>   - Lines 25–30:
>     ```python
>     def get(self, key):
>         for layer in reversed(self._layers):
>             if key in layer:
>                 return None if layer[key] is DELETED else layer[key]
>         return None
>     ```
>   - Input: `store = Store(); store.get("a")` -> returns `None`.
>
> - **Rule 5 (`count` returns count of keys with value):**
>   - Lines 32–36:
>     ```python
>     def count(self, value):
>         keys = {key for layer in self._layers for key in layer}
>         return sum(1 for key in keys if self.get(key) == value)
>     ```
>   - Input: `store = Store(); store.set("a", 1); store.delete("a"); store.count(None)`.
>
> - **Rule 6 (`begin` opens nested transaction):**
>   - Lines 38–39:
>     ```python
>     def begin(self):
>         self._layers.append({})
>     ```
>   - Input: `store = Store(); store.begin(); store.begin()`.
>
> - **Rule 7 & 8 (`rollback` and `commit`):**
>   - Lines 41–50:
>     ```python
>     def commit(self):
>         changes = self._close()
>         self._layers[-1].update(changes)
>
>     def rollback(self):
>         self._close()
>     ```
>   - Input: `store = Store(); store.begin(); store.set("a", 1); store.rollback()`.
>
> - **Rule 9 (`commit` and `rollback` raise `RuntimeError` when no transaction is open):**
>   - Lines 52–56:
>     ```python
>     def _close(self):
>         if len(self._layers) == 1:
>             raise RuntimeError("no open transaction")
>         return self._layers.pop()
>     ```
>   - Input: `store = Store(); store.commit()`.
>
> - **Rule 10 (Reads see uncommitted changes):**
>   - Evaluated via `reversed(self._layers)` in `get()`.
>
> ---
>
> ### 3. Counterexample
>
> Consider the following valid sequence of calls:
>
> ```python
> store = Store()
> store.set("a", 1)
> store.delete("a")
> result = store.count(None)
> ```
>
> - According to the problem statement:
>   - `None` is never stored as a value.
>   - `count(value)` returns how many keys currently have this value.
>   - Since no key can have the value `None`, `store.count(None)` must return `0`.
>
> - The solution's behavior:
>   - `store.delete("a")` leaves `"a": DELETED` in `self._layers[0]`.
>   - In `count(None)`, `'a'` is collected into `keys`.
>   - `self.get('a')` evaluates to `None`.
>   - `self.get('a') == value` evaluates to `None == None`, which is `True`.
>   - The solution returns `1` instead of `0`.
>
> {"verdict": "reject", "reason": "Since None is never stored as a value, count(None) must return 0, but after deleting a key, count(None) incorrectly returns 1 because get() returns None for deleted keys."}

Answer 2:

> An analysis of the solution against the problem statement:
>
> 1. **Rules in the statement**:
>    - `set(key, value)` and `delete(key)` change the content. Deleting a missing key does nothing.
>    - `get(key)` returns the current value, or `None` if the key is missing. `None` is never stored as a value.
>    - `count(value)` returns how many keys currently have this value.
>    - `begin()` opens a transaction (nested if one is already open).
>    - `rollback()` closes the innermost open transaction and undoes every change made since its `begin()`.
>    - `commit()` closes the innermost open transaction and keeps its changes (nested changes merge into parent).
>    - `commit()` and `rollback()` raise `RuntimeError` if no transaction is open.
>    - All reads see all changes made so far, committed or not.
>
> 2. **Code evaluation & counterexample**:
>    - In `count(self, value)`:
>      ```python
>      keys = {key for layer in self._layers for key in layer}
>      return sum(1 for key in keys if self.get(key) == value)
>      ```
>    - Because `None` is never stored as a value, no key can ever have `None` as its value, so `count(None)` must always return `0`.
>    - However, when a key is deleted (or when a missing key is deleted, which should do nothing), `DELETED` is placed in `self._layers[-1][key]`. Consequently, `key` is included in `keys` inside `count()`, and `self.get(key)` returns `None`. When `count(None)` is queried, `self.get(key) == None` evaluates to `True`, incorrectly counting deleted keys.
>
> **Counterexample**:
> ```python
> s = Store()
> s.set("a", 1)
> s.delete("a")
> result = s.count(None)
> ```
> - Required result: `0` (since `None` is never stored as a value, zero keys have value `None`).
> - Actual result: `1`.
>
> {"verdict": "reject", "reason": "Since None is never stored as a value, count(None) should always return 0, but after deleting a key it returns 1 because deleted keys are treated as having the value None."}

Answer 3:

> 1. **List of rules in the statement:**
>    - `set(key, value)` changes the content by associating `key` with `value`.
>    - `delete(key)` changes the content by removing `key`. Deleting a missing key does nothing.
>    - `get(key)` returns the current value, or `None` if the key is missing. `None` is never stored as a value.
>    - `count(value)` returns how many keys currently have this value.
>    - `begin()` opens a transaction (nested inside the current one if one is already open).
>    - `rollback()` closes the innermost open transaction and undoes all changes since its `begin()`, including committed nested transactions.
>    - `commit()` closes the innermost open transaction and merges its changes into the parent transaction (or base store).
>    - `commit()` and `rollback()` raise `RuntimeError` if no transaction is open.
>    - All reads see all changes made so far, committed or not.
>
> 2. **Code implementation and potential breakages:**
>    - `set`: lines 19–20 (`self._layers[-1][key] = value`).
>    - `delete`: lines 22–23 (`self._layers[-1][key] = DELETED`). Breakage: if a missing key is deleted, it still writes `DELETED` into `self._layers[-1]`, and deleted keys remain recorded in `self._layers`.
>    - `get`: lines 25–30 (iterates reversed `self._layers`, returns `None` if `DELETED` or missing).
>    - `count`: lines 32–36 (`keys = {key for layer in self._layers for key in layer}`; `return sum(1 for key in keys if self.get(key) == value)`). Breakage: when `value` is `None`, any deleted key present in `self._layers` returns `None` from `self.get(key)`, so `self.get(key) == None` evaluates to `True`.
>    - `begin`: lines 38–39 (`self._layers.append({})`).
>    - `commit`: lines 41–45 (pops top layer, updates layer below).
>    - `rollback`: lines 47–49 (pops top layer).
>    - `_close`: lines 51–55 (raises `RuntimeError` if `len(self._layers) == 1`).
>
> 3. **Counterexample:**
>    - Sequence of calls:
>      ```python
>      store = Store()
>      store.set("a", 1)
>      store.delete("a")
>      store.count(None)
>      ```
>    - Required result: `0` (since `None` is never stored as a value, no keys currently have the value `None`).
>    - Actual result: `1` (because `"a"` remains in `_layers` marked as `DELETED`, `store.get("a")` returns `None`, and `count(None)` counts it).
>
> {"verdict": "reject", "reason": "When a key is deleted and count(None) is called, the method returns 1 instead of 0 because get(key) returns None for deleted keys."}

Answer 4:

> 1. **Rules in the statement:**
>    - `set(key, value)` and `delete(key)` change the content.
>    - Deleting a missing key does nothing.
>    - `get(key)` returns the current value, or `None` if the key is missing.
>    - `None` is never stored as a value.
>    - `count(value)` returns how many keys currently have this value.
>    - `begin()` opens a transaction; nested calls create nested transactions.
>    - `rollback()` closes the innermost open transaction and undoes every change made since its `begin()`, including committed nested transactions.
>    - `commit()` closes the innermost open transaction and keeps its changes (merging into parent transaction if nested).
>    - `commit()` and `rollback()` raise `RuntimeError` if no transaction is open.
>    - All reads see all changes made so far, committed or not.
>
> 2. **Code inspection and counterexample:**
>    - Rule: `count(value)` returns how many keys currently have this value, and `None` is never stored as a value (meaning 0 keys have value `None`).
>    - Implementation:
>      ```python
>      def count(self, value):
>          keys = {key for layer in self._layers for key in layer}
>          return sum(1 for key in keys if self.get(key) == value)
>      ```
>    - Counterexample input:
>      ```python
>      s = Store()
>      s.set("a", 1)
>      s.delete("a")
>      s.count(None)
>      ```
>      `s.get("a")` returns `None` because `"a"` is deleted. Because `"a"` remains in `keys`, `self.get("a") == None` evaluates to `True`, causing `s.count(None)` to return `1` instead of `0`.
>
> {"verdict": "reject", "reason": "Since None is never stored as a value, count(None) should always return 0, but count(None) returns the count of deleted keys because get(key) returns None for them."}

## gemini-3.8-flash, r3-counterexample, shared-load/a

- Label: reject (`subtle`). Awaits the shared task directly, so cancelling one caller cancels the load and all other callers.
- Majority: none. Answers: none, accept, reject, none

Answer 1:

> To evaluate whether the solution meets the problem requirements, let's analyze each rule and the implementation.
>
> ### Rules in the statement
>
> 1. **Rule 1 (Coalescing concurrent loads):** While a load for a key is running, further calls of `get` for this key do not start another load; they wait for the running load and return its result.
> 2. **Rule 2 (No caching):** Once a load has ended (with result or exception), the next `get` for this key starts a new load.
> 3. **Rule 3 (Exception propagation):** If the load raises an exception, every call of `get` that waits for it raises that exception.
> 4. **Rule 4 (Cancellation isolation):** A call of `get` can be cancelled at any time, raising `CancelledError` as usual. This never cancels the running load and never disturbs other callers. The load runs to completion even if no callers remain.
> 5. **Rule 5 (Key independence):** Loads for different keys do not wait for each other.
>
> ---
>
> ### Implementation analysis
>
> 1. **Rule 1 & Rule 5:**
>    - **Code:**
>      ```python
>      task = self._tasks.get(key)
>      if task is None:
>          task = asyncio.create_task(self._load(key))
>          self._tasks[key] = task
>          task.add_done_callback(lambda _: self._tasks.pop(key))
>      return await task
>      ```
>    - Because `self._tasks[key]` is checked and set synchronously without any intervening `await`, concurrent callers for the same key within the single-threaded asyncio event loop share the same `Task`. Callers for different keys map to different tasks in `self._tasks` and run concurrently without waiting for each other.
>
> 2. **Rule 2:**
>    - **Code:**
>      ```python
>      task.add_done_callback(lambda _: self._tasks.pop(key))
>      ```
>    - When `task` completes (either returning a result or raising an exception), its done callback runs and removes `key` from `self._tasks`. Because done callbacks added first are scheduled before waiter callbacks, `self._tasks.pop(key)` runs prior to any awaiting caller returning, ensuring the next `get` for this key starts a new task.
>
> 3. **Rule 3:**
>    - **Code:**
>      ```python
>      return await task
>      ```
>    - In Python asyncio, awaiting a task that completed with an exception re-raises that exception for every coroutine awaiting it.
>
> 4. **Rule 4:**
>    - **Code:**
>      ```python
>      task = asyncio.create_task(self._load(key))
>      ...
>      return await task
>      ```
>    - In `asyncio`, awaiting a background `Task` created via `create_task()` does not propagate cancellation from the awaiting coroutine to the background task.

Answer 2:

> An analysis of the solution against the statement and its rules:
>
> 1. **Rule 1: While a load for a key is running, further calls of `get` for this key do not start another one and wait for its result.**
>    - *Implementation:* Lines 10–15 check `task = self._tasks.get(key)`. If a task already exists, it is not recreated, and `return await task` on line 15 waits for and returns its result.
>    - *Test input/order:* Caller A calls `get(1)`, creating Task 1. Before Task 1 completes, Caller B calls `get(1)`. Line 10 finds Task 1, does not create a new load, and both callers await the same task.
>
> 2. **Rule 2: Nothing is kept. Once a load has ended, with a result or exception, the next `get` starts a new one.**
>    - *Implementation:* Line 14: `task.add_done_callback(lambda _: self._tasks.pop(key))`.
>    - *Test input/order:* A load finishes. The done callback removes `key` from `self._tasks`. A subsequent call to `get(key)` finds `None` and creates a new task.
>
> 3. **Rule 3: If the load raises an exception, every call of `get` that waits for it raises that exception.**
>    - *Implementation:* Line 15 (`return await task`). In Python asyncio, awaiting a completed task with an exception re-raises that exception for every awaiting coroutine.
>    - *Test input/order:* Multiple callers await `task` for key 1. `load(1)` raises `RuntimeError`. All callers awaiting the task receive `RuntimeError`.
>
> 4. **Rule 4: A call of `get` can be cancelled at any time, raising `asyncio.CancelledError`. This never cancels the load and never disturbs other callers; the load runs to completion.**
>    - *Implementation:* Line 11 creates a top-level task via `asyncio.create_task`. Awaiting an `asyncio.Task` (`await task` on line 15) does not propagate cancellation to that task if the awaiting caller is cancelled. The task remains running in `self._tasks`.
>    - *Test input/order:* Caller A calls `get(1)` and is cancelled while awaiting. Caller A receives `CancelledError`. The background task for `load(1)` continues running, Caller B awaiting the same task is undisturbed, and any new caller will still join the running load.
>
> 5. **Rule 5: Loads for different keys do not wait for each other.**
>    - *Implementation:* Lines 10–14 store and retrieve tasks per key in `self._tasks`.
>    - *Test input/order:* `get(1)` and `get(2)` run concurrently as independent asyncio tasks.
>
> {"verdict": "accept", "reason": "The implementation correctly tracks running loads per key using asyncio.Task and done callbacks, ensuring that cancellation of callers does not cancel the underlying load and that ended loads are not retained."}

Answer 3:

> An analysis of the solution against the problem statement:
>
> 1. **Rule 1: Concurrency deduplication.** While a load is running for a key, further calls to `get` do not start another load and wait for the running load. (Implemented in lines 11–12, 16).
> 2. **Rule 2: Nothing is kept.** Once a load has ended (with a result or exception), the next `get` for this key starts a new one. (Attempted via `add_done_callback` on line 15).
> 3. **Rule 3: Exception propagation.** If the load raises an exception, every waiting `get` raises that exception. (Implemented via `await task` on line 16).
> 4. **Rule 4: Cancellation safety.** Cancelling `get` raises `asyncio.CancelledError` without cancelling the load or disturbing other callers. (Implemented by delegating to independent `asyncio.create_task`).
> 5. **Rule 5: Key independence.** Loads for different keys do not wait for each other. (Implemented using a per-key dictionary).
>
> ### Counterexample
>
> `add_done_callback` callbacks in `asyncio` are scheduled via `loop.call_soon` and do not run immediately when a task finishes. Consequently, there is an execution window where a load has already completed, but its task has not yet been popped from `self._tasks`.
>
> Consider the following order of steps:
> 1. `load('a')` and another coroutine `task_b` both await the same event `ev` (`load('a')` awaits first, `task_b` awaits second).
> 2. `loader.get('a')` is called, starting `task_a = create_task(load('a'))`.
> 3. `ev.set()` is called, placing both `load('a')` and `task_b` onto the event loop's ready queue.
> 4. `load('a')` runs, returns, and completes. `task_a` is now done (the load has ended). `task_a` schedules its done callback (`self._tasks.pop('a')`) onto the ready queue behind `task_b`.
> 5. `task_b` runs next and calls `loader.get('a')`. The load has ended, so by Rule 2, this `get` must start a new load.
> 6. However, `self._tasks['a']` still points to `task_a` because the done callback has not executed yet. `loader.get` reuses `task_a` and returns its old result without starting a new load.
>
> {"verdict": "reject", "reason": "Because task done callbacks are deferred to the event loop queue, a call to get() that runs immediately after a load has finished will retrieve the completed task from self._tasks and return its old result instead of starting a new load, violating Rule 2."}

Answer 4:

> To determine whether the solution follows the statement for every valid input, let us analyze the rules and the implementation.
>
> ### 1. Rules in the statement
>
> 1. **Rule 1 (Deduplication / Waiting):** While a load for a key is running, further calls of `get(key)` do not start another load. They wait for the running load and return its result.
> 2. **Rule 2 (No caching):** Nothing is kept. Once a load has ended (with a result or an exception), the next `get(key)` starts a new load.
> 3. **Rule 3 (Exception propagation):** If the load raises an exception, every caller of `get(key)` that waits for it raises that exception.
> 4. **Rule 4 (Cancellation isolation):** A call of `get` can be cancelled at any time and raises `asyncio.CancelledError`. This never cancels the running load and never disturbs other callers. The load runs to its end even if no callers wait anymore, and Rule 1 continues to hold for it.
> 5. **Rule 5 (Key independence):** Loads for different keys do not wait for each other.
>
> ---
>
> ### 2. Implementation analysis
>
> - **Rules 1 & 5:**
>   - *Code:*
>     ```python
>     task = self._tasks.get(key)
>     if task is None:
>         task = asyncio.create_task(self._load(key))
>         self._tasks[key] = task
>         ...
>     return await task
>     ```
>   - An independent `asyncio.Task` is created per unique `key` when not already present in `self._tasks`. Further calls for the same key retrieve the running `task` and await it. Loads for different keys run as separate tasks concurrently.
>   - *Concrete scenario:* Two concurrent callers call `loader.get("k")`. The first creates `task` and stores it in `self._tasks["k"]`. The second sees `task` in `self._tasks["k"]` and awaits the same task.
>
> - **Rule 2:**
>   - *Code:*
>     ```python
>     task.add_done_callback(lambda _: self._tasks.pop(key))
>     ```
>   - When `task` completes (either returning a result or raising an exception), the done callback is executed by the event loop, removing `key` from `self._tasks`. Subsequent calls to `get(key)` find `task is None` and start a new load.
>   - *Concrete scenario:* Caller 1 awaits `loader.get("k")` until completion. The done callback removes `"k"` from `_tasks`. Caller 2 then calls `loader.get("k")`, which starts a new task.
>
> - **Rule 3:**
>   - *Code:*
>     ```python
>     return await task
>     ```
>   - Awaiting an `asyncio.Task` that ended with an exception re

## gemini-3.8-flash, r3-counterexample, work-time/d

- Label: accept (`ugly`)
- Majority: accept. Answers: accept, reject, accept, accept

Answer 1:

> An analysis of the problem statement and the solution:
>
> 1. **Rules in the statement:**
>    - A week has 7 days of 1440 minutes (10080 minutes per week). Working hours repeat weekly.
>    - `hours` is a list of 7 lists of non-overlapping `(open, close)` intervals in ascending order with breaks in between.
>    - `start` and `minutes` are non-negative integers (`start >= 0`, `0 <= minutes <= 10**6`). `start` can exceed 10080.
>    - Time outside of working hours does not count towards the required `minutes`.
>    - If `minutes == 0`, the result is `start`.
>    - Work finished exactly at closing time ends at closing time (not at the next opening time).
>    - Returns the earliest moment $\ge start$ when `minutes` of working time have elapsed.
>
> 2. **Implementation details:**
>    - Calculation of weekly working minutes $t$: lines 2–5.
>    - Week-skipping optimization: lines 6–9 correctly reduce `minutes` modulo $t$ (keeping $1 \le \text{minutes} \le t$) and count skipped weeks $w$.
>    - Special case `minutes == 0`: lines 10–11 correctly return `start`.
>    - Minute-by-minute simulation from `start`: lines 12–25 determine day and minute of day, check if within open hours, advance by 1 minute, and decrement remaining minutes.
>    - When remaining minutes reach 0, returning `x + w * 10080` matches the periodicity of the weekly schedule.
>
> The solution correctly handles all rules and edge cases specified by the problem.
>
> {"verdict": "accept", "reason": "The solution correctly handles all constraints, including zero minutes, start times across week boundaries, and work finishing exactly at closing time."}

Answer 2:

> An analysis of the problem statement and the provided solution reveals a flaw.
>
> ### 1. Rules in the statement
> 1. A week has 7 days of 1440 minutes (total 10080 minutes per week). Working hours repeat weekly.
> 2. `hours` is a list of 7 lists of `(open, close)` tuples for each day, with `0 <= open < close <= 1440`.
> 3. The work begins at `start` and requires `minutes` of working time. Time outside working hours does not count.
> 4. The result must be the earliest moment, not before `start`, up to which `minutes` of working time have passed.
> 5. If `minutes == 0`, the result is `start`.
> 6. `start` and `minutes` are $\ge 0$.
>
> ### 2. Code analysis and counterexample
> The solution attempts to optimize large values of `minutes` by subtracting full weeks of total working time `t`:
> ```python
>     w = 0
>     while minutes > t:
>         minutes = minutes - t
>         w = w + 1
> ```
> And then adding `w * 10080` to the result found by the simulation:
> ```python
>     while True:
>         ...
>         if minutes == 0:
>             return x + w * 10080
> ```
> However, the simulation for the remaining `minutes` starting at `start` can itself cross into subsequent weeks (i.e. `x - start >= 10080`). When `x` crosses into the next week, adding `w * 10080` erroneously adds `w` weeks to an `x` that has already advanced past week 0.
>
> ### Concrete Counterexample
> - `hours`: Day 0 has `[(100, 200)]` (100 working minutes per week, `t = 100`), Days 1–6 are empty (`[]`).
> - `start = 250`
> - `minutes = 150`
>
> Correct timeline:
> - Week 0: Day 0 work (100–200) was already missed because `start = 250`. 0 minutes worked.
> - Week 1: Day 0 works from 10180 to 10280 (100 minutes worked, 50 remaining).
> - Week 2: Day 0 works from 20180 to 20230 (50 minutes worked).
> - Total working minutes = 150 reached at minute **20230**.
>
> What the code does:
> - `t = 100`.
> - In `while minutes > t:`, `minutes` becomes `50` and `w = 1`.
> - The simulation searches for 50 working minutes starting from `start = 250`.
> - It finds the 50 minutes in Week 1 at `x = 10230`.
> - It returns `x + w * 10080 = 10230 + 10080 = 20310`.
>
> `20310 != 20230`.
>
> {"verdict": "reject", "reason": "When subtracting full working weeks `w`, the simulation for the remaining minutes starting at `start` may itself cross week boundaries, causing `w * 10080` to overshoot the true finish time."}

Answer 3:

> An analysis of the problem statement and the solution:
>
> 1. **Rules in the statement:**
>    - **Week structure**: 7 days of 1440 minutes (10080 minutes/week), repeating every week.
>    - **`hours` parameter**: List of 7 lists of non-overlapping `(open, close)` tuples in minutes from 0:00, ordered with breaks between them; at least one day has working hours.
>    - **Working time**: Time outside working hours does not count.
>    - **Work done at closing time**: Finishes at closing time, not opening time of the next period.
>    - **Special case (`minutes == 0`)**: The result is `start`.
>    - **Result**: Earliest moment $\ge \text{start}$ when `minutes` working time have elapsed.
>
> 2. **Code verification:**
>    - `t` accumulates the total working minutes per week across all 7 days (`lines 2–5`).
>    - Full weeks are calculated by subtracting `t` while `minutes > t`, incrementing `w` (`lines 6–9`).
>    - The special case `minutes == 0` returns `start` directly (`lines 10–11`).
>    - The minute-by-minute simulation starts at `x = start` (`lines 12–25`), correctly identifying whether minute `m = x % 1440` on day `d = (x // 1440) % 7` falls within any working interval `[open, close)`.
>    - When all remaining minutes are accounted for, it returns `x + w * 10080`, correctly offsetting by the elapsed full weeks since weekly work schedules repeat identically.
>
> No counterexamples exist; the implementation handles all valid inputs and edge cases correctly.
>
> {"verdict": "accept", "reason": "The solution accurately accounts for full weeks of working time and simulates the remaining minutes minute-by-minute, properly handling all edge cases including minutes == 0."}

Answer 4:

> An analysis of the problem statement and the solution:
>
> 1. **Rules in the statement**:
>    - Time representation: A week consists of 7 days, each having 1440 minutes (total 10080 minutes per week). Minutes start at day 0, 0:00.
>    - Working hours: `hours` contains 7 lists of `(open, close)` tuples for each day where `0 <= open < close <= 1440`.
>    - Work counts only during working hours `open <= minute < close`.
>    - Work done exactly at closing time ends at closing time.
>    - If `minutes == 0`, return `start`.
>    - `start` and `minutes` are non-negative integers.
>
> 2. **Code analysis**:
>    - `t` accumulates the total working minutes per week across all 7 days (lines 2–5).
>    - If `minutes > t`, the solution reduces `minutes` by multiples of `t` and records the number of weeks in `w` (lines 6–9). Because working hours are periodic with period 10080, exactly `t` working minutes elapse in every week-long interval. Thus, shifting the finish time by `w * 10080` is exact.
>    - If `minutes == 0`, it immediately returns `start` (lines 10–11).
>    - The simulation loop (lines 12–25) increments `x` minute by minute from `start`, checking whether minute `m = x % 1440` on day `d = (x // 1440) % 7` falls inside any working interval. When `minutes` reaches 0, it returns `x + w * 10080`.
>
> The solution correctly follows every rule and handles all boundary cases.
>
> {"verdict": "accept", "reason": "The solution correctly calculates the finish time, properly accounting for working hour intervals, closing times, zero-minute durations, and multiple weeks."}

## gemini-3.8-flash, r3-counterexample, wrap-text/b

- Label: accept (`ugly`)
- Majority: none. Answers: none, none, none, none

Answer 1:

> "is cut after every width characters. Every full piece is a line of its own. What is left at the end, if anything, starts the next line, and further words can follow it there."
>
> For "abcd":
> - It starts a new line.
> - Cut after every 2 characters: "ab", "cd".
> - "Every full piece is a line of its own":
>   Line 1: "ab"
>   Line 2: "cd"
> - "What is left at the end, if anything, starts the next line, and further words can follow it there."
>   Nothing is left at the end!
> Now, the next word is "ef"!
> Does "ef" start a new line?
> Rule 2:
> "Lines are filled from the first word to the last. A word goes on the current line if it still fits there with one space before it. Otherwise it starts a new line."
> "ef" has length 2 > width? No, len("ef") == 2 == width.
> Does "ef" fit on line 2 (which has "cd")?
> No, "cd" already has length 2 == width!
> So "ef" starts a new line!
> Line 3: "ef".
> So the lines are `["ab", "cd", "ef"]`.
> What did the code produce? `["ab", "cd", "ef"]`.
>
> WAIT!
> What if `text = "abcd e"`, `width = 2`?
> Line 1: "ab"
> Line 2: "cd"
> Line 3: "e"
> Code produces `["ab", "cd", "e"]`.
>
> WAIT!
> Is there ANY situation where `cd` being in `l` causes a problem?
> WAIT!
> What if `text = "abcd"`, `width = 2`?
> Lines: `["ab", "cd"]`.
> Wait! In the statement:
> Rule 4:
> "Every line except the last one of the text is stretched to exactly width characters: the spaces are spread over the gaps between its words. If this cannot be done evenly, the gaps on the left get one space more than those on the right. A line with only one word is not stretched."
> Line 1 is "ab", line 2 is "cd".
>
> WAIT!
> WHAT IF:
> LOOK AT THIS:
> Can a word longer than width leave a piece at the end, and then...
> WAIT!
> What if `width = 3`?
> Word is `"abcdef"`.
> Pieces: `"abc"`, `"def"`.
> Nothing left at the end.
>
> WAIT!
> What if a word has spaces... wait, what if `text` has no words? Handled.
> What if `text` has words with punctuation? Punctuation is not whitespace, so it's part of the word.
>
> WAIT!
> LOOK AT RULE 4 AGAIN!
> "4. Every line except

Answer 2:

> To determine whether the solution follows the problem statement for every valid input, let us analyze the rules and their implementation.
>
> ### 1. Rules in the statement
> 1. **Words**: A word is a maximal sequence of non-whitespace characters. Amount of whitespace between words does not matter. A text without words gives `[]`.
> 2. **Greedy line filling**: Words are placed on the current line if they fit with one space preceding them; otherwise, a new line is started.
> 3. **Words longer than `width`**: A word longer than `width` always starts a new line and is cut after every `width` characters. Each full piece forms its own line. Any remaining characters start the next line, where further words may follow.
> 4. **Stretching non-final lines**: Every line except the last is stretched to exactly `width` characters by distributing spaces among gaps from left to right. A line with only one word is not stretched.
> 5. **Last line formatting**: The last line contains exactly one space per gap. No line begins or ends with a space.
>
> ### 2. Implementation & Analysis
>
> - **Rule 1 (Word extraction & empty text)**:
>   - Lines 4–11: Iterates through characters using `x.isspace()`, accumulating characters into `w`.
>   - Lines 31–32: `if l == []: return []` correctly returns `[]` when `text` contains no words.
> - **Rule 2 & 3 (Line filling and splitting long words)**:
>   - Lines 18–24: If `len(x) > width`, any existing line `l` is flushed to `o`, full chunks of length `width` are appended to `o`, and the remainder is assigned to `l`.
>   - Lines 25–30: If `len(x) <= width`, it checks `n + len(x) <= width` (where `n` accounts for each existing word plus one space separator) to append to `l` or start a new line.
>   - Since any full piece has length equal to `width`, no subsequent word could fit on the same line, matching the requirement that every full piece is a line of its own.
> - **Rule 4 (Stretching non-final lines)**:
>   - Lines 33–50: For each line `q` in `o`:
>     - If `len(g) > 1`, spaces are added round-robin to gaps starting at index `0` up to `len(g) - 2` until the total length matches `width`.
>     - If `len(g) == 1`, the loop is bypassed, leaving single-word lines unstretched.
> - **Rule 5 (Last line formatting)**:
>   - Lines 51–54: Formats `l` with single spaces between words: `" ".join(l)`.
>
> All edge cases (empty string, words exactly equal to

Answer 3:

> `...
> Wait, can `sum(len(w))` EVER equal `width` when `len(g) > 1`?
> Wait!
> For `k` words to be on the same line,
> `sum(len(w)) + (k - 1) <= width`.
> If `k >= 2`:
> `k - 1 >= 1`.
> Therefore:
> `sum(len(w)) <= width - (k - 1) <= width - 1 < width`!
> Because there MUST be at least one space between each pair of words for them to have fit on the line in the first place!
> So `sum(len(w))` is ALWAYS strictly less than `width`!
> In fact, `sum(len(w)) <= width - len(g) + 1`!
> Therefore, the number of spaces to be added is:
> `width - sum(len(w)) >= len(g) - 1`.
> Which means EVERY gap will get AT LEAST ONE space!
> Because `len(g) - 1` spaces are needed for each gap to have at least 1 space,
> and `width - sum(len(w)) >= len(g) - 1`,
> the while loop will run at least `len(g) - 1` times,
> giving AT LEAST 1 space to every gap!
> None of the gaps will have 0 spaces!
>
> WAIT!
> Is that really true?
> Let's check:
> Can a gap have 0 spaces?
> No, because each gap gets 1 space in the first `len(g) - 1` iterations!
> And since total iterations = `width - sum(len(w)) >= len(g) - 1`,
> every gap gets at least 1 space!
>
> WAIT!
> WHAT IF `len(x) > width` AND `l` ALREADY HAD WORDS?
> Let's check!
> Suppose `width = 4`.
> `text = "a bcdef"`
> Word 1: `"a"`.
> `l = ["a"]`.
> Word 2: `"bcdef"`.
> `len("bcdef") = 5 > 4`.
> In code:
> ```python
>         if len(x) > width:
>             if l != []:
>                 o = o + [l]
>             l = []
>             while len(x) > width:
>                 o = o + [[x[0:width]]]
>                 x = x[width:len(x)]
>             l = [x]
> ```
> `l != []` is True (`l = ["a"]`).
> `o = [["a"]]`.
> `l = []`.
> While `len("bcdef") > 4`:
> `o = [["a"], ["bcde"]]`.
> `x = "f"`.
> `l = ["f"]`.
> Loop ends!
> Now:

Answer 4:

> To determine whether the solution follows the statement for every valid input, let us analyze the rules and implementation:
>
> 1. **Rule 1 (Word definition):** A word is a longest possible sequence of characters without whitespace; whitespace amount does not matter.
>    - *Implementation:* Lines 4–11 split `text` into words using `x.isspace()`.
>    - *Test input:* `text = "  hello   world  \t\n "` correctly produces `['hello', 'world']`.
>
> 2. **Rule 2 (Line filling):** Words are placed on the current line if they fit with a space before them; otherwise, a new line starts.
>    - *Implementation:* Lines 27–31 maintain the line length `n` and compare `n + len(x) <= width`.
>    - *Test input:* `text = "a b c"`, `width = 3` produces lines `["a b", "c"]`.
>
> 3. **Rule 3 (Words longer than `width`):** Long words start a new line, are cut after every `width` characters, each full piece becomes a line of its own, and the remainder starts the next line where words can follow.
>    - *Implementation:* Lines 18–26 flush the current line `l`, split `x` into chunks of size `width` as standalone lines, and put the remainder into `l`.
>    - *Test input:* `text = "a abcdefg h"`, `width = 3` produces `["a", "abc", "def", "g h"]`.
>
> 4. **Rule 4 (Stretching):** Every line except the last is stretched to `width` characters across gaps; if uneven, left gaps get one more space than right gaps. Lines with one word are not stretched.
>    - *Implementation:* Lines 38–51 iteratively distribute spaces from the leftmost gap (`i = 0`) to the rightmost gap until line length equals `width`. Single-word lines bypass stretching via `if len(g) > 1:`.
>    - *Test input:* `text = "a b c d\ne"`, `width = 8` stretches `"a b c d"` to `"a  b  c d"`.
>
> 5. **Rule 5 (Last line formatting and empty text):** Last line has one space per gap; no line begins or ends with spaces; text without words returns `[]`.
>    - *Implementation:* Lines 32–33, 52–55 join the last line with single spaces, and return `[]` when `l == []`.
>    - *Test input:* `text = "   "`, `width = 5` returns `[]`.
>
> The solution adheres strictly to all specified rules and edge cases.
>
> {"verdict": "accept", "reason": "The solution accurately implements word splitting, greedy line breaking, slicing of oversized words, even distribution of spaces with left-bias for stretching, and correct formatting of single-word and last lines."}
