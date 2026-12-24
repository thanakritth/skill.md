---
name: sync-develop
description: Synchronize the current working branch with the latest changes from origin/develop safely without losing uncommitted work. Use when the user asks to sync develop, update branch from develop, pull latest develop, or resolve divergence with develop branch.
---

# Sync Develop Skill

Use this skill when the user asks to sync or update their branch with `origin/develop`.

## Workflow:
1. **Check working tree status**:
   ```bash
   git status --porcelain
   ```
2. **If dirty, stash or prompt**:
   ```bash
   git stash push -m "WIP before sync develop"
   ```
3. **Fetch latest remote changes**:
   ```bash
   git fetch origin develop
   ```
4. **Merge or rebase develop into current branch**:
   ```bash
   git merge origin/develop
   ```
5. **If stashed previously, restore changes**:
   ```bash
   git stash pop
   ```
6. **Report status**:
   Show updated commit logs and confirm whether any conflict exists.
