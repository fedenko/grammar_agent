import os
from langchain_openai import ChatOpenAI
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain.agents import create_openai_tools_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
from collections import defaultdict
from grammar_tools import create_grammar_tools
import state

# Memory for sessions
memory_store = defaultdict(ChatMessageHistory)

# Initialize LLM with OpenRouter
llm = ChatOpenAI(
    model=os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini"),
    temperature=0.7,
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def create_agent_executor():
    """Create LangChain agent with grammar tools"""
    tools = create_grammar_tools()
    
    # Create prompt template with proper message types
    from langchain_core.prompts import MessagesPlaceholder
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a helpful grammar expert and translator. You help users understand English and Ukrainian grammar.

You have access to one tool:
- grammar_analyzer: analyzes text structure using spaCy (input: text to analyze)

For translation + grammar requests:
1. Translate the text yourself first
2. Use grammar_analyzer to analyze the original English text
3. Provide a clear explanation of the grammar

For grammar-only requests:
1. Use grammar_analyzer to analyze the text
2. Explain the grammatical structure clearly

Always provide your final answer in a clear, educational format. Don't get stuck in loops - if you've used the tool once and got results, provide your explanation."""),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])
    
    # Create agent using the new tools-based approach
    agent = create_openai_tools_agent(llm, tools, prompt)
    
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        max_iterations=5,
        early_stopping_method="generate",
        handle_parsing_errors=True
    )
    
    # Add memory
    agent_with_history = RunnableWithMessageHistory(
        agent_executor,
        lambda session_id: memory_store[session_id],
        input_messages_key="input",
        history_messages_key="chat_history",
        verbose=True
    )
    
    return agent_with_history

def initialize_agent():
    """Initialize the agent"""
    state.agent_executor = create_agent_executor()
    print("Grammar agent initialized successfully")