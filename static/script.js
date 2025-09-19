// static/script.js
const API_BASE = 'http://localhost:5000/api';

// DOM Elements
const chatMessages = document.getElementById('chat-messages');
const userInput = document.getElementById('user-input');
const currentTip = document.getElementById('current-tip');
const motivationQuote = document.getElementById('motivation-quote');

// Initialize the page
document.addEventListener('DOMContentLoaded', function() {
    getRandomTip();
    getMotivation();
    setupCategoryButtons();
});

// Set up category buttons
function setupCategoryButtons() {
    const buttons = document.querySelectorAll('.category-btn');
    buttons.forEach(button => {
        button.addEventListener('click', function() {
            buttons.forEach(btn => btn.classList.remove('active'));
            this.classList.add('active');
            const category = this.dataset.category;
            if (category === 'all') {
                getRandomTip();
            } else {
                getCategoryTips(category);
            }
        });
    });
}

// Get random study tip
async function getRandomTip() {
    try {
        const response = await fetch(`${API_BASE}/random-tip`);
        const data = await response.json();
        currentTip.textContent = data.tip;
    } catch (error) {
        currentTip.textContent = 'Unable to load study tip. Please try again.';
    }
}

// Get tips by category
async function getCategoryTips(category) {
    try {
        const response = await fetch(`${API_BASE}/study-tips?category=${category}`);
        const data = await response.json();
        // For now, just show a random tip from the category
        const randomTip = data.tips[Math.floor(Math.random() * data.tips.length)];
        currentTip.textContent = randomTip;
    } catch (error) {
        currentTip.textContent = 'Unable to load study tips. Please try again.';
    }
}

// Get motivational quote
async function getMotivation() {
    try {
        const response = await fetch(`${API_BASE}/motivation`);
        const data = await response.json();
        motivationQuote.textContent = data.quote;
    } catch (error) {
        motivationQuote.textContent = 'Stay focused and keep learning!';
    }
}

// Send message to chatbot
async function sendMessage() {
    const message = userInput.value.trim();
    if (!message) return;

    addMessage(message, 'user');
    userInput.value = '';

    try {
        const response = await fetch(`${API_BASE}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message: message })
        });

        const data = await response.json();
        addMessage(data.response, 'bot');
    } catch (error) {
        addMessage('Sorry, I encountered an error. Please try again.', 'bot');
    }
}

// Send quick message from button
function sendQuickMessage(message) {
    userInput.value = message;
    sendMessage();
}

// Add message to chat
function addMessage(text, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.innerHTML = `<strong>${sender === 'user' ? 'You' : 'Study Bot'}:</strong> ${text}`;
    
    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);
    
    // Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Handle Enter key press
function handleKeyPress(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}