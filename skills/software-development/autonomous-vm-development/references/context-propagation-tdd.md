# Scoped context-propagation TDD

## Behavioral seam

For a service that passes external context to a semantic decision runner, exercise the public command with injected external gateway and decision runner. Keep feature extraction and classification plumbing real; mock only side-effect boundaries. Assert the exact consumer request field, including all supplied metadata. A successful final classification alone cannot prove the runner saw the missing context.

1. Read existing tests and capture dirty state before edits. Honor the file allowlist; do not repair upstream modules owned by another worker.
2. Trace the producer's output vocabulary and date representation before constructing fixtures.
3. First RED: supply a target-date prescription plus a same-date completed activity and neighboring-date prescriptions; expect only the exact target object at the runner boundary.
4. GREEN: minimally recognize the producer's actual prescription type, retaining existing compatible types unless explicitly asked otherwise.
5. If timestamp-shaped dates are required, add that case only after the first green. Observe its own RED, then normalize the comparison consistently with the producer. Preserve the original context object; do not convert calendar dates through timezones unnecessarily.
6. Add absence guards: empty calendar and calendar containing only completed/wrong-date entries should produce the existing explicit no-plan representation. Passing guards prove preserved behavior, not additional RED cycles.
7. Run the scoped regression suite and typecheck after the final edits. Report command, actual counts, exit code, and warnings separately.

## Concrete AlphaRunner seam

`GarminGateway.fetchContext` emits `activity` and `fbtAdaptiveWorkout` items. The service previously selected only `workout`/`adaptiveWorkout`. At `createCoachServices` → `analyze-run` → `classifyWorkout`, assert `request.state.plan` equals `[targetAdaptiveItem]`; when none matches, assert it is explicitly `[]`. Date-only calendar entries are the primary fixture. Timestamp entries can be compared using `String(item.date).slice(0, 10)` against the validated target date, matching the gateway's date-prefix convention. No live model is needed to prove propagation; unknown-choice fixture responses satisfy the decision contract without inventing semantic conclusions.

## Vitest and pnpm recipes

For a package whose `test` script is `vitest`:

```sh
pnpm run test --run --config /dev/null src/lib/coach/__tests__/service.test.ts src/lib/coach/__tests__/service-scope.test.ts
pnpm exec tsc --noEmit
```

Use config isolation only for plain backend tests that do not require aliases, plugins, or setup files, when the default application Vite config adds unrelated startup behavior. This is a narrow unit-test gate, not a replacement for application integration/build checks. `/dev/null` avoids writing an out-of-scope config file on Linux. When configuration changes are authorized, do not leave this diagnostic bypass as the permanent test workflow: a minimal dedicated Vitest config should allow the standard package command to finish cleanly without application-server plugin startup. See `canonical-verification-and-safe-repairs.md`. Inspect the echoed runner command and actual discovered test files: `pnpm run test -- --run ...` can leave a literal `--` in the Vitest invocation and unintentionally run the full suite/default config.

Array fixtures in `it.each` are positional argument rows. To pass a calendar array as one value, use:

```ts
it.each([{calendar: []}, {calendar: distractors}])('keeps no plan explicit (%j)', async ({calendar}) => {
  // inject calendar, exercise service, assert runner state
})
```

Fixture-shape TypeErrors are test scaffolding failures, not behavioral RED. Repair the fixture, not production code. For later verification-only notices, rerun a fresh direct package-script command, read the result, and do not reopen implementation or release scope merely because a tracker requested fresh evidence.
