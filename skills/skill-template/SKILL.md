---
name: skill-template
description: Create and publish portable Agent Skills from a minimal GitHub template. Use when turning a repeatable agent workflow into a new SKILL.md package, setting up its repository, validating its structure, or publishing it for installation by other agents.
---

# Create and Publish an Agent Skill

Turn a concrete, repeatable workflow into a concise skill repository that follows the open Agent Skills format.

## 1. Define the skill

- Identify two or three realistic user requests that should trigger the skill.
- Determine the outcome, required inputs, important decisions, and completion checks.
- Choose a lowercase hyphenated name of at most 64 characters.
- Write a description that states both what the skill does and when to use it.
- Ask one concise question only when a missing choice would materially change the skill.

## 2. Create the repository

If already working in a repository created from `elimelt/skill-template`, continue there. Otherwise:

1. Confirm the repository owner, name, and visibility when they are not clear from context.
2. Create a GitHub repository from the template only when the user requested publishing or authorized remote creation:

   ```bash
   gh repo create <owner>/<repo> --template elimelt/skill-template --public --clone
   ```

   Use `--private` instead when requested.

3. For local-only creation, copy or clone the template without creating a remote repository.
4. Initialize the included skill:

   ```bash
   python3 scripts/init_skill.py <skill-name> \
     --description "<what the skill does and when to use it>"
   ```

## 3. Author the skill

Edit `skills/<skill-name>/SKILL.md`:

- Keep only `name` and `description` in frontmatter unless an optional specification field is genuinely required.
- Write the body as direct, imperative instructions for another agent.
- Include procedural or domain knowledge the agent would not reliably infer on its own.
- Keep the main file concise. Move detailed material to `references/`.
- Add deterministic or repeatedly rewritten operations to `scripts/` and test them directly.
- Put output templates and static resources in `assets/`.
- Reference bundled files with paths relative to the skill directory.
- Delete unused sections and do not create empty resource directories.

Do not add user-facing guides inside the skill directory. Keep repository usage documentation in the root `README.md`.

## 4. Validate and test

Run the repository validator:

```bash
./scripts/validate.sh
```

Fix every reported problem. Then test any bundled scripts and exercise the skill against at least one realistic request. Check that the description triggers at the right time and that the instructions produce the intended outcome without hidden context.

## 5. Publish

Publish only when the user requested it or approved the remote write:

1. Review `git status` and preserve unrelated user changes.
2. Commit the skill and push the repository.
3. Confirm that the remote repository exposes the skill:

   ```bash
   npx skills add <owner>/<repo> --list
   ```

4. Provide the repository URL and install command:

   ```bash
   npx skills add <owner>/<repo> --skill <skill-name>
   ```

If publishing is not authorized, stop after local validation and report the exact files ready to publish.
