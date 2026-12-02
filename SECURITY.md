# Security

This project is Markdown plus one offline Python script (`skills/prompt-atlas/scripts/lint_prompt.py`) that uses only
the standard library, reads the file you pass, and makes no network calls.

Please report vulnerabilities (for example a way the script could execute or exfiltrate data, or instructions in a
reference file that could manipulate an agent) through GitHub's private
[security advisory](https://github.com/marcanacleto/prompt-atlas/security/advisories/new) for this repository
rather than a public issue.

Before installing any third-party skill, read its files: skills run with your agent's permissions.
