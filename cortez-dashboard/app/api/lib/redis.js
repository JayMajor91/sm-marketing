// Simple Upstash Redis REST client (no npm dependency needed)
const UPSTASH_URL = process.env.UPSTASH_REDIS_REST_URL;
const UPSTASH_TOKEN = process.env.UPSTASH_REDIS_REST_TOKEN;

async function redis(command, ...args) {
  const res = await fetch(`${UPSTASH_URL}`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${UPSTASH_TOKEN}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify([command, ...args]),
  });
  const data = await res.json();
  if (data.error) throw new Error(data.error);
  return data.result;
}

export async function getTasks() {
  const raw = await redis("GET", "cortez:tasks");
  return raw ? JSON.parse(raw) : [];
}

export async function saveTasks(tasks) {
  await redis("SET", "cortez:tasks", JSON.stringify(tasks));
}

export async function getChat() {
  const raw = await redis("GET", "cortez:chat");
  return raw ? JSON.parse(raw) : [];
}

export async function saveChat(chat) {
  // Keep last 200 messages
  const trimmed = chat.slice(-200);
  await redis("SET", "cortez:chat", JSON.stringify(trimmed));
}
