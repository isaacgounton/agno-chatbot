# Agno Customer Service Chat Widget

A professional customer service chat widget built with the Agno framework, featuring AI-powered responses, customer information collection, and meeting scheduling capabilities.

## Features

✅ **AI-Powered Customer Service**
- Built with Agno framework and GPT-4
- Professional, well-formatted responses
- Context-aware conversations

✅ **Customer Information Collection**
- Name, email, phone collection
- Company and notes storage
- Professional data management

✅ **Meeting Scheduling**
- Availability checking
- Meeting booking system
- Email confirmations (configurable)

✅ **Beautiful Widget Interface**
- Modern, responsive design
- Customizable branding and colors
- Mobile-friendly interface

✅ **Easy Integration**
- Simple script tag implementation
- Configurable via JavaScript
- No complex setup required

## Quick Start

### 1. Installation

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Environment Setup

Create a `.env` file with your OpenAI API key:

```env
OPENAI_API_KEY=your-openai-api-key-here
```

### 3. Start the API Server

```bash
source venv/bin/activate
source .env
python agno_chatbot_api.py
```

The API will be available at `http://0.0.0.0:8000`

### 4. Add Widget to Your Website

Add this code to your HTML:

```html
<script>
    window.AgnoChatWidgetConfig = {
        api: {
            url: 'http://0.0.0.0:8000/chat'  // Your API URL
        },
        branding: {
            logo: 'https://yourwebsite.com/logo.png',
            name: 'Your Company',
            welcomeText: 'Hi 👋, how can we help?',
            responseTimeText: 'We typically respond right away'
        },
        style: {
            primaryColor: '#854fff',
            secondaryColor: '#6b3fd4',
            position: 'right',
            backgroundColor: '#ffffff',
            fontColor: '#333333'
        }
    };
</script>
<script src="agno_chatbot_widget.js"></script>
```

## Configuration Options

### API Configuration
- `url`: Your chat API endpoint
- `timeout`: Request timeout (optional)

### Branding Configuration
- `logo`: Company logo URL
- `name`: Company name
- `welcomeText`: Welcome message
- `responseTimeText`: Response time notice

### Style Configuration
- `primaryColor`: Main theme color
- `secondaryColor`: Secondary theme color
- `position`: 'left' or 'right'
- `backgroundColor`: Chat background color
- `fontColor`: Text color

## Agent Capabilities

### Customer Service Functions
- **Greetings**: Professional welcome messages
- **Information Collection**: Gather customer details
- **Meeting Scheduling**: Book appointments
- **Company Information**: Answer business questions
- **General Inquiry**: Handle various customer requests

### Tool Integration
- **Customer Info Collection**: Save and manage customer data
- **Meeting Scheduling**: Check availability and book meetings
- **Company Information**: Provide business details
- **Web Search**: Answer general knowledge questions

### Response Formatting
- **Professional Layout**: Clean, structured responses
- **Visual Elements**: Emojis and formatting for engagement
- **Clear Information**: Well-organized details and next steps
- **Branding Consistency**: Matches your company's voice

## API Endpoints

### Chat Endpoint
```
POST /chat
Content-Type: application/json

{
  "message": "Hello, I'd like to schedule a meeting",
  "sessionId": "unique-session-id"
}
```

### Health Check
```
GET /health
```

### Session Management
```
GET /sessions/{session_id}
DELETE /sessions/{session_id}
GET /sessions
```

## File Structure

```
agno-chat-widget/
├── agno_chatbot_api.py          # FastAPI server
├── agno_chatbot_widget.js       # Chat widget frontend
├── customer_service_agent.py    # Agno agent implementation
├── requirements.txt             # Python dependencies
├── .env                         # Environment variables
├── test_api.py                  # API testing script
├── widget-test.html             # Widget testing page
└── README.md                    # This file
```

## Testing

### API Testing
```bash
source venv/bin/activate
source .env
python test_api.py
```

### Widget Testing
Open `widget-test.html` in your browser to test the widget interface.

## Customization

### Agent Behavior
Edit `customer_service_agent.py` to customize:
- Response prompts and instructions
- Available tools and capabilities
- Company information and services
- Meeting scheduling logic

### Widget Styling
Edit `agno_chatbot_widget.js` to customize:
- CSS styles and animations
- Widget behavior and interactions
- Response handling and error management
- Mobile responsiveness

### Email Integration
Configure email notifications in `customer_service_agent.py`:
```python
email_sender = EmailSender("smtp.gmail.com", 587, "your-email@gmail.com", "your-password")
```

## Troubleshooting

### Common Issues

**Agent Not Responding**
- Check OpenAI API key in `.env`
- Verify API key is valid and has credits
- Check network connectivity

**Widget Not Loading**
- Verify widget script path is correct
- Check browser console for errors
- Ensure API server is running

**Email Not Working**
- Verify SMTP configuration
- Check email server credentials
- Ensure email server allows sending

## 📚 Documentation

For more detailed information:

- [Agno Documentation](https://docs.agno.com)
- [FastAPI Documentation](https://fastapi.tiangolo.com)

## 🤝 Support

Need help? Join our [Discord community](https://agno.link/discord)
