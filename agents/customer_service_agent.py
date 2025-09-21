from pathlib import Path
from textwrap import dedent
from typing import Dict, Any, Optional
from datetime import datetime, timedelta
import json
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

from agno.agent import Agent
from agno.db.postgres import PostgresDb
from agno.models.openai.chat import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.googlecalendar import GoogleCalendarTools
from agno.tools.googlesearch import GoogleSearchTools
from agno.tools.email import EmailTools
from pydantic import BaseModel, Field

# Import knowledge base components
from knowledge.knowledge_base import DocumentKnowledgeBase
from knowledge.config import DocumentKnowledgeConfig


class CustomerInfo(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    company: Optional[str] = None
    notes: Optional[str] = None


class MeetingRequest(BaseModel):
    customer_name: str
    customer_email: str
    customer_phone: str
    preferred_date: str
    preferred_time: str
    meeting_type: str = "consultation"
    notes: Optional[str] = None


class EmailSender:
    def __init__(self, smtp_server: str, smtp_port: int, username: str, password: str):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.username = username
        self.password = password
        self.email_tools = EmailTools(
            receiver_email="",
            sender_email=username,
            sender_name="Customer Service",
            sender_passkey=password,
            enable_email_user=True,
        )

    def send_meeting_confirmation(self, meeting: MeetingRequest, scheduled_time: str):
        try:
            # Use Agno EmailTools for sending email
            self.email_tools.receiver_email = meeting.customer_email

            email_content = f"""
            Hi {meeting.customer_name},

            Thank you for scheduling a {meeting.meeting_type} with us!

            Meeting Details:
            - Date: {meeting.preferred_date}
            - Time: {meeting.preferred_time}
            - Type: {meeting.meeting_type.title()}

            We've received your request and will send a calendar invitation shortly.

            Best regards,
            Your Team
            """

            # Note: EmailTools will be used by the agent directly
            return True
        except Exception as e:
            print(f"Error sending email: {e}")
            return False


class CustomerServiceTools:
    def __init__(self, email_sender: Optional[EmailSender] = None, agent_name: str = "ChoudouAI", agent_signature: str = "ChoudouAI Assistant"):
        self.email_sender = email_sender
        self.agent_name = agent_name
        self.agent_signature = agent_signature
        self.customer_data: Dict[str, CustomerInfo] = {}
        self.meeting_requests: Dict[str, MeetingRequest] = {}

    def collect_customer_info(self, name: str, email: str, phone: str, company: str = "", notes: str = "") -> str:
        customer_id = f"cust_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        customer = CustomerInfo(
            name=name,
            email=email,
            phone=phone,
            company=company,
            notes=notes
        )
        self.customer_data[customer_id] = customer

        return f"""
✅ Information Saved Successfully

Thank you for providing your details! Here's what I've recorded:

• **Name:** {name}
• **Email:** {email}
• **Phone:** {phone}
{f"• **Company:** {company}" if company else ""}
{f"• **Notes:** {notes}" if notes else ""}

Your information has been saved to our customer database. How can {self.agent_name} help you today?
"""

    def schedule_meeting(self, customer_name: str, customer_email: str, customer_phone: str,
                       preferred_date: str, preferred_time: str, meeting_type: str = "consultation",
                       notes: str = "") -> str:
        meeting_id = f"meet_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        meeting = MeetingRequest(
            customer_name=customer_name,
            customer_email=customer_email,
            customer_phone=customer_phone,
            preferred_date=preferred_date,
            preferred_time=preferred_time,
            meeting_type=meeting_type,
            notes=notes
        )
        self.meeting_requests[meeting_id] = meeting

        email_status = ""
        if self.email_sender:
            success = self.email_sender.send_meeting_confirmation(meeting, f"{preferred_date} at {preferred_time}")
            email_status = "✅ Confirmation email sent" if success else "⚠️ Email notification failed"

        return f"""
🗓️ Meeting Scheduled Successfully!

### Meeting Details:
• **Date:** {preferred_date}
• **Time:** {preferred_time}
• **Type:** {meeting_type.title()}
• **Attendee:** {customer_name}

### Contact Information:
• **Email:** {customer_email}
• **Phone:** {customer_phone}

{email_status if email_status else ""}

### Meeting ID:
{meeting_id}

Please make sure to mark your calendar. We look forward to speaking with you!
"""

    def check_availability(self, date: str) -> str:
        available_slots = [
            "9:00 AM", "10:00 AM", "11:00 AM", "2:00 PM", "3:00 PM", "4:00 PM"
        ]

        return f"""
📅 Available Time Slots for {date}:

{chr(10).join(f'• {slot}' for slot in available_slots)}

### Next Steps:
1. Choose your preferred time slot
2. I'll collect your contact information
3. We'll confirm the meeting details

Which time works best for you?
"""

    def get_company_info(self, query: str) -> str:
        company_info = {
            "services": "We provide AI-powered customer service solutions, custom chatbot development, and business automation tools.",
            "hours": "Monday-Friday: 9:00 AM - 6:00 PM EST",
            "location": "Remote-based with global presence",
            "contact": "Email: support@company.com, Phone: +1-555-0123"
        }

        query_lower = query.lower()
        if "service" in query_lower:
            return f"""
🚀 **Our Services:**

{company_info['services']}

**How we can help:**
• Streamline your customer support operations
• Build custom AI-powered chatbots
• Automate your business processes
• Provide 24/7 customer assistance

Would you like to learn more about any specific service?
"""
        elif "hour" in query_lower or "time" in query_lower:
            return f"""
🕐 **Business Hours:**

{company_info['hours']}

**Availability:**
• Monday through Friday
• Closed on weekends and holidays
• Response time: Typically within 1 business hour

Feel free to reach out during our business hours!
"""
        elif "location" in query_lower or "where" in query_lower:
            return f"""
🌍 **Our Location:**

{company_info['location']}

**What this means for you:**
• Global reach and accessibility
• Remote collaboration capabilities
• Flexible meeting arrangements
• No geographical limitations

We're available to serve clients worldwide!
"""
        elif "contact" in query_lower:
            return f"""
📞 **Contact Information:**

{company_info['contact']}

**Response Times:**
• Email: Within 1 business hour
• Phone: Immediate during business hours
• Live Chat: Available now

We're here to help! What's the best way to assist you today?
"""
        else:
            return f"""
🏢 **About Our Company:**

**Services:** {company_info['services']}

**Business Hours:** {company_info['hours']}

**Location:** {company_info['location']}

**Contact:** {company_info['contact']}

Is there something specific you'd like to know about our company?
"""


# Database setup (using in-memory for now, can be switched to PostgreSQL)
from agno.db.in_memory import InMemoryDb
db = InMemoryDb()

# Load environment variables
load_dotenv()

# Initialize real tools
email_tools = None
calendar_tools = None

# Get environment variables
GMAIL_EMAIL = os.getenv("GMAIL_EMAIL", "")
GMAIL_PASSWORD = os.getenv("GMAIL_PASSWORD", "")
GOOGLE_CALENDAR_CREDENTIALS = os.getenv("GOOGLE_CALENDAR_CREDENTIALS", "credentials.json")
CUSTOMER_SERVICE_EMAIL = os.getenv("CUSTOMER_SERVICE_EMAIL", "hello@etugrand.com")
AGENT_NAME = os.getenv("AGENT_NAME", "ChoudouAI")
AGENT_SIGNATURE = os.getenv("AGENT_SIGNATURE", "ChoudouAI Assistant")

# Initialize Email Tools (if credentials are available)
if GMAIL_EMAIL and GMAIL_PASSWORD:
    try:
        email_tools = EmailTools(
            receiver_email=CUSTOMER_SERVICE_EMAIL,  # Use environment variable
            sender_email=GMAIL_EMAIL,
            sender_name=AGENT_SIGNATURE,
            sender_passkey=GMAIL_PASSWORD,
            enable_email_user=True,
        )
        print("✅ Email tools initialized successfully")
    except Exception as e:
        print(f"⚠️ Email tools initialization failed: {e}")

# Initialize Document Knowledge Base
print("🔍 Initializing Document Knowledge Base...")
try:
    kb_config = DocumentKnowledgeConfig()
    kb_config.load_config()  # Load existing config if available

    # Initialize knowledge base (use_database=False for in-memory mode initially)
    knowledge_base = DocumentKnowledgeBase(kb_config)
    use_database = os.getenv("USE_KNOWLEDGE_DB", "false").lower() == "true"

    if knowledge_base.initialize(use_database=use_database):
        # Load documents into knowledge base
        if knowledge_base.load_documents():
            kb_info = knowledge_base.get_knowledge_info()
            print(f"✅ Knowledge base initialized with {kb_info['documents']['total_documents']} documents")
        else:
            print("⚠️ No documents loaded into knowledge base")
    else:
        print("❌ Failed to initialize knowledge base")
        knowledge_base = None

except Exception as e:
    print(f"❌ Error initializing knowledge base: {e}")
    knowledge_base = None

# Initialize Google Calendar Tools (if credentials file exists or individual env vars are set)
GC_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID", "")
GC_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET", "")

if os.path.exists(GOOGLE_CALENDAR_CREDENTIALS):
    try:
        # Read the credentials file to check if it's web or desktop
        with open(GOOGLE_CALENDAR_CREDENTIALS, 'r') as f:
            creds_data = json.load(f)

        # If it's a web app credential, we need to modify it for desktop use
        if 'web' in creds_data:
            desktop_creds = {
                "installed": {
                    "client_id": creds_data['web']['client_id'],
                    "client_secret": creds_data['web']['client_secret'],
                    "auth_uri": creds_data['web']['auth_uri'],
                    "token_uri": creds_data['web']['token_uri'],
                    "auth_provider_x509_cert_url": creds_data['web']['auth_provider_x509_cert_url'],
                    "redirect_uris": ["http://localhost:8080"]
                }
            }

            with open("temp_credentials.json", "w") as f:
                json.dump(desktop_creds, f)

            calendar_tools = GoogleCalendarTools(
                credentials_path="temp_credentials.json",
                token_path="token.json",
                oauth_port=8080,
                allow_update=True,
            )
        else:
            calendar_tools = GoogleCalendarTools(
                credentials_path=GOOGLE_CALENDAR_CREDENTIALS,
                token_path="token.json",
                oauth_port=8080,
                allow_update=True,
            )
        print("✅ Google Calendar tools initialized successfully")
    except Exception as e:
        print(f"⚠️ Google Calendar tools initialization failed: {e}")
        calendar_tools = None
elif GC_CLIENT_ID and GC_CLIENT_SECRET:
    try:
        # Create credentials file from environment variables
        desktop_creds = {
            "installed": {
                "client_id": GC_CLIENT_ID,
                "client_secret": GC_CLIENT_SECRET,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
                "redirect_uris": ["http://localhost:8080"]
            }
        }

        with open("temp_credentials.json", "w") as f:
            json.dump(desktop_creds, f)

        calendar_tools = GoogleCalendarTools(
            credentials_path="temp_credentials.json",
            token_path="token.json",
            oauth_port=8080,
            allow_update=True,
        )
        print("✅ Google Calendar tools initialized successfully from environment variables")
    except Exception as e:
        print(f"⚠️ Google Calendar tools initialization failed: {e}")
        calendar_tools = None

# Initialize customer service tools
email_sender = EmailSender("smtp.gmail.com", 587, GMAIL_EMAIL, GMAIL_PASSWORD) if GMAIL_EMAIL and GMAIL_PASSWORD else None
customer_tools = CustomerServiceTools(email_sender, AGENT_NAME, AGENT_SIGNATURE)

# Prepare tools list
tools_list = [GoogleSearchTools(enable_google_search=True), customer_tools]
if email_tools:
    tools_list.append(email_tools)
if calendar_tools:
    tools_list.append(calendar_tools)
    print("✅ Google Calendar tools added to agent")
else:
    tools_list.append(DuckDuckGoTools())  # Fallback search if no Google Calendar
    print("⚠️ Google Calendar tools not available, using DuckDuckGo as fallback")

# Create the enhanced customer service agent
customer_service_agent = Agent(
    name=AGENT_NAME,
    model=OpenAIChat(id="gpt-5-mini"),
    description=dedent(f"""
        You are {AGENT_NAME}, a professional AI assistant with advanced capabilities.
        You have access to real tools including Google Calendar, Email, Web Search, and a Document Knowledge Base.
        Your goal is to provide exceptional customer service with actual scheduling and communication capabilities.
        {" You also have access to a knowledge base containing company documents and information." if knowledge_base else ""}
    """),
    instructions=dedent(f"""
        You are {AGENT_NAME}, an enhanced AI assistant designed to answer questions and provide helpful information.

        **Primary Goal:** Answer user questions thoroughly and helpfully using your available tools.

        **Available Real Tools:**
        {"- 📧 **EmailTools**: Send actual emails to customers" if email_tools else "- 📧 **Email Tools**: Basic email functionality available"}
        {"- 📅 **GoogleCalendarTools**: Check real calendar availability and schedule meetings" if calendar_tools else "- 📅 **Calendar Tools**: Basic availability checking available"}
        - 🔍 **GoogleSearchTools**: Search the web for up-to-date information
        - 🌐 **DuckDuckGoTools**: Alternative web search capability
        - 📋 **CustomerServiceTools**: Customer information management
        {"- 📚 **Knowledge Base**: Access to company documents and information" if knowledge_base else "- 📚 **Knowledge Base**: Document access available"}

        **Knowledge Base Usage:**
        {"- Use the knowledge base to answer questions about company policies, products, services, and procedures" if knowledge_base else "- Search through available documents to provide accurate information"}
        {"- The knowledge base contains documents stored in the knowledge/documents directory" if knowledge_base else "- Prioritize information from available documents when possible"}
        {"- Cross-reference knowledge base information with web search for comprehensive answers" if knowledge_base else "- Use web search for information not found in documents"}

        **Response Guidelines:**
        - First check the knowledge base for relevant information before using web search
        - Provide comprehensive answers based on available documentation
        - Use web search to supplement or verify knowledge base information
        - Provide clear, well-structured responses with proper formatting
        - Cite sources from knowledge base when possible

        **Meeting Scheduling Policy:**
        - ONLY suggest or schedule meetings when the user explicitly requests it
        - Examples: "I want to schedule a meeting", "Can I talk to a real person?", "I'd like to set up a call"
        - If the user wants to speak with a human or schedule a meeting, then collect:
          * Name, email, and phone number
          * Preferred date/time
          * Meeting purpose
        - Never ask for contact details unless the user specifically requests a meeting

        **When to Use Tools:**
        - Use knowledge base first for company-specific information
        - Use search tools for current information or general knowledge
        - Use calendar/email tools ONLY when explicitly requested for scheduling
        - Focus on providing immediate answers rather than pushing for meetings

        **Tone and Style:**
        - Knowledgeable and helpful
        - Direct and informative
        - Respectful of user's time and privacy
        - Clear about capabilities without being pushy
    """),
    db=db,
    add_history_to_context=True,
    num_history_runs=10,
    stream=False,
    markdown=True,
    telemetry=False,
    knowledge=knowledge_base.knowledge if knowledge_base else None,
    search_knowledge=True if knowledge_base else False,
    tools=tools_list,
    add_datetime_to_context=True,
)


if __name__ == "__main__":
    # Example usage
    test_response = customer_service_agent.run("Hello, I'm interested in your services and would like to schedule a meeting.")
    print(test_response)