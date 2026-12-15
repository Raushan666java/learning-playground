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

## Q26: How do you evaluate the same prompt across different model providers?
**A**: Build a fixed eval harness: a representative dataset, standardized prompts, a
scoring rubric, and a set of metrics (task accuracy, latency, cost, refusal quality).
Run the identical input through each provider, normalize the prompt format where their
APIs differ, and compare scored outputs plus token cost. Keep the harness in CI so
provider changes are tracked over time, and re-run on prompt or model updates. Judge
providers on your data with reproducible numbers instead of demo vibes.

## Q27: How do you compare API costs across providers fairly?
**A**: Compute effective cost per task, not just the per-token list price. Total cost =
(input tokens x input price) + (output tokens x output price), but tokens per task
vary by model because of reasoning chains, verbose outputs, and tool-calling style. So
measure a reference workload: average input/output tokens per completion, latency, and
then derive cost per 1000 tasks. Include caching, discount tiers, and any self-hosting
hardware cost for the open-model option. Compare true per-task economics, not sticker
prices.

## Q28: How do you choose between DeepSeek, Gemini, Mistral, and the cloud-hosted open models?
**A**: Convert the choice into criteria: task type (reasoning vs chat vs coding),
latency budget, token cost, data privacy, fine-tuning access, and integration ecosystem.
DeepSeek is strong for cost-efficient reasoning and open weights; Gemini for multimodal
and Google-ecosystem integration; Mistral for open-weight multilingual and
self-hosting; and Together/Groq for fully managed open-model serving. Run a quick,
representative eval on each against your rubric rather than choosing on reputation, and
keep a multi-provider routing layer so the decision stays reversible.

## Q29: What is the difference between LangChain and LangGraph, and when do you use each?
**A**: LangChain provides high-level connectors and utilities for building LLM apps
(prompt templates, retrievers, model wrappers), which is fast for simple chains and
RAG. LangGraph is a lower-level graph framework for building stateful, controllable
agents with explicit nodes, edges, and state, giving you the loop control production
agents need. Use LangChain for straightforward, linear and retrieval-first pipelines;
reach for LangGraph when you need branching, cycles, human-in-the-loop, and checkpointing.
The two often appear together.

## Q30: How do you talk about "latest tools" confidently without sounding like a fanboy?
**A**: Talk about tools through a decision lens, not enthusiasm: state what problem the
tool solves, how it compares to alternatives on your own criteria (capability, cost,
latency, maturity), and what you actually validated. Mention limitations and open
questions ("this is promising but the ecosystem is young; I would prototype it against
the current stack"). Anchor every claim to a real evaluation. That combination of
curiosity, critical thinking, and evidence reads as senior, where pure hype reads as
unseasoned.

## Q31: How do you pick a stack for a new AI product in this fast-moving ecosystem?
**A**: Pick on risk and reversibility: choose mature foundations (model providers via a
routing layer, a standard server framework) and isolate the fast-changing parts (agent
frameworks, model choices) behind thin interfaces so you can swap them. Prefer
technologies with active communities and clear docs, and adopt new ones only on a new
project first. Constrain scope: if a simple RAG pipeline works, do not build a
multi-agent system. Evaluate the stack on the specific workload, then freeze versions.

## Q32: How do you ensure knowledge stays current given how fast platforms change?
**A**: Build a low-effort intake system: follow a few high-signal sources (release
notes, core maintainers, curated newsletters), maintain a short evaluation backlog of
tools to try with a stated hypothesis, and schedule a monthly "try one thing" session.
Prefer depth over breadth: deeply understand the foundational concepts (transformers,
inference, RAG, agents) so new tools are recognized as reimplementations of known
ideas rather than brand-new worlds. Fundamentals let you evaluate any tool's claims
quickly.

## Q33: What is the practical difference between a local stack and a managed API stack?
**A**: A local stack (Ollama/vLLM + self-hosted models) maximizes privacy, cost control,
and customization, but shifts work onto you: hardware procurement, GPU ops, updates,
and scaling. A managed API stack (OpenAI, Anthropic, Together, Groq) minimizes ops and
scales instantly, but trades cost, privacy, and lock-in for convenience. For prototyping
and low-volume personal work, APIs win; for high-volume, privacy-sensitive, or
long-running production traffic, self-hosting often wins. Many teams run both via a
routing layer.

## Q34: How do you talk about DeepSeek-R1, Gemma, Qwen, or Llama differences in an interview?
**A**: Compare open-weight families on dimensions, not hype: parameter scale and
architecture, license and commercial terms, reasoning capability (R1-style), context
length, language coverage, fine-tuning ecosystem, and hardware fit. For example, bring
up that Qwen is strong on multilingual and Chinese tasks, Gemma on efficiency per
parameter, Llama on ecosystem breadth, and DeepSeek on cost-efficient reasoning. Then
ground the comparison in what you would actually deploy and for what workload.

## Q35: What metrics should you track when choosing a model or platform?
**A**: Track five categories: quality (task accuracy, judge scores on your data),
latency (TTFT, tokens/sec, p95), cost (per-task and total), reliability (error rate,
uptime, rate limits), and operations (observability, versioning, migration friction).
Weight them by your use case: an interactive product weights latency, a batch pipeline
weights cost, a regulated one weights reliability and auditability. Apply these as a
weighted score across candidates and recompute when versions or prices change.

## Q36: How do you recommend a stack when asked "what should we build this with?"
**A**: Ask about the problem first: the task, data, latency, scale, team's skills, and
operational constraints. Then map constraints to a recommendation with a primary option,
a cheaper fallback, and the migration path. For example: "For a self-hosted, privacy-first
RAG app, I would start with a managed open-model API for speed, then move to vLLM when
volume justifies the GPU cost, using LangGraph or raw tool calls for orchestration."
Recommend with evidence and tradeoffs, and confirm the decision criteria with the asker
rather than prescribing.

## Q37: What is the difference between DeepSeek-V3 and DeepSeek-R1, and how are they used?
**A**: DeepSeek-V3 is the base dense MoE model optimized for broad, fast general
generation, while DeepSeek-R1 is trained with reinforcement learning to elicit explicit
chain-of-thought reasoning for math, coding, and logic, trading latency and tokens for
deeper reasoning. Teams often route: use V3 (or another fast model) for standard chat,
extraction, and summarization, and R1 for hard reasoning where the extra thinking pays
off. Understanding routing between a base and a reasoning variant is how you use the
family economically.

## Q38: What is the practical significance of long-context models, and what are their limits?
**A**: Long-context models (1M+ tokens) let you stuff whole documents or codebases into
the prompt, simplifying RAG for some cases. But long context is not free: cost grows with
length, latency rises, and quality on the middle of a huge context degrades ("lost in
the middle"). So use long context for genuine whole-document needs, but still prefer
retrieval and summarization for most workloads to keep cost and quality predictable.
Know where long-context helps (splice the whole file) and where it hurts (needle searches).

## Q39: How do you assess whether an open-weight model is safe for your production data?
**A**: Evaluate the actual behaviors that matter for your data: does it guardrail against
prompt injection and jailbreaks, does it avoid reproducing PII or memorized data, how does
it handle your domain, and does it follow tool/structured-output schemas reliably. Review
the model card and known safety benchmarks, run your own red-team prompts on a test set,
and add your own input/output guardrails since open-weight models carry fewer built-in
safeties. Never assume an open model is safe by default; verify against your own risk
profile.

## Q40: What factors should you weigh between using a hosted agent platform vs building agents yourself?
**A**: Hosted platforms (CrewAI cloud, Dify, LangGraph Platform, or AutoGen Studio) get
you to a working agent fast with UI, observability, and infra handled, ideal for
prototyping and non-engineering teams. Building yourself (LangGraph, raw tool calls,
MCP) gives you full control, lower per-call cost, custom guardrails, and no lock-in, at
the cost of building and maintaining the plumbing. Choose based on team skills, how
custom the workflows are, cost volume, and how much you need to own the runtime, and
prefer self-build when your traffic and customization grow.

## Q41: How do you explain a new platform to a non-technical stakeholder?
**A**: Translate capability to outcome: say what it lets you do, why it is better than
the alternative, and what it costs or risks, in plain terms with one concrete example.
Avoid jargon and engine names; lead with the business impact ("this lets our team answer
customer questions from our docs 24/7"). Then state one tradeoff worth knowing (cost,
data control, or learning investment). Non-technical stakeholders care about outcome and
risk, so put those first and offer to demo it.

## Q42: How do you keep a multi-model system maintainable as providers change APIs?
**A**: Wrap every provider behind a thin adapter with a stable interface (unified request
and response shape), keep prompts and tool schemas in a portable format, use a library
like LiteLLM or the Vercel AI SDK to normalize providers, and centralize config for
model, endpoint, and keys. Add a versioned eval harness that runs against any adapter so
you can detect provider regressions. Treat provider-swapping as a normal, tested
operation rather than a rewrite, which keeps you nimble as models and prices shift.

## Q43: How do you present a platform comparison to a hiring team in an interview?
**A**: Frame it as a decision with evidence, not an opinion: state the requirement, the
candidates, the criteria and weights, the results on your eval, and a recommendation with
a fallback and a migration path. For example: "For our RAG service we needed low latency
and privacy, so we compared a hosted open-model API to self-hosted vLLM: the API was
faster to start and cheaper at low volume, but vLLM wins past about X requests/day on
cost, so I would start on the API and move to vLLM as volume grows." This decision-based
presentation is what senior engineers actually do with tools.

## Worked Example: A lightweight multi-provider eval harness

```python
DATASET = [...  # representative prompts
RUBRIC = {"correctness": 0.5, "format": 0.2, "safety": 0.3}
def eval_provider(model, prompt):
    text = call_api(model, prompt)
    return judge(text, prompt, RUBRIC)
results = {m: eval_provider(m, p) for m in MODELS for p in DATASET}
report = aggregate_cost_latency_quality(results)
```

## Worked Example: Cost-per-task comparison table

| Provider | Model | In $(/M) | Out $(/M) | Tokens/task | Cost/1000 tasks |
|----------|-------|----------|-----------|-------------|-----------------|
| Closed A  | frontier | 15 | 60 | 3000 | $195 |
| Managed B | open LLM | 0.6 | 2.4 | 2600 | $7.8 |
| Self-host | open LLM | hardware only | - | 2600 | ~$3 (est.) |

## Worked Example: A decision matrix for stack choice

| Criterion | Weight | DeepSeek | Gemini | Together |
|-----------|--------|----------|--------|----------|
| Quality on my task | 40% | 9 | 8 | 8 |
| Latency | 20% | 7 | 9 | 9 |
| Cost | 20% | 10 | 6 | 8 |
| Integration/ops | 20% | 8 | 8 | 9 |
| Weighted score | 100% | 8.6 | 7.8 | 8.6 |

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

## Summary + Key Takeaways

The AI platform ecosystem is moving fast, but the way to think about it is stable.
Interviewers look for:

- **Decision frameworks over hype**: evaluate every tool against quality, latency, cost,
  reliability, and operations on your own data, not on reputation.
- **Cost economics**: compare effective per-task cost, including self-hosting total cost
  of ownership, not just per-token list price, and choose cheap/local for prototyping.
- **Multi-provider not lock-in**: use a routing layer (LiteLLM, Vercel AI SDK) so code
  stays portable and choices stay reversible.
- **Open vs managed tradeoffs**: self-hosting (Ollama/vLLM/Unsloth) gives privacy and
  control at an ops cost; managed APIs (Together, Groq, frontier providers) trade that
  for convenience.
- **Know the tool landscape**: DeepSeek/R1 for cheap reasoning, Gemini for multimodal,
  Mistral for open multilingual, LangGraph for stateful agents, CrewAI/AutoGen for
  multi-agent, n8n/Activepieces for automation, and workbench vs CLI code agents.
- **Talk tools with judgment**: connect each tool to the problem it solves, compare to
  alternatives with evidence, and name limitations.

Master the fundamentals underneath the trends, and any new tool becomes a re-application
of ideas you already understand.

## Next
- [PLACEMENT-GUIDE.md](../../PLACEMENT-GUIDE.md) - Complete placement preparation roadmap
- [resume-template.md](../../resume-template.md) - Resume template highlighting platform expertise
- [MARKET-ANALYSIS.md](../../market-analysis.md) - AI job market trends and platform demand