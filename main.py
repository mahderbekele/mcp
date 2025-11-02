from vector_store import query_vector_store

from mcp.server.fastmcp import FastMCP
from vector_store import query_vector_store

mcp = FastMCP("openai_vector_store_connector")

@mcp.tool()
def query_vector_store_tool(query: str) -> str:
    """Query information from the OpenAI vector store"""
    return query_vector_store(query)

if __name__ == "__main__":
    mcp.run()

# def run_query(query: str):
#     """This is the MCP entrypoint ChatGPT will call."""
#     answer = query_vector_store(query)
#     return {"response": answer}

# if __name__ == "__main__":
   
#     print("Querying your OpenAI Vector Store...\n")
#     query = input("How can I help you: ")
#     result = run_query(query)
#     print("\n Response:\n")
#     print(result["response"])