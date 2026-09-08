# Trending AI/ML Platforms Interview Questions

## Q1: What is DeepSeek and what makes it notable?
**A**: Chinese AI lab behind DeepSeek-V3 and DeepSeek-R1. R1 uses reinforcement learning for chain-of-thought reasoning, achieving OpenAI o1-level performance at a fraction of the cost. Notable for being open-weight and highly efficient in training.

## Q2: How does n8n work for AI workflow automation?
**A**: Open-source workflow automation tool with a visual builder. Create AI workflows: trigger, LLM node, tool calls, output. Supports 400+ integrations, self-hosting, and AI-specific nodes for OpenAI, Claude, LangChain, and vector stores. Excellent for non-developers to build AI pipelines.

## Q3: What is Ollama and how do you use it?
**A**: Local LLM runner for macOS, Linux, and Windows. Download models with `ollama pull llama3.2`, run with `ollama run llama3.2`. Supports OpenAI-compatible API for integration with existing tools. Popular for prototyping, privacy-sensitive tasks, and offline use.

## Q4: What is vLLM and why is it important?
**A**: High-throughput LLM serving engine. Uses PagedAttention for efficient KV cache management, continuous batching, and tensor parallelism. Achieves 2-4x higher throughput than Hugging Face default serving. The standard choice for self-hosted production LLM deployment.

## Q5: How do Hugging Face and Ollama complement each other?
**A**: Hugging Face is the model hub (download, upload, share, and discover models and datasets). Ollama is the local runner (serve models locally with minimal setup). Typical workflow: find a model on Hugging Face, convert to GGUF format, serve locally with Ollama.

## Q6: What is Unsloth and how does it speed up fine-tuning?
**A**: Library that optimizes LoRA and QLoRA fine-tuning with custom CUDA kernels. Delivers 2x faster training and 50% less memory usage. Works with Llama, Mistral, and Gemma models. Drop-in replacement for Hugging Face Transformers Trainer.

## Q7: What is the Vercel AI SDK?
**A**: TypeScript toolkit for building AI applications. Provides streaming responses, tool calling, and multi-model support with providers (OpenAI, Anthropic, Google). Simplifies frontend and backend AI integration. Key features: `useChat` hook, `streamText`, and tool definitions.

## Q8: How do agent platforms like CrewAI and AutoGen differ?
**A**: CrewAI focuses on role-based agents with structured task delegation (like a company team). AutoGen focuses on conversational agents that talk to each other and to humans. CrewAI is better for structured workflows; AutoGen for open-ended collaborative problem-solving.

## Q9: What is Activepieces and how does it compare to n8n?
**A**: Open-source automation tool similar to n8n but more developer-focused with TypeScript pieces. Supports AI workflows, RAG pipelines, and custom integrations. Lighter than n8n but has a smaller community. Good choice for developers who prefer code-first automation.

## Q10: How do you choose between Claude Code and Codex CLI?
**A**: Claude Code (Anthropic) integrates with Claude for agentic coding: edit files, run tests, commit. Codex CLI (OpenAI) does similar with GPT-4o. Claude Code excels at complex refactoring and long-context tasks; Codex CLI at fast iteration. Try both for your workflow.

## Q11: What are reasoning models and why do they matter?
**A**: Models like DeepSeek-R1, OpenAI o1, and Claude 3.5 with extended chain-of-thought that "think" before answering. They excel at math, coding, and multi-step logic. Tradeoff: higher latency and cost per query. Use them for complex reasoning, not simple chat.

## Q12: What is the current state of open-source LLMs?
**A**: Meta Llama 3.1 (405B), Mistral Large, DeepSeek-V3, and Qwen2.5 are competitive with proprietary models on many benchmarks. Open weights allow fine-tuning, local deployment, and full control. Gap is narrowing on reasoning and multilingual tasks.

## Q13: How is multimodal AI trending in 2026?
**A**: Vision-language models (GPT-4o, Gemini 2.0, Claude 3.5) accept text, images, audio, and video. Use cases: document understanding, visual QA, image generation from text, and video analysis. Multimodal is becoming the default, not a special feature.

## Q14: What is the Model Context Protocol trend?
**A**: MCP (Anthropic) is emerging as a standard for connecting LLMs to tools and data. Adopted by Claude, with growing ecosystem support. Enables portable tool definitions across frameworks. Similar to how USB standardized device connections, MCP standardizes agent-tool interfaces.

## Q15: How do you decide when to adopt a new AI platform?
**A**: Evaluate: does it solve a problem your current stack cannot? Is it stable enough for production? What is the migration cost? Is the community active? Wait 2-3 months after initial hype for early bugs to surface. Adopt for new projects first, migrate existing ones cautiously.

## Q16: What is the trend in RAG vs agent architectures?
**A**: RAG remains the foundation for knowledge-grounded AI. Agents add action capabilities on top of RAG. The trend is convergence: agents use RAG for retrieval, RAG systems add agentic query reformulation. Pure RAG is simpler and cheaper; agents are needed when actions are required.

## Q17: How is the cost of frontier models trending?
**A**: Prices dropping rapidly. GPT-4 class models went from $60/M input tokens (early 2023) to under $3/M in 2026. Open-weight models enable self-hosting at near-zero marginal cost. Cost is no longer the primary barrier; latency, quality, and reliability are the new differentiators.

## Q18: What is the Ollama ecosystem's significance?
**A**: Ollama democratized local LLM inference. One-command model downloads, OpenAI-compatible API, and growing plugin ecosystem. Enables privacy-sensitive applications, offline use, and rapid prototyping without API costs. It is the "Docker for LLMs."

## Q19: What are the key trends in AI developer tooling?
**A**: AI-native IDEs (Cursor, Windsurf), agentic coding assistants (Claude Code, Codex CLI), automated code review, AI-powered testing, and MCP-based tool integration. The developer workflow is shifting from writing code to reviewing and directing AI-written code.

## Q20: What is Together AI and why does it matter?
**A**: Cloud platform for running open-source models with an OpenAI-compatible API. Supports Llama, Mistral, Flux (image gen), and more. Offers fine-tuning, serverless inference, and dedicated endpoints. Good alternative to OpenAI when you want open-source model flexibility.

## Q21: What is Groq and how is it different?
**A**: Custom LPU (Language Processing Unit) hardware optimized for LLM inference. Delivers extremely fast token generation (500+ tok/s) with low latency. Hosts popular open models. Ideal for real-time applications where speed matters more than cost.

## Q22: What is OpenClaw (Hermes) and who uses it?
**A**: Open-source agent framework focused on local and privacy-first deployments. Hermes models are fine-tuned for function calling and agent tasks. Popular among developers who want full control over their agent stack without relying on cloud APIs.

## Q23: How do you build a local AI stack in 2026?
**A**: Ollama for model serving, Unsloth for fine-tuning, Hugging Face for model discovery, vLLM for production serving, and LangChain or LlamaIndex for application frameworks. Total cost: zero API fees. Tradeoff: you manage infrastructure, updates, and scaling yourself.

## Common Mistakes
- **Chasing every new model**: Evaluating every release is exhausting and unproductive. Set evaluation criteria and test only models that meet them.
- **Ignoring cost in prototyping**: Running GPT-4 for every experiment when a local model would suffice. Prototype cheap, scale to frontier models for production.
- **Assuming open-source equals free**: Self-hosting has infrastructure costs (GPU, memory, operations). Calculate total cost of ownership before choosing.
- **Skipping evaluation benchmarks**: Adopting a model based on hype instead of running it on your specific task. Always benchmark on your data.
- **Over-engineering agent workflows**: Building complex multi-agent systems when a single RAG pipeline solves the problem.
- **Ignoring model update cadence**: Open-source models update frequently. Track versions and test compatibility before upgrading.
- **Not testing locally before cloud deployment**: Ollama local testing catches many issues before you spend on API calls.
- **Confusing latency with throughput**: Groq has low latency; vLLM has high throughput. Choose based on your use case, not benchmarks alone.
- **Locking into one provider**: OpenAI-only integrations are hard to migrate. Use abstraction layers like LiteLLM or Vercel AI SDK for portability.
- **Ignoring safety with local models**: Open-weight models have fewer guardrails. Add your own safety layers when deploying locally.

## Chapter Quiz (5 MCQ)

**Q1**: What makes DeepSeek-R1 notable in the AI landscape?
- A) It is the largest model ever built
- B) It achieves o1-level reasoning with open weights at lower cost
- C) It only works with Chinese language
- D) It cannot be fine-tuned

**Answer: B**

**Q2**: What is the primary advantage of vLLM over Hugging Face default serving?
- A) Simpler setup
- B) 2-4x higher throughput via PagedAttention and continuous batching
- C) Better model quality
- D) Smaller model file sizes

**Answer: B**

**Q3**: When should you choose a reasoning model over a standard model?
- A) For all tasks because they are always better
- B) For complex math, coding, and multi-step logic tasks requiring extended thinking
- C) For simple chat and Q&A tasks
- D) Never; standard models are sufficient

**Answer: B**

**Q4**: What is the recommended approach when evaluating a new AI platform?
- A) Adopt it immediately for all production workloads
- B) Wait for hype to settle, test on a new project, evaluate against your specific benchmarks
- C) Ignore it until it becomes the industry standard
- D) Replace your entire stack with it

**Answer: B**

**Q5**: What is the significance of MCP in the current AI ecosystem?
- A) It is a new LLM training method
- B) It standardizes how LLMs connect to tools, enabling portable tool definitions
- C) It replaces the need for APIs
- D) It only works with Anthropic models

**Answer: B**

## Next
- [PLACEMENT-GUIDE.md](PLACEMENT-GUIDE.md) - Complete placement preparation roadmap
- [resume-template.md](resume-template.md) - Resume template highlighting platform expertise
- [MARKET-ANALYSIS.md](MARKET-ANALYSIS.md) - AI job market trends and platform demand
