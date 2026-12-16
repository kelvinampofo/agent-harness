---
name: type-discipline
description: Use for type-safe changes in TypeScript or Python, including data models, signatures, input validation, type errors, casts and suppressions.
---

# Type discipline

Use types to rule out invalid states, mismatched values and unhandled variants.

- Reuse existing types and derive them from the authoritative schema. Parse external input at the boundary with the project's schema library.
- Keep exported signatures stable unless the task covers their callers.
- Run the type check and record existing errors. Start at input boundaries and shared types. Fix one module or error class at a time, preserve behaviour and rerun the check. Review the diff for type escapes and fix new errors.
- Report what the types now reject, the check result, bugs exposed and any remaining errors or type escapes.

## TypeScript

- Run `npx tsc -b --noEmit` from the relevant `tsconfig.json` directory. Plain `tsc --noEmit` can pass without checking referenced projects. On a clean Next.js checkout, run `npx next typegen` first.
- Use discriminated unions with fields valid for each variant. Check exhaustiveness with `satisfies never`. Apply `Partial` or `Pick` to variants individually when their discriminants must stay linked to their fields.
- Brand IDs, units or validated strings when a swap could cause a bug. Keep the cast in the validating constructor.
- Treat external input as `unknown`, including results from `JSON.parse` and `response.json()`. Verify type predicates as carefully as casts.
- Inspect `any`, double casts, `@ts-ignore`, `@ts-nocheck` and `@ts-expect-error` before removing them. Some document tool limitations or test type guarantees.
- Test a specific type guarantee with a reasoned `@ts-expect-error`. In Vitest, use a `.test-d.ts` file and run `vitest run --typecheck`. Prefer `@ts-expect-error` to `@ts-ignore` because it fails when the error disappears.
- Inspect effective settings with `npx tsc -p tsconfig.json --showConfig`. `strict` leaves indexed access unchecked without `noUncheckedIndexedAccess`. Try `npx tsc -p tsconfig.json --noEmit --noUncheckedIndexedAccess` before enabling that option. Point `-p` at the referenced project in a solution build. Enable the option once its errors are gone.

## Python

Use the project's type check. Otherwise, run `ty check` from the project root or `uvx ty check path/to/script.py` for a standalone script. Use the project's Python environment for third-party imports.
