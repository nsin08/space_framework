# Slash Commands: Quick User Guide

**For**: All team members  
**Version**: 1.0  
**Last Updated**: January 22, 2026

---

## What Are Slash Commands?

Slash commands are shortcuts for common GitHub workflow actions. Instead of manually applying labels, changing project board columns, or following complex approval workflows, you type a command in an issue comment.

**Example**:
```
/ready
```

This single command:
- ✅ Validates that the issue meets Definition of Ready
- ✅ Applies the `status:ready` label
- ✅ Removes the `status:approved` label
- ✅ Moves the issue to the "Ready" column on the project board
- ✅ Posts a confirmation comment
- ✅ Logs the action to the audit trail

---

## Getting Started (30 seconds)

### 1. Open an Issue or PR

Go to any GitHub issue or PR in the space_framework repository.

### 2. Type a Command

In the comment box, type `/help`:

```
/help
```

Click "Comment". The system will post all available commands.

### 3. Use a Command

Pick a command and type it. For example, to assign an issue to someone:

```
/assign @alice
```

---

## Most Common Commands

### For Product Owners / Project Managers

Move issues through the workflow:

```
/approve-idea          # This idea is good → move to Approved
/ready                 # Ready for implementation → validate & move
/label type:story      # Mark as a story
/assign @alice         # Assign to implementer
/estimate 8            # 8 story points
```

### For Developers / Implementers

Work on issues:

```
/in-progress           # Start working on this issue
/request-review @bob   # Ask bob to review my PR
```

### For Code Reviewers

Review & approve work:

```
/done                  # Issue is approved, mark as done
```

### For Everyone

Get help and info:

```
/help                  # Show all commands
/help /ready           # Show help for /ready command
/status                # Show current issue state
/cc @charlie           # Mention charlie for awareness
```

---

## Command Anatomy

Every command has this structure:

```
/command-name [parameters]
```

### Example 1: No Parameters
```
/ready
```

### Example 2: One Parameter
```
/assign @alice
```

### Example 3: Multiple Parameters
```
/label type:story epic:auth status:ready
```

### Example 4: Named Parameters (Phase 2+)
```
/deploy production --auto-rollback --notify-slack
```

---

## Workflow Examples

### Example 1: PM Approves Idea

**Issue** #30: "Add slash commands"  
**State**: Idea  
**PM Action**:

```
/approve-idea This aligns with Q1 roadmap
```

**Result**:
```
✅ Issue moved to Approved
- Label added: status:approved
- Label removed: status:idea
```

---

### Example 2: Developer Starts Work

**Issue** #30: "Add slash commands"  
**State**: Ready  
**Assigned to**: @alice  
**Alice's Action**:

```
/in-progress
```

**Result**:
```
✅ Issue moved to In Progress
- Label removed: status:ready
- Label added: status:in-progress
- Branch created: alice/issue-30
```

---

### Example 3: Developer Requests Review

**PR** #100: "Implement slash commands"  
**Author**: @alice  
**Alice's Action**:

```
/request-review @bob @charlie
```

**Result**:
```
✅ Review requested from @bob and @charlie
- Both receive notifications
- PR marked for review
```

---

### Example 4: Reviewer Approves & CodeOwner Releases

**PR** #100 approved  
**CodeOwner**: @nsin08  
**Action**:

```
/done
```

**Result**:
```
✅ Issue marked as Done
- PR merged
- Label updated: status:done
```

Then:

```
/release v1.0.0
```

**Result**:
```
✅ Released in v1.0.0
- Tag created
- Release workflow triggered
```

---

## Permission Rules

Not all commands work for all people. The system enforces role-based access control.

**Your Role** is determined by:
1. GitHub Teams membership (`@org/team-role-pm`, etc.)
2. CODEOWNERS file (if you're listed there)
3. Issue assignment (if you're the assignee)

### Quick Reference

| Command | Who Can Use |
|---------|-------------|
| `/approve-idea` | PM, Architect, CodeOwner |
| `/ready` | PM only |
| `/in-progress` | Implementer (if assigned), PM, CodeOwner |
| `/done` | CodeOwner, Reviewer |
| `/assign` | PM, Architect, CodeOwner, Anyone (self) |
| `/help` | Everyone |
| `/status` | Everyone |

**Not authorized?** The command will tell you who to ask:

```
❌ Permission Denied: /ready

Your Role: Implementer
Required Roles: PM

Next Steps:
1. Ask @sachshar (PM) to run: /ready
2. Or request PM role assignment
```

---

## Error Messages

If something goes wrong, the command tells you why and how to fix it:

```
❌ Command Failed: /ready

Reason: Issue is not in Approved state
Current: Idea
Required: Approved

Next Steps:
1. Ask PM to run: /approve-idea
2. Or run: /help /ready

Try again after PM approves.
```

---

## Getting Help

### Quick Help
Type `/help` to see all commands:
```
/help
```

### Command-Specific Help
Type `/help /command-name`:
```
/help /ready
```

**Output**:
```
Command: /ready
Category: State Machine
Authorized Roles: PM, Architect
Purpose: Move issue from Approved → Ready

Syntax: /ready
Parameters: None

Example:
User: /ready
Result: Issue moved to Ready state
        Definition of Ready validated
        Labels updated

Requirements:
- Issue must be in "Approved" state
- Definition of Ready must be 100% complete

Learn more: https://github.com/nsin08/space_framework/wiki/commands#ready
```

### Ask a Human
Can't find what you need?
- Mention @nsin08 (CodeOwner)
- Ask @sachshar (PM)
- Post in #space-framework Slack channel

---

## Common Issues & Solutions

### "Command not recognized"

**Problem**: You typed `/reaady` instead of `/ready`

**Solution**: Use `/help` to see exact command names, or copy-paste from help text.

---

### "Permission Denied"

**Problem**: You're not authorized to run that command

**Solution**: Follow the recovery path in the error message. Usually you need to ask your PM or CodeOwner.

---

### "Issue is not in Ready state"

**Problem**: You tried `/in-progress` but issue is still in Approved

**Solution**: Move issue to Ready first. Ask PM to run `/ready`.

---

### "Definition of Ready incomplete"

**Problem**: You ran `/ready` but the DoR checklist isn't complete

**Solution**: Check the DoR items in the issue description. Complete any unchecked items. Then try `/ready` again.

---

## Pro Tips

### Tip 1: Chain Commands
You can type multiple commands in one comment:

```
/assign @alice
/label type:story epic:auth
/estimate 8
```

All three will execute.

### Tip 2: @Mention in Commands
Use `@me` to refer to yourself:

```
/assign @me         # Assign to myself
/audit @me          # Show my command history
/cc @me             # Mention me
```

### Tip 3: Copy From Help
When you see a command syntax in help text, copy it exactly:

```
Syntax: /label type:story epic:auth status:ready
                   ↓              ↓              ↓
                 Label 1        Label 2       Label 3
```

---

## FAQ

**Q: Can I create custom slash commands?**  
A: Not in Phase 1. We're starting with 5 core commands. Suggest new ones on [Issue #30](https://github.com/nsin08/space_framework/issues/30).

**Q: What if I make a mistake?**  
A: Every command posts a confirmation comment. If you disagree, ask a PM or CodeOwner to revert it. All actions are logged.

**Q: Do slash commands work in PRs?**  
A: Yes! They work in PR comments too. Use `/ready` in a PR to validate Definition of Ready before merge.

**Q: Can I see a history of all commands I've run?**  
A: Yes! Type `/audit @me` to see your command history.

**Q: How do I know if a command worked?**  
A: The system posts a response comment. Look for ✅ (success) or ❌ (error).

---

## Next Steps

1. ✅ Read this guide (you're done!)
2. 🔄 Try `/help` on an issue
3. 🔄 Try `/status` on an issue
4. 🔄 Try a command like `/assign @me`
5. 📖 Read role-specific guide:
   - [PM Guide](02-pm-guide.md)
   - [Implementer Guide](03-implementer-guide.md)
   - [Reviewer Guide](04-reviewer-guide.md)
   - [CodeOwner Guide](05-codeowner-guide.md)

---

## Feedback

Found a bug? Have a suggestion?
- Comment on [Issue #30](https://github.com/nsin08/space_framework/issues/30)
- Tag: `feedback:slash-commands`

---

**Version**: 1.0 (Planning Phase)  
**Last Updated**: January 22, 2026  
**Status**: In Active Development  

*This guide will evolve as features are implemented. Check back often!*

