'use client';
import { useState, useEffect } from 'react';

const REFRESH_INTERVAL = 30000;

function StatCard({ label, value, sub, color = '#10b981' }) {
  return (
    <div style={{
      background: '#111',
      borderRadius: 12,
      padding: '24px 20px',
      border: '1px solid #222',
      minWidth: 0,
    }}>
      <div style={{ fontSize: 13, color: '#888', fontWeight: 500, textTransform: 'uppercase', letterSpacing: 1 }}>{label}</div>
      <div style={{ fontSize: 36, fontWeight: 800, color, marginTop: 4, lineHeight: 1.1 }}>{value}</div>
      {sub && <div style={{ fontSize: 12, color: '#666', marginTop: 6 }}>{sub}</div>}
    </div>
  );
}

function ProgressBar({ current, target, color = '#10b981' }) {
  const pct = Math.min((current / target) * 100, 100);
  return (
    <div style={{ background: '#222', borderRadius: 8, height: 8, width: '100%', overflow: 'hidden' }}>
      <div style={{
        background: color,
        height: '100%',
        width: `${pct}%`,
        borderRadius: 8,
        transition: 'width 0.6s ease',
      }} />
    </div>
  );
}

function IndustryBar({ name, count, max }) {
  const pct = max > 0 ? (count / max) * 100 : 0;
  const colors = {
    'law firm': '#8b5cf6',
    'dental': '#06b6d4',
    'insurance': '#f59e0b',
    'real estate': '#10b981',
    'accounting': '#6366f1',
    'medical': '#ec4899',
    'marketing': '#f97316',
    'recruiting': '#14b8a6',
    'e-commerce': '#a855f7',
    'home services': '#84cc16',
    'property management': '#0ea5e9',
    'financial advisor': '#eab308',
    'auto dealer': '#ef4444',
    'logistics': '#64748b',
    'saas': '#22d3ee',
  };
  const color = colors[name.toLowerCase()] || '#10b981';

  return (
    <div style={{ marginBottom: 10 }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 4 }}>
        <span style={{ fontSize: 13, color: '#ccc', fontWeight: 500 }}>{name}</span>
        <span style={{ fontSize: 13, color: '#888' }}>{count}</span>
      </div>
      <div style={{ background: '#222', borderRadius: 4, height: 6, overflow: 'hidden' }}>
        <div style={{ background: color, height: '100%', width: `${pct}%`, borderRadius: 4, transition: 'width 0.4s ease' }} />
      </div>
    </div>
  );
}

function ActivityItem({ item }) {
  const icons = { sent: '📧', reply: '💬', meeting: '📅', closed: '💰', bounce: '❌', open: '👁️' };
  return (
    <div style={{
      display: 'flex', gap: 12, padding: '10px 0',
      borderBottom: '1px solid #1a1a1a', alignItems: 'flex-start',
    }}>
      <span style={{ fontSize: 18 }}>{icons[item.type] || '📋'}</span>
      <div style={{ flex: 1, minWidth: 0 }}>
        <div style={{ fontSize: 13, color: '#ddd', fontWeight: 500 }}>{item.text}</div>
        <div style={{ fontSize: 11, color: '#666', marginTop: 2 }}>{item.time}</div>
      </div>
    </div>
  );
}

export default function Dashboard() {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  async function fetchStats() {
    try {
      const res = await fetch('/api/stats', { cache: 'no-store' });
      let data = await res.json();
      // Handle double-encoded JSON from Redis
      if (typeof data === 'string') {
        try { data = JSON.parse(data); } catch {}
      }
      if (typeof data === 'string') {
        try { data = JSON.parse(data); } catch {}
      }
      setStats(data);
    } catch (e) {
      console.error('Failed to fetch stats:', e);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    fetchStats();
    const interval = setInterval(fetchStats, REFRESH_INTERVAL);
    return () => clearInterval(interval);
  }, []);

  if (loading) {
    return (
      <div style={{ background: '#0a0a0a', minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center', color: '#666' }}>
        Loading...
      </div>
    );
  }

  const p = stats?.pipeline || {};
  const o = stats?.outreach || {};
  const r = stats?.revenue || { target: 1000000, closed: 0, pipeline: 0 };
  const industries = stats?.industries || {};
  const activity = stats?.recentActivity || [];
  const maxIndustry = Math.max(...Object.values(industries), 1);

  const formatMoney = (n) => {
    if (n >= 1000000) return `$${(n / 1000000).toFixed(1)}M`;
    if (n >= 1000) return `$${(n / 1000).toFixed(0)}K`;
    return `$${n}`;
  };

  return (
    <div style={{ background: '#0a0a0a', minHeight: '100vh', color: '#fff', padding: '32px 24px' }}>
      <div style={{ maxWidth: 1200, margin: '0 auto' }}>

        {/* Header */}
        <div style={{ marginBottom: 32, display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', flexWrap: 'wrap', gap: 16 }}>
          <div>
            <h1 style={{ margin: 0, fontSize: 28, fontWeight: 800, letterSpacing: -0.5 }}>
              🤖 Ryan Serhant
            </h1>
            <p style={{ margin: '4px 0 0', color: '#666', fontSize: 14 }}>Autonomous Sales Agent — SM Marketing</p>
          </div>
          <div style={{ textAlign: 'right' }}>
            <div style={{ fontSize: 12, color: '#444' }}>Last updated</div>
            <div style={{ fontSize: 13, color: '#888' }}>
              {stats?.lastUpdated ? new Date(stats.lastUpdated).toLocaleString() : 'Waiting for data...'}
            </div>
          </div>
        </div>

        {/* Revenue Target */}
        <div style={{ background: '#111', border: '1px solid #222', borderRadius: 12, padding: 24, marginBottom: 24 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
            <div>
              <span style={{ fontSize: 13, color: '#888', fontWeight: 500, textTransform: 'uppercase', letterSpacing: 1 }}>Revenue Target</span>
              <div style={{ fontSize: 32, fontWeight: 800, color: '#10b981', marginTop: 2 }}>
                {formatMoney(r.closed)} <span style={{ fontSize: 16, color: '#444', fontWeight: 500 }}>/ {formatMoney(r.target)}</span>
              </div>
            </div>
            <div style={{ textAlign: 'right' }}>
              <div style={{ fontSize: 13, color: '#888' }}>Pipeline Value</div>
              <div style={{ fontSize: 22, fontWeight: 700, color: '#f59e0b' }}>{formatMoney(r.pipeline)}</div>
            </div>
          </div>
          <ProgressBar current={r.closed} target={r.target} />
          <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: 6 }}>
            <span style={{ fontSize: 11, color: '#555' }}>{((r.closed / r.target) * 100).toFixed(1)}% of goal</span>
            <span style={{ fontSize: 11, color: '#555' }}>6-month target</span>
          </div>
        </div>

        {/* Main Stats Grid */}
        <div style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(160px, 1fr))',
          gap: 12,
          marginBottom: 24,
        }}>
          <StatCard label="Total Leads" value={p.totalLeads || 0} sub={`${p.leadsWithEmail || 0} with email`} color="#8b5cf6" />
          <StatCard label="Emails Sent" value={o.totalSent || 0} sub={`${o.todaySent || 0} today`} color="#06b6d4" />
          <StatCard label="Contacted" value={p.contacted || 0} sub={`${o.rejected || 0} bounced`} color="#f59e0b" />
          <StatCard label="Replies" value={p.replied || 0} sub={`${o.replyRate || 0}% rate`} color="#10b981" />
          <StatCard label="Meetings" value={p.meetings || 0} color="#ec4899" />
          <StatCard label="Deals Closed" value={p.closed || 0} color="#22c55e" />
        </div>

        {/* Two Column Layout */}
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 16 }}>

          {/* Pipeline by Score */}
          <div style={{ background: '#111', border: '1px solid #222', borderRadius: 12, padding: 24 }}>
            <h3 style={{ margin: '0 0 16px', fontSize: 15, fontWeight: 600, color: '#ccc' }}>Pipeline Breakdown</h3>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', padding: '8px 12px', background: '#1a1a1a', borderRadius: 8 }}>
                <span style={{ color: '#ef4444' }}>🔥 Hot</span>
                <span style={{ fontWeight: 700 }}>{p.hot || 0}</span>
              </div>
              <div style={{ display: 'flex', justifyContent: 'space-between', padding: '8px 12px', background: '#1a1a1a', borderRadius: 8 }}>
                <span style={{ color: '#f59e0b' }}>🟡 Warm</span>
                <span style={{ fontWeight: 700 }}>{p.warm || 0}</span>
              </div>
              <div style={{ display: 'flex', justifyContent: 'space-between', padding: '8px 12px', background: '#1a1a1a', borderRadius: 8 }}>
                <span style={{ color: '#3b82f6' }}>🔵 Cool</span>
                <span style={{ fontWeight: 700 }}>{p.cool || 0}</span>
              </div>
            </div>

            <h3 style={{ margin: '24px 0 16px', fontSize: 15, fontWeight: 600, color: '#ccc' }}>Outreach Funnel</h3>
            <div style={{ display: 'flex', flexDirection: 'column', gap: 4 }}>
              {[
                { label: 'Discovered', value: p.totalLeads || 0, color: '#8b5cf6' },
                { label: 'With Email', value: p.leadsWithEmail || 0, color: '#6366f1' },
                { label: 'Contacted', value: p.contacted || 0, color: '#06b6d4' },
                { label: 'Replied', value: p.replied || 0, color: '#10b981' },
                { label: 'Meeting Booked', value: p.meetings || 0, color: '#f59e0b' },
                { label: 'Closed', value: p.closed || 0, color: '#22c55e' },
              ].map((step, i) => (
                <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 8, padding: '6px 0' }}>
                  <div style={{ width: 8, height: 8, borderRadius: '50%', background: step.color, flexShrink: 0 }} />
                  <span style={{ fontSize: 13, color: '#999', flex: 1 }}>{step.label}</span>
                  <span style={{ fontSize: 14, fontWeight: 600, color: step.color }}>{step.value}</span>
                </div>
              ))}
            </div>
          </div>

          {/* Industries + Activity */}
          <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
            {/* Industries */}
            <div style={{ background: '#111', border: '1px solid #222', borderRadius: 12, padding: 24 }}>
              <h3 style={{ margin: '0 0 16px', fontSize: 15, fontWeight: 600, color: '#ccc' }}>Outreach by Industry</h3>
              {Object.entries(industries).length > 0 ? (
                Object.entries(industries)
                  .sort(([, a], [, b]) => b - a)
                  .map(([name, count]) => (
                    <IndustryBar key={name} name={name} count={count} max={maxIndustry} />
                  ))
              ) : (
                <div style={{ color: '#555', fontSize: 13 }}>No outreach data yet</div>
              )}
            </div>

            {/* Recent Activity */}
            <div style={{ background: '#111', border: '1px solid #222', borderRadius: 12, padding: 24, flex: 1 }}>
              <h3 style={{ margin: '0 0 12px', fontSize: 15, fontWeight: 600, color: '#ccc' }}>Recent Activity</h3>
              {activity.length > 0 ? (
                activity.slice(0, 10).map((item, i) => <ActivityItem key={i} item={item} />)
              ) : (
                <div style={{ color: '#555', fontSize: 13 }}>No activity yet</div>
              )}
            </div>
          </div>
        </div>

        {/* Footer */}
        <div style={{ textAlign: 'center', marginTop: 32, color: '#333', fontSize: 12 }}>
          SM Marketing — Autonomous AI Sales Agent • Auto-refreshes every 30s
        </div>
      </div>
    </div>
  );
}
