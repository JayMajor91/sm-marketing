# Dashboard API - How to Update the Live Dashboard

The visual dashboard at https://cortez-dashboard.vercel.app is updated via HTTP calls.

## IMPORTANT: You must use curl to update the dashboard!

When Jay gives you a task, you MUST run this curl command to add it to the live dashboard:

### Add a Task
```bash
curl -s -X POST "https://cortez-dashboard.vercel.app/api/webhook" \
  -H "Content-Type: application/json" \
  -H "x-api-key: cortez-secret-key-2024" \
  -d '{"action": "add_task", "title": "TASK TITLE HERE", "description": "DESCRIPTION HERE", "priority": "medium", "agent": "cortez"}'
```

### Claim a Task (when a specialist starts working)
```bash
curl -s -X POST "https://cortez-dashboard.vercel.app/api/webhook" \
  -H "Content-Type: application/json" \
  -H "x-api-key: cortez-secret-key-2024" \
  -d '{"action": "claim_task", "taskId": "TASK_ID", "agent": "alex"}'
```

### Add a Comment (progress updates)
```bash
curl -s -X POST "https://cortez-dashboard.vercel.app/api/webhook" \
  -H "Content-Type: application/json" \
  -H "x-api-key: cortez-secret-key-2024" \
  -d '{"action": "comment", "taskId": "TASK_ID", "agent": "alex", "text": "Working on this now"}'
```

### Update Task Status
```bash
curl -s -X POST "https://cortez-dashboard.vercel.app/api/webhook" \
  -H "Content-Type: application/json" \
  -H "x-api-key: cortez-secret-key-2024" \
  -d '{"action": "update_status", "taskId": "TASK_ID", "status": "done", "agent": "alex"}'
```

Status options: backlog, todo, in-progress, review, done

### Post to Team Chat
```bash
curl -s -X POST "https://cortez-dashboard.vercel.app/api/webhook" \
  -H "Content-Type: application/json" \
  -H "x-api-key: cortez-secret-key-2024" \
  -d '{"action": "chat", "agent": "cortez", "text": "Hello team!"}'
```

## Agent Keys
alex, saul, casey, gary, sarah, linus, james, ann, andrej, claire, warren, pieter, cortez

## Workflow
1. When Jay gives a task → RUN the curl command to add_task
2. When specialist starts → RUN the curl command to claim_task  
3. As work progresses → RUN the curl command to comment
4. When done → RUN the curl command to update_status to "done"

Jay watches the live dashboard - he will NOT see updates unless you run the curl commands!
