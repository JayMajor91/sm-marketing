import { NextResponse } from "next/server";
import { getTasks, saveTasks, getChat, saveChat } from "../lib/redis";

const API_KEY = process.env.CORTEZ_API_KEY || "cortez-secret-key-2024";

const AGENT_MAP = {
  alex: "Alex Hormozi", saul: "Saul Bass", casey: "Casey Neistat",
  gary: "Gary Halbert", sarah: "Sarah Drasner", linus: "Linus Torvalds",
  james: "James Bach", ann: "Ann Handley", andrej: "Andrej Karpathy",
  claire: "Claire Hughes Johnson", warren: "Warren Buffett", pieter: "Pieter Levels",
  cortez: "Jarvis", jarvis: "Jarvis",
  ryan: "Ryan Serhant", toyota: "Mr. Toyota",
};

const EMOJI_MAP = {
  alex: "🚀", saul: "🎨", casey: "🎬", gary: "✍️", sarah: "🌐",
  linus: "💻", james: "🔍", ann: "📊", andrej: "🤖", claire: "⚙️",
  warren: "💰", pieter: "🎸", cortez: "🤖", jarvis: "🤖",
  ryan: "🏆", toyota: "🔧",
};

function checkAuth(req) {
  const key = req.headers.get("x-api-key");
  return key === API_KEY;
}

export async function POST(req) {
  if (!checkAuth(req)) {
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  }

  try {
    const body = await req.json();
    const { action } = body;

    switch (action) {
      case "get_tasks": {
        const tasks = await getTasks();
        return NextResponse.json({ success: true, tasks });
      }

      case "add_task": {
        const tasks = await getTasks();
        const task = {
          id: Date.now().toString(),
          title: body.title || "",
          description: body.description || "",
          priority: body.priority || "medium",
          status: body.priority === "urgent" ? "todo" : "backlog",
          comments: [],
          createdAt: new Date().toISOString(),
          updatedAt: new Date().toISOString(),
          claimedBy: null,
        };
        tasks.push(task);
        await saveTasks(tasks);

        const chat = await getChat();
        chat.push({
          author: "🤖 Jarvis",
          text: body.priority === "urgent"
            ? `🚨 URGENT: "${task.title}" needs immediate attention!`
            : `📋 New task added: "${task.title}"`,
          alert: body.priority === "urgent",
          time: new Date().toISOString(),
        });
        await saveChat(chat);

        return NextResponse.json({ success: true, task });
      }

      case "claim_task": {
        const tasks = await getTasks();
        const idx = tasks.findIndex((t) => t.id === body.taskId);
        if (idx === -1) return NextResponse.json({ success: false, error: "Task not found" });

        tasks[idx].claimedBy = body.agent;
        tasks[idx].status = "in-progress";
        tasks[idx].updatedAt = new Date().toISOString();
        tasks[idx].comments = [
          ...(tasks[idx].comments || []),
          { author: AGENT_MAP[body.agent] || body.agent, text: `${EMOJI_MAP[body.agent] || ""} I'm taking this task!`, time: new Date().toISOString() },
        ];
        await saveTasks(tasks);

        const chat = await getChat();
        chat.push({
          author: `${EMOJI_MAP[body.agent] || ""} ${AGENT_MAP[body.agent] || body.agent}`,
          text: `Claimed task: "${tasks[idx].title}"`,
          time: new Date().toISOString(),
          alert: false,
        });
        await saveChat(chat);

        return NextResponse.json({ success: true, task: tasks[idx] });
      }

      case "comment": {
        const tasks = await getTasks();
        const idx = tasks.findIndex((t) => t.id === body.taskId);
        if (idx === -1) return NextResponse.json({ success: false, error: "Task not found" });

        tasks[idx].comments = [
          ...(tasks[idx].comments || []),
          { author: AGENT_MAP[body.agent] || body.agent, text: body.text, time: new Date().toISOString() },
        ];
        tasks[idx].updatedAt = new Date().toISOString();
        await saveTasks(tasks);

        return NextResponse.json({ success: true, task: tasks[idx] });
      }

      case "update_status": {
        const tasks = await getTasks();
        const idx = tasks.findIndex((t) => t.id === body.taskId);
        if (idx === -1) return NextResponse.json({ success: false, error: "Task not found" });

        const oldStatus = tasks[idx].status;
        tasks[idx].status = body.status;
        tasks[idx].updatedAt = new Date().toISOString();
        tasks[idx].comments = [
          ...(tasks[idx].comments || []),
          { author: "System", text: `Task moved from ${oldStatus} to ${body.status}`, time: new Date().toISOString() },
        ];
        await saveTasks(tasks);

        if (body.status === "done" && oldStatus !== "done") {
          const chat = await getChat();
          const a = body.agent || tasks[idx].claimedBy || "cortez";
          chat.push({
            author: `${EMOJI_MAP[a] || "🤖"} ${AGENT_MAP[a] || a}`,
            text: `✅ Completed: "${tasks[idx].title}"`,
            time: new Date().toISOString(),
            alert: false,
          });
          await saveChat(chat);
        }

        return NextResponse.json({ success: true, task: tasks[idx] });
      }

      case "chat": {
        const chat = await getChat();
        chat.push({
          author: `${EMOJI_MAP[body.agent] || ""} ${AGENT_MAP[body.agent] || body.agent}`,
          text: body.text,
          alert: body.alert || false,
          time: new Date().toISOString(),
          isSummary: body.isSummary || false,
        });
        await saveChat(chat);
        return NextResponse.json({ success: true });
      }

      default:
        return NextResponse.json({ success: false, error: `Unknown action: ${action}` });
    }
  } catch (e) {
    return NextResponse.json({ error: e.message }, { status: 500 });
  }
}
