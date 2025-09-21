# Agno Chatbot Widget

A self-hosted chatbot widget powered by Agno AI agents that you can embed on any website.

## Features

- 🤖 Powered by Agno AI agents with MCP support
- 🎨 Customizable branding and styling
- 💬 Real-time chat interface
- 🔒 Session-based conversations
- 📱 Responsive design
- 🚀 Easy to embed on any website

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Environment Variables

```bash
export OPENAI_API_KEY="your-openai-api-key"
```

### 3. Run the Backend API

```python
python agno_chatbot_api.py
```

The API will be available at `http://localhost:8000`

### 4. Embed on Your Website

Add this script to your HTML page:

```html
<script>
    window.AgnoChatWidgetConfig = {
        api: {
            url: 'http://localhost:8000/chat'  // Your API endpoint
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
            position: 'right', // 'left' or 'right'
            backgroundColor: '#ffffff',
            fontColor: '#333333'
        }
    };
</script>
<script src="path/to/agno_chatbot_widget.js"></script>
```

## Configuration Options

### API Configuration

- `url`: Your Agno API endpoint URL

### Branding Configuration

- `logo`: URL to your company logo
- `name`: Your company/brand name
- `welcomeText`: Welcome message shown to users
- `responseTimeText`: Response time information
- `poweredBy.text`: Footer text
- `poweredBy.link`: Footer link URL

### Style Configuration

- `primaryColor`: Main brand color (hex)
- `secondaryColor`: Secondary brand color (hex)
- `position`: Widget position ('left' or 'right')
- `backgroundColor`: Chat background color (hex)
- `fontColor`: Text color (hex)

## Deployment

### Backend Deployment

For production deployment, consider using:

- **Docker**: Containerize the FastAPI app
- **Railway/Vercel**: Serverless deployment
- **AWS/GCP/Azure**: Cloud deployment
- **nginx/Apache**: Reverse proxy setup

### Frontend Deployment

The widget script can be:

- Hosted on your own CDN
- Served from your web server
- Included directly in your HTML

## Security Considerations

- Set appropriate CORS origins in production
- Use HTTPS for all communications
- Consider authentication for the API
- Rate limiting for production use

## Customization

### Customizing the Agent

Edit `agno_chatbot_api.py` to customize the Agno agent:

```python
def create_agent():
    return Agent(
        model=OpenAIChat(id="gpt-4o"),  # Change model
        db=InMemoryDb(),
        add_history_to_context=True,
        num_history_runs=5,
        stream=False,
        markdown=True,
        telemetry=False,
        # Add custom instructions
        instructions="You are a helpful customer support assistant...",
        # Add tools
        tools=[YourCustomTools()],
    )
```

### Styling

The widget uses CSS custom properties for easy theming. You can override styles by adding custom CSS after the widget script.

## Examples

See the `examples/` directory for different configurations and use cases.</content>
<parameter name="filePath">/media/etugrand/DATA/DEV.ai/Agents/agno/cookbook/chatbot/README.md

cd /media/etugrand/DATA/DEV.ai/Agents/agno/cookbook/chatbot
pip install -r requirements.txt

python agno_chatbot_api.py
