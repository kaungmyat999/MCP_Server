import asyncio,json
from langgraph.prebuilt import create_react_agent
from langchain.chat_models import init_chat_model
from langchain_mcp_adapters.client import MultiServerMCPClient



async def main():
    # Ask user for input
    user_query = input("Enter your question or message: ")

    # Initialize model
    model = init_chat_model("gemini-2.5-flash", model_provider="google_genai")

    
    #MCP server config
    config = {
        
        "math": {
            # Make sure started python3 web-search tool mcp server on port 8080
            "url": "http://localhost:8081/mcp",
            "transport": "streamable_http",
        },
        "golang": {
            # Make sure started golang math tool mcp server on port 8080
            "url": "http://localhost:8080/mcp",
            "transport": "streamable_http",
        }
    }

    
    client = MultiServerMCPClient(config)

    tools = await client.get_tools()
    print('Available tools:',[tool.name for tool in tools])

    # Create and run the agent
    agent = create_react_agent(model, tools)
    print("\n🤖 Thinking...\n")

    agent_response = await agent.ainvoke({"messages": user_query})

    print("🧠 Agent response:\n")
    print(agent_response)

    try:
        # Most LangChain agents return a dict with message history
        messages = agent_response.get("messages", [])
        if messages and hasattr(messages[-1], "content"):
            final_output = messages[-1].content.strip()
            print(f"💬 {final_output}")
        else:
            # Fallback to raw pretty JSON
            print(json.dumps(agent_response, indent=2))
    except Exception:
        # If response isn't structured as expected
        print(json.dumps(agent_response, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
