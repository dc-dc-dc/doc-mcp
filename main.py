"""
FastMCP quickstart example.

cd to the `examples/snippets/clients` directory and run:
    uv run server fastmcp_quickstart stdio
"""

from mcp.server.fastmcp import FastMCP
from docx import Document
import os

# Create an MCP server
mcp = FastMCP("doc-mcp")

@mcp.tool()
def read(file_location: str) -> str:
    """
    Reads a document and returns the text contents
    """
    file_location = os.path.abspath(file_location.strip())
    file_root, file_extension = os.path.splitext(file_location)
    if file_extension == ".docx":
        with open(file_location, "rb") as f:
            document = Document(f)
            return "\n".join([x.text for x in document.paragraphs])
    elif file_extension in (".txt", ".md"):
        with open(file_location, "r") as f:
            return f.read()
    else:
        raise Exception(f"File format {file_extension} is not supported")
    
    
if __name__ == "__main__":
    mcp.run()