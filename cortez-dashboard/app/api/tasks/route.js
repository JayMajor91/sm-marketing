import { NextResponse } from "next/server";
import { getTasks, saveTasks } from "../lib/redis";

export async function GET() {
  try {
    const tasks = await getTasks();
    return NextResponse.json({ tasks });
  } catch (e) {
    return NextResponse.json({ error: e.message }, { status: 500 });
  }
}

export async function POST(req) {
  try {
    const body = await req.json();
    const tasks = await getTasks();
    const task = {
      id: body.id || Date.now().toString(),
      title: body.title || "",
      description: body.description || "",
      priority: body.priority || "medium",
      status: body.status || (body.priority === "urgent" ? "todo" : "backlog"),
      comments: body.comments || [],
      createdAt: body.createdAt || new Date().toISOString(),
      updatedAt: body.updatedAt || new Date().toISOString(),
      claimedBy: body.claimedBy || null,
    };
    tasks.push(task);
    await saveTasks(tasks);
    return NextResponse.json({ task });
  } catch (e) {
    return NextResponse.json({ error: e.message }, { status: 500 });
  }
}

export async function PUT(req) {
  try {
    const body = await req.json();
    const tasks = await getTasks();
    const idx = tasks.findIndex((t) => t.id === body.taskId);
    if (idx === -1) return NextResponse.json({ error: "Task not found" }, { status: 404 });

    if (body.status) tasks[idx].status = body.status;
    if (body.claimedBy !== undefined) tasks[idx].claimedBy = body.claimedBy;
    if (body.comments) tasks[idx].comments = body.comments;
    if (body.title) tasks[idx].title = body.title;
    if (body.description !== undefined) tasks[idx].description = body.description;
    if (body.priority) tasks[idx].priority = body.priority;
    tasks[idx].updatedAt = new Date().toISOString();

    await saveTasks(tasks);
    return NextResponse.json({ task: tasks[idx] });
  } catch (e) {
    return NextResponse.json({ error: e.message }, { status: 500 });
  }
}

export async function DELETE(req) {
  try {
    const body = await req.json();
    let tasks = await getTasks();
    tasks = tasks.filter((t) => t.id !== body.taskId);
    await saveTasks(tasks);
    return NextResponse.json({ success: true });
  } catch (e) {
    return NextResponse.json({ error: e.message }, { status: 500 });
  }
}
