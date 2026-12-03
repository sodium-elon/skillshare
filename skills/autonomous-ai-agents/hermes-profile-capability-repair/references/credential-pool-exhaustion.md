# Per-profile credential pool exhaustion

## Symptom

A specialized profile (e.g. `coder`) fails every LLM call with `401 token expired` or `429 insufficient balance`, but the **default** profile using the exact same API key works fine.

## Root cause

Each Hermes profile has its **own** `auth.json` credential pool:

- `~/.hermes/auth.json` — default profile pool
- `~/.hermes/profiles/<profile>/auth.json` — per-profile pool

When a provider returns 429/401, Hermes marks that credential entry as `exhausted` in the **current profile's** pool with a cooldown timer. The key itself is valid — it's the pool state that blocks calls. The same key in another profile's pool may still be marked `ok`.

## Diagnostic recipe

1. **Check the failing profile's auth list:**
   ```bash
   hermes --profile <profile> auth list
   ```
   Look for `rate-limited (429)` or `exhausted` status on the provider.

2. **Inspect the profile's auth.json directly:**
   ```python
   import json, os
   path = os.path.expanduser(f"~/.hermes/profiles/<profile>/auth.json")
   with open(path) as f:
      auth = json.load(f)
   for provider, creds in auth.get("credential_pool", {}).items():
      for c in creds:
         print(f"{provider} #{c.get('label')}: last_status={c.get('last_status')} "
               f"err={c.get('last_error_code')} base={c.get('base_url')}")
   ```

3. **Compare with default profile:**
   ```bash
   hermes auth list
   ```
   If the same provider shows `ok` here, it's a pool-lock, not a real key issue.

4. **Test the key directly** to distinguish pool-lock from a real provider block:
   ```bash
   curl -s -H "Authorization: Bearer $KEY" \
     https://api.<provider>/v1/chat/completions \
     -H "Content-Type: application/json" \
     -d '{"model":"<model>","messages":[{"role":"user","content":"hi"}],"max_tokens":5}'
   ```
   - `200` → key works, pool-lock confirmed
   - `429 insufficient balance` → real account issue, reset won't help
   - `401 token expired` → key actually expired

## Fix

```bash
hermes --profile <profile> auth reset <provider>
```

This clears the exhausted/cooldown state in that profile's pool. No key rotation needed if the key still works.

## Also check: base_url mismatches

Credentials in the pool carry a `base_url` field. A manually-added credential may point to a different endpoint path than the env-derived one (e.g. `/api/coding/paas/v4` vs `/api/paas/v4`). Both can coexist in the pool — one may work while the other doesn't. Inspect `base_url` on each credential entry when debugging.

## Real case

- `coder` profile on `zai` / `glm-5.2` — every call returned `401 token expired or incorrect`
- Default profile on the same `zai` key — working fine
- Root cause: `coder`'s `auth.json` had the `zai` credential marked `exhausted` with `last_error_code: 429`
- Default's `auth.json` had the same key fingerprint marked `last_status: ok`
- Fix: `hermes --profile coder auth reset zai`
