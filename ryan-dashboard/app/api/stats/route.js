import { NextResponse } from 'next/server';

const UPSTASH_URL = process.env.UPSTASH_REDIS_REST_URL || 'https://still-chigger-54615.upstash.io';
const UPSTASH_TOKEN = process.env.UPSTASH_REDIS_REST_TOKEN || 'AdVXAAIncDI2ZjJjMTg0MDJjOTM0YzQ1OGExM2QyYTY2MjYzNmMxOXAyNTQ2MTU';

async function redisGet(key) {
  try {
    const res = await fetch(`${UPSTASH_URL}/get/${key}`, {
      headers: { Authorization: `Bearer ${UPSTASH_TOKEN}` },
      cache: 'no-store',
    });
    const data = await res.json();
    if (!data.result) return null;
    // Handle double-encoded JSON strings
    let parsed = data.result;
    if (typeof parsed === 'string') {
      try { parsed = JSON.parse(parsed); } catch {}
    }
    if (typeof parsed === 'string') {
      try { parsed = JSON.parse(parsed); } catch {}
    }
    return parsed;
  } catch {
    return null;
  }
}

export async function GET() {
  const stats = await redisGet('ryan:stats');

  if (!stats) {
    return NextResponse.json({
      lastUpdated: null,
      pipeline: {
        totalLeads: 0,
        leadsWithEmail: 0,
        hot: 0,
        warm: 0,
        cool: 0,
        contacted: 0,
        replied: 0,
        meetings: 0,
        closed: 0,
      },
      outreach: {
        totalSent: 0,
        todaySent: 0,
        rejected: 0,
        openRate: 0,
        replyRate: 0,
      },
      revenue: {
        target: 1000000,
        closed: 0,
        pipeline: 0,
      },
      industries: {},
      recentActivity: [],
    });
  }

  return NextResponse.json(stats);
}
