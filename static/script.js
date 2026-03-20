// ─── DOM Elements ───
const chatMessages  = document.getElementById('chat-messages');
const userInput     = document.getElementById('user-input');
const btnSend       = document.getElementById('btn-send');
const btnReset      = document.getElementById('btn-reset');
const btnTheme      = document.getElementById('btn-theme');
const statusText    = document.getElementById('status-text');
const moodEmoji     = document.getElementById('mood-emoji');
const moodIndicator = document.getElementById('mood-indicator');
const quickActions  = document.getElementById('quick-actions');
const toast         = document.getElementById('toast');

let isTyping = false;

// ─── Theme Toggle ───
const savedTheme = localStorage.getItem('chatbot-theme') || 'dark';
document.body.setAttribute('data-theme', savedTheme);

btnTheme.addEventListener('click', () => {
    const current = document.body.getAttribute('data-theme');
    const next = current === 'dark' ? 'light' : 'dark';
    document.body.setAttribute('data-theme', next);
    localStorage.setItem('chatbot-theme', next);
});

// ─── Auto-resize textarea ───
userInput.addEventListener('input', () => {
    userInput.style.height = 'auto';
    userInput.style.height = Math.min(userInput.scrollHeight, 120) + 'px';
});

// ─── Send on Enter ───
userInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

btnSend.addEventListener('click', sendMessage);

// ─── Quick Actions ───
document.querySelectorAll('.quick-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        userInput.value = btn.dataset.message;
        sendMessage();
    });
});

// ─── Reset ───
btnReset.addEventListener('click', async () => {
    try {
        await fetch('/reset', { method: 'POST' });
        chatMessages.innerHTML = '';
        addBotMessage("Memory cleared! 🔄 Let's start fresh. How can I help you?");
        showToast('Conversation reset! 🔄');
        moodEmoji.textContent = '😐';
    } catch (err) {
        showToast('Failed to reset.');
    }
});

// ─── Send Message ───
async function sendMessage() {
    const message = userInput.value.trim();
    if (!message || isTyping) return;

    if (quickActions) quickActions.style.display = 'none';

    addUserMessage(message);
    userInput.value = '';
    userInput.style.height = 'auto';

    isTyping = true;
    statusText.textContent = 'Mini is typing...';
    const typingEl = addTypingIndicator();

    try {
        const res = await fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message }),
        });
        const data = await res.json();

        await new Promise(r => setTimeout(r, 600 + Math.random() * 800));
        typingEl.remove();

        addBotMessage(data.response, data.timestamp);
        updateMood(data.mood);

        statusText.textContent = data.name
            ? `Online • Chatting with ${data.name}`
            : 'Online • Ready to chat';
    } catch (err) {
        typingEl.remove();
        addBotMessage("Oops! Something went wrong. 😅");
        showToast('Connection error.');
    }

    isTyping = false;
}

function addUserMessage(text) {
    const time = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    const div = document.createElement('div');
    div.className = 'message user-message animate-in';
    div.innerHTML = `
        <div class="message-content">
            <div class="message-bubble">${escapeHtml(text)}</div>
            <span class="message-time">${time}</span>
        </div>
        <div class="message-avatar">🧑</div>
    `;
    chatMessages.appendChild(div);
    scrollToBottom();
}

function addBotMessage(text, time) {
    time = time || new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    const div = document.createElement('div');
    div.className = 'message bot-message animate-in';
    const fmt = escapeHtml(text).replace(/\n/g, '<br>');
    div.innerHTML = `
        <div class="message-avatar">🤖</div>
        <div class="message-content">
            <div class="message-bubble">${fmt}</div>
            <span class="message-time">${time}</span>
        </div>
    `;
    chatMessages.appendChild(div);
    scrollToBottom();
}

function addTypingIndicator() {
    const div = document.createElement('div');
    div.className = 'message bot-message typing-indicator animate-in';
    div.innerHTML = `
        <div class="message-avatar">🤖</div>
        <div class="message-content">
            <div class="message-bubble typing-bubble">
                <span class="dot"></span><span class="dot"></span><span class="dot"></span>
            </div>
        </div>
    `;
    chatMessages.appendChild(div);
    scrollToBottom();
    return div;
}

function updateMood(mood) {
    const moods = { happy: '😊', angry: '😠', neutral: '😐' };
    moodEmoji.textContent = moods[mood] || '😐';
    moodIndicator.setAttribute('title', `Detected mood: ${mood}`);
    moodIndicator.classList.add('pulse');
    setTimeout(() => moodIndicator.classList.remove('pulse'), 600);
}

function showToast(msg) {
    toast.textContent = msg;
    toast.classList.add('show');
    setTimeout(() => toast.classList.remove('show'), 3000);
}

function scrollToBottom() {
    requestAnimationFrame(() => { chatMessages.scrollTop = chatMessages.scrollHeight; });
}

function escapeHtml(text) {
    const d = document.createElement('div');
    d.appendChild(document.createTextNode(text));
    return d.innerHTML;
}

userInput.focus();
