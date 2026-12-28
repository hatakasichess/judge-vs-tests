# Cases to read

Built by `python -m jvt report`. Do not edit.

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
