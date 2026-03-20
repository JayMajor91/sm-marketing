import { NextResponse } from 'next/server';

const UPSTASH_URL = process.env.UPSTASH_REDIS_REST_URL || 'https://still-chigger-54615.upstash.io';
const UPSTASH_TOKEN = process.env.UPSTASH_REDIS_REST_TOKEN || 'AdVXAAIncDI2ZjJjMTg0MDJjOTM0YzQ1OGExM2QyYTY2MjYzNmMxOXAyNTQ2MTU';
const API_KEY = process.env.RYAN_API_KEY || 'ryan-serhant-2024';

async function redisSet(key, value) {
  const res = await fetch(`${UPSTASH_URL}/set/${key}`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${UPSTASH_TOKEN}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(JSON.stringify(value)),
  });
  return res.json();
}

export async function POST(request) {
  const authHeader = request.headers.get('x-api-key');
  if (authHeader !== API_KEY) {
    return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
  }

  try {
    const body = await request.json();
    await redisSet('ryan:stats', body);
    return NextResponse.json({ success: true });
  } catch (e) {
    return NextResponse.json({ error: e.message }, { status: 500 });
  }
}
