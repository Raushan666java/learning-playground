# Trending AI/ML Platforms Interview Questions

## Q1: What is DeepSeek and what makes it notable?
**A**: Chinese AI lab behind DeepSeek-V3 and DeepSeek-R1. R1 uses reinforcement learning for chain-of-thought reasoning, achieving OpenAI o1-level performance at a fraction of the cost. Notable for being open-weight and highly efficient.

## Q2: How does n8n work for AI workflow automation?
**A**: Open-source workflow automation tool with a visual builder. Create AI workflows: trigger → LLM node → tool calls → output. Supports 400+ integrations, self-hosting, and AI-specific nodes for OpenAI, Claude, LangChain, and vector stores.

## Q3: What is Ollama and how do you use it?
**A**: Local LLM runner for macOS, Linux, and Windows. Download models with `ollama pull llama3.2`, run with `ollama run llama3.2`. Supports OpenAI-compatible API for integration. Popular for prototyping and offline use.

## Q4: What is vLLM and why is it important?
**A**: High-throughput LLM serving engine. Uses PagedAttention for efficient KV cache management, continuous batching, and tensor parallelism. Achieves 2-4x higher throughput than Hugging Face's default implementation. Standard for self-hosted deployment.

## Q5: How do Hugging Face and Ollama complement each other?
**A**: Hugging Face is the model hub (download, upload, share models). Ollama is the local runner (serve models locally). Typical workflow: download from Hugging Face → convert to GGUF → serve with Ollama for local inference.

## Q6: What is Unsloth and how does it speed up fine-tuning?
**A**: Library that optimizes LoRA/QLoRA fine-tuning with custom CUDA kernels. 2x faster training, 50% less memory. Works with Llama, Mistral, Gemma. Drop-in replacement for Hugging Face Transformers Trainer.

## Q7: What is the Vercel AI SDK?
**A**: TypeScript toolkit for building AI apps. Provides streaming, tool calling, and multi-modal support with providers (OpenAI, Anthropic, Google). Simplifies frontend/backend AI integration. Key features: `useChat` hook, `streamText`, tool definitions.

## Q8: How do agent platforms like CrewAI and AutoGen differ?
**A**: CrewAI focuses on role-based agents with task delegation (like a company). AutoGen focuses on conversational agents that can talk to each other and humans. Both support tool use; choose CrewAI for structured workflows, AutoGen for open-ended conversation.

## Q9: What is Activepieces and how does it compare to n8n?
**A**: Open-source automation tool like n8n but more developer-focused with TypeScript pieces. Supports AI workflows, RAG pipelines, and custom pieces. Lighter than n8n but smaller community. Good for developers who want code-first automation.

## Q10: How do you choose between Claude Code and Codex CLI for coding?
**A**: Claude Code (Anthropic) integrates with Claude 4 Sonnet for agentic coding — edit files, run tests, commit. Codex CLI (OpenAI) does similar with GPT-4o. Claude Code excels at complex refactoring; Codex CLI at fast iteration. Both support terminal-based development.

## Practice Checklist
- [ ] Can deploy a model with Ollama + vLLM
- [ ] Can build an n8n workflow with LLM nodes
- [ ] Can fine-tune with Unsloth
- [ ] Can build an AI app with Vercel AI SDK
- [ ] Can evaluate agent platforms for a use case
