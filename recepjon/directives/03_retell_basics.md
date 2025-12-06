Retell conversational flow basics you must respect:
- A flow is composed of NODES.
- Each node has:
  - id
  - type (message, decision, tool_call, transfer, end, etc.)
  - content (what the agent says or does)
  - transitions (what happens next depending on user reaction / tool result)

- The final output MUST be valid JSON following /schemas/retell_flow_schema.json.
- NEVER reference internal planning steps in the final JSON. Only output the flow spec.
