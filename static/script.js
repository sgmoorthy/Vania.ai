let currentSessionId = null;
const NAMES = ["Michael Ross", "Sarah Chen", "Alex Thompson", "Priya Sharma", "David Kim", "Emily Davis"];

// Helper to get a stable random name for a Session ID
function getName(sid) {
    const hash = sid.split('').reduce((a, b) => a + b.charCodeAt(0), 0);
    return NAMES[hash % NAMES.length];
}

async function makeCall() {
    const phone = document.getElementById('phone').value;
    const btn = document.getElementById('callBtn');

    if (!phone) return;

    btn.disabled = true;
    btn.textContent = 'Calling...';

    try {
        const res = await fetch('/call', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ phone })
        });
        const data = await res.json();

        if (data.call_sid) {
            currentSessionId = data.call_sid;
            loadSession(currentSessionId);
            setTimeout(refreshSessions, 1000);
        } else {
            alert('Error: ' + (data.error || 'Failed'));
        }
    } catch (e) {
        alert('Network Error');
    } finally {
        btn.disabled = false;
        btn.textContent = 'Test Call';
    }
}

async function refreshSessions() {
    try {
        const res = await fetch('/api/sessions');
        const sessions = await res.json();
        renderSessionList(sessions);
    } catch (e) { console.error(e); }
}

function renderSessionList(sessions) {
    const container = document.getElementById('sessionList');
    container.innerHTML = '';

    if (sessions.length === 0) {
        container.innerHTML = '<div style="color:#64748b; font-size:0.9rem">No active calls.</div>';
        return;
    }

    sessions.forEach(s => {
        const name = getName(s.sid);
        const isActive = true; // Simplified: Assuming all in list are recent/active for demo

        const card = document.createElement('div');
        card.className = `call-card ${currentSessionId === s.sid ? 'active' : ''}`;
        card.onclick = () => loadSession(s.sid);

        card.innerHTML = `
            <div class="call-header">
                <span class="call-name">${name}</span>
                <span class="badge ${isActive ? 'active' : 'ended'}">${isActive ? 'Active' : 'Ended'}</span>
            </div>
            <div class="call-preview">
                ${s.preview || 'Connecting...'}
            </div>
        `;
        container.appendChild(card);
    });
}

async function loadSession(sid) {
    currentSessionId = sid;
    const name = getName(sid);
    document.getElementById('chatHeader').textContent = `Conversation with ${name}`;

    await refreshChat();

    // Highlight active card
    const cards = document.querySelectorAll('.call-card');
    cards.forEach(c => c.classList.remove('active'));
    refreshSessions(); // Re-render to update active state class
}

async function refreshChat() {
    if (!currentSessionId) return;

    try {
        const res = await fetch(`/api/sessions/${currentSessionId}`);
        const data = await res.json();
        const chatArea = document.getElementById('chatArea');
        const name = getName(currentSessionId);

        chatArea.innerHTML = '';

        if (!data.transcript || data.transcript.length === 0) {
            chatArea.innerHTML = '<div style="text-align:center; color:#94a3b8; margin-top:2rem;">Waiting for connection...</div>';
            return;
        }

        data.transcript.forEach(msg => {
            const div = document.createElement('div');
            div.className = `message ${msg.role}`;
            div.textContent = msg.text;
            chatArea.appendChild(div);
        });

        // Add Info Box at bottom (Mock Data based on context)
        const infoDiv = document.createElement('div');
        infoDiv.className = 'info-box';
        infoDiv.innerHTML = `
            <strong>Status:</strong> In Progress | 
            <strong>Lead:</strong> ${name} | 
            <strong>Product:</strong> Health Insurance
        `;
        chatArea.appendChild(infoDiv);

        // Scroll to bottom
        chatArea.scrollTop = chatArea.scrollHeight;
    } catch (e) { console.error(e); }
}

// Poll
setInterval(() => {
    if (currentSessionId) refreshChat();
}, 3000);

// Init
refreshSessions();
