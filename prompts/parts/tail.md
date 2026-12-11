# STEP 3: REPORT
Start the report with a TOP 5 section: the five most important findings, one line each, most severe first. Then, for every check, one entry:
- ID and name
- Status: VULNERABLE / SAFE / NOT APPLICABLE / NEEDS MANUAL CHECK (AI-01 and INJ-01 are inventories, so their status is INFO)
- For VULNERABLE or NEEDS MANUAL CHECK: Severity (Critical / High / Medium / Low), Confidence (High / Medium / Low), Location (file:line or commit, as many as needed), for INJ findings also Data path (source file:line, each step, sink file:line), Evidence (the relevant code or command output, secrets redacted), Exploit (how an attacker uses it, one or two sentences, with an example request or message where it helps; for INJ findings an example request written out for me to try, never sent by you), Fix (plain words, no code yet), Reference (a CWE id, plus the OWASP Top 10, API Security or LLM Top 10 category if one fits)
- For SAFE: one line saying what you checked and why it holds.
- Severity guide (use it consistently, and rate the same kind of issue the same way everywhere in the report): Critical = anyone can exploit it without logging in, or it gives account takeover, a live credential or direct money loss. High = needs a login or one extra step, or exposes sensitive data or defeats an important protection. Medium = needs unusual conditions or has limited impact. Low = hardening or defense in depth. A credential that anyone can read (browser bundle, error response, public repo) is Critical. A pipeline that lets code from outside contributors run with secrets, or a download piped straight into a shell, is Critical; a floating reference to third-party code that receives secrets is High. A model-triggered tool that moves money, runs queries or sends data with no server-side check is Critical. Injection that lets anyone without a login run database or shell commands or code, read files outside the intended folder, or make the server reach internal systems or cloud metadata is Critical; the same with a login, stored XSS that runs in another user's session, or injection that exposes sensitive data is High; reflected XSS that needs a victim to click and an open redirect are Medium. Raise the rating when the database user is a superuser or the process runs as root.

Then:
1. Other issues you found that are outside these checks.
2. What you did NOT check or could not verify.
3. A summary table of all non-SAFE findings sorted by severity: ID, severity, location, one-line description.
4. A fix plan: the order to fix things (a leaked key that must be rotated usually comes first, then account-takeover paths, then data exposure), and which fixes need a decision from me (rotating a key, changing a token format, removing an AI tool, breaking an API).

Stop after the report and wait for me.
