// Agno Chatbot Widget Script
(function () {
    console.log('Agno Chatbot Widget script loaded');
    // Create and inject styles (same as n8n widget)
    const styles = `
        .agno-chat-widget {
            --chat--color-primary: var(--agno-chat-primary-color, #854fff);
            --chat--color-secondary: var(--agno-chat-secondary-color, #6b3fd4);
            --chat--color-background: var(--agno-chat-b    const chatContainer = document.createElement('div');    const toggleButton = document.createElement('button');
    toggleButton.className = \`chat-toggle\${config.style.position === 'left' ? ' position-left' : ''}\`;
    // Ensure positioning
    toggleButton.style.position = 'fixed';
    toggleButton.style.bottom = '20px';
    toggleButton.style.right = config.style.position === 'left' ? 'auto' : '20px';
    toggleButton.style.left = config.style.position === 'left' ? '20px' : 'auto';
    toggleButton.style.width = '60px';
    toggleButton.style.height = '60px';
    toggleButton.style.borderRadius = '30px';
    toggleButton.style.background = \`linear-gradient(135deg, \${config.style.primaryColor || '#854fff'} 0%, \${config.style.secondaryColor || '#6b3fd4'} 100%)\`;
    toggleButton.style.color = 'white';
    toggleButton.style.border = 'none';
    toggleButton.style.cursor = 'pointer';
    toggleButton.style.boxShadow = '0 4px 12px rgba(133, 79, 255, 0.3)';
    toggleButton.style.zIndex = '999';
    toggleButton.innerHTML = \`
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">
            <path d="M12 2C6.477 2 2 6.477 2 12c0 1.821.487 3.53 1.338 5L2.5 21.5l4.5-.838A9.955 9.955 0 0012 22c5.523 0 10-4.477 10-10S17.523 2 12 2zm0 18c-1.476 0-2.886-.313-4.156-.878l-3.156.586.586-3.156A7.962 7.962 0 014 12c0-4.411 3.589-8 8-8s8 3.589 8 8-3.589 8-8 8z"/>
        </svg>\`;hatContainer.className = \`chat-container\${config.style.position === 'left' ? ' position-left' : ''}\`;
    // Ensure positioning
    chatContainer.style.position = 'fixed';
    chatContainer.style.bottom = '20px';
    chatContainer.style.right = config.style.position === 'left' ? 'auto' : '20px';
    chatContainer.style.left = config.style.position === 'left' ? '20px' : 'auto';
    chatContainer.style.zIndex = '1000';
    chatContainer.style.display = 'none';
    chatContainer.style.width = '380px';
    chatContainer.style.height = '600px';
    chatContainer.style.background = config.style.backgroundColor || '#ffffff';
    chatContainer.style.borderRadius = '12px';
    chatContainer.style.boxShadow = '0 8px 32px rgba(133, 79, 255, 0.15)';
    chatContainer.style.border = '1px solid rgba(133, 79, 255, 0.2)';
    chatContainer.style.overflow = 'hidden';kground-color, #ffffff);
            --chat--color-font: var(--agno-chat-font-color, #333333);
            font-family: 'Geist Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
        }

        .agno-chat-widget .chat-container {
            position: fixed;
            bottom: 20px;
            right: 20px;
            z-index: 1000;
            display: none;
            width: 380px;
            height: 600px;
            background: var(--chat--color-background);
            border-radius: 12px;
            box-shadow: 0 8px 32px rgba(133, 79, 255, 0.15);
            border: 1px solid rgba(133, 79, 255, 0.2);
            overflow: hidden;
            font-family: inherit;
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
            padding: 16px;
            display: flex;
            align-items: center;
            gap: 12px;
            border-bottom: 1px solid rgba(133, 79, 255, 0.1);
            position: relative;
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
            padding: 20px;
            text-align: center;
            width: 100%;
            max-width: 300px;
            margin: 0 auto;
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
            padding: 12px 16px;
            margin: 8px 0;
            border-radius: 12px;
            max-width: 80%;
            word-wrap: break-word;
            font-size: 14px;
            line-height: 1.5;
            display: flex;
            flex-direction: column;
            animation: fadeIn 0.3s ease-in;
        }

        .agno-chat-widget .chat-message .message-content {
            margin-bottom: 4px;
        }

        .agno-chat-widget .chat-message .message-time {
            font-size: 10px;
            opacity: 0.6;
            align-self: flex-end;
        }

        .agno-chat-widget .chat-message.user .message-time {
            align-self: flex-start;
        }

        .agno-chat-widget .chat-message.user {
            background: linear-gradient(135deg, var(--chat--color-primary) 0%, var(--chat--color-secondary) 100%);
            color: white;
            align-self: flex-end;
            box-shadow: 0 4px 12px rgba(133, 79, 255, 0.2);
            border: none;
        }

        .agno-chat-widget .chat-message.bot {
            background: var(--chat--color-background);
            border: 1px solid rgba(133, 79, 255, 0.2);
            color: var(--chat--color-font);
            align-self: flex-start;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
        }

        .agno-chat-widget .chat-message.error {
            background: #fee;
            border: 1px solid #fcc;
            color: #c33;
        }

        .agno-chat-widget .typing {
            background: var(--chat--color-background);
            border: 1px solid rgba(133, 79, 255, 0.2);
            color: var(--chat--color-font);
            align-self: flex-start;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
        }

        .agno-chat-widget .typing-indicator {
            display: flex;
            gap: 4px;
            padding: 8px 0;
        }

        .agno-chat-widget .typing-indicator span {
            width: 6px;
            height: 6px;
            border-radius: 50%;
            background: var(--chat--color-primary);
            animation: typing 1.4s infinite ease-in-out;
        }

        .agno-chat-widget .typing-indicator span:nth-child(1) {
            animation-delay: -0.32s;
        }

        .agno-chat-widget .typing-indicator span:nth-child(2) {
            animation-delay: -0.16s;
        }

        .agno-chat-widget .chat-input {
            padding: 16px;
            background: var(--chat--color-background);
            border-top: 1px solid rgba(133, 79, 255, 0.1);
            display: flex;
            gap: 8px;
        }

        .agno-chat-widget .chat-input textarea {
            flex: 1;
            padding: 12px;
            border: 1px solid rgba(133, 79, 255, 0.2);
            border-radius: 8px;
            background: var(--chat--color-background);
            color: var(--chat--color-font);
            resize: none;
            font-family: inherit;
            font-size: 14px;
        }

        .agno-chat-widget .chat-input textarea::placeholder {
            color: var(--chat--color-font);
            opacity: 0.6;
        }

        .agno-chat-widget .chat-input button {
            background: linear-gradient(135deg, var(--chat--color-primary) 0%, var(--chat--color-secondary) 100%);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 0 20px;
            cursor: pointer;
            transition: transform 0.2s;
            font-family: inherit;
            font-weight: 500;
        }

        .agno-chat-widget .chat-input button:hover {
            transform: scale(1.05);
        }

        .agno-chat-widget .chat-toggle {
            position: fixed;
            bottom: 20px;
            right: 20px;
            width: 60px;
            height: 60px;
            border-radius: 30px;
            background: linear-gradient(135deg, var(--chat--color-primary) 0%, var(--chat--color-secondary) 100%);
            color: white;
            border: none;
            cursor: pointer;
            box-shadow: 0 4px 12px rgba(133, 79, 255, 0.3);
            z-index: 999;
            transition: transform 0.3s;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .agno-chat-widget .chat-toggle.position-left {
            right: auto;
            left: 20px;
        }

        .agno-chat-widget .chat-toggle:hover {
            transform: scale(1.05);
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

        .agno-chat-widget .loading {
            display: inline-block;
            width: 16px;
            height: 16px;
            border: 2px solid rgba(255, 255, 255, 0.3);
            border-radius: 50%;
            border-top-color: white;
            animation: spin 1s ease-in-out infinite;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        @keyframes typing {
            0%, 80%, 100% {
                transform: scale(0);
                opacity: 0.5;
            }
            40% {
                transform: scale(1);
                opacity: 1;
            }
        }

        @keyframes spin {
            to { transform: rotate(360deg); }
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
    console.log('Styles injected');

    // Default configuration
    const defaultConfig = {
        api: {
            url: 'http://localhost:8000/chat'  // Your Agno API endpoint
        },
        branding: {
            logo: '',
            name: '',
            welcomeText: '',
            responseTimeText: '',
            poweredBy: {
                text: 'Powered by Agno',
                link: 'https://github.com/agno-agi/agno'
            }
        },
        style: {
            primaryColor: '',
            secondaryColor: '',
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

    let currentSessionId = null;
    let isSending = false;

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
    // Ensure positioning
    chatContainer.style.position = 'fixed';
    chatContainer.style.bottom = '20px';
    chatContainer.style.right = config.style.position === 'left' ? 'auto' : '20px';
    chatContainer.style.left = config.style.position === 'left' ? '20px' : 'auto';
    chatContainer.style.zIndex = '1000';
    chatContainer.style.display = 'none';
    chatContainer.style.width = '380px';
    chatContainer.style.height = '600px';
    chatContainer.style.background = config.style.backgroundColor || '#ffffff';
    chatContainer.style.borderRadius = '12px';
    chatContainer.style.boxShadow = '0 8px 32px rgba(133, 79, 255, 0.15)';
    chatContainer.style.border = '1px solid rgba(133, 79, 255, 0.2)';
    chatContainer.style.overflow = 'hidden';

    const newConversationHTML = `
        <div class="brand-header" >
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
                Send us a message
            </button>
            <p class="response-text">${config.branding.responseTimeText}</p>
        </div>
    `;

    const chatInterfaceHTML = `
        <div class="chat-interface" >
            <div class="brand-header">
                <img src="${config.branding.logo}" alt="${config.branding.name}">
                <span>${config.branding.name}</span>
                <button class="close-button">×</button>
            </div>
            <div class="chat-messages"></div>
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
    toggleButton.className = `chat - toggle${config.style.position === 'left' ? ' position-left' : ''} `;
    toggleButton.innerHTML = `
        <svg xmlns = "http://www.w3.org/2000/svg" viewBox = "0 0 24 24" >
            <path d="M12 2C6.477 2 2 6.477 2 12c0 1.821.487 3.53 1.338 5L2.5 21.5l4.5-.838A9.955 9.955 0 0012 22c5.523 0 10-4.477 10-10S17.523 2 12 2zm0 18c-1.476 0-2.886-.313-4.156-.878l-3.156.586.586-3.156A7.962 7.962 0 014 12c0-4.411 3.589-8 8-8s8 3.589 8 8-3.589 8-8 8z" />
        </svg > `;

    widgetContainer.appendChild(chatContainer);
    widgetContainer.appendChild(toggleButton);
    document.body.appendChild(widgetContainer);

    const newChatBtn = chatContainer.querySelector('.new-chat-btn');
    const chatInterface = chatContainer.querySelector('.chat-interface');
    const messagesContainer = chatContainer.querySelector('.chat-messages');
    const textarea = chatContainer.querySelector('textarea');
    const sendButton = chatContainer.querySelector('button[type="submit"]');

    async function startNewConversation() {
        // Start new session
        currentSessionId = null;
        chatContainer.querySelector('.brand-header').style.display = 'none';
        chatContainer.querySelector('.new-conversation').style.display = 'none';
        chatInterface.classList.add('active');
    }

    async function sendMessage(message) {
        if (isSending) return;
        isSending = true;
        console.log('sendMessage called with:', message);

        // Disable input and button
        textarea.disabled = true;
        sendButton.disabled = true;
        sendButton.textContent = 'Sending...';

        // Add user message to UI
        const userMessageDiv = document.createElement('div');
        userMessageDiv.className = 'chat-message user';
        userMessageDiv.innerHTML = `<div class="message-content" > ${message}</div> <div class="message-time">${new Date().toLocaleTimeString()}</div>`;
        messagesContainer.appendChild(userMessageDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;

        // Show loading indicator
        const loadingDiv = document.createElement('div');
        loadingDiv.className = 'chat-message bot';
        loadingDiv.innerHTML = '<div class="loading"></div> Thinking...';
        messagesContainer.appendChild(loadingDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;

        try {
            const body = {
                message: message,
                session_id: currentSessionId
            };
            console.log('Sending request:', body);

            // Show typing indicator
            const typingDiv = document.createElement('div');
            typingDiv.className = 'chat-message bot typing';
            typingDiv.innerHTML = `
        <div class="typing-indicator" >
                    <span></span>
                    <span></span>
                    <span></span>
                </div>
        <div class="message-time">${new Date().toLocaleTimeString()}</div>
    `;
            messagesContainer.appendChild(typingDiv);
            messagesContainer.scrollTop = messagesContainer.scrollHeight;

            const response = await fetch(config.api.url, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(body)
            });

            // Remove typing indicator
            messagesContainer.removeChild(typingDiv);

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status} `);
            }

            const data = await response.json();

            // Update session ID
            currentSessionId = data.session_id;

            // Add bot response
            const botMessageDiv = document.createElement('div');
            botMessageDiv.className = 'chat-message bot';
            botMessageDiv.innerHTML = `<div class="message-content" > ${data.response}</div> <div class="message-time">${new Date().toLocaleTimeString()}</div>`;
            messagesContainer.appendChild(botMessageDiv);
            messagesContainer.scrollTop = messagesContainer.scrollHeight;

        } catch (error) {
            console.error('Error:', error);
            // Remove typing indicator if present
            const typingIndicator = messagesContainer.querySelector('.typing');
            if (typingIndicator) {
                messagesContainer.removeChild(typingIndicator);
            }

            // Add error message
            const errorDiv = document.createElement('div');
            errorDiv.className = 'chat-message bot error';
            errorDiv.innerHTML = `<div class="message-content" > Sorry, I encountered an error.Please try again.</div> <div class="message-time">${new Date().toLocaleTimeString()}</div>`;
            messagesContainer.appendChild(errorDiv);
            messagesContainer.scrollTop = messagesContainer.scrollHeight;
        } finally {
            isSending = false;
            textarea.disabled = false;
            sendButton.disabled = false;
            sendButton.textContent = 'Send';
        }
    }

    newChatBtn.addEventListener('click', startNewConversation);

    sendButton.addEventListener('click', () => {
        const message = textarea.value.trim();
        if (message) {
            sendMessage(message);
            textarea.value = '';
        }
    });

    textarea.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            const message = textarea.value.trim();
            if (message) {
                sendMessage(message);
                textarea.value = '';
            }
        }
    });

    toggleButton.addEventListener('click', () => {
        chatContainer.classList.toggle('open');
        chatContainer.style.display = chatContainer.classList.contains('open') ? 'flex' : 'none';
    });

    // Add close button handlers
    const closeButtons = chatContainer.querySelectorAll('.close-button');
    closeButtons.forEach(button => {
        button.addEventListener('click', () => {
            chatContainer.classList.remove('open');
            chatContainer.style.display = 'none';
        });
    });
})();