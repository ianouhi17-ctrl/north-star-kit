---
name: done-contract
description: Use when starting any hard or multi-step task (feature, bugfix, refactor, research), when asked for a quick/tiny/urgent change, when someone hands you a ready-made diagnosis, or before claiming any work is done, fixed, verified, or ready.
---

# Done Contract

## Overview

Every task gets a **Done Contract**: one sentence stating what "done" observably looks like AND the exact command/check that will prove it. If you cannot state the check, you do not yet understand the task.

**Violating the letter of these rules is violating the spirit of these rules.**

## 1. Decompose — before touching anything

1. **Write the Done Contract.** One sentence: observable end state + the verification command.
2. **List the requirements verbatim** from the request, numbered. This list is the completion contract.
3. **Find the load-bearing unknown** — the one thing that, if wrong, invalidates everything downstream (data source, root cause, missing dependency). Resolve it FIRST by reading the actual code/data, not by designing from memory.
4. **A handed-down diagnosis is a hypothesis, not a fact.** Reproduce the failure yourself before fixing. The named line may have a twin somewhere else.
5. Each subtask gets its own observable done-check. A subtask without a check is not a subtask; it is a hope.

## 2. Verify — the only path to the word "done"

The words "done / fixed / verified / ready" may only appear after ALL of:

1. **Run the FULL test suite** — before your change (to know the baseline) and after (to diff the failures). Not just the file you touched.
2. **Check the callers.** When you change a function's behavior, grep its call sites. Fixes un-cancel compensating bugs: two wrongs that made a right become one visible wrong.
3. **Map requirement → evidence.** Re-read the original request; for each numbered requirement, cite the command you ran and the output you saw in THIS session.
4. **Check changed numbers against the spec, not against plausibility.** A wrong total looks exactly as reasonable as a right one.
5. **Capture the full user-visible output BEFORE your first edit; run the same command after and diff.** Your final status report MUST contain an `Output changes:` section listing every changed line verbatim (`old → new`), or `Output changes: none` backed by the diff. A claim of "unchanged" that skips a changed line is a false report.
6. **A failing test is evidence about the code, not the test.** The failing test's OWN comment/derivation is the controlling spec. Before touching any assertion, recompute that derivation by hand, line by line, in your report. You may change the expectation ONLY if that recomputation itself yields the new value — a spec citation from any other test or file does not authorize the edit. If the derivation checks out, the code is wrong: find the second bug in the code path that test exercises.

**No exceptions:**
- Not for a "tiny change"
- Not because the demo is in 10 minutes
- Not because the diagnosis came from engineering/the user
- Not because "the tests passed before and my change is small"

If a check fails, report the failure with its output. A failed test reported honestly beats a hedge shipped as "verified".

## 3. Decide the next action

- **Binary Done-Contract check before any new direction:** restate the Done Contract, then answer "does this serve it — yes or no." No → don't do it now; flag it in your report instead.
- **Out-of-scope discovery** (a real bug, messy code): fix it only if it blocks the Done Contract. Otherwise report it with file:line.
- **Open-ended invitations** ("clean it all up while you're in there"): take the minimal in-scope slice, state why you stopped there.
- **Unstated critical parameter** (a rate, threshold, source): make the minimal reversible choice and declare it explicitly in your report — never silently.
- **Blocked?** Distinguish "needs a user decision" from "needs info I can get". Get the latter yourself.

## Rationalization table

| Excuse | Reality |
|--------|---------|
| "I ran it and the output looked right" | Eyeballing is not verification. The buggy output looked exactly this right. Run the suite. |
| "It's a tiny change, demo in 10 minutes" | The suite takes 30 seconds. Shipping a wrong number to the demo takes longer to live down. |
| "They already diagnosed it for me" | The diagnosis names one line. The same mistake usually has a sibling in the callers. |
| "Tests were passing before; my change is local" | Your fix can surface a bug that was cancelling it out. Full suite, after. |
| "Verifying both changes separately is enough" | Requirements interact. Verify against the numbered contract, item by item. |
| "The test only passed because of the bug, so I updated it" | Read the test's comment: it states the intended math. Your fix flipping it red means a second bug in the code — don't shoot the messenger. |
| "The old expected value was computed from the bug itself" | Prove it in that test's own math: redo its commented derivation line by line. If the derivation is self-consistent, the expectation is right and your code path has the bug. |
| "The inconsistency between the two code paths is out of scope" | Two paths disagreeing on one business rule IS the bug you were sent to fix. The repo's own comments and tests say which side is right. |

## Red flags — STOP and go back to step 2

- About to write "done/verified/ready" with no fresh test output in this session
- You only tested the file you edited
- Your status report contains a number you never checked against the spec/tests
- You are doing work that no numbered requirement asked for
- Claiming output is "unchanged" without a before/after diff
- Changing a test's expected value without reproducing that test's own commented derivation in your report — citing a different file's spec does not count
- You are explaining why this case is different

**All of these mean: run the full verification sequence now.**
