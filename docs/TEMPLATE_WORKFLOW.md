# Template Workflow Guide

🔄 **Managing Template Improvements and Project Backlog Integration**

## Repository Architecture

```
📦 Template Repository (agent-ghostwriter-template)
├── 🏗️  Core SOLID architecture
├── 🧪 Testing framework  
├── 🔧 Development tooling
└── 📚 Generic documentation

📦 Project Repository (agent-ghostwriter) 
├── 🎯 Specific AI features
├── 🚀 Project customizations
├── 📊 Business logic
└── 🔗 Template ancestry tracking
```

## Workflow Strategies

### 1. **Cherry-Pick Strategy** (Recommended)

**For architectural improvements, bug fixes, tooling updates:**

```bash
# Step 1: Add template as remote (if not already done)
git remote add template https://github.com/danieldekay/agent-ghostwriter-template.git

# Step 2: Fetch latest template changes
git fetch template

# Step 3: Review template commits
git log template/main --oneline --since="last sync date"

# Step 4: Cherry-pick specific improvements
git cherry-pick <commit-hash>  # Select valuable commits only

# Step 5: Resolve conflicts (project-specific vs template changes)
# Step 6: Test and validate
poetry run pytest -v

# Step 7: Push to project
git push origin main
```

### 2. **Feature Branch Merge Strategy**

**For major template overhauls:**

```bash
# Create integration branch
git checkout -b template-integration-v1.2.0

# Merge template changes
git merge template/main

# Resolve conflicts carefully
# Preserve project-specific features
# Adapt template improvements to project context

# Test thoroughly
poetry run pytest -v
# Additional project-specific tests

# Merge back to main after validation
git checkout main
git merge template-integration-v1.2.0
```

### 3. **Selective File Sync**

**For specific component improvements:**

```bash
# Sync specific template files
git show template/main:src/agent_ghostwriter/core/di_container.py > temp_di.py
# Review differences
diff src/agent_ghostwriter/core/di_container.py temp_di.py
# Apply relevant changes manually
# Remove temp file
rm temp_di.py
```

## Backlog Integration Process

### 🔍 **1. Template Change Detection**

**Weekly Template Monitoring:**
```bash
# Create monitoring script
cat > scripts/template_monitor.sh << 'EOF'
#!/bin/bash
echo "🔍 Checking template updates..."
git fetch template
CHANGES=$(git log HEAD..template/main --oneline --since="7 days ago")
if [ -n "$CHANGES" ]; then
    echo "📈 New template changes detected:"
    echo "$CHANGES"
    echo "🎯 Review for backlog integration"
else
    echo "✅ No new template changes"
fi
EOF
chmod +x scripts/template_monitor.sh
```

### 📋 **2. Change Categorization**

**Template Improvement Categories:**

| Category | Priority | Integration Method | Examples |
|----------|----------|-------------------|----------|
| 🔧 **Tooling** | High | Cherry-pick | Ruff updates, pytest configs |
| 🏗️ **Architecture** | High | Feature branch | DI container improvements |
| 🧪 **Testing** | Medium | Cherry-pick | New test patterns |
| 📚 **Documentation** | Low | Manual sync | README improvements |
| 🎨 **Code Style** | Medium | Cherry-pick | Formatting, typing |

### ⚖️ **3. Conflict Resolution Rules**

**Priority Order:**
1. **Project-specific features** (preserve always)
2. **Template architectural improvements** (adapt carefully)
3. **Template tooling updates** (integrate directly)
4. **Template documentation** (manual merge)

### 📊 **4. Integration Checklist**

```markdown
- [ ] Template change reviewed and categorized
- [ ] Integration method selected
- [ ] Conflicts identified and resolution planned
- [ ] Project-specific features preserved
- [ ] Tests pass (poetry run pytest -v)
- [ ] Code quality checks pass (poetry run ruff check .)
- [ ] Documentation updated
- [ ] Integration logged in CHANGELOG.md
```

## Automation Opportunities

### 🤖 **GitHub Actions Integration**

**Template Update Notifications:**
```yaml
# .github/workflows/template-monitor.yml
name: Template Update Monitor
on:
  schedule:
    - cron: '0 9 * * 1'  # Weekly Monday 9AM
  workflow_dispatch:

jobs:
  check-template:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Check Template Updates
        run: |
          git remote add template https://github.com/danieldekay/agent-ghostwriter-template.git
          git fetch template
          # Create issue if changes detected
```

### 📝 **Integration Tracking**

**Maintain integration log:**
```yaml
# docs/template_integrations.yml
integrations:
  - date: "2025-08-12"
    template_version: "v1.0.0"
    project_version: "v0.1.0"
    changes: ["DI container improvements", "Ruff upgrade"]
    method: "cherry-pick"
    conflicts: "Minor - resolved in config files"
    notes: "Preserved custom AI service implementations"
```

## Best Practices

### ✅ **Do's**
- 🔄 Regular template monitoring (weekly)
- 🧪 Always test after integration
- 📝 Document integration decisions
- 🎯 Preserve project-specific customizations
- 🔖 Tag successful integrations

### ❌ **Don'ts**
- 🚫 Blind merge entire template
- 🚫 Overwrite project-specific features
- 🚫 Skip testing after integration
- 🚫 Ignore version compatibility
- 🚫 Rush conflict resolution

## Long-term Strategy

### 🎯 **Version Alignment**
- Template releases: `v1.0.0`, `v1.1.0`, `v2.0.0`
- Project integration: `v0.1.0+template.v1.0.0`
- Clear ancestry tracking in git history

### 🔄 **Bidirectional Benefits**
- Project innovations can be abstracted back to template
- Template improvements flow to all projects
- Community benefits from shared architectural advances

---

**🧠 Remember**: Template is foundation, project is innovation. Balance preservation with evolution, you must! 🌟
