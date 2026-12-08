const recallPrompts = {
  python: 'Without looking at the lab, when would you choose a dictionary over a list?',
  agent: 'From memory, what happens between a tool request and the next model response?',
  tools: 'How would you describe a tool input contract, and where should it be validated?',
  llm: 'Which pieces of a model call would you record to compare two runs?',
  eval: 'What would you keep fixed to compare two versions of an agent?',
  rag: 'Describe how a user query becomes a set of supporting passages.',
  guardrails: 'Where would you check user input and tool output in an agent loop?',
};

export const lessons = [
  ['python', 'Python foundations', 'Run the Python basics lab and explain how its data structures model the input.', 'l00_python_basics.py'],
  ['agent', 'Build an agent loop', 'Trace one tool call from model output through dispatch and back to the model.', 'l01_agent_loop.py'],
  ['tools', 'Define a tool schema', 'Identify the required arguments and explain where invalid input is rejected.', 'l02_tool_schema.py'],
  ['llm', 'Call an LLM', 'Run a model call and record the response and usage for the same input twice.', 'l03_llm_calls.py'],
  ['eval', 'Evaluate an agent', 'Run the evaluation lab and describe one failure the checks catch.', 'l04_eval.py'],
  ['rag', 'Retrieve supporting context', 'Trace a query through retrieval and inspect the returned context.', 'l05_rag.py'],
  ['guardrails', 'Add agent guardrails', 'Run the guardrails lab and identify where unsafe input is rejected.', 'l06_guardrails.py'],
].map(([id, title, objective, filename]) => ({ id, title, objective, filename, recallPrompt: recallPrompts[id] }));
