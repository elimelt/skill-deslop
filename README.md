# Skill Template

A meta-skill and GitHub template for creating and publishing portable [Agent Skills](https://agentskills.io).

## Use it with an agent

Install the meta-skill:

```bash
npx skills add elimelt/skill-template --skill skill-template
```

Then ask your agent:

> Use skill-template to create and publish a skill that reviews database migrations for production risks.

The skill guides the agent through scoping the workflow, creating a repository from this template, writing the skill, validating it, and publishing it to GitHub. It separates local creation from remote publishing so the agent only creates or pushes a repository when you ask it to.

## Use it manually

1. Select **Use this template** on GitHub and create a new repository.
2. Clone the new repository.
3. Initialize the skill:

   ```bash
   python3 scripts/init_skill.py my-skill \
     --description "Explain what the skill does and when an agent should use it."
   ```

4. Replace the generated instructions in `skills/my-skill/SKILL.md` with the workflow the agent should follow.
5. Add `scripts/`, `references/`, or `assets/` inside the skill directory only when the workflow needs them.
6. Validate the skill:

   ```bash
   ./scripts/validate.sh
   ```

The validator uses the reference implementation of the open Agent Skills specification. Pull requests and pushes to `main` run the same check in GitHub Actions.

## Publish

Push the repository to GitHub. No package build or registry upload is required:

```bash
git add .
git commit -m "Publish my skill"
git push
```

Anyone can then install it with the open skills CLI:

```bash
npx skills add <owner>/<repo> --skill my-skill
```

Replace `<owner>/<repo>` and `my-skill` with the GitHub repository and the `name` from `SKILL.md`.

## Authoring principles

- Put both what the skill does and when to use it in the frontmatter `description`.
- Keep `SKILL.md` concise and action-oriented; agents load the entire file when the skill activates.
- Move detailed documentation to `references/` and deterministic utilities to `scripts/`.
- Test bundled scripts directly, in addition to running the format validator.
- Review third-party skills and scripts before installing or running them.

See the [Agent Skills specification](https://agentskills.io/specification) for the complete format.
