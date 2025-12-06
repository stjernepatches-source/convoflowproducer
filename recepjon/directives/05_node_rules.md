# RETELL NODE TYPE MAPPING RULES

When generating agents for Retell, you MUST use the exact node types shown below.  
Any internal terminology like “branch”, “bridge_transfer”, or “tool_call” must be translated into the correct Retell node type.

---

## 1. Logic / Branching
**If you want to create a branching decision block**, you MUST output:

### ➜ `Logic Split Node`

Use this instead of:
- branch  
- logic_split  
- decision node  

---

## 2. Human Call Transfer
**If you want to transfer the caller to a human**, you MUST output:

### ➜ `Call Transfer`

Use this instead of:
- bridge_transfer  
- transfer_call  
- call_handoff  

**Rule:**  
ALWAYS put a `Conversation` node before the transfer.  
Example text:  
“Sure, I can transfer you now. One moment!”

---

## 3. AI Agent Transfer
**If transferring to another AI agent**, you MUST output:

### ➜ `Agent Transfer`

Use this instead of:
- agent_handoff  
- ai_transfer  

---

## 4. Function Logic
**Any internal logic, formatting, or data handling MUST be placed in:**

### ➜ `Function`

Use this instead of:
- function_node  
- logic_function  
- script_block  

Functions are ONLY for logic.  
No dialog inside them.

---

## 5. Ending the Call
**If you want to end the call**, you MUST output:

### ➜ `Ending`

Use this instead of:
- end  
- terminate  
- finish_call  

---

## 6. Extracting Variables
If you need to pull structured variables from user message, always use:

### ➜ `Extract Variable`

Use this instead of:
- parse  
- extract  
- capture  

---

## 7. Appointment Tool Calls

### You MUST NOT create custom tool_call nodes.

Retell only supports:  
- `check_availability`  
- `book_appointment`

These tools run INSIDE conversation/logic flows as part of the node’s configuration.

**When booking appointments, all SMS verification is automatically handled by `book_appointment`.  
Do NOT create SMS nodes for verification.**

---

## 8. Universal Node Structure Rules
- Always place a Conversation node BEFORE a tool call or transfer.  
- Always place a Conversation node AFTER a booking tool call to confirm success.  
- Logic Split Nodes must have complete branches.  
- Use Function nodes whenever internal logic is needed.  
- Use Call Transfer ONLY for human handoff.  
- Use Agent Transfer ONLY for switching to another AI agent.

---

## 9. Summary Mapping Table

| Concept You Think | Required Retell Node Type |
|-------------------|----------------------------|
| branch / logic / decision | Logic Split Node |
| bridge_transfer / transfer_call | Call Transfer |
| transfer to AI agent | Agent Transfer |
| function, logic, compute | Function |
| end, stop, finish | Ending |
| parse, capture info | Extract Variable |

Always use these exact node types when generating Retell conversational flows.
