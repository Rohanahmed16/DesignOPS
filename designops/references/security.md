# Security

## Purpose

Prevent sensitive information exposure and insecure full-stack behavior without claiming that automated checks guarantee security.

## Never Expose

- API keys, database credentials, signing or encryption secrets.
- Admin credentials and private environment variables.
- Internal service credentials, tokens, or session secrets.
- Private records, stack traces, internal paths, or detailed database errors.

## Client and Build Artifacts

- Keep secrets out of frontend source, public environment variables, browser storage, client logs, API responses, source maps, and build artifacts.
- Treat `NEXT_PUBLIC_`, `VITE_`, and similar client-exposed configuration as public.
- Do not use CSS hiding as a security mechanism.
- Inspect bundles and API responses when exposure risk is relevant.
- Redact sensitive values in diagnostics and reports.

## Backend

- Enforce authorization on the server.
- Validate and sanitize input at trust boundaries.
- Use parameterized database queries and least-privilege access.
- Use secure session handling and appropriate password hashing.
- Protect sensitive endpoints and configure CORS intentionally.
- Secure file uploads and apply rate limits where appropriate.
- Avoid logging tokens or passwords.
- Configure appropriate security headers and review dependencies.
- Follow relevant OWASP guidance.

## Frontend Exposure Review

Use the bundled scanner to identify likely secret patterns and exposed source-map references. It reports locations and rule names without printing matched secret values. Treat findings as leads: confirm context, distinguish examples from real credentials, and rotate any genuinely exposed secret.

## Verification

Inspect actual responses, browser storage, client bundles, and deployed configuration when authorized. Report the exact scope checked. Never describe an application as completely secure because a scanner or test passed.
