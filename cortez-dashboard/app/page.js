"use client";
import { useState, useEffect, useCallback } from "react";

const AGENTS = {
  alex: { name: "Alex Hormozi", emoji: "🚀", role: "Marketing Maven", color: "#F87171", bg: "rgba(248,113,113,0.15)" },
  saul: { name: "Saul Bass", emoji: "🎨", role: "Creative Director", color: "#A78BFA", bg: "rgba(167,139,250,0.15)" },
  casey: { name: "Casey Neistat", emoji: "🎬", role: "Video Producer", color: "#F472B6", bg: "rgba(244,114,182,0.15)" },
  gary: { name: "Gary Halbert", emoji: "✍️", role: "Copywriter", color: "#FBBF24", bg: "rgba(251,191,36,0.15)" },
  sarah: { name: "Sarah Drasner", emoji: "🌐", role: "Web Developer", color: "#34D399", bg: "rgba(52,211,153,0.15)" },
  linus: { name: "Linus Torvalds", emoji: "💻", role: "Developer", color: "#60A5FA", bg: "rgba(96,165,250,0.15)" },
  james: { name: "James Bach", emoji: "🔍", role: "QA Lead", color: "#FB923C", bg: "rgba(251,146,60,0.15)" },
  ann: { name: "Ann Handley", emoji: "📊", role: "Content Manager", color: "#F472B6", bg: "rgba(244,114,182,0.15)" },
  andrej: { name: "Andrej Karpathy", emoji: "🤖", role: "AI Agent Specialist", color: "#2DD4BF", bg: "rgba(45,212,191,0.15)" },
  claire: { name: "Claire Hughes Johnson", emoji: "⚙️", role: "Operations Manager", color: "#94A3B8", bg: "rgba(148,163,184,0.15)" },
  warren: { name: "Warren Buffett", emoji: "💰", role: "Financial Accountant", color: "#4ADE80", bg: "rgba(74,222,128,0.15)" },
  pieter: { name: "Pieter Levels", emoji: "🎸", role: "Vibe Coder", color: "#FB923C", bg: "rgba(251,146,60,0.15)" },
  ryan: { name: "Ryan Serhant", emoji: "🏆", role: "Autonomous Sales Agent", color: "#F59E0B", bg: "rgba(245,158,11,0.15)" },
  toyota: { name: "Mr. Toyota", emoji: "🔧", role: "Optimization Agent", color: "#38BDF8", bg: "rgba(56,189,248,0.15)" },
};

const COLUMNS = [
  { id: "backlog", title: "Backlog", icon: "📋", accent: "#64748B" },
  { id: "todo", title: "To Do", icon: "📝", accent: "#818CF8" },
  { id: "in-progress", title: "In Progress", icon: "⚡", accent: "#F59E0B" },
  { id: "review", title: "Review", icon: "👁", accent: "#A78BFA" },
  { id: "done", title: "Done", icon: "✓", accent: "#34D399" },
];

const IS_DEPLOYED = typeof window !== "undefined" && !window.location.hostname.includes("localhost");

// ─── Theme Constants ──────────────────────────────────────────
const T = {
  bg: "#0B0F1A",
  surface: "#111827",
  surfaceHover: "#1F2937",
  card: "#1A1F2E",
  cardHover: "#232A3B",
  border: "rgba(255,255,255,0.06)",
  borderLight: "rgba(255,255,255,0.1)",
  text: "#F1F5F9",
  textMuted: "#94A3B8",
  textDim: "#64748B",
  accent: "#818CF8",
  accentGlow: "rgba(129,140,248,0.15)",
  danger: "#EF4444",
  success: "#34D399",
  warning: "#F59E0B",
  glass: "rgba(17,24,39,0.8)",
  glassBorder: "rgba(255,255,255,0.08)",
};

export default function Dashboard() {
  const [tasks, setTasks] = useState([]);
  const [chat, setChat] = useState([]);
  const [filter, setFilter] = useState("all");
  const [showAdd, setShowAdd] = useState(false);
  const [selectedTask, setSelectedTask] = useState(null);
  const [isUrgent, setIsUrgent] = useState(false);
  const [chatMsg, setChatMsg] = useState("");
  const [dragTask, setDragTask] = useState(null);
  const [commentText, setCommentText] = useState("");
  const [notifyEnabled, setNotifyEnabled] = useState(false);
  const [lastSummaryDate, setLastSummaryDate] = useState(null);
  const [summaryTime, setSummaryTime] = useState("17:00");
  const [loading, setLoading] = useState(true);
  const [connStatus, setConnStatus] = useState("connecting");
  const [sidebarCollapsed, setSidebarCollapsed] = useState(false);
  const [showChat, setShowChat] = useState(false);

  // ─── Data Loading ───────────────────────────────────────────────
  const fetchData = useCallback(async () => {
    if (!IS_DEPLOYED) {
      const stored = localStorage.getItem("cortez-data");
      if (stored) {
        const d = JSON.parse(stored);
        setTasks(d.tasks || []);
        setChat(d.chat || []);
        setLastSummaryDate(d.lastSummaryDate || null);
        setSummaryTime(d.summaryTime || "17:00");
      }
      setLoading(false);
      setConnStatus("local");
      return;
    }
    try {
      const [tRes, cRes] = await Promise.all([fetch("/api/tasks"), fetch("/api/chat")]);
      if (tRes.ok && cRes.ok) {
        const tData = await tRes.json();
        const cData = await cRes.json();
        setTasks(tData.tasks || []);
        setChat(cData.chat || []);
        setConnStatus("connected");
      } else {
        setConnStatus("error");
      }
    } catch {
      setConnStatus("error");
    }
    setLoading(false);
  }, []);

  useEffect(() => { fetchData(); const i = setInterval(fetchData, 5000); return () => clearInterval(i); }, [fetchData]);
  useEffect(() => { if (!IS_DEPLOYED) localStorage.setItem("cortez-data", JSON.stringify({ tasks, chat, lastSummaryDate, summaryTime })); }, [tasks, chat, lastSummaryDate, summaryTime]);
  useEffect(() => { if ("Notification" in window) { if (Notification.permission === "granted") setNotifyEnabled(true); else if (Notification.permission !== "denied") Notification.requestPermission().then(p => setNotifyEnabled(p === "granted")); } }, []);

  const notify = (title, body) => { if (notifyEnabled && "Notification" in window) new Notification(title, { body, icon: "🤖" }); };

  // ─── Agent Stats ────────────────────────────────────────────────
  const getAgentStats = (agentKey) => {
    const agentTasks = tasks.filter(t => t.claimedBy === agentKey);
    const done = agentTasks.filter(t => t.status === "done").length;
    const active = agentTasks.filter(t => ["in-progress", "review", "todo"].includes(t.status)).length;
    const total = agentTasks.length;
    const status = active > 0 ? "working" : done > 0 ? "idle" : "available";
    return { done, active, total, status };
  };

  // ─── Summary ────────────────────────────────────────────────────
  const generateSummary = useCallback(() => {
    const today = new Date(); today.setHours(0, 0, 0, 0);
    const completed = tasks.filter(t => t.status === "done" && new Date(t.updatedAt) >= today);
    const inProgress = tasks.filter(t => t.status === "in-progress");
    const inReview = tasks.filter(t => t.status === "review");
    const lagging = tasks.filter(t => t.status === "in-progress" && (Date.now() - new Date(t.updatedAt).getTime()) / 3600000 > 24);
    const newToday = tasks.filter(t => new Date(t.createdAt) >= today);

    let s = `📊 END OF DAY REPORT — ${new Date().toLocaleDateString("en-US", { weekday: "long", month: "short", day: "numeric" })}\n\n`;
    s += `✅ Completed: ${completed.length}\n`;
    completed.forEach(t => { const a = t.claimedBy ? (AGENTS[t.claimedBy]?.emoji + " ") : ""; s += `   ${a}${t.title}\n`; });
    s += `\n⚡ In Progress: ${inProgress.length}\n`;
    inProgress.slice(0, 3).forEach(t => { const a = t.claimedBy ? (AGENTS[t.claimedBy]?.emoji + " ") : ""; s += `   ${a}${t.title}\n`; });
    if (inProgress.length > 3) s += `   ...and ${inProgress.length - 3} more\n`;
    s += `\n👁 In Review: ${inReview.length}\n`;
    if (lagging.length > 0) { s += `\n⚠️ Lagging (>24hrs): ${lagging.length}\n`; lagging.forEach(t => { s += `   ${t.title} (${Math.round((Date.now() - new Date(t.updatedAt).getTime()) / 3600000)}hrs)\n`; }); }
    s += `\n📋 New Today: ${newToday.length}`;
    const score = completed.length > 0 ? Math.min(100, Math.round((completed.length / Math.max(completed.length + inProgress.length, 1)) * 100 + completed.length * 10)) : 0;
    s += `\n\n🏆 Productivity: ${score}/100`;
    if (score >= 80) s += " 🔥"; else if (score >= 50) s += " 👍"; else if (completed.length === 0) s += " 💪";
    return s;
  }, [tasks]);

  const postSummary = useCallback(async () => {
    const text = generateSummary();
    const msg = { author: "🤖 Jarvis", text, alert: false, time: new Date().toISOString(), isSummary: true };
    if (IS_DEPLOYED) { await fetch("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(msg) }); fetchData(); }
    else setChat(c => [...c, msg]);
    setLastSummaryDate(new Date().toDateString());
    notify("🤖 Jarvis Daily Summary", "Your end-of-day report is ready!");
  }, [generateSummary, fetchData]);

  useEffect(() => {
    const check = () => { const now = new Date(); const ds = now.toDateString(); const [h, m] = summaryTime.split(":").map(Number); if (lastSummaryDate !== ds && now.getHours() === h && now.getMinutes() === m) postSummary(); };
    const i = setInterval(check, 60000); check(); return () => clearInterval(i);
  }, [lastSummaryDate, summaryTime, postSummary]);

  // ─── Task Actions ───────────────────────────────────────────────
  const addTask = async (e) => {
    e.preventDefault();
    const f = e.target;
    const priority = f.priority.value;
    const task = { id: Date.now().toString(), title: f.title.value, description: f.description.value, priority, status: priority === "urgent" ? "todo" : "backlog", comments: [], createdAt: new Date().toISOString(), updatedAt: new Date().toISOString(), claimedBy: null };
    if (IS_DEPLOYED) { await fetch("/api/tasks", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(task) }); fetchData(); }
    else setTasks([...tasks, task]);
    setShowAdd(false); f.reset();
    const chatMsg = { author: "🤖 Jarvis", text: priority === "urgent" ? `🚨 URGENT: "${task.title}" needs immediate attention!` : `📋 New task: "${task.title}"`, alert: priority === "urgent", time: new Date().toISOString() };
    if (IS_DEPLOYED) await fetch("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(chatMsg) });
    else setChat(c => [...c, chatMsg]);
    if (priority === "urgent") notify("🚨 Urgent Task Added", task.title);
  };

  const postChat = async (author, text, alert = false) => {
    const msg = { author, text, alert, time: new Date().toISOString() };
    if (IS_DEPLOYED) { await fetch("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(msg) }); fetchData(); }
    else setChat(c => [...c, msg]);
    if (alert) notify(author, text);
  };

  const updateTaskStatus = async (taskId, newStatus) => {
    const task = tasks.find(t => t.id === taskId);
    if (!task) return;
    const oldStatus = task.status;
    if (IS_DEPLOYED) {
      await fetch("/api/tasks", { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ taskId, status: newStatus, comments: [...(task.comments || []), { author: "System", text: `Task moved from ${oldStatus} to ${newStatus}`, time: new Date().toISOString() }] }) });
      if (newStatus === "done" && oldStatus !== "done") { await fetch("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ author: "🤖 Jarvis", text: `✅ Task completed: "${task.title}"`, time: new Date().toISOString() }) }); notify("✅ Task Completed", task.title); }
      fetchData();
    } else {
      setTasks(tasks.map(t => {
        if (t.id === taskId) {
          const updated = { ...t, status: newStatus, updatedAt: new Date().toISOString(), comments: [...(t.comments || []), { author: "System", text: `Task moved from ${oldStatus} to ${newStatus}`, time: new Date().toISOString() }] };
          if (newStatus === "done" && oldStatus !== "done") { notify("✅ Task Completed", t.title); postChat("🤖 Jarvis", `✅ Task completed: "${t.title}"`); }
          return updated;
        }
        return t;
      }));
    }
    setSelectedTask(s => s && s.id === taskId ? { ...s, status: newStatus } : s);
  };

  const handleDrop = (colId) => { if (dragTask) { updateTaskStatus(dragTask.id, colId); setDragTask(null); } };

  const addComment = async (taskId) => {
    if (!commentText.trim()) return;
    const comment = { author: "Jay", text: commentText, time: new Date().toISOString() };
    if (IS_DEPLOYED) {
      const task = tasks.find(t => t.id === taskId);
      await fetch("/api/tasks", { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ taskId, comments: [...(task?.comments || []), comment] }) });
      fetchData();
    } else {
      setTasks(tasks.map(t => t.id === taskId ? { ...t, comments: [...(t.comments || []), comment], updatedAt: new Date().toISOString() } : t));
      setSelectedTask(s => s && s.id === taskId ? { ...s, comments: [...(s.comments || []), comment] } : s);
    }
    setCommentText("");
  };

  const getColumnTasks = (colId) => {
    let filtered = tasks.filter(t => t.status === colId);
    if (filter !== "all") {
      if (filter === "urgent") filtered = filtered.filter(t => t.priority === "urgent");
      else filtered = filtered.filter(t => t.claimedBy === filter);
    }
    return filtered.sort((a, b) => a.priority === "urgent" ? -1 : b.priority === "urgent" ? 1 : 0);
  };

  const isLagging = (t) => t.status === "in-progress" && (Date.now() - new Date(t.updatedAt).getTime()) / 3600000 > 24;

  const totalActive = tasks.filter(t => ["in-progress", "todo"].includes(t.status)).length;
  const totalDone = tasks.filter(t => t.status === "done").length;
  const totalReview = tasks.filter(t => t.status === "review").length;

  // ─── Loading State ──────────────────────────────────────────────
  if (loading) return (
    <div style={{ minHeight: "100vh", background: T.bg, display: "flex", justifyContent: "center", alignItems: "center" }}>
      <div style={{ textAlign: "center" }}>
        <div style={{ fontSize: 48, marginBottom: 20, animation: "pulse 2s infinite" }}>🤖</div>
        <p style={{ color: T.textMuted, fontSize: 14, letterSpacing: "0.5px" }}>Loading Jarvis Command Center...</p>
      </div>
    </div>
  );

  // ─── Main Render ────────────────────────────────────────────────
  return (
    <div style={{ minHeight: "100vh", background: T.bg, display: "flex", color: T.text }}>

      {/* ═══ LEFT SIDEBAR ═══ */}
      <div style={{
        width: sidebarCollapsed ? 56 : 220,
        minWidth: sidebarCollapsed ? 56 : 220,
        background: T.surface,
        borderRight: `1px solid ${T.border}`,
        display: "flex",
        flexDirection: "column",
        transition: "all 0.25s cubic-bezier(0.4, 0, 0.2, 1)",
        overflow: "hidden",
        position: "relative",
        zIndex: 10,
      }}>
        {/* Sidebar Header */}
        <div style={{
          padding: sidebarCollapsed ? "16px 8px" : "20px 16px",
          borderBottom: `1px solid ${T.border}`,
          display: "flex",
          alignItems: "center",
          justifyContent: sidebarCollapsed ? "center" : "space-between",
        }}>
          {!sidebarCollapsed && (
            <div>
              <div style={{ fontSize: 11, fontWeight: 700, letterSpacing: "1.5px", textTransform: "uppercase", color: T.textDim }}>
                Team
              </div>
              <div style={{ fontSize: 10, color: T.textDim, marginTop: 2 }}>
                {Object.keys(AGENTS).length} agents
              </div>
            </div>
          )}
          <button
            onClick={() => setSidebarCollapsed(!sidebarCollapsed)}
            style={{
              background: "none", border: "none", color: T.textDim, cursor: "pointer",
              fontSize: 14, padding: 4, borderRadius: 4,
              transition: "color 0.2s",
            }}
            onMouseEnter={e => e.currentTarget.style.color = T.text}
            onMouseLeave={e => e.currentTarget.style.color = T.textDim}
          >
            {sidebarCollapsed ? "▸" : "◂"}
          </button>
        </div>

        {/* Jarvis (Boss) */}
        <div style={{
          padding: sidebarCollapsed ? "12px 8px" : "14px 16px",
          borderBottom: `1px solid ${T.border}`,
          background: "rgba(129,140,248,0.06)",
          display: "flex",
          alignItems: "center",
          gap: 10,
          justifyContent: sidebarCollapsed ? "center" : "flex-start",
        }}>
          <div style={{ fontSize: sidebarCollapsed ? 18 : 20, flexShrink: 0 }}>🤖</div>
          {!sidebarCollapsed && (
            <div>
              <div style={{ fontWeight: 700, fontSize: 12, color: T.text }}>Jarvis</div>
              <div style={{ fontSize: 10, color: T.accent }}>● Orchestrator</div>
            </div>
          )}
        </div>

        {/* Agent List */}
        <div style={{ flex: 1, overflowY: "auto", padding: "4px 0" }}>
          {Object.entries(AGENTS).map(([key, agent]) => {
            const stats = getAgentStats(key);
            const statusColor = stats.status === "working" ? T.success : stats.status === "idle" ? T.warning : T.textDim;
            const isActive = filter === key;

            return (
              <div
                key={key}
                onClick={() => setFilter(filter === key ? "all" : key)}
                style={{
                  padding: sidebarCollapsed ? "8px" : "8px 16px",
                  cursor: "pointer",
                  display: "flex",
                  alignItems: "center",
                  gap: 10,
                  background: isActive ? "rgba(129,140,248,0.1)" : "transparent",
                  borderLeft: isActive ? `2px solid ${T.accent}` : "2px solid transparent",
                  transition: "all 0.15s ease",
                  justifyContent: sidebarCollapsed ? "center" : "flex-start",
                }}
                onMouseEnter={e => { if (!isActive) e.currentTarget.style.background = "rgba(255,255,255,0.03)"; }}
                onMouseLeave={e => { if (!isActive) e.currentTarget.style.background = "transparent"; }}
              >
                <div style={{ position: "relative", flexShrink: 0 }}>
                  <span style={{ fontSize: sidebarCollapsed ? 16 : 17 }}>{agent.emoji}</span>
                  <div style={{
                    position: "absolute", bottom: -1, right: -3,
                    width: 7, height: 7, borderRadius: "50%",
                    background: statusColor, border: `1.5px solid ${T.surface}`,
                  }} />
                </div>
                {!sidebarCollapsed && (
                  <div style={{ flex: 1, minWidth: 0 }}>
                    <div style={{ fontWeight: 500, fontSize: 12, color: isActive ? T.text : T.textMuted, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>
                      {agent.name.split(" ")[0]}
                    </div>
                    <div style={{ fontSize: 10, color: T.textDim, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>
                      {agent.role}
                    </div>
                  </div>
                )}
                {!sidebarCollapsed && stats.total > 0 && (
                  <span style={{ fontSize: 9, color: T.textDim, flexShrink: 0 }}>
                    {stats.done}✓
                  </span>
                )}
              </div>
            );
          })}
        </div>

        {/* Sidebar Footer */}
        {!sidebarCollapsed && (
          <div style={{ padding: "14px 16px", borderTop: `1px solid ${T.border}`, fontSize: 11 }}>
            <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 6 }}>
              <span style={{ color: T.textDim }}>Tasks</span>
              <span style={{ color: T.textMuted, fontWeight: 600 }}>{tasks.length}</span>
            </div>
            <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 6 }}>
              <span style={{ color: T.textDim }}>Done</span>
              <span style={{ color: T.success, fontWeight: 600 }}>{totalDone}</span>
            </div>
            <div style={{ display: "flex", justifyContent: "space-between" }}>
              <span style={{ color: T.textDim }}>Active</span>
              <span style={{ color: T.warning, fontWeight: 600 }}>{totalActive}</span>
            </div>
          </div>
        )}
      </div>

      {/* ═══ MAIN CONTENT ═══ */}
      <div style={{ flex: 1, display: "flex", flexDirection: "column", overflow: "hidden" }}>

        {/* ── Top Bar ── */}
        <div style={{
          padding: "14px 24px",
          background: T.surface,
          borderBottom: `1px solid ${T.border}`,
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          flexShrink: 0,
        }}>
          <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
            <h1 style={{ fontSize: 16, fontWeight: 700, margin: 0, color: T.text, letterSpacing: "-0.3px" }}>
              Jarvis Command Center
            </h1>
            <span style={{
              fontSize: 10, padding: "3px 10px", borderRadius: 20, fontWeight: 600, letterSpacing: "0.5px",
              background: connStatus === "connected" ? "rgba(52,211,153,0.12)" : connStatus === "local" ? "rgba(251,191,36,0.12)" : "rgba(239,68,68,0.12)",
              color: connStatus === "connected" ? T.success : connStatus === "local" ? T.warning : T.danger,
              border: `1px solid ${connStatus === "connected" ? "rgba(52,211,153,0.2)" : connStatus === "local" ? "rgba(251,191,36,0.2)" : "rgba(239,68,68,0.2)"}`,
            }}>
              {connStatus === "connected" ? "● LIVE" : connStatus === "local" ? "● LOCAL" : "● OFFLINE"}
            </span>
          </div>
          <div style={{ display: "flex", gap: 8, alignItems: "center" }}>
            <div style={{ display: "flex", alignItems: "center", gap: 6, marginRight: 8 }}>
              <span style={{ fontSize: 11, color: T.textDim }}>Summary</span>
              <input type="time" value={summaryTime} onChange={e => setSummaryTime(e.target.value)} style={{
                fontSize: 11, padding: "4px 8px", background: T.card, border: `1px solid ${T.border}`,
                borderRadius: 6, color: T.textMuted, outline: "none",
              }} />
            </div>
            <button onClick={() => setShowChat(!showChat)} style={{
              padding: "7px 14px", background: showChat ? T.accent : T.card, color: showChat ? "white" : T.textMuted,
              border: `1px solid ${showChat ? T.accent : T.border}`, borderRadius: 8, cursor: "pointer", fontWeight: 600, fontSize: 12,
              transition: "all 0.2s",
            }}>
              💬 {chat.length > 0 ? chat.length : ""}
            </button>
            <button onClick={postSummary} style={{
              padding: "7px 14px", background: T.card, color: T.textMuted,
              border: `1px solid ${T.border}`, borderRadius: 8, cursor: "pointer", fontWeight: 600, fontSize: 12,
              transition: "all 0.2s",
            }}
              onMouseEnter={e => { e.currentTarget.style.background = T.surfaceHover; e.currentTarget.style.color = T.text; }}
              onMouseLeave={e => { e.currentTarget.style.background = T.card; e.currentTarget.style.color = T.textMuted; }}
            >
              📊 Report
            </button>
            <button onClick={() => { setIsUrgent(false); setShowAdd(true); }} style={{
              padding: "7px 14px", background: T.accent, color: "white",
              border: "none", borderRadius: 8, cursor: "pointer", fontWeight: 600, fontSize: 12,
              transition: "all 0.2s",
            }}
              onMouseEnter={e => e.currentTarget.style.opacity = "0.9"}
              onMouseLeave={e => e.currentTarget.style.opacity = "1"}
            >
              + Task
            </button>
          </div>
        </div>

        {/* ── Stat Chips ── */}
        <div style={{
          padding: "12px 24px",
          display: "flex",
          gap: 10,
          flexShrink: 0,
          flexWrap: "wrap",
          alignItems: "center",
        }}>
          {[
            { label: "All", val: "all" },
            { label: "Urgent", val: "urgent", color: T.danger },
          ].map(f => (
            <button key={f.val} onClick={() => setFilter(f.val)} style={{
              padding: "6px 14px", fontSize: 12, fontWeight: 500, cursor: "pointer",
              borderRadius: 20, transition: "all 0.15s",
              background: filter === f.val ? (f.color ? `${f.color}20` : T.accentGlow) : "transparent",
              border: filter === f.val ? `1px solid ${f.color || T.accent}40` : `1px solid ${T.border}`,
              color: filter === f.val ? (f.color || T.accent) : T.textDim,
            }}>
              {f.label}
            </button>
          ))}
          <div style={{ flex: 1 }} />
          <div style={{ display: "flex", gap: 16, fontSize: 12 }}>
            <span style={{ color: T.textDim }}>{totalActive} active</span>
            <span style={{ color: T.textDim }}>{totalReview} review</span>
            <span style={{ color: T.success }}>{totalDone} done</span>
          </div>
        </div>

        {/* ── Board + Chat ── */}
        <div style={{ flex: 1, display: "flex", overflow: "hidden", padding: "0 24px 24px" }}>

          {/* ── Kanban Board ── */}
          <div style={{
            flex: 1,
            display: "flex",
            gap: 12,
            overflow: "hidden",
          }}>
            {COLUMNS.map(col => {
              const colTasks = getColumnTasks(col.id);
              return (
                <div key={col.id}
                  onDragOver={e => { e.preventDefault(); e.currentTarget.style.background = "rgba(129,140,248,0.04)"; }}
                  onDragLeave={e => { e.currentTarget.style.background = "transparent"; }}
                  onDrop={e => { e.currentTarget.style.background = "transparent"; handleDrop(col.id); }}
                  style={{
                    flex: 1,
                    minWidth: 0,
                    display: "flex",
                    flexDirection: "column",
                    borderRadius: 12,
                    transition: "background 0.2s",
                  }}
                >
                  {/* Column Header */}
                  <div style={{
                    display: "flex", justifyContent: "space-between", alignItems: "center",
                    padding: "10px 12px", marginBottom: 8,
                  }}>
                    <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
                      <span style={{
                        fontSize: 11, width: 22, height: 22, borderRadius: 6,
                        display: "flex", alignItems: "center", justifyContent: "center",
                        background: `${col.accent}18`, color: col.accent,
                      }}>
                        {col.icon}
                      </span>
                      <span style={{ fontWeight: 600, fontSize: 12, color: T.textMuted, letterSpacing: "0.3px" }}>
                        {col.title}
                      </span>
                    </div>
                    <span style={{
                      fontSize: 11, fontWeight: 600, color: T.textDim,
                      background: T.card, padding: "2px 8px", borderRadius: 10,
                    }}>
                      {colTasks.length}
                    </span>
                  </div>

                  {/* Cards */}
                  <div style={{ flex: 1, overflowY: "auto", padding: "0 4px 4px", }}>
                    {colTasks.map(task => {
                      const agentInfo = task.claimedBy ? AGENTS[task.claimedBy] : null;
                      return (
                        <div key={task.id} draggable onDragStart={() => setDragTask(task)}
                          onClick={() => { setSelectedTask(tasks.find(t => t.id === task.id) || task); setCommentText(""); }}
                          style={{
                            background: T.card,
                            borderRadius: 10,
                            padding: "12px 14px",
                            marginBottom: 8,
                            cursor: "pointer",
                            border: `1px solid ${task.priority === "urgent" ? "rgba(239,68,68,0.3)" : T.border}`,
                            transition: "all 0.15s ease",
                            position: "relative",
                          }}
                          onMouseEnter={e => {
                            e.currentTarget.style.background = T.cardHover;
                            e.currentTarget.style.borderColor = task.priority === "urgent" ? "rgba(239,68,68,0.4)" : T.borderLight;
                          }}
                          onMouseLeave={e => {
                            e.currentTarget.style.background = T.card;
                            e.currentTarget.style.borderColor = task.priority === "urgent" ? "rgba(239,68,68,0.3)" : T.border;
                          }}
                        >
                          {/* Priority indicator line */}
                          <div style={{
                            position: "absolute", top: 0, left: 0, width: "100%", height: 2, borderRadius: "10px 10px 0 0",
                            background: task.priority === "urgent" ? T.danger : task.priority === "high" ? T.warning : "transparent",
                            opacity: 0.8,
                          }} />

                          <div style={{ fontWeight: 600, fontSize: 12, color: T.text, marginBottom: 6, lineHeight: 1.4 }}>
                            {task.title}
                            {isLagging(task) && (
                              <span style={{
                                background: "rgba(239,68,68,0.15)", color: T.danger,
                                padding: "1px 6px", borderRadius: 4, fontSize: 9, fontWeight: 700, marginLeft: 6,
                              }}>STALE</span>
                            )}
                          </div>

                          {task.description && (
                            <div style={{
                              fontSize: 11, color: T.textDim, marginBottom: 8,
                              overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap",
                            }}>
                              {task.description}
                            </div>
                          )}

                          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
                            <div style={{ display: "flex", gap: 6, alignItems: "center" }}>
                              {agentInfo && (
                                <span style={{
                                  fontSize: 10, padding: "2px 8px", borderRadius: 10,
                                  background: agentInfo.bg, color: agentInfo.color,
                                  fontWeight: 500,
                                }}>
                                  {agentInfo.emoji} {agentInfo.name.split(" ")[0]}
                                </span>
                              )}
                              {task.comments?.length > 0 && (
                                <span style={{ fontSize: 10, color: T.textDim }}>💬 {task.comments.length}</span>
                              )}
                            </div>
                            <span style={{
                              fontSize: 9, padding: "2px 7px", borderRadius: 10, fontWeight: 600,
                              textTransform: "uppercase", letterSpacing: "0.5px",
                              color: task.priority === "urgent" ? T.danger : task.priority === "high" ? T.warning : task.priority === "medium" ? T.accent : T.textDim,
                              background: task.priority === "urgent" ? "rgba(239,68,68,0.12)" : task.priority === "high" ? "rgba(245,158,11,0.12)" : task.priority === "medium" ? "rgba(129,140,248,0.12)" : "rgba(100,116,139,0.12)",
                            }}>
                              {task.priority}
                            </span>
                          </div>
                        </div>
                      );
                    })}
                  </div>
                </div>
              );
            })}
          </div>

          {/* ── Chat Panel (toggleable) ── */}
          {showChat && (
            <div style={{
              width: 300,
              marginLeft: 12,
              background: T.surface,
              borderRadius: 12,
              border: `1px solid ${T.border}`,
              display: "flex",
              flexDirection: "column",
              flexShrink: 0,
              overflow: "hidden",
            }}>
              <div style={{
                padding: "12px 16px",
                borderBottom: `1px solid ${T.border}`,
                display: "flex", justifyContent: "space-between", alignItems: "center",
              }}>
                <span style={{ fontWeight: 600, fontSize: 13, color: T.text }}>💬 Team Chat</span>
                <button onClick={() => setShowChat(false)} style={{
                  background: "none", border: "none", color: T.textDim, cursor: "pointer", fontSize: 14,
                }}>×</button>
              </div>
              <div style={{ flex: 1, overflowY: "auto", padding: 12 }}>
                {chat.length === 0 && <p style={{ color: T.textDim, fontSize: 12, textAlign: "center", marginTop: 40 }}>No messages yet</p>}
                {chat.map((msg, i) => (
                  <div key={i} style={{
                    marginBottom: 10, padding: 10, borderRadius: 8,
                    background: msg.isSummary ? "rgba(52,211,153,0.06)" : msg.alert ? "rgba(239,68,68,0.06)" : T.card,
                    borderLeft: msg.isSummary ? `2px solid ${T.success}` : msg.alert ? `2px solid ${T.danger}` : `2px solid transparent`,
                  }}>
                    <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 4 }}>
                      <span style={{ fontWeight: 600, fontSize: 11, color: T.textMuted }}>{msg.author}</span>
                      <span style={{ fontSize: 10, color: T.textDim }}>{new Date(msg.time).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}</span>
                    </div>
                    <div style={{ fontSize: 12, color: T.textMuted, whiteSpace: "pre-wrap", lineHeight: 1.5 }}>{msg.text}</div>
                  </div>
                ))}
              </div>
              <div style={{ padding: 12, borderTop: `1px solid ${T.border}` }}>
                <input value={chatMsg} onChange={e => setChatMsg(e.target.value)}
                  onKeyPress={e => { if (e.key === "Enter" && chatMsg.trim()) { postChat("Jay", chatMsg); setChatMsg(""); } }}
                  placeholder="Message..."
                  style={{
                    width: "100%", padding: "8px 12px", background: T.card,
                    border: `1px solid ${T.border}`, borderRadius: 8, fontSize: 12,
                    color: T.text, outline: "none", boxSizing: "border-box",
                  }}
                />
              </div>
            </div>
          )}
        </div>
      </div>

      {/* ═══ MODALS ═══ */}

      {/* Add Task Modal */}
      {showAdd && (
        <div style={{ position: "fixed", inset: 0, background: "rgba(0,0,0,0.6)", backdropFilter: "blur(4px)", display: "flex", justifyContent: "center", alignItems: "center", zIndex: 1000 }}>
          <div style={{ background: T.surface, borderRadius: 16, padding: 28, width: 480, maxWidth: "90%", border: `1px solid ${T.border}` }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 24 }}>
              <h2 style={{ margin: 0, color: T.text, fontSize: 18, fontWeight: 700 }}>{isUrgent ? "🚨 Urgent Task" : "New Task"}</h2>
              <button onClick={() => setShowAdd(false)} style={{ background: "none", border: "none", fontSize: 20, cursor: "pointer", color: T.textDim }}>×</button>
            </div>
            <form onSubmit={addTask}>
              <div style={{ marginBottom: 16 }}>
                <label style={{ display: "block", marginBottom: 6, fontWeight: 500, color: T.textMuted, fontSize: 12 }}>Title</label>
                <input name="title" required style={{ width: "100%", padding: "10px 14px", background: T.card, border: `1px solid ${T.border}`, borderRadius: 8, fontSize: 13, color: T.text, outline: "none", boxSizing: "border-box" }}
                  onFocus={e => e.target.style.borderColor = T.accent}
                  onBlur={e => e.target.style.borderColor = T.border}
                />
              </div>
              <div style={{ marginBottom: 16 }}>
                <label style={{ display: "block", marginBottom: 6, fontWeight: 500, color: T.textMuted, fontSize: 12 }}>Description</label>
                <textarea name="description" rows={3} style={{ width: "100%", padding: "10px 14px", background: T.card, border: `1px solid ${T.border}`, borderRadius: 8, fontSize: 13, color: T.text, resize: "vertical", outline: "none", boxSizing: "border-box", fontFamily: "inherit" }}
                  onFocus={e => e.target.style.borderColor = T.accent}
                  onBlur={e => e.target.style.borderColor = T.border}
                />
              </div>
              <div style={{ marginBottom: 24 }}>
                <label style={{ display: "block", marginBottom: 6, fontWeight: 500, color: T.textMuted, fontSize: 12 }}>Priority</label>
                <select name="priority" defaultValue={isUrgent ? "urgent" : "medium"} style={{ width: "100%", padding: "10px 14px", background: T.card, border: `1px solid ${T.border}`, borderRadius: 8, fontSize: 13, color: T.text, outline: "none" }}>
                  <option value="low">Low</option>
                  <option value="medium">Medium</option>
                  <option value="high">High</option>
                  <option value="urgent">🚨 Urgent</option>
                </select>
              </div>
              <button type="submit" style={{
                width: "100%", padding: "11px 20px", background: T.accent, color: "white",
                border: "none", borderRadius: 10, cursor: "pointer", fontWeight: 600, fontSize: 14,
                transition: "opacity 0.2s",
              }}
                onMouseEnter={e => e.currentTarget.style.opacity = "0.9"}
                onMouseLeave={e => e.currentTarget.style.opacity = "1"}
              >
                Create Task
              </button>
            </form>
          </div>
        </div>
      )}

      {/* Task Detail Modal */}
      {selectedTask && (
        <div style={{ position: "fixed", inset: 0, background: "rgba(0,0,0,0.6)", backdropFilter: "blur(4px)", display: "flex", justifyContent: "center", alignItems: "center", zIndex: 1000 }} onClick={() => setSelectedTask(null)}>
          <div style={{ background: T.surface, borderRadius: 16, padding: 28, width: 580, maxWidth: "90%", maxHeight: "80vh", overflowY: "auto", border: `1px solid ${T.border}` }} onClick={e => e.stopPropagation()}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", marginBottom: 20 }}>
              <div>
                <span style={{
                  fontSize: 10, padding: "3px 10px", borderRadius: 10, fontWeight: 600, letterSpacing: "0.5px",
                  textTransform: "uppercase", display: "inline-block", marginBottom: 10,
                  color: selectedTask.priority === "urgent" ? T.danger : selectedTask.priority === "high" ? T.warning : selectedTask.priority === "medium" ? T.accent : T.textDim,
                  background: selectedTask.priority === "urgent" ? "rgba(239,68,68,0.12)" : selectedTask.priority === "high" ? "rgba(245,158,11,0.12)" : selectedTask.priority === "medium" ? "rgba(129,140,248,0.12)" : "rgba(100,116,139,0.12)",
                }}>
                  {selectedTask.priority}
                </span>
                <h2 style={{ margin: 0, color: T.text, fontSize: 18, fontWeight: 700, lineHeight: 1.3 }}>{selectedTask.title}</h2>
              </div>
              <button onClick={() => setSelectedTask(null)} style={{ background: "none", border: "none", fontSize: 20, cursor: "pointer", color: T.textDim, flexShrink: 0 }}>×</button>
            </div>

            {selectedTask.description && (
              <div style={{ marginBottom: 20, padding: 14, background: T.card, borderRadius: 10, border: `1px solid ${T.border}` }}>
                <p style={{ margin: 0, color: T.textMuted, whiteSpace: "pre-wrap", fontSize: 13, lineHeight: 1.6 }}>{selectedTask.description}</p>
              </div>
            )}

            {/* Status buttons */}
            <div style={{ marginBottom: 20 }}>
              <label style={{ display: "block", marginBottom: 8, fontWeight: 600, color: T.textMuted, fontSize: 11, textTransform: "uppercase", letterSpacing: "0.5px" }}>Status</label>
              <div style={{ display: "flex", gap: 6, flexWrap: "wrap" }}>
                {COLUMNS.map(col => (
                  <button key={col.id} onClick={() => updateTaskStatus(selectedTask.id, col.id)} style={{
                    padding: "6px 14px", fontSize: 12, fontWeight: 500, cursor: "pointer",
                    borderRadius: 8, transition: "all 0.15s",
                    background: selectedTask.status === col.id ? `${col.accent}20` : T.card,
                    border: selectedTask.status === col.id ? `1px solid ${col.accent}60` : `1px solid ${T.border}`,
                    color: selectedTask.status === col.id ? col.accent : T.textDim,
                  }}>
                    {col.icon} {col.title}
                  </button>
                ))}
              </div>
            </div>

            {/* Claimed By */}
            <div style={{ marginBottom: 20 }}>
              <label style={{ display: "block", marginBottom: 8, fontWeight: 600, color: T.textMuted, fontSize: 11, textTransform: "uppercase", letterSpacing: "0.5px" }}>
                {selectedTask.claimedBy ? "Assigned To" : "Unassigned"}
              </label>
              {selectedTask.claimedBy ? (
                <span style={{
                  padding: "6px 14px", borderRadius: 10, display: "inline-flex", alignItems: "center", gap: 6,
                  background: AGENTS[selectedTask.claimedBy]?.bg, color: AGENTS[selectedTask.claimedBy]?.color,
                  fontSize: 12, fontWeight: 500,
                }}>
                  {AGENTS[selectedTask.claimedBy]?.emoji} {AGENTS[selectedTask.claimedBy]?.name}
                </span>
              ) : (
                <p style={{ fontSize: 12, color: T.textDim, margin: 0 }}>Agents will review and claim this task</p>
              )}
            </div>

            {/* Activity */}
            <div style={{ marginBottom: 20 }}>
              <label style={{ display: "block", marginBottom: 8, fontWeight: 600, color: T.textMuted, fontSize: 11, textTransform: "uppercase", letterSpacing: "0.5px" }}>
                Activity ({selectedTask.comments?.length || 0})
              </label>
              <div style={{ maxHeight: 220, overflowY: "auto", marginBottom: 10 }}>
                {(!selectedTask.comments || selectedTask.comments.length === 0) && <p style={{ color: T.textDim, fontSize: 12 }}>No activity yet</p>}
                {selectedTask.comments?.map((c, i) => (
                  <div key={i} style={{
                    padding: 10, borderRadius: 8, marginBottom: 6,
                    background: c.author === "System" ? "transparent" : T.card,
                    borderLeft: c.author === "System" ? `2px solid ${T.border}` : `2px solid ${T.accent}`,
                  }}>
                    <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 4 }}>
                      <span style={{ fontWeight: 600, fontSize: 11, color: c.author === "System" ? T.textDim : T.textMuted }}>{c.author}</span>
                      <span style={{ fontSize: 10, color: T.textDim }}>{new Date(c.time).toLocaleString([], { month: "short", day: "numeric", hour: "2-digit", minute: "2-digit" })}</span>
                    </div>
                    <p style={{ margin: 0, fontSize: 12, color: T.textMuted, lineHeight: 1.5 }}>{c.text}</p>
                  </div>
                ))}
              </div>
              <div style={{ display: "flex", gap: 8 }}>
                <input value={commentText} onChange={e => setCommentText(e.target.value)}
                  onKeyPress={e => { if (e.key === "Enter") addComment(selectedTask.id); }}
                  placeholder="Add a comment..."
                  style={{
                    flex: 1, padding: "8px 12px", background: T.card,
                    border: `1px solid ${T.border}`, borderRadius: 8, fontSize: 12,
                    color: T.text, outline: "none",
                  }}
                  onFocus={e => e.target.style.borderColor = T.accent}
                  onBlur={e => e.target.style.borderColor = T.border}
                />
                <button onClick={() => addComment(selectedTask.id)} style={{
                  padding: "8px 16px", background: T.accent, color: "white",
                  border: "none", borderRadius: 8, cursor: "pointer", fontWeight: 600, fontSize: 12,
                }}>
                  Send
                </button>
              </div>
            </div>

            {/* Timestamps */}
            <div style={{ fontSize: 11, color: T.textDim, borderTop: `1px solid ${T.border}`, paddingTop: 14, display: "flex", gap: 20 }}>
              <span>Created {new Date(selectedTask.createdAt).toLocaleDateString()}</span>
              <span>Updated {new Date(selectedTask.updatedAt).toLocaleDateString()}</span>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
