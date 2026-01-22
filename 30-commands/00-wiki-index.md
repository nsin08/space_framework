# Slash Commands Wiki

Welcome to the Slash Commands documentation. This wiki provides guides, specifications, and examples for using and implementing slash commands in the space_framework.

## 📚 Documentation Structure

### User Guides
- [Quick Start: Using Slash Commands](01-user-guide.md) — For all users
- [PM Guide: Workflow Commands](02-pm-guide.md) — For Product Owners
- [Implementer Guide: Work Commands](03-implementer-guide.md) — For Developers
- [Reviewer Guide: Review Commands](04-reviewer-guide.md) — For Reviewers
- [CodeOwner Guide: Administrative Commands](05-codeowner-guide.md) — For CodeOwners

### Technical Specifications
- [Command Taxonomy](10-command-taxonomy.md) — All commands, categories, parameters
- [Role-Based Access Control (RBAC)](11-role-matrix.md) — Who can execute what
- [Command Schema](12-command-schema.md) — YAML structure for command definitions
- [Error Handling & Messages](13-error-patterns.md) — Standardized error responses
- [Role, Workflow & Template Integration](03-role-workflow-template-integration.md) — How /commands fit into space_framework

### Design & Architecture
- [Architecture Overview](../SLASH_COMMANDS_ARCHITECTURE.md) — Full technical paper (in .context/project/)
- [Implementation Guide](20-implementation-guide.md) — Step-by-step implementation
- [Security Considerations](21-security.md) — Authentication, authorization, input validation

### Examples & Troubleshooting
- [Common Workflows](30-workflows.md) — Step-by-step examples (PM approves → Dev implements → Review → Release)
- [Troubleshooting](31-troubleshooting.md) — FAQ and common errors
- [Performance & Scaling](32-performance.md) — Rate limits, caching, optimization

---

## 🎯 Quick Reference

### Most Common Commands

```
/help                           # See all available commands
/ready                          # Move issue to Ready state
/done                           # Move issue to Done state
/assign @user                   # Assign issue to user
/label type:story status:ready  # Apply labels
```

### Command Categories

| Category | Purpose | Example |
|----------|---------|---------|
| **State Machines** | Move through workflow | `/ready`, `/in-progress`, `/done` |
| **Assignment** | Assign work | `/assign @alice` |
| **Classification** | Labels & metadata | `/label type:story /estimate 8` |
| **Meta** | Info & help | `/help`, `/status`, `/history` |
| **Management** | Close, lock, move | `/close`, `/move column-name` |

---

## 🔐 Access Control Quick Reference

**Can execute most commands**: PM, Architect, CodeOwner  
**Can execute development commands**: Implementer, Reviewer  
**Can execute administrative commands**: CodeOwner only (e.g., `/deploy`, `/release`)  

See [Role Matrix](11-role-matrix.md) for full details.

---

## 🚀 Getting Started

### For End Users
1. Go to [Quick Start: Using Slash Commands](01-user-guide.md)
2. Find your role guide (PM / Implementer / Reviewer / CodeOwner)
3. Try a command on a test issue

### For Architects/Implementers
1. Read [Architecture Overview](../SLASH_COMMANDS_ARCHITECTURE.md)
2. Review [Command Taxonomy](10-command-taxonomy.md)
3. Follow [Implementation Guide](20-implementation-guide.md)

### For Governance/Framework Designers
1. Review [RBAC Model](11-role-matrix.md)
2. Understand [Security Model](21-security.md)
3. See integration with [space_framework Rules](../../20-rules/)

---

## 📋 Table of Contents by Role

### 👔 Product Owner
- [PM Guide](02-pm-guide.md)
- [Workflow Examples](30-workflows.md#pm-workflow)
- [Command Reference: State Machine](10-command-taxonomy.md#state-machine-commands)

### 👨‍💻 Implementer / Developer
- [Implementer Guide](03-implementer-guide.md)
- [Workflow Examples](30-workflows.md#implementer-workflow)
- [Command Reference: Work Commands](10-command-taxonomy.md#assignment-commands)

### 👀 Reviewer
- [Reviewer Guide](04-reviewer-guide.md)
- [Workflow Examples](30-workflows.md#reviewer-workflow)
- [Command Reference: Review Commands](10-command-taxonomy.md#integration-commands)

### 🔐 CodeOwner
- [CodeOwner Guide](05-codeowner-guide.md)
- [Security Considerations](21-security.md)
- [Command Reference: All Commands](10-command-taxonomy.md)

---

## 🔗 Integration Points

Slash commands integrate with:

- **Framework Rules**: [Rule 01: State Machine](../../20-rules/01-state-machine.md), [Rule 02: Definition of Ready](../../20-rules/02-definition-of-ready.md), [Rule 05: Approval Gates](../../20-rules/05-approval-gates.md)
- **Enforcement**: [70-enforcement/18-command-parser.yml](../../70-enforcement/18-command-parser.yml)
- **Role Definitions**: [10-roles/](../../10-roles/)
- **Label Taxonomy**: [Rule 12: Label Taxonomy](../../20-rules/12-label-taxonomy.md)

---

## 📊 Command Statistics

| Metric | Current | Target (Month 1) |
|--------|---------|------------------|
| Total Commands | 9 | 5 (Phase 1 MVP) |
| Command Usage/Week | N/A | > 50 |
| Success Rate | N/A | > 95% |
| User Adoption | 0% | 80% |

---

## 🐛 Report Issues

Found a bug or have a suggestion? 
- File an issue on [GitHub Issues](https://github.com/nsin08/space_framework/issues)
- Tag with `component:slash-commands`
- Reference this wiki

---

## 📝 Contributing

To contribute to this wiki:
1. See [Implementation Guide](20-implementation-guide.md) for technical setup
2. Follow [space_framework Rules](../../20-rules/)
3. Create a feature PR with updates to /wiki
4. Request review from @architect

---

## 📞 Support

- **Questions about a command**: `@mention-bot /help command-name`
- **Permission denied?** See [Troubleshooting: Permission Issues](31-troubleshooting.md#permission-denied)
- **Command not working?** See [Troubleshooting: Common Errors](31-troubleshooting.md)
- **Contact**: Ping @nsin08 (CodeOwner) or @sachshar (PM)

---

## 📚 Related Documentation

- [space_framework README](../../README.md)
- [Quick Start Guides](../../00-quick-start/)
- [Governance Rules](../../20-rules/)
- [Architecture Decision Records](../)

---

**Last Updated**: January 22, 2026  
**Version**: 1.0 (Planning Phase)  
**Status**: In Active Development

