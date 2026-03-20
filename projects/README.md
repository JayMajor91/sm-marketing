# Project Management Workspace

This directory contains all active and archived projects, along with standardized templates and tools for effective project coordination.

## Directory Structure

```
projects/
├── active/           # Currently running projects
├── archived/         # Completed or cancelled projects
├── templates/        # Standardized project templates
├── kanban/          # Kanban board configurations
└── dashboard.md     # Real-time project status overview
```

## Quick Start

### For New Projects
1. Copy template from `templates/project-template/`
2. Create project folder in `active/`
3. Set up Kanban board in `kanban/`
4. Add to dashboard.md
5. Schedule kickoff meeting

### For Team Coordination
- Daily: Check `dashboard.md` for blockers
- Weekly: Update project status files
- Monthly: Review and archive completed projects

## Project Naming Convention

Format: `YYYY-MM-ProjectName` (start date + descriptive name)
Examples: `2026-02-WebsiteRedesign`, `2026-01-ProductLaunch`

## Status Codes

- 🟢 **ON_TRACK** - Meeting deadlines, no blockers
- 🟡 **AT_RISK** - Minor delays or potential issues
- 🔴 **DELAYED** - Behind schedule, needs attention
- ⭐ **COMPLETED** - Successfully delivered
- ❌ **CANCELLED** - Project discontinued