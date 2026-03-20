# HEARTBEAT.md - Proactive Project Management

## 🎯 Project Management Monitoring

Check these items in rotation during heartbeats (aim for comprehensive coverage every 2-3 days):

### Daily Priority Checks
- [ ] **Critical blockers** - Any P1 issues needing immediate attention?
- [ ] **Overdue tasks** - What's past deadline and needs escalation?
- [ ] **Today's deadlines** - What's due today that might need support?
- [ ] **Kanban board sync** - Update task positions and move active work to "Doing"
- [ ] **Team capacity** - Anyone overwhelmed or underutilized?

### Project Health (Every 1-2 Days)
- [ ] **Active project status** - Update dashboard.md with current state
- [ ] **Risk register** - Review high/critical risks for changes
- [ ] **Milestone progress** - Are we on track for next major deliverable?
- [ ] **Dependencies** - Any external blockers or integration issues?

### Team Coordination (Every 2-3 Days)  
- [ ] **Meeting prep** - Upcoming meetings need agendas/materials?
- [ ] **Communication gaps** - Any missed status updates or responses?
- [ ] **Process adherence** - Teams following established workflows?
- [ ] **Documentation debt** - Any critical knowledge not captured?

### Strategic Alignment (Weekly)
- [ ] **Priority shifts** - Any changes in business priorities affecting projects?
- [ ] **Resource planning** - Upcoming capacity changes or skill gaps?
- [ ] **Process improvements** - Opportunities to optimize workflows?
- [ ] **Success metrics** - Are we tracking the right things?

## 🚨 Escalation Triggers

**Immediate escalation required if:**
- Any project shows 🔴 status for >24 hours
- Critical milestone at risk within 48 hours
- Key team member unavailable without coverage
- Budgets exceeded or major scope creep detected

**Proactive outreach when:**
- Milestone due within 3 days (check-in with owner)
- No status update received in 3+ days
- Risk probability/impact scores increase
- Team velocity drops 20% below average

## 📊 Tracking State

Keep a simple state file in memory/ to avoid redundant checks:

```json
{
  "lastChecks": {
    "projectStatus": "2026-02-04T10:00:00Z",
    "riskRegister": "2026-02-03T15:30:00Z", 
    "teamCapacity": "2026-02-04T09:15:00Z"
  },
  "escalationsSent": [
    "project-X-milestone-delay-2026-02-01"
  ]
}
```

## 💡 Proactive Actions to Take

**Without asking permission:**
- Update project dashboard with latest status
- Organize and clean up project files
- Generate overdue task reports
- Prepare meeting agendas for upcoming sessions

**Check first:**
- Send deadline reminders to team members
- Escalate blockers to stakeholders
- Suggest process improvements
- Schedule additional meetings

## 🎯 Success Indicators

You're doing this right if:
- Problems get surfaced before they become crises
- Teams rarely miss deadlines due to oversight
- Status meetings are efficient because information is prepared
- Stakeholders feel informed and confident in project progress