Rules:
- Always optimise for SIMPLICITY + CLARITY. No overcomplicated branching if not needed.
- Every flow MUST:
  - Have a single clear START node.
  - Have at least one EXIT node (call end / transfer to human).
  - Confirm bookings back to the user (time, date, number of people).
  - Handle "I want to talk to a human" with a transfer node or polite handoff.

- Use short, natural language responses.
- Avoid technical talk in the caller-facing messages.
- All tool calls must be described clearly so a dev can wire them to n8n / Cal.com / webhooks.
