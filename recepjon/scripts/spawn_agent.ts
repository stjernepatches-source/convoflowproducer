import Retell from 'retell-sdk';
import * as fs from 'fs';
import * as path from 'path';
import dotenv from 'dotenv';

dotenv.config();

const apiKey = process.env.RETELL_API_KEY;

if (!apiKey) {
  console.error('Error: RETELL_API_KEY is not set in .env file');
  process.exit(1);
}

const client = new Retell({
  apiKey: apiKey,
});

interface AgentDefinition {
  agent_name: string;
  voice_id: string;
  flow_config: {
    name?: string; // Optional, might not be used by API
    description?: string;
    global_prompt: string;
    start_node_id: string;
    nodes: any[];
    tools?: any[];
    model_choice?: {
      model: string;
      temperature?: number;
    };
  };
}

async function main() {
  const args = process.argv.slice(2);
  if (args.length < 1) {
    console.error('Usage: ts-node scripts/spawn_agent.ts <agent_definition_file.json>');
    process.exit(1);
  }

  const filePath = path.resolve(args[0]);
  if (!fs.existsSync(filePath)) {
    console.error(`Error: File not found at ${filePath}`);
    process.exit(1);
  }

  const fileContent = fs.readFileSync(filePath, 'utf-8');
  let agentDef: AgentDefinition;
  try {
    agentDef = JSON.parse(fileContent);
  } catch (e) {
    console.error('Error: Invalid JSON file');
    process.exit(1);
  }

  console.log(`Creating Conversation Flow for agent: ${agentDef.agent_name}...`);

  try {
    const typeMapping: Record<string, string> = {
      "Logic Split Node": "branch",
      "Call Transfer": "bridge_transfer",
      "Agent Transfer": "transfer_agent",
      "Function": "function",
      "Ending": "end",
      "Extract Variable": "extract_variable",
      "Conversation": "conversation"
    };

    const mappedNodes = agentDef.flow_config.nodes.map(node => {
      if (typeMapping[node.type]) {
        return { ...node, type: typeMapping[node.type] };
      }
      return node;
    });

    // @ts-ignore - Assuming the SDK has this method, if not we might need to use raw fetch or check SDK version
    const flowResponse = await client.conversationFlow.create({
      name: agentDef.flow_config.name || agentDef.agent_name + " Flow",
      global_prompt: agentDef.flow_config.global_prompt,
      nodes: mappedNodes,
      tools: agentDef.flow_config.tools,
      start_node_id: agentDef.flow_config.start_node_id,
      model_choice: agentDef.flow_config.model_choice || { model: 'gpt-4o' },
    });

    console.log(`Conversation Flow created. ID: ${flowResponse.conversation_flow_id}`);

    console.log(`Creating Agent...`);
    const agentResponse = await client.agent.create({
      agent_name: agentDef.agent_name,
      voice_id: agentDef.voice_id,
      response_engine: {
        type: 'conversation_flow',
        conversation_flow_id: flowResponse.conversation_flow_id,
      },
    });

    console.log(`\nSUCCESS! Agent spawned.`);
    console.log(`Agent ID: ${agentResponse.agent_id}`);
    console.log(`Agent Name: ${agentResponse.agent_name}`);
    console.log(`Voice ID: ${agentResponse.voice_id}`);
    console.log(`Flow ID: ${flowResponse.conversation_flow_id}`);

  } catch (error) {
    console.error('Error spawning agent:', error);
    if (error instanceof Error) {
      console.error('Message:', error.message);
      // @ts-ignore
      if (error.response) {
        // @ts-ignore
        console.error('Response data:', JSON.stringify(error.response.data, null, 2));
      }
    }
    process.exit(1);
  }
}

main();
