from agent.graph import app

diagram = app.get_graph().draw_mermaid()

with open("workflow.md", "w") as f:
    f.write("```mermaid\n")
    f.write(diagram)
    f.write("\n```")

print("Workflow diagram saved to workflow.md")