# Examples

## Explain Example

**Question:** "How does configuration loading work?"

```text
### Overview
Configuration loading resolves defaults, repository settings, and environment
overrides before the application constructs its runtime services.

### How It Works
The entry point calls loadConfig(), which reads the base file and applies
environment overrides in order. The resolved object is passed to createApp(),
which constructs dependencies once for the process.

### Scope and Limits
Inspected src/config.ts and src/app.ts; did not run the application or inspect
provider-specific credentials.
```

## Audit Finding Example

```text
#### High: Unbounded retries on unavailable external service

- **Confidence:** High
- **Location:** `src/network/client.ts:88` — `sendRequest()`
- **Evidence:** The retry loop has no terminal attempt count or timeout. Existing
  callers await sendRequest() directly.
- **Impact:** A permanently unavailable service can keep a request path occupied.
- **Recommendation:** Add a bounded attempt count and total deadline, and
  preserve the final error for callers.
```

## Weak Finding to Omit

```text
src/cache.ts might become a bottleneck if traffic grows significantly.
```

Omit this because it does not identify a measured or traced defect. A valid
alternative would require actual access patterns, limits, or reproduced failure.
