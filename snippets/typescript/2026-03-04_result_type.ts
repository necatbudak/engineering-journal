export type Result<T, E = Error> =
  | { ok: true; value: T }
  | { ok: false; error: E };

export function attempt<T>(fn: () => T): Result<T, string> {
  try {
    return { ok: true, value: fn() };
  } catch (error) {
    return { ok: false, error: (error as Error).message };
  }
}
// Reviewed 2026-03-04
