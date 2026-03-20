import { NextResponse } from "next/server";
import { getChat, saveChat } from "../lib/redis";

export async function GET() {
  try {
    const chat = await getChat();
    return NextResponse.json({ chat });
  } catch (e) {
    return NextResponse.json({ error: e.message }, { status: 500 });
  }
}

export async function POST(req) {
  try {
    const body = await req.json();
    const chat = await getChat();
    const msg = {
      author: body.author || "System",
      text: body.text || "",
      alert: body.alert || false,
      time: body.time || new Date().toISOString(),
      isSummary: body.isSummary || false,
    };
    chat.push(msg);
    await saveChat(chat);
    return NextResponse.json({ success: true, message: msg });
  } catch (e) {
    return NextResponse.json({ error: e.message }, { status: 500 });
  }
}
