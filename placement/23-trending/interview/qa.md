# Trending AI/ML Platforms Interview Questions

## Q1: What is DeepSeek and what makes it notable?
**A**: DeepSeek is a Chinese AI research lab whose open-weight models (DeepSeek-V3,
DeepSeek-R1) disrupted the frontier market. DeepSeek-R1 uses reinforcement learning
to elicit chain-of-thought reasoning, matching OpenAI o1-class performance on math and
coding tasks at a fraction of the training and inference cost. Its open weights let
teams self-host, fine-tune, and deploy for near-zero marginal cost. It is notable less
for one breakthrough and more for proving that open-weight models can compete with
closed leaders on efficiency, not just quality.

## Q2: How does n8n work for AI workflow automation?
**A**: n8n is an open-source, node-based workflow automation platform with a visual
builder. For AI use, you chain a trigger node to an LLM node (OpenAI, Claude, etc.),
tool and function nodes, and vector-store or search nodes, then route the output to a
destination. It supports 400+ integrations, self-hosting, and code nodes so a
non-developer can assemble a pipeline while a developer drops in custom logic. Its
value is low-friction, no-lock-in automation that keeps AI inside your own data.

## Q3: What is Ollama and how do you use it?
**A**: Ollama is a local LLM runner for macOS, Linux, and Windows. You pull a model
with `ollama pull llama3.2`, run it with `ollama run llama3.2`, and it exposes an
OpenAI-compatible API so existing tools can talk to it. It is popular for prototyping,
offline and privacy-sensitive use, and avoiding per-token API costs. Its tradeoff is
that local hardware limits model size and speed, so it suits development and small
workloads, not high-concurrency production serving.

## Q4: What is vLLM and why is it important?
**A**: vLLM is a high-throughput, open-source LLM serving engine. Its PagedAttention
algorithm manages the KV cache in fixed-size blocks, plus continuous batching and
tensor parallelism, to deliver 2-4x the throughput of the Hugging Face default
inference path with much better memory efficiency. Because it serves the
OpenAI-compatible API, clients switch with minimal code. It is the de facto standard
for self-hosted production inference where GPU efficiency and concurrency matter.

## Q5: How do Hugging Face and Ollama complement each other?
**A**: Hugging Face is the model hub: a registry to discover, download, upload, and
share models, datasets, and tokenizers. Ollama is the local runner: it serves models
on your machine with a one-command interface. A typical flow is finding a model on
Hugging Face, converting it to GGUF (with a llama.cpp tool or a conversion script),
then `ollama create` to register and serve it locally. Hugging Face provides the
ecosystem; Ollama provides the easy runtime.

## Q6: What is Unsloth and how does it speed up fine-tuning?
**A**: Unsloth is a library that accelerates LoRA and QLoRA fine-tuning with
hand-optimized CUDA kernels, often delivering roughly 2x faster training with up to
50-70% less memory. It works with Llama, Mistral, Gemma, and Qwen families and is a
mostly drop-in replacement for the Hugging Face Transformers trainer. It matters
because it makes parameter-efficient fine-tuning feasible on consumer GPUs, lowering
the barrier for custom models.

## Q7: What is the Vercel AI SDK?
**A**: The Vercel AI SDK is a TypeScript toolkit for building AI apps across frontend
and backend. It provides `useChat` and `useCompletion` streaming hooks for React,
`streamText` for server-side streaming, and a unified provider abstraction for OpenAI,
Anthropic, Google, and more. Its tool-calling support lets you register typed tools
the model can invoke. Its main value is portability: you write once and can swap model
providers without rewriting your app.

## Q8: How do agent platforms like CrewAI and AutoGen differ?
**A**: CrewAI models agents as roles on a team that delegate tasks in a structured
workflow ("researcher", "writer", "QA") suited to repeatable pipelines. AutoGen models
agents as conversational peers that exchange messages with each other and humans,
suited to open-ended collaborative problem-solving. CrewAI gives structure and
predictability; AutoGen gives flexibility and emergent conversation. Choose based on
whether your task is a defined assembly line or an open dialogue.

## Q9: What is Activepieces and how does it compare to n8n?
**A**: Activepieces is an open-source automation platform similar to n8n but more
developer-friendly, with TypeScript "pieces" you can write and version. It supports AI
workflows, RAG pipelines, and custom integrations, and is generally lighter than n8n.
Its community and integration catalog are smaller, so n8n wins for breadth, while
Activepieces wins for engineers who prefer a code-first, horizontally-scalable
automation layer.

## Q10: How do you choose between Claude Code and Codex CLI?
**A**: Both are agentic coding CLIs: Claude Code (Anthropic) and Codex CLI (OpenAI)
read your repo, edit files, run tests, and commit. Claude Code tends to shine on
complex refactoring and long multi-file tasks using long context; Codex CLI leans
toward fast, iterative turnarounds. Neither is universally better, so run both on a
representative task and pick by fit, latency, cost, and your model preference. Both
are a preview of the shift from "write code" to "direct an agent."

## Q11: What are reasoning models and why do they matter?
**A**: Reasoning models (DeepSeek-R1, OpenAI o1/o3, Claude with extended thinking)
generate hidden chain-of-thought before answering, which dramatically improves math,
coding, and multi-step logic. The tradeoff is higher latency and cost, so they are
inappropriate for trivial chat. Use them for complex tasks and a fast standard model
for everything else. The trend is that reasoning capability is becoming a toggle, not
a separate product.

## Q12: What is the current state of open-source LLMs?
**A**: Open-weight models (Meta Llama 3.x/4, Mistral Large, DeepSeek-V3, Qwen 2.5/3)
are now competitive with proprietary models on many benchmarks while offering
fine-tuning, local deployment, and full control. The gap on reasoning and multilingual
tasks is closing fastest. The remaining tradeoffs are ease-of-use and leading-edge
capability on the frontier, but for most production workloads an open model is a
credible default.

## Q13: How is multimodal AI trending in 2026?
**A**: Multimodal is becoming the default, not a feature: models like GPT-4o, Gemini
2.x, and Claude now accept text, image, audio, and video in one context. Real use
cases include document and chart understanding, image captioning, visual QA, and
speech interfaces. Engineers should design for mixed inputs and be prepared for
challenges like alignment across modalities, token cost for images and video, and
evaluation of non-text output.

## Q14: What is the Model Context Protocol trend?
**A**: MCP (released by Anthropic) is an open standard for connecting LLMs to tools and
data sources. It lets an agent declare tools, resources, and prompts that any
MCP-compatible host can use, making tool definitions portable across frameworks.
Adoption across clients, servers, and tooling is growing fast. The analogy is USB for
agent-tool interfaces: standardize the connection so ecosystems interoperate.

## Q15: How do you decide when to adopt a new AI platform?
**A**: Evaluate four things: does it solve a problem your current stack cannot, is it
stable and production-ready, what is the migration cost, and is the community active?
Wait 2-3 months after initial hype for early bugs and security issues to surface. Adopt
on a new project first, measure against your own benchmarks, and only migrate existing
workloads when the evidence is clear. Resist novelty for its own sake.

## Q16: What is the trend in RAG vs agent architectures?
**A**: RAG remains the foundation for knowledge-grounded question-answering because it
is simple, cheap, and controllable. Agents add action and multi-step reasoning on top.
The trend is convergence: agents use RAG internally for retrieval, and RAG pipelines
gain agentic query reformulation and iterative retrieval. Choose RAG when grounding is
the goal, and escalate to agents only when the task requires acting on retrieved
information.

## Q17: How is the cost of frontier models trending?
**A**: Inference prices are falling sharply. GPT-4-class input tokens dropped from
roughly $60/M in early 2023 to single-digit dollars per million by mid-2026, and
open-weight self-hosting approaches zero marginal cost besides hardware. This
reshapes decisions: cost is no longer the primary barrier, so reliability, latency,
quality, governance, and developer velocity now dominate platform choice.

## Q18: What is the Ollama ecosystem's significance?
**A**: Ollama democratized local inference by making model downloads and serving a
one-command experience with an OpenAI-compatible API and a growing plugin ecosystem.
It enables privacy-sensitive apps, fully offline use, and cheap prototyping,
effectively becoming "Docker for LLMs." Its ceiling is hardware-bound, but as a
development and edge-inference layer it is central to the local-first AI stack.

## Q19: What are the key trends in AI developer tooling?
**A**: The trends are AI-native IDEs (Cursor, Windsurf), agentic coding assistants
(Claude Code, Codex CLI), automated code review and test generation, and MCP-based tool
integration. The developer workflow is shifting from writing code to specifying,
reviewing, and directing AI-written code. That changes which skills matter: clear
requirements, code review judgment, and debugging AI output become as valuable as raw
syntax fluency.

## Q20: What is Together AI and why does it matter?
**A**: Together AI is a cloud platform for running open-source models with an
OpenAI-compatible API. It hosts Llama, Mistral, Qwen, and image models like Flux, and
offers fine-tuning, serverless inference, and dedicated endpoints. It matters because
it gives teams open-model flexibility (no vendor lock-in, cheaper serving options)
without operating GPUs, serving as a bridge between local open models and managed
closed APIs.

## Q21: What is Groq and how is it different?
**A**: Groq runs open models on a custom LPU (Language Processing Unit) chip built
specifically for LLM inference, producing extremely fast token generation (often 500+
tokens/sec) with low latency. It is ideal for real-time, latency-sensitive applications
where speed matters more than raw cost. Its tradeoff is limited memory per chip, so
very large or long-context models may not fit. It complements vLLM: Groq for latency,
vLLM for throughput.

## Q22: What is OpenClaw (Hermes) and who uses it?
**A**: OpenClaw is an open-source agent framework oriented to local, privacy-first
deployment, paired with Hermes models fine-tuned for function calling and agentic
tasks (a lineage of Nous Research fine-tunes). It appeals to developers who want full
control of their agent stack, no cloud dependency, and the ability to run with local
or private data. It represents the trend toward self-hosted, customizable agents
rather than managed cloud ones.

## Q23: How do you build a local AI stack in 2026?
**A**: A typical stack: Ollama for quick local serving, vLLM for production-grade
serving, Unsloth or Axolotl for fine-tuning, Hugging Face for discovery and datasets,
and LangChain/LlamaIndex or raw MCP tools for the application layer. The benefit is
zero API fees, full data privacy, and unlimited experimentation. The cost is managing
hardware, updates, version pinning, and scaling yourself, so it fits startups,
edge/private deployments, and cost-sensitive teams.

## Q24: How do you manage a multi-provider AI strategy?
**A**: Abstract away vendors with a routing layer such as LiteLLM, the Vercel AI SDK,
or an internal gateway so your code is not married to one provider. Keep a primary
provider for quality, a fallback for reliability, and a cheap or local option for bulk
or simple calls. Evaluate models on your own data with evals before committing, and
treat lock-in as a real risk by keeping prompts and tool schemas portable.

## Q25: What one platform would you research first for an agent project?
**A**: Start with the one that matches your control and scale needs: for structured
teams use CrewAI, for open-ended dialogue use AutoGen, for a robust graph and state
orchestration use LangGraph, and for no-code automation use n8n or Dify. Before
choosing, define your eval set, the level of streaming and observability you need, and
whether you will self-host. The framework matters less than your evaluation harness
and your ability to debug it.

## Common Mistakes
- **Chasing every new model**: "I must try every release" wastes time and dilutes
  focus. Set evaluation criteria, test only models that meet them, and judge on your
  own benchmarks.
- **Ignoring cost in prototyping**: Running a frontier model for every experiment when
  a local or small model would suffice. Prototype cheaply, then scale up for production.
- **Assuming open-source equals free**: Self-hosting still costs GPUs, memory, and
  operations time. Compare total cost of ownership, not just API fees.
- **Skipping evaluation benchmarks**: Adopting a model on hype instead of running it on
  your task. Always benchmark on your own data with a fixed eval set.
- **Over-engineering agent workflows**: Building a multi-agent system when a single RAG
  pipeline or a chain would do. Agents add cost, latency, and failure modes.
- **Ignoring model update cadence**: Open models release frequently. Track versions,
  pin them, and re-test before upgrading.
- **Not testing locally first**: Ollama or local serving catches many issues before you
  spend money on API calls, so validate locally before launching at scale.
- **Confusing latency with throughput**: Groq gives low latency, vLLM gives high
  throughput. Match the tool to the requirement instead of trusting a headline benchmark.
- **Locking into one provider**: OpenAI-only integrations are hard to migrate. Use
  LiteLLM or the Vercel AI SDK as an abstraction layer for portability.
- **Ignoring safety with local models**: Open-weight models carry fewer built-in
  guardrails. Add your own input and output safety layers when self-hosting.

## Chapter Quiz (5 MCQ)

**Q1**: What makes DeepSeek-R1 notable in the AI landscape?
- A) It is the largest model ever built
- B) It achieves o1-level reasoning with open weights at lower cost
- C) It only works with the Chinese language
- D) It cannot be fine-tuned

**Answer: B**

**Q2**: What is the primary advantage of vLLM over the Hugging Face default serving path?
- A) Simpler setup for beginners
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
- B) Wait for hype to settle, test on a new project, evaluate against your own benchmarks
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