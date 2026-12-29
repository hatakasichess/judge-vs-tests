# Cases to read

Built by `python -m jvt report`. Do not edit.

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
