# Slash Commands Wiki

This wiki documents the planned `/commands` feature: what commands exist, who can run them, how they integrate with the framework, and how to test them.

## Start Here

- User guide: `30-commands/01-user-guide.md`
- Architecture paper: `.context/project/SLASH_COMMANDS_ARCHITECTURE.md`

## Specs

- Command taxonomy: `30-commands/10-command-taxonomy.md`
- RBAC matrix: `30-commands/11-role-matrix.md`
- Role/workflow/template integration: `30-commands/03-role-workflow-template-integration.md`
- `/review` deep dive: `30-commands/02-review-integration.md`
- Test strategy: `30-commands/04-test-strategy.md`
- Local runner (Codex/Cline): `30-commands/05-local-agent-runner.md`

## Integration Points

- Framework rules: `20-rules/01-state-machine.md`, `20-rules/02-definition-of-ready.md`, `20-rules/03-definition-of-done.md`, `20-rules/12-label-taxonomy.md`
- Enforcement today: `70-enforcement/*` (label/event driven; no `/command` parser yet)
- Planned: `70-enforcement/18-command-parser.yml` (comment parser entrypoint)

## Contributing

- Update docs under `30-commands/`
- Keep labels aligned to `state:*` and `type:*` (Rule 12)
- Keep role semantics aligned to `10-roles/*` + Rule 01 owners
