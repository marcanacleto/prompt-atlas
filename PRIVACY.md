# Privacy

Last updated: 2026-12-02

This policy covers the prompt-atlas plugin and skill (the folder `plugins/prompt-atlas`).

## What the plugin handles

prompt-atlas is a set of Markdown files that Claude reads as instructions. It works only with the text you choose to
share with Claude in the conversation, such as a prompt or an instruction file you paste or point it to.

## What it collects, stores or sends

Nothing. The plugin:

- has no code, scripts, hooks or MCP servers;
- makes no network requests and uses no connectors;
- does not store conversation content, memory or files;
- has no analytics, telemetry or tracking.

The maintainer receives no data from your use of the plugin.

How Claude itself processes your conversations is governed by Anthropic's own terms and privacy policy, not by this
plugin.

## Optional linter

The repository also contains `tools/lint_prompt.py`, which is not part of the plugin. It runs only when you start it
yourself, reads the file you pass, prints its results locally, and makes no network calls.

## Changes and contact

Changes to this policy are recorded in this file's history on GitHub. Questions:
https://github.com/marcanacleto/prompt-atlas/issues
