import json
import os
import sys
import urllib.request
import urllib.error

# Load API Key
def get_api_key():
    # Try to load from .env file manually since we might not have python-dotenv
    try:
        with open('.env', 'r') as f:
            for line in f:
                if line.startswith('RETELL_API_KEY='):
                    return line.strip().split('=', 1)[1]
    except FileNotFoundError:
        pass
    
    return os.environ.get('RETELL_API_KEY')

API_KEY = get_api_key()

if not API_KEY:
    print("Error: RETELL_API_KEY not found in .env or environment variables.")
    sys.exit(1)

BASE_URL = "https://api.retellai.com"

def make_request(endpoint, method, data=None):
    url = f"{BASE_URL}{endpoint}"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    json_data = json.dumps(data).encode('utf-8') if data else None
    req = urllib.request.Request(url, data=json_data, headers=headers, method=method)
    
    try:
        with urllib.request.urlopen(req) as response:
            return json.loads(response.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        print(f"HTTP Error calling {endpoint}: {e.code}")
        print(e.read().decode('utf-8'))
        sys.exit(1)
    except Exception as e:
        print(f"Error calling {endpoint}: {e}")
        sys.exit(1)

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 spawn_agent.py <agent_definition_file.json>")
        sys.exit(1)

    file_path = sys.argv[1]
    try:
        with open(file_path, 'r') as f:
            agent_def = json.load(f)
    except Exception as e:
        print(f"Error reading JSON file: {e}")
        sys.exit(1)

    print(f"Creating Conversation Flow for agent: {agent_def['agent_name']}...")

    # 1. Create Conversation Flow
    flow_config = agent_def['flow_config']
    
    # Map friendly node types to API node types
    def map_node(node):
        type_mapping = {
            "Logic Split Node": "branch",
            "Call Transfer": "bridge_transfer",
            "Agent Transfer": "transfer_agent",
            "Function": "function",
            "Ending": "end",
            "Extract Variable": "extract_variable",
            "Conversation": "conversation"
        }
        if node.get('type') in type_mapping:
            node['type'] = type_mapping[node['type']]
        return node

    if 'nodes' in flow_config:
        flow_config['nodes'] = [map_node(n) for n in flow_config['nodes']]

    
    # Prepare payload for Create Conversation Flow
    # API expects: name, description, global_prompt, nodes, start_node_id, model_choice, tools, etc.
    flow_payload = {
        "name": flow_config.get('name', f"{agent_def['agent_name']} Flow"),
        "description": flow_config.get('description', ""),
        "global_prompt": flow_config['global_prompt'],
        "nodes": flow_config['nodes'],
        "start_node_id": flow_config['start_node_id'],
        "start_speaker": flow_config.get('start_speaker', 'agent'),
        "model_choice": flow_config.get('model_choice', {"type": "cascading", "model": "gpt-4o"}),
    }
    
    # Add tools if present (Retell API expects 'tools' at the top level of flow config for global tools, 
    # or within nodes. The schema we designed put them in flow_config.tools)
    if 'tools' in flow_config:
        flow_payload['tools'] = flow_config['tools']

    flow_response = make_request("/create-conversation-flow", "POST", flow_payload)
    flow_id = flow_response['conversation_flow_id']
    print(f"Conversation Flow created. ID: {flow_id}")

    # 2. Create Agent
    print(f"Creating Agent...")
    agent_payload = {
        "agent_name": agent_def['agent_name'],
        "voice_id": agent_def['voice_id'],
        "response_engine": {
            "type": "conversation-flow",
            "conversation_flow_id": flow_id
        }
    }
    
    agent_response = make_request("/create-agent", "POST", agent_payload)
    
    print(f"\nSUCCESS! Agent spawned.")
    print(f"Agent ID: {agent_response['agent_id']}")
    print(f"Agent Name: {agent_response['agent_name']}")
    print(f"Voice ID: {agent_response['voice_id']}")
    print(f"Flow ID: {flow_id}")

if __name__ == "__main__":
    main()
