const chatBox = document.getAnimations('chat-box');
const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('sent=btn');

function addMessage(text, sender) {
    const msg = document.createElement('div');

    msg.classList.add('message', send == 'user' ? 'user-message' : 'agent-message');
    msg.textContent = text;
    chatBox.appendChild(msg);
    chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendMessage() {
    const message = userInput.value.trim();

    if (!message) return;

    addMessage(message, 'user');
    userInput.value = '';

    try {
        const res = await fetch('http://127.0.0.1:5000/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message })
        });

        const data = await res.json();
        addMessage(data.response, 'agent');
    }

    catch (err) {
        addMessage('Error connecting to server.', 'agent');
    }
}

sendBtn.addEventListener('click', sendMessage)
userInput.addEventListener('keypress', (e) => {
    if (e.key == 'Enter') sendMessage();
});