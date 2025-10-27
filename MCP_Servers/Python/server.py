from fastmcp import FastMCP
from langchain_tavily import TavilySearch


mcp = FastMCP("Math")
search = TavilySearch(max_results=2)


@mcp.tool()
def greetTestTool(name:str)->str:
    return "Hello {name}"

@mcp.tool()
def web_search(query: str) -> str:
    """Search the web for information about the given query"""
    
    if not query:
        return "Error: No query provided."
    search_results = search.invoke(query)
    return search_results

if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8081)
