---
description: Run the multi-agent carbon LCA screening workflow and produce Markdown, Excel, figures and scripts
agent: lca-orchestrator
---

Start the carbon LCA screening workflow for: $ARGUMENTS

Before any analysis:
1. Load the `carbon-lca-screening` skill and follow its Phase 0 intake.
2. Treat any uploaded files, file paths or pasted notes in this conversation as project inputs. If source files or a project name are missing, ask the user for them with the question tool.
3. Launch `lca-document-intake` to read the inputs, then prepare `work/00_project_brief.md` and ask the user only for missing or conflicting information.
4. Do not start specialist analysis until the user explicitly confirms the project brief.

Default deliverables are the five Markdown files, the live Excel model, figures and scripts. Do not create Word, PDF or presentation files until QA passes and the user explicitly selects those formats at the format gate.
