# Agent Definition Schema (Conversation Flow)

When designing an agent, create a JSON file (e.g., `agent_definitions/restaurant_agent.json`) with the following structure.
Ensure you follow the rules in `/directives/05_node_rules.md`.

```json
{
  "agent_name": "Name of the agent (e.g., 'Pasta Palace Receptionist')",
  "voice_id": "Voice ID from Retell (e.g., '11labs-Adrian')",
  "flow_config": {
    "name": "Name of the flow",
    "description": "Description of what the flow does",
    "start_speaker": "agent",
    "global_prompt": "You are a helpful assistant...",
    "start_node_id": "start",
    "tools": [
       {
        "type": "custom",
        "name": "check_availability",
        "tool_id": "check_availability",
        "description": "Check availability...",
        "url": "https://example.com/api/check",
        "method": "POST",
        "parameters": { ... }
       }
    ],
    "nodes": [
      {
        "id": "start",
        "type": "conversation",
        "instruction": {
          "type": "prompt",
          "text": "Greet the user and ask how you can help."
        },
        "edges": [
          {
            "id": "edge_1",
            "transition_condition": {
              "type": "prompt",
              "prompt": "User wants to book a table"
            },
            "destination_node_id": "booking_logic"
          }
        ]
      },
      {
        "id": "booking_logic",
        "type": "Logic Split Node",
        "instruction": {
            "type": "prompt",
            "text": "Determine if user knows the time."
        },
        "edges": [
            {
                "id": "edge_knows_time",
                "transition_condition": { "type": "prompt", "prompt": "User knows time" },
                "destination_node_id": "book_tool"
            }
        ]
      },
      {
          "id": "transfer_node",
          "type": "Call Transfer",
          "number": "+15550000000",
          "edges": []
      }
    ]
  }
}
```

## Supported Node Types
- `conversation`: Standard interaction.
- `Logic Split Node`: Branching based on intent.
- `Call Transfer`: Transfer to a phone number.
- `Ending`: End the conversation.
- `Agent Transfer`: Transfer to another AI agent.
- `Function`: Internal logic.
- `Extract Variable`: Capture data.

## Workflow
1. Create this JSON file.
2. Run: `python3 scripts/spawn_agent.py <path_to_json>`
