// Agno Chat Widget Script
(function () {
    // Create and inject styles
    const styles = `
        .agno-chat-widget {
            --chat--color-primary: var(--agno-chat-primary-color, #854fff);
            --chat--color-secondary: var(--agno-chat-secondary-color, #6b3fd4);
            --chat--color-background: var(--agno-chat-background-color, #ffffff);
            --chat--color-font: var(--agno-chat-font-color, #333333);
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
        }

        .agno-chat-widget .chat-container {
            position: fixed;
            bottom: 20px;
            right: 20px;
            z-index: 1000;
            display: none;
            width: 400px;
            height: 650px;
            background: var(--chat--color-background);
            border-radius: 16px;
            box-shadow: 0 20px 40px rgba(133, 79, 255, 0.15), 0 0 0 1px rgba(133, 79, 255, 0.1);
            overflow: hidden;
            font-family: inherit;
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
        }

        .agno-chat-widget .chat-container.position-left {
            right: auto;
            left: 20px;
        }

        .agno-chat-widget .chat-container.open {
            display: flex;
            flex-direction: column;
        }

        .agno-chat-widget .brand-header {
            padding: 20px;
            display: flex;
            align-items: center;
            gap: 14px;
            border-bottom: 1px solid rgba(133, 79, 255, 0.1);
            position: relative;
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.95) 0%, rgba(248, 250, 252, 0.95) 100%);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
        }

        .agno-chat-widget .close-button {
            position: absolute;
            right: 16px;
            top: 50%;
            transform: translateY(-50%);
            background: none;
            border: none;
            color: var(--chat--color-font);
            cursor: pointer;
            padding: 4px;
            display: flex;
            align-items: center;
            justify-content: center;
            transition: color 0.2s;
            font-size: 20px;
            opacity: 0.6;
        }

        .agno-chat-widget .close-button:hover {
            opacity: 1;
        }

        .agno-chat-widget .brand-header img {
            width: 32px;
            height: 32px;
        }

        .agno-chat-widget .brand-header span {
            font-size: 18px;
            font-weight: 500;
            color: var(--chat--color-font);
        }

        .agno-chat-widget .new-conversation {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            padding: 20px;
            text-align: center;
            width: 100%;
            max-width: 300px;
        }

        .agno-chat-widget .welcome-text {
            font-size: 24px;
            font-weight: 600;
            color: var(--chat--color-font);
            margin-bottom: 24px;
            line-height: 1.3;
        }

        .agno-chat-widget .new-chat-btn {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            width: 100%;
            padding: 16px 24px;
            background: linear-gradient(135deg, var(--chat--color-primary) 0%, var(--chat--color-secondary) 100%);
            color: white;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 16px;
            transition: transform 0.3s;
            font-weight: 500;
            font-family: inherit;
            margin-bottom: 12px;
        }

        .agno-chat-widget .new-chat-btn:hover {
            transform: scale(1.02);
        }

        .agno-chat-widget .message-icon {
            width: 20px;
            height: 20px;
        }

        .agno-chat-widget .response-text {
            font-size: 14px;
            color: var(--chat--color-font);
            opacity: 0.7;
            margin: 0;
        }

        .agno-chat-widget .chat-interface {
            display: none;
            flex-direction: column;
            height: 100%;
        }

        .agno-chat-widget .chat-interface.active {
            display: flex;
        }

        .agno-chat-widget .chat-messages {
            flex: 1;
            overflow-y: auto;
            padding: 20px;
            background: var(--chat--color-background);
            display: flex;
            flex-direction: column;
        }

        .agno-chat-widget .chat-message {
            padding: 14px 18px;
            margin: 10px 0;
            border-radius: 18px;
            max-width: 80%;
            word-wrap: break-word;
            font-size: 14px;
            line-height: 1.6;
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            transition: all 0.3s ease;
        }

        .agno-chat-widget .chat-message.user {
            background: linear-gradient(135deg, var(--chat--color-primary) 0%, var(--chat--color-secondary) 100%);
            color: white;
            align-self: flex-end;
            box-shadow: 0 6px 20px rgba(133, 79, 255, 0.3), 0 0 0 1px rgba(255, 255, 255, 0.1);
            border: none;
            transform-origin: bottom right;
            animation: messageSlideIn 0.3s ease-out;
        }

        .agno-chat-widget .chat-message.bot {
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.9) 0%, rgba(248, 250, 252, 0.9) 100%);
            border: 1px solid rgba(133, 79, 255, 0.15);
            color: var(--chat--color-font);
            align-self: flex-start;
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.08), 0 0 0 1px rgba(133, 79, 255, 0.05);
            transform-origin: bottom left;
            animation: messageSlideIn 0.3s ease-out;
        }

        .agno-chat-widget .chat-input {
            padding: 20px;
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.95) 0%, rgba(248, 250, 252, 0.95) 100%);
            border-top: 1px solid rgba(133, 79, 255, 0.1);
            display: flex;
            gap: 12px;
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
        }

        .agno-chat-widget .chat-input textarea {
            flex: 1;
            padding: 14px 18px;
            border: 1px solid rgba(133, 79, 255, 0.15);
            border-radius: 12px;
            background: rgba(255, 255, 255, 0.8);
            color: var(--chat--color-font);
            resize: none;
            font-family: inherit;
            font-size: 14px;
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            transition: all 0.3s ease;
        }

        .agno-chat-widget .chat-input textarea::placeholder {
            color: var(--chat--color-font);
            opacity: 0.6;
        }

        .agno-chat-widget .chat-input button {
            background: linear-gradient(135deg, var(--chat--color-primary) 0%, var(--chat--color-secondary) 100%);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 14px 24px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-family: inherit;
            font-weight: 500;
            font-size: 14px;
            box-shadow: 0 4px 15px rgba(133, 79, 255, 0.3);
        }

        .agno-chat-widget .chat-input button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(133, 79, 255, 0.4);
        }

        .agno-chat-widget .chat-toggle {
            position: fixed;
            bottom: 20px;
            right: 20px;
            width: 64px;
            height: 64px;
            border-radius: 32px;
            background: linear-gradient(135deg, var(--chat--color-primary) 0%, var(--chat--color-secondary) 100%);
            color: white;
            border: none;
            cursor: pointer;
            box-shadow: 0 8px 25px rgba(133, 79, 255, 0.4), 0 0 0 1px rgba(255, 255, 255, 0.1);
            z-index: 999;
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            display: flex;
            align-items: center;
            justify-content: center;
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
        }

        .agno-chat-widget .chat-toggle.position-left {
            right: auto;
            left: 20px;
        }

        .agno-chat-widget .chat-toggle:hover {
            transform: scale(1.1) translateY(-2px);
            box-shadow: 0 12px 35px rgba(133, 79, 255, 0.5), 0 0 0 1px rgba(255, 255, 255, 0.2);
        }

        .agno-chat-widget .chat-toggle svg {
            width: 24px;
            height: 24px;
            fill: currentColor;
        }

        .agno-chat-widget .chat-footer {
            padding: 8px;
            text-align: center;
            background: var(--chat--color-background);
            border-top: 1px solid rgba(133, 79, 255, 0.1);
        }

        .agno-chat-widget .chat-footer a {
            color: var(--chat--color-primary);
            text-decoration: none;
            font-size: 12px;
            opacity: 0.8;
            transition: opacity 0.2s;
            font-family: inherit;
        }

        .agno-chat-widget .chat-footer a:hover {
            opacity: 1;
        }

        .agno-chat-widget .typing-indicator {
            display: none;
            align-items: center;
            padding: 8px 16px;
            margin: 8px 0;
            border-radius: 12px;
            background: var(--chat--color-background);
            border: 1px solid rgba(133, 79, 255, 0.2);
            color: var(--chat--color-font);
            align-self: flex-start;
            font-size: 12px;
        }

        .agno-chat-widget .typing-indicator.active {
            display: flex;
        }

        .agno-chat-widget .typing-dots {
            display: flex;
            gap: 4px;
        }

        .agno-chat-widget .typing-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: var(--chat--color-primary);
            animation: typing 1.4s infinite;
        }

        .agno-chat-widget .typing-dot:nth-child(2) {
            animation-delay: 0.2s;
        }

        .agno-chat-widget .typing-dot:nth-child(3) {
            animation-delay: 0.4s;
        }

        @keyframes typing {
            0%, 60%, 100% {
                transform: translateY(0);
            }
            30% {
                transform: translateY(-10px);
            }
        }

        @keyframes messageSlideIn {
            0% {
                opacity: 0;
                transform: translateY(20px) scale(0.95);
            }
            100% {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
        }
    `;

    // Load Geist font
    const fontLink = document.createElement('link');
    fontLink.rel = 'stylesheet';
    fontLink.href = 'https://cdn.jsdelivr.net/npm/geist@1.0.0/dist/fonts/geist-sans/style.css';
    document.head.appendChild(fontLink);

    // Inject styles
    const styleSheet = document.createElement('style');
    styleSheet.textContent = styles;
    document.head.appendChild(styleSheet);

    // Default configuration
    const defaultConfig = {
        api: {
            url: ''
        },
        branding: {
            logo: '',
            name: 'Customer Service',
            welcomeText: 'Hi 👋, how can we help?',
            responseTimeText: 'We typically respond right away',
            poweredBy: {
                text: 'Powered by Agno',
                link: 'https://docs.agno.com'
            }
        },
        style: {
            primaryColor: '#854fff',
            secondaryColor: '#6b3fd4',
            position: 'right',
            backgroundColor: '#ffffff',
            fontColor: '#333333'
        }
    };

    // Merge user config with defaults
    const config = window.AgnoChatWidgetConfig ?
        {
            api: { ...defaultConfig.api, ...window.AgnoChatWidgetConfig.api },
            branding: { ...defaultConfig.branding, ...window.AgnoChatWidgetConfig.branding },
            style: { ...defaultConfig.style, ...window.AgnoChatWidgetConfig.style }
        } : defaultConfig;

    // Prevent multiple initializations
    if (window.AgnoChatWidgetInitialized) return;
    window.AgnoChatWidgetInitialized = true;

    let currentSessionId = '';
    let isProcessing = false;

    // Create widget container
    const widgetContainer = document.createElement('div');
    widgetContainer.className = 'agno-chat-widget';

    // Set CSS variables for colors
    widgetContainer.style.setProperty('--agno-chat-primary-color', config.style.primaryColor);
    widgetContainer.style.setProperty('--agno-chat-secondary-color', config.style.secondaryColor);
    widgetContainer.style.setProperty('--agno-chat-background-color', config.style.backgroundColor);
    widgetContainer.style.setProperty('--agno-chat-font-color', config.style.fontColor);

    const chatContainer = document.createElement('div');
    chatContainer.className = `chat-container${config.style.position === 'left' ? ' position-left' : ''}`;

    const newConversationHTML = `
        <div class="brand-header">
            <img src="${config.branding.logo}" alt="${config.branding.name}">
            <span>${config.branding.name}</span>
            <button class="close-button">×</button>
        </div>
        <div class="new-conversation">
            <h2 class="welcome-text">${config.branding.welcomeText}</h2>
            <button class="new-chat-btn">
                <svg class="message-icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">
                    <path fill="currentColor" d="M20 2H4c-1.1 0-2 .9-2 2v18l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zm0 14H5.2L4 17.2V4h16v12z"/>
                </svg>
                Start Conversation
            </button>
            <p class="response-text">${config.branding.responseTimeText}</p>
        </div>
    `;

    const chatInterfaceHTML = `
        <div class="chat-interface">
            <div class="brand-header">
                <img src="${config.branding.logo}" alt="${config.branding.name}">
                <span>${config.branding.name}</span>
                <button class="close-button">×</button>
            </div>
            <div class="chat-messages"></div>
            <div class="typing-indicator">
                <span>Agent is typing</span>
                <div class="typing-dots">
                    <div class="typing-dot"></div>
                    <div class="typing-dot"></div>
                    <div class="typing-dot"></div>
                </div>
            </div>
            <div class="chat-input">
                <textarea placeholder="Type your message here..." rows="1"></textarea>
                <button type="submit">Send</button>
            </div>
            <div class="chat-footer">
                <a href="${config.branding.poweredBy.link}" target="_blank">${config.branding.poweredBy.text}</a>
            </div>
        </div>
    `;

    chatContainer.innerHTML = newConversationHTML + chatInterfaceHTML;

    const toggleButton = document.createElement('button');
    toggleButton.className = `chat-toggle${config.style.position === 'left' ? ' position-left' : ''}`;
    toggleButton.innerHTML = `
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">
            <path d="M12 2C6.477 2 2 6.477 2 12c0 1.821.487 3.53 1.338 5L2.5 21.5l4.5-.838A9.955 9.955 0 0012 22c5.523 0 10-4.477 10-10S17.523 2 12 2zm0 18c-1.476 0-2.886-.313-4.156-.878l-3.156.586.586-3.156A7.962 7.962 0 014 12c0-4.411 3.589-8 8-8s8 3.589 8 8-3.589 8-8 8z"/>
        </svg>`;

    widgetContainer.appendChild(chatContainer);
    widgetContainer.appendChild(toggleButton);
    document.body.appendChild(widgetContainer);

    const newChatBtn = chatContainer.querySelector('.new-chat-btn');
    const chatInterface = chatContainer.querySelector('.chat-interface');
    const messagesContainer = chatContainer.querySelector('.chat-messages');
    const textarea = chatContainer.querySelector('textarea');
    const sendButton = chatContainer.querySelector('button[type="submit"]');
    const typingIndicator = chatContainer.querySelector('.typing-indicator');

    function generateUUID() {
        return crypto.randomUUID();
    }

    function showTypingIndicator() {
        typingIndicator.classList.add('active');
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    function hideTypingIndicator() {
        typingIndicator.classList.remove('active');
    }

    async function startNewConversation() {
        currentSessionId = generateUUID();

        chatContainer.querySelector('.brand-header').style.display = 'none';
        chatContainer.querySelector('.new-conversation').style.display = 'none';
        chatInterface.classList.add('active');

        const welcomeMessage = {
            message: "Hello! I'm your customer service assistant. How can I help you today?",
            sessionId: currentSessionId
        };

        const botMessageDiv = document.createElement('div');
        botMessageDiv.className = 'chat-message bot';
        botMessageDiv.textContent = welcomeMessage.message;
        messagesContainer.appendChild(botMessageDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    async function sendMessage(message) {
        if (isProcessing) return;
        isProcessing = true;

        const userMessageDiv = document.createElement('div');
        userMessageDiv.className = 'chat-message user';
        userMessageDiv.textContent = message;
        messagesContainer.appendChild(userMessageDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;

        showTypingIndicator();

        try {
            const response = await fetch(config.api.url, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    message: message,
                    sessionId: currentSessionId
                })
            });

            hideTypingIndicator();

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();

            // Handle team responses (array) or single response
            let responseText;
            if (data.responses && Array.isArray(data.responses)) {
                // Team response - combine all responses
                responseText = data.responses.map(r => r.content).join('\n\n');
            } else if (data.response) {
                // Single response
                responseText = data.response;
            } else if (data.message) {
                // Fallback
                responseText = data.message;
            } else {
                responseText = "I apologize, but I'm having trouble responding right now.";
            }

            const botMessageDiv = document.createElement('div');
            botMessageDiv.className = 'chat-message bot';
            botMessageDiv.textContent = responseText;
            messagesContainer.appendChild(botMessageDiv);
            messagesContainer.scrollTop = messagesContainer.scrollHeight;

        } catch (error) {
            hideTypingIndicator();
            console.error('Error:', error);

            const errorMessageDiv = document.createElement('div');
            errorMessageDiv.className = 'chat-message bot';
            errorMessageDiv.textContent = "I'm sorry, but I'm having trouble connecting to the service right now. Please try again later.";
            messagesContainer.appendChild(errorMessageDiv);
            messagesContainer.scrollTop = messagesContainer.scrollHeight;
        } finally {
            isProcessing = false;
        }
    }

    newChatBtn.addEventListener('click', startNewConversation);

    sendButton.addEventListener('click', () => {
        const message = textarea.value.trim();
        if (message && !isProcessing) {
            sendMessage(message);
            textarea.value = '';
        }
    });

    textarea.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            const message = textarea.value.trim();
            if (message && !isProcessing) {
                sendMessage(message);
                textarea.value = '';
            }
        }
    });

    toggleButton.addEventListener('click', () => {
        chatContainer.classList.toggle('open');
    });

    // Add close button handlers
    const closeButtons = chatContainer.querySelectorAll('.close-button');
    closeButtons.forEach(button => {
        button.addEventListener('click', () => {
            chatContainer.classList.remove('open');
        });
    });

    // Auto-resize textarea
    textarea.addEventListener('input', function() {
        this.style.height = 'auto';
        this.style.height = Math.min(this.scrollHeight, 120) + 'px';
    });
})();