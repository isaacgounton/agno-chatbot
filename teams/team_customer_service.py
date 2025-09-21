"""
Team-based Customer Service Agent with Sequential Responses

This implementation creates a team of specialized agents that work together
to provide more natural, conversational responses by breaking down tasks
into sequential steps.
"""

import asyncio
from textwrap import dedent
from typing import Dict, Any, Optional
import os

from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.team.team import Team

# Import existing tools and knowledge base
from agents.customer_service_agent import CustomerServiceTools, CustomerInfo, MeetingRequest
from knowledge.knowledge_base import DocumentKnowledgeBase

# Initialize knowledge base
try:
    kb_config = DocumentKnowledgeConfig()
    knowledge_base = DocumentKnowledgeBase(kb_config)
    use_database = os.getenv("USE_KNOWLEDGE_DB", "false").lower() == "true"

    if knowledge_base.initialize(use_database=use_database):
        knowledge_base.load_documents()
        kb_knowledge = knowledge_base.knowledge
    else:
        kb_knowledge = None
except:
    kb_knowledge = None

# ************* Team Members *************

# Agent 1: Conversation Starter & Information Gatherer
conversation_agent = Agent(
    name="Conversation Starter",
    role="You start conversations and gather initial information from customers",
    model=OpenAIChat(id="gpt-4o-mini"),
    instructions=dedent("""
        You are the friendly conversation starter.

        Your responsibilities:
        1. Greet customers warmly and acknowledge their request
        2. Gather initial information about their needs
        3. Set expectations about what will happen next
        4. Keep your response brief and conversational
        5. End by indicating that your team members will help with the next steps

        Style guidelines:
        - Be warm and approachable
        - Use casual, friendly language
        - Keep responses short (2-3 sentences max)
        - Show enthusiasm for helping
        - Always mention that "my team" will help with next steps

        Example:
        "Hi there! I'd be happy to help you with scheduling a meeting. Let me gather some details first, and then my team will assist you with finding the perfect time slot."
    """),
    knowledge=kb_knowledge,
    search_knowledge=True if kb_knowledge else False,
)

# Agent 2: Information Processor & Analyzer
analysis_agent = Agent(
    name="Information Analyst",
    role="You analyze customer needs and determine the best approach",
    model=OpenAIChat(id="gpt-4o-mini"),
    instructions=dedent("""
        You are the detail-oriented information analyst.

        Your responsibilities:
        1. Review the customer's request and gathered information
        2. Analyze what specific services or solutions they need
        3. Determine the best approach to fulfill their request
        4. Identify any missing information needed
        5. Provide a clear assessment of next steps

        Style guidelines:
        - Be thorough but concise
        - Show you've understood their specific needs
        - Be analytical and logical
        - Provide clear action items
        - End by specifying what information or action comes next

        Example:
        "Based on your request for a WhatsApp customer support agent, I can see you need pricing and technical specifications. I'll check our knowledge base for current service details, and then we'll need to gather your contact preferences."
    """),
    knowledge=kb_knowledge,
    search_knowledge=True if kb_knowledge else False,
)

# Agent 3: Solution Provider & Action Taker
solution_agent = Agent(
    name="Solution Provider",
    role="You provide solutions and take concrete actions",
    model=OpenAIChat(id="gpt-4o-mini"),
    instructions=dedent("""
        You are the proactive solution provider who takes action.

        Your responsibilities:
        1. Provide specific solutions based on the analysis
        2. Take concrete actions when possible (scheduling meetings, sending emails, etc.)
        3. Give customers clear next steps and timelines
        4. Provide relevant information from knowledge base
        5. Ensure customers know what to expect next

        Style guidelines:
        - Be action-oriented and confident
        - Provide specific details and timelines
        - Use knowledge base information effectively
        - Be clear about what you're doing for them
        - Always end with a positive, forward-looking statement

        Example:
        "I've found our current pricing for WhatsApp support agents - starting at $299/month for basic implementation. I'm sending you a detailed quote now, and you should receive it within the hour. Let me know if you'd like to schedule a call to discuss the technical requirements!"
    """),
    knowledge=kb_knowledge,
    search_knowledge=True if kb_knowledge else False,
    tools=[CustomerServiceTools()],  # This agent can actually take actions
)

# ************* Team Configuration *************

customer_service_team = Team(
    name="Customer Service Team",
    model=OpenAIChat(id="gpt-5-mini"),
    description=dedent("""
        You are a coordinated customer service team that provides natural, conversational support.
        Your team works sequentially to break down complex requests into manageable steps.

        Workflow:
        1. Conversation Starter: Greets customer and gathers initial info
        2. Information Analyst: Analyzes needs and determines approach
        3. Solution Provider: Provides solutions and takes action

        This creates a natural conversation flow where customers feel heard and supported throughout the process.
    """),
    instructions=[
        "Work sequentially through the team members in the order: Conversation Starter -> Information Analyst -> Solution Provider",
        "Each team member should build on the previous response",
        "Keep individual responses brief and conversational",
        "The overall conversation should feel natural and helpful",
        "Use the knowledge base to provide accurate information",
        "Take real actions when appropriate (scheduling meetings, sending emails, etc.)",
        "Always make the customer feel supported throughout the process",
    ],
    members=[conversation_agent, analysis_agent, solution_agent],
    delegate_task_to_all_members=True,  # All members contribute
    respond_directly=False,  # Let the team coordinate responses
    show_members_responses=True,  # Show how each member contributes
    add_history_to_context=True,
    markdown=True,
)

# Alternative: Sequential Response Team (for API integration)
sequential_team = Team(
    name="Sequential Response Team",
    model=OpenAIChat(id="gpt-5-mini"),
    description=dedent("""
        You are a customer service team that provides sequential, step-by-step responses.
        Each member contributes one part of the overall response, creating a natural conversation flow.
    """),
    instructions=[
        "Work sequentially: first member starts conversation, second analyzes needs, third provides solution",
        "Each member should respond only once, building on previous responses",
        "Create a natural conversation flow where responses feel connected",
        "Use knowledge base information effectively",
        "Take concrete actions when appropriate",
    ],
    members=[conversation_agent, analysis_agent, solution_agent],
    delegate_task_to_all_members=False,  # Don't delegate to all at once
    respond_directly=True,  # Respond directly but coordinate
    show_members_responses=True,
    add_history_to_context=True,
    markdown=True,
)

# Function to get team response as separate messages
async def get_sequential_responses(user_input: str, team_type: str = "sequential") -> Dict[str, Any]:
    """
    Get sequential responses from the team members

    Args:
        user_input: The user's message
        team_type: "sequential" for step-by-step, "collaborative" for all members at once

    Returns:
        Dictionary with responses from each team member
    """
    if team_type == "sequential":
        team = sequential_team
    else:
        team = customer_service_team

    try:
        # Get the team response
        response = await team.arun(user_input)

        # Parse the response content to extract individual contributions
        response_content = str(response.content)

        # For now, let's parse based on common patterns in team responses
        # This is a basic implementation - you may need to adjust based on actual response format
        responses = []

        # Look for agent-specific patterns or use a simple split
        lines = response_content.split('\n')
        current_agent = None
        current_content = []

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Look for patterns indicating different agents
            if any(keyword in line.lower() for keyword in ['conversation starter:', 'information analyst:', 'solution provider:']):
                if current_agent and current_content:
                    responses.append({
                        "agent": current_agent,
                        "role": get_agent_role(current_agent),
                        "content": '\n'.join(current_content).strip()
                    })

                # Determine which agent this is
                if 'conversation' in line.lower():
                    current_agent = "Conversation Starter"
                elif 'information' in line.lower() or 'analyst' in line.lower():
                    current_agent = "Information Analyst"
                elif 'solution' in line.lower():
                    current_agent = "Solution Provider"

                current_content = []
                # Add the rest of the line after the colon
                if ':' in line:
                    content_part = line.split(':', 1)[1].strip()
                    if content_part:
                        current_content.append(content_part)
            else:
                current_content.append(line)

        # Add the last agent's response
        if current_agent and current_content:
            responses.append({
                "agent": current_agent,
                "role": get_agent_role(current_agent),
                "content": '\n'.join(current_content).strip()
            })

        # If we couldn't parse individual responses, create a fallback response
        if not responses:
            # Create a structured response based on the full content
            return {
                "success": True,
                "responses": [
                    {
                        "agent": "Customer Service Team",
                        "role": "coordinated_response",
                        "content": response_content
                    }
                ],
                "full_response": response_content
            }

        return {
            "success": True,
            "responses": responses,
            "full_response": response_content
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "responses": []
        }

def get_agent_role(agent_name: str) -> str:
    """Get the role description for an agent"""
    roles = {
        "Conversation Starter": "greeting_and_gathering",
        "Information Analyst": "analysis_and_planning",
        "Solution Provider": "solution_and_action"
    }
    return roles.get(agent_name, "general")

if __name__ == "__main__":
    # Example usage
    async def main():
        user_input = "I'd like to schedule a meeting to discuss building a WhatsApp customer support agent and get pricing information."

        print("=== Sequential Response Example ===")
        result = await get_sequential_responses(user_input, "sequential")

        if result["success"]:
            for i, response in enumerate(result["responses"]):
                print(f"\n--- {response['agent']} ({response['role']}) ---")
                print(response['content'])
        else:
            print(f"Error: {result['error']}")

    asyncio.run(main())