# Multimodal AI — Interview Q&A

## Q1: What is multimodal AI and what are its key modalities?
**A**: Multimodal AI processes and integrates multiple data types: text, image, audio, video, and sensor data. Key challenge is aligning representations across modalities into a shared embedding space. Models like GPT-4V, Gemini, and LLaVA handle interleaved multimodal inputs natively.

## Q2: How does CLIP work for image-text understanding?
**A**: CLIP trains a vision encoder (ViT) and text encoder (Transformer) with contrastive learning on 400M image-text pairs. It maximizes cosine similarity between matching pairs and minimizes it for non-matching pairs. Enables zero-shot image classification, cross-modal retrieval, and serves as a backbone for many multimodal systems.

```python
import clip
model, preprocess = clip.load("ViT-B/32")
image = preprocess(Image.open("cat.jpg")).unsqueeze(0)
text = clip.tokenize(["a photo of a cat"])
image_features = model.encode_image(image)
text_features = model.encode_text(text)
similarity = image_features @ text_features.T
```

## Q3: What are Vision Transformers (ViT) and how do they work?
**A**: ViT splits an image into fixed-size patches (e.g., 16x16 pixels), flattens each patch into a vector, adds positional embeddings, and feeds the sequence into a standard Transformer encoder. Self-attention captures global relationships between patches. ViT scales better with data than CNNs and achieves state-of-the-art on many vision benchmarks.

## Q4: How do object detection models like YOLO work?
**A**: YOLO divides the image into a grid; each cell predicts bounding boxes, objectness scores, and class probabilities in one forward pass. Real-time capable (50+ FPS). Modern versions (YOLOv8+) support instance segmentation and pose estimation. Single-stage detectors like YOLO are faster than two-stage detectors (Faster R-CNN).

## Q5: What is speech-to-text (STT) and how does Whisper work?
**A**: OpenAI Whisper is a Transformer-based STT model trained on 680K hours of multilingual audio. The encoder processes log-Mel spectrograms; the decoder generates text tokens autoregressively. Supports transcription and translation across 99 languages. Robust to noise, accents, and background music.

## Q6: How do you build a system that processes both images and text?
**A**: Use separate encoders per modality (ViT for images, Transformer for text) with a fusion layer. Fusion strategies: cross-attention (attend text to image features), concatenation (merge embeddings), or a multimodal adapter (project image features into the LLM's token space). Models like LLaVA use a projection layer to feed image tokens into a language model.

## Q7: What is visual question answering (VQA)?
**A**: Model takes an image + natural language question and outputs an answer. Requires understanding both visual content and language semantics. Modern VQA uses vision-language models (VLMs) that reason about objects, relationships, spatial layout, and scene context. Benchmarks: VQAv2, GQA, TextVQA, ScienceQA.

## Q8: How do you handle text-to-speech (TTS) in production?
**A**: Pipeline: text, phoneme encoding, spectrogram generation ( Tacotron, VITS), vocoder (HiFi-GAN) for waveform synthesis. Modern zero-shot TTS (Bark, ElevenLabs) clone voices from short audio samples. Key metrics: MOS (mean opinion score), latency, naturalness. Cache common phrases for performance.

## Q9: What is image segmentation and what architectures are used?
**A**: Semantic segmentation assigns a class to each pixel. Instance segmentation distinguishes individual object instances. U-Net (encoder-decoder with skip connections) for biomedical; SAM (Segment Anything Model) for promptable zero-shot segmentation. Mask R-CNN combines detection and segmentation. Applications: medical imaging, autonomous driving.

## Q10: How do you evaluate multimodal models?
**A**: Task-specific metrics: accuracy for classification, mAP for detection, IoU for segmentation, BLEU/METEOR for captioning. For VLMs: VQAv2, MMMU, MMBench benchmarks. Cross-modal retrieval recall@K. Hallucination rate in generated captions. Also measure latency, throughput, and cost per multimodal inference.

## Q11: What are the main challenges in multimodal training?
**A**: Aligning different modalities in a shared space, handling missing modalities gracefully, high computational cost (multiple encoders), data scarcity for paired multimodal data, modality imbalance (one modality dominates learning), evaluation complexity across tasks, and balancing modality-specific pre-training with joint fine-tuning.

## Q12: How do image patches and tokenization work in ViT?
**A**: An image of size 224x224 is split into 196 patches of 16x16. Each patch is flattened to a 768-dimensional vector (for ViT-B), linearly projected, and a [CLS] token and positional embeddings are added. The resulting sequence of 197 tokens is processed by the Transformer. Patch size controls the resolution-granularity trade-off.

## Q13: What are fusion strategies in multimodal models?
**A**: Early fusion: combine raw inputs or early features before the main model (simple but loses modality-specific processing). Late fusion: process each modality with separate encoders, combine at the decision level (flexible but misses cross-modal interactions). Cross-attention fusion: one modality attends to the other (LLaVA, Flamingo). Most modern VLMs use late fusion with cross-attention.

## Q14: What is modality alignment and why is it important?
**A**: Modality alignment maps different data types into a shared embedding space where semantically similar concepts cluster together regardless of modality. Without alignment, "cat" (text) and a cat image would have unrelated representations. CLIP-style contrastive learning is the most common alignment technique. Critical for cross-modal retrieval and multimodal reasoning.

## Q15: What is multimodal RAG and how does it differ from text RAG?
**A**: Multimodal RAG retrieves documents across modalities (images, tables, charts, text) based on a query. Instead of only retrieving text chunks, it can retrieve relevant images, screenshots, or diagrams. Requires multimodal embeddings (CLIP) for retrieval and multimodal LLMs for generation. Use cases: document AI, technical documentation with diagrams.

## Q16: How do you do OCR and document understanding with multimodal models?
**A**: Traditional OCR: Tesseract, EasyOCR for text extraction from images. Modern approach: use VLMs (GPT-4V, Gemini) that natively understand document layouts, tables, and handwritten text. For structured extraction: combine OCR with layout analysis (Detectron2, LayoutLM) to parse forms, invoices, and receipts into structured JSON.

## Q17: What is video understanding and how is it different from image understanding?
**A**: Video understanding requires processing temporal sequences of frames, capturing motion, actions, and temporal relationships. Approaches: sample keyframes and process each with a vision encoder, use 3D convolutions (I3D, VideoMAE), or use video-language models (Video-LLaVA). Key challenges: long-range temporal reasoning, computational cost of processing many frames, and action localization.

## Q18: How do you fine-tune a multimodal model?
**A**: Freeze the vision encoder and language model, train only the projection layer (alignment). Then optionally unfreeze the language model for task-specific fine-tuning. Use LoRA for efficiency. Data: paired image-text instruction datasets. LLaVA-style training: (1) feature alignment pre-training on image-text pairs, (2) visual instruction tuning on VQA/captioning tasks.

## Q19: What is cross-modal retrieval?
**A**: Given a query in one modality (e.g., text), retrieve relevant results in another modality (e.g., images). Use shared embedding spaces (CLIP) to compute similarity. Applications: text-to-image search, image-to-text search, audio-to-text retrieval. Evaluate with recall@K (how many relevant items appear in top K results).

## Q20: What are the input limits for multimodal models?
**A**: Varies by model: GPT-4V accepts up to ~20 images per message. Gemini handles long video (up to 1 hour). LLaVA typically processes 1-5 images per prompt. Audio models (Whisper) handle up to 30 minutes per call. Context windows limit total token count across all modalities—images consume hundreds to thousands of tokens each.

## Q21: How do you handle missing modalities in multimodal systems?
**A**: Use modality-specific encoders that can operate independently. During training, randomly mask modalities so the model learns to work with partial inputs. At inference, fill missing modalities with learned placeholder embeddings or skip the missing encoder. Some architectures use a gating mechanism to weight available modalities.

## Q22: What is the difference between generative and discriminative multimodal models?
**A**: Discriminative models classify or detect within a modality (image classification, object detection). Generative models create content across modalities (text-to-image with DALL-E/Stable Diffusion, image-to-text with GPT-4V). Many modern systems combine both: a discriminative encoder with a generative decoder for end-to-end multimodal understanding and generation.

## Q23: How do you deploy multimodal models efficiently?
**A**: Use model parallelism for large VLMs (split vision and language across GPUs). Quantize the vision encoder (INT8) to reduce memory. Batch image preprocessing on CPU while GPU handles inference. Use TensorRT for the vision encoder. Cache CLIP embeddings for repeated images. Serve with Triton Inference Server for multi-model orchestration.

## Q24: What are the main applications of multimodal AI in industry?
**A**: Document AI (invoice processing, form understanding), autonomous driving (fusing camera, LiDAR, radar), medical imaging (combining scans with clinical notes), accessibility (image descriptions, real-time captioning), content moderation (text + image analysis), robotics (visual perception + language commands), and retail (visual search, product recommendations).

## Q25: How do you evaluate multimodal hallucination?
**A**: Multimodal hallucination is when the model describes objects, attributes, or relationships not present in the image. Detect by: comparing generated captions to image content using automated metrics (CHAIR, POPE), LLM-as-judge with the image provided, or human evaluation. POPE asks yes/no questions about object presence to measure hallucination rate systematically.

## Q26: What are vision encoders and how are they pre-trained?
**A**: A vision encoder converts raw images into dense feature vectors. Modern ones are ViT backbones (or hybrids like the ConvNeXt/ViT used in CLIP) pre-trained with contrastive objectives (align image and text), masked image modeling (SimMIM, MAE), or supervised classification. The resulting encoder is frozen or fine-tuned as the visual frontend of a VLM. The choice of pre-training objective shapes what the encoder captures, so engineers pick an encoder aligned with the downstream task (semantic vs fine-grained vs spatial).

## Q27: How do you build CLIP-style embeddings for image retrieval in practice?
**A**: Load a CLIP image encoder, embed all candidate images offline into a vector database (FAISS, Milvus, or pgvector), then at query time embed the text or image query with the same encoder and do an approximate nearest-neighbor search. Keep the query and index embeddings from the same model and version to avoid embedding-space mismatch, re-embed when you upgrade the model, and evaluate with recall@K on a labeled set.

```python
import faiss, torch, clip
model, preprocess = clip.load("ViT-B/32")
def embed(images):
    feats = model.encode_image(preprocess(batch)).float().numpy()
    return feats / np.linalg.norm(feats, axis=1, keepdims=True)
index = faiss.IndexFlatIP(512)
index.add(embed(corpus_images))
scores, ids = index.search(embed([query_img]), k=5)
```

## Q28: How does an ASR system convert audio to text, and what are the key components?
**A**: ASR (automatic speech recognition) maps an audio waveform to text. Typical components: feature extraction (log-Mel spectrograms or raw waveforms), an acoustic model that maps acoustic features to token probabilities, and a language model/decoder that turns those into the most likely text sequence. Modern end-to-end models (Whisper, and conformer-based models) fold these into a single transformer. Key considerations for production ASR: language and accent coverage, noise robustness, punctuation/casing normalization, and streaming (word-by-word) vs full-utterance mode.

## Q29: What are the components of a TTS pipeline and the main quality metrics?
**A**: TTS goes text -> linguistic features -> acoustic features (mel spectrogram) -> waveform. Components include text normalization, grapheme-to-phoneme conversion, an acoustic model (Tacotron, VITS), and a vocoder (HiFi-GAN) that converts spectrograms to audio. Modern neural TTS can be single-stage (VITS, RVC) or use zeta-shot voice cloning. Quality metrics are MOS (subjective), word error rate on synthesized samples, and naturalness and latency. In production, pre-render and cache common phrases, and stream audio to avoid long client-side waits.

## Q30: What is OCR and how do you build a document-understanding pipeline?
**A**: OCR extracts text from images or scanned documents. Stages: page detection/deskew, text detection (find text regions, e.g., CRAFT), recognition (CRNN or a language model head), and layout/order reconstruction. For structured documents (invoices, forms, tables), add layout analysis to understand tables and reading order. Modern VLMs do end-to-end document understanding with native layout awareness, but for high-volume, low-cost OCR, a dedicated OCR model plus post-processing is often faster and cheaper. OCR accuracy on poor scans is frequently the real bottleneck in document AI.

## Q31: How do you do feature fusion across modalities and what are the tradeoffs?
**A**: Fusion combines modality representations. Early fusion concatenates raw or shallow features before modeling (captures low-level correlations, but one modality can dominate and alignment is hard). Late fusion combines high-level decisions or embeddings from separate encoders (modality-specific processing, but can miss cross-modal interactions). Cross-modal attention (one modality attends to the other) is favored in modern VLMs (LLaVA, Flamingo). The tradeoff is expressiveness vs computational cost and data requirements; cross-attention is usually the sweet spot for vision-language.

## Q32: How do you handle video understanding at production scale?
**A**: Video is many images plus time, so cost blows up fast. Strategies: sample keyframes or uniformly spaced frames instead of processing every frame, use a lightweight frame encoder plus a temporal aggregator (either a simple mean-pool, a transformer over frames, or 3D-convolution), and attend to temporal position. For action detection you need temporal localization (past/current/future windows). Monitor token cost carefully: a 10-second clip at 1fps can cost more than a long text prompt, so design a sampling rate and a maximum clip length to meet a latency/price budget.

## Q33: What are vision-language models (VLMs) and how do they combine encoders and decoders?
**A**: A VLM couples a vision encoder (usually a frozen ViT/CLIP backbone) with an LLM decoder via a projection layer that maps image features into the LLM's embedding space, then language models the tokens. Generation handles text conditioned on the image. The projection (an MLP or a Q-Former-style connector) is the main trainable bridge. VLMs like LLaVA, Qwen-VL, and GPT-4V enable captioning, VQA, and interleaved reasoning. The design tension is keeping the vision encoder generic vs fine-tuning it for a domain.

## Q34: What is spatial-temporal reasoning in video and why is it hard?
**A**: Spatial-temporal reasoning means answering questions that depend on both where objects are and how they move or change over time, for example "Did the car stop before the pedestrian crossed?" It is hard because the model must (a) localize objects in space, (b) track them across frames, and (c) reason about the order/timing of events. Early models treat frames independently and fail on ordering. Approaches use temporal encoders, event/state tracking modules, and dedicated video-QA datasets. This distinguishes real video understanding from per-frame image tagging.

## Q35: How do you evaluate a multimodal search or retrieval system end to end?
**A**: Define a labeled qrel set (queries mapped to relevant items), then measure recall@K and precision@K, mean reciprocal rank (MRR) for the top hit, and nDCG for ranking quality. For text-to-image, also check the diversity and relevance of results. Separately evaluate the embeddings (are semantically similar pairs close?) and the index (are results fast, >= p99 under budget?). Monitor both offline metric improvements and online signals (click-through on retrieved items), and re-evaluate whenever the embedding model version changes.

## Worked Example: Fine-tuning a VLM for document VQA with PEFT

```python
from transformers import AutoProcessor, AutoModelForVision2Seq
from peft import LoraConfig, get_peft_model

processor = AutoProcessor.from_pretrained("microsoft/florence-2-base")
model = AutoModelForVision2Seq.from_pretrained("microsoft/florence-2-base")
model = get_peft_model(model, LoraConfig(r=8, lora_alpha=16,
                        target_modules=["q_proj", "v_proj"]))
```

Freezing the backbone and training only LoRA adapters keeps GPU memory low while adapting the model to your document domain.

## Worked Example: Token cost of images

| Input | Approx tokens |
|-------|---------------|
| 1 image @ 336x336 (ViT patch 14) | ~256 tokens |
| 1 image @ 512x512 | ~578 tokens |
| 1 page of scanned text (as image) | hundreds+ |
| 1 frame of video @ 1fps over 30s | 30 images |

Always budget the token cost of images before designing the context window.

## Q36: What is a contrastive learning objective and why is it central to multimodal alignment?
**A**: Contrastive learning trains the model to pull matching pairs together and push
non-matching pairs apart in embedding space. For image-text, CLIP maximizes cosine
similarity between a correct image-text pair and minimizes it for all other (negative)
pairs in the batch. This is what creates a shared space where "cat" as text and a cat
image are close. It is contrastive because it needs negatives; without hard negatives
the space collapses. The same idea underlies audio-text (CLAP) and video-text alignment,
so understanding it opens the door to aligning any modality.

## Q37: How do you build an image-captioning or VQA dataset and model?
**A**: A typical recipe is paired image-text data from sources like COCO captions or a
curated domain corpus, with instruction-style prompts for VQA. For the model, start with
a frozen CLIP/vision encoder plus a projection layer and a generative LLM, and train in
two stages: feature alignment (map image embeddings into text space on image-text pairs),
then instruction tuning on VQA/captioning examples. Use LoRA for efficiency and
curate high-quality hard examples. Evaluate caption quality with BLEU/METEOR/ROUGE plus
a human or judge sample, and VQA accuracy on the held-out split.

## Q38: What is audio-text alignment (CLAP) and how is it used?
**A**: CLAP (Contrastive Language-Audio Pretraining) is audio's counterpart to CLIP:
it aligns audio and text in a shared embedding space via contrastive learning. It
enables text-to-audio retrieval, audio classification via text labels, and zero-shot
sound recognition. Applications include music search by natural-language description,
sound event tagging, and grounding spoken queries to audio. The same projection-plus-contrastive
recipe applies, and CLAP embeddings are a common frontend for audio reasoning models.

## Q39: How do you handle very long videos with bounded compute in a multimodal pipeline?
**A**: Use hierarchical sampling: extract a uniform set of keyframes, run a lightweight
frame encoder, and summarize segments with a temporal aggregator or cluster similar
frames to avoid redundancy. Optionally use a video-level embedding model for retrieval
and reserve expensive frame-by-frame reasoning for short clips. Set a max clip length
and a sampling budget, then compress motion into short shot summaries. This trades a
little temporal fidelity for tractable cost, which is usually the right call under a
budget.

## Q40: What is interleaved multimodal input and why is it important for modern models?
**A**: Interleaved multimodal means alternating text and images (and audio/video) within
one prompt or document, for example a paper with figures, captions, and paragraphs
mixed inline. Native interleaved support (GPT-4V, Gemini, Qwen-VL) lets the model reason
across the document, grounding text in specific figures. This is key for document
understanding and slide-based Q&A. It differs from single-image-plus-prompt setups and
requires the model to keep alignment between where an image appears and the text around
it, which is a harder training objective.

## Q41: How do you evaluate image generation models that are not easily scored?
**A**: No single number captures image quality. Use FID (feature distribution distance
to real images), IS (Inception Score) for how classifiable and diverse images are, and
CLIP score for text-image alignment. Pair these with human evaluation (are the images
accurate and on-prompt?) and task-specific checks (e.g., text rendering accuracy in
text-to-image). Because generated-image metrics can be gamed, always combine automatic
scores with qualitative review and failure analysis, and be clear about which property
each metric measures.

## Q42: How do you do cross-modal translation (image to text, text to image) and what differs between directions?
**A**: Image-to-text (captioning/VQA) uses an encoder-decoder that maps image features
through a projection into the LLM and generates text; the text is constrained by the
image content. Text-to-image (Stable Diffusion, DALL-E) is generative on the visual side:
a text encoder (T5/CLIP) conditions a latent diffusion or autoregressive model to
produce pixels. The directions differ fundamentally: one is discriminative/generation of
a discrete sequence given continuous input, the other is generative of continuous pixels
given discrete text, with different evaluation and failure modes (hallucination vs
distortion/misalignment).

## Q43: What is the difference between joint and factorized multimodal training?
**A**: Joint training optimizes all modalities with one shared objective from the start,
encouraging deep cross-modal alignment but risking modality collapse and higher compute
and data needs. Factorized training pre-trains modality-specific encoders (vision, text,
audio) separately, then aligns or fuses them later with a projection/contrastive stage,
which is cheaper and reuses strong singles. CLIP and most VLMs are factorized (pre-trained
encoders + alignment), while fully joint training is rarer. Factorized is the pragmatic
default because it reuses pre-trained backbones and needs less paired data.

## Q44: How do you handle datasets where modalities are weakly aligned or noisy?
**A**: Noisy or weakly aligned pairs (the text caption only partially describes the
image, or is a generic tag) hurt contrastive and generative training. Handle by
cleaning and filtering with heuristics or a smaller trusted model, using hard-negative
mining to improve contrastive learning, applying noise-robust losses (multiple positives,
soft labels), and up-weighting high-alignment pairs. For retrieval and RAG, evaluate the
embedding quality on a clean holdout and accept that weak alignment caps end performance,
so invest in data quality before model complexity.

## Q45: What are the key multimodal evaluation benchmarks and what do they test?
**A**: Important ones: MMMU and MMMU-Pro for broad multimodal reasoning; MMBench for
general multimodal capability; VQAv2 and GQA for VQA; TextVQA for text-in-image understanding;
ScienceQA for multimodal reasoning with diagrams; and Video-MME or VideoQA for video. For
hallucination, CHAIR/POPE; for retrieval, recall@K/MRR on cross-modal search sets. Pick
benchmarks that match your modality and task, and combine them with your own domain eval
because public benchmarks do not predict your production performance.

## Worked Example: An OCR + layout document pipeline

```text
Scan -> deskew/detect page -> text detection (CRAFT) -> recognition (CRNN/LLM head)
     -> layout analysis (tables, reading order) -> structured JSON (fields)
```

## Worked Example: Choosing a vision encoder

| Encoder | Pre-training | Strength | Best for |
|---------|--------------|----------|----------|
| CLIP ViT | contrastive image-text | semantic alignment | retrieval, VLM frontend |
| MAE ViT | masked image modeling | robust features | fine-grained tasks |
| ConvNeXt | supervised | strong spatial | detection/segmentation |
| SigLIP | sigmoid contrastive | stable alignment | open-vocab classification |

## Worked Example: A multimodal RAG retrieval flow

```text
Query text -> embed with CLIP text
Corpus -> embed images/charts/tables with CLIP vision, index in vector DB
Retrieve top-k -> hand multimodal chunks to VLM -> generate grounded answer
```

## Q46: How do you choose embedding and similarity metrics for multimodal retrieval?
**A**: Match the metric to how the embedding space was trained. CLIP uses cosine
similarity, so use cosine (or normalized dot product) for CLIP embeddings. For retrieval
over a vector index, cosine with normalized vectors and a flat or HNSW/IVF index is
standard. Evaluate with recall@K, precision@K, and MRR rather than raw similarity values,
which are not comparable across models. Choose the distance based on the embedding family
and the downstream tolerance for false positives versus false negatives.

## Q47: What is the difference between patch tokenization in ViT vs Q-Former style learnable queries in Flamingo/InstructBLIP?
**A**: ViT tokenization directly maps every image patch to a token the transformer attends
over, which is dense and faithful but costly and uneven in what it highlights. A
Q-Former (or Perceiver-style) uses a fixed small set of learnable query tokens that
"query" the image features via cross-attention and distill them into a compact set of
tokens fed to the LLM. This gives a controllable, smaller token budget and lets the
queries specialize to what the LLM needs. The tradeoff is compression (some detail
lost) vs density, and the choice depends on how much visual detail the task requires.

## Q48: How do you build a text-to-image system with controllable generation?
**A**: Most production systems use a latent diffusion model (Stable Diffusion family)
conditioned on a text prompt, with a text encoder turning the prompt into conditioning.
Control is added through techniques like ControlNet (spatial conditioning for pose,
edges, depth), prompt weighting, and layout guidance, plus optional fine-tuning on the
domain. For evaluation, combine FID/CLIP-score with human and domain checks (accuracy,
safe content, style). Key production concerns are cost (many denoising steps), latency,
and safety filters, so caching common prompts and batching helps.

## Q49: What are the signs that your multimodal model is memorizing training data?
**A**: Signs include: it reproduces near-duplicate images or exact captions from training
data, produces unique identifiers or names of specific training items it should not know,
locks onto distribution artifacts, and overfits the training distribution while failing
on genuinely new inputs. Detect with membership-inference-style probes, near-duplicate
retrieval against the training set, and held-out evaluation. Mitigate with deduplication,
data sanitization of PII and exact copies, and careful evaluation splits. Memorization
is a privacy and generalization risk, so it matters beyond just accuracy.

## Q50: How do you evaluate a multimodal model with limited or imbalanced data?
**A**: Use small-scale but rigorous methods: stratified cross-validation that respects
label and modality balance, careful class/modal weighting, and evaluation on hard or
rare subsets rather than aggregate accuracy alone. For few examples, use a small
human-labeled test set and report confidence intervals rather than a single point.
Combine task metrics with qualitative spot checks, and clearly state the data
limitations. Rigor under small data means measuring variance and being honest about
what cannot be concluded, which is more credible than an overconfident single number.

## Q51: What are the security and safety concerns of multimodal models?
**A**: Multimodal systems broaden risks: adversarial images can misclassify or carry
hidden triggers; OCR-extracted text can smuggle prompt injection inside images; deepfake
generation raises authenticity concerns; and a model may generate toxic or copyrighted
content across modalities. Mitigations include input sanitization (strip metadata, detect
embedded text), guardrails on both visual and text outputs, provenance and watermarking,
and content moderation across all modalities. Safety is harder because harmful content
can be encoded visually or in audio, so you need modality-aware detection, not just text
filters.

## Q52: What is a multimodal agent and how is it different from a VLM?
**A**: A multimodal agent is an agent that perceives and acts across modalities: it can
see a screenshot, read a document, hear audio, and then take actions (click, call a tool,
generate output) in a loop. A VLM is the perception-plus-reasoning model underneath; the
agent adds tool use, memory, and a control loop on top. So a VLM answers, while a
multimodal agent executes, using the VLM as its perceiving and reasoning brain. Agents
like computer-use models are this pattern, and they face the full set of agent security
and reliability concerns layered on multimodal perception.

## Q53: How do you deploy video understanding with a strict latency budget?
**A**: Precompute and cache what you can: run the frame encoder and most of the
temporal aggregation offline where the video is static, storing compact clip embeddings,
so runtime only retrieves and reasons over a summarized representation. For interactive
query over video, retrieve relevant segments with a searchable embedding index rather
than re-processing the whole video. Keep a small model for latency-sensitive tasks and a
heavier one for on-demand deep reasoning, and set a max frame budget per request. Latency
budgets push you to front-load compute and reduce what happens on the critical path.

## Q54: What are the main trends in multimodal evaluation, and why is it still hard?
**A**: Trends: composite benchmarks (MMMU, MMBench) that mix many tasks; harder
reasoning and hallucination tests (POPE, CHAIR, MME-Perception); judging by stronger
models or human panels; and grounding checks ("is the answer actually in the image?").
It is still hard because multimodal errors are qualitative (visual hallucinations,
misalignment), there is no single metric, and human agreement is subjective. Practically,
you need layered evaluation: task metrics, hallucination checks, groundedness checks,
human review, and domain-specific tests. The field is converging on "reasoning + grounding
+ safety" as the dimensions that matter.

## Q55: What is the difference between image retrieval and semantic image search?
**A**: Image retrieval is the generic task of finding images relevant to a query, while
semantic image search specifically means matching on meaning or content, not just
metadata or pixel similarity. Semantic search uses CLIP-style embeddings so a query can
describe intent ("a dog playing in snow") rather than match an exact tag. The practical
difference is in the index and query: semantic search needs embedding indexing and
re-ranking, handles unseen concepts via open-vocabulary, and is language-driven, whereas
plain retrieval may rely on tags or narrow features. Modern systems blend embedding
retrieval with optional metadata filters for the best precision.

## Q56: How do you combine a multimodal model with a traditional OCR engine in one system?
**A**: Use each where it is strongest: a fast traditional OCR engine (Tesseract, EasyOCR)
for high-volume, low-cost text extraction, and a VLM for layout reasoning, tables,
handwriting, and ambiguous documents where OCR alone is error-prone. Route low-confidence
OCR pages to the VLM as a fallback, or run OCR first and use the VLM to structure and
reason over the extracted text. This hybrid gets you speed and cost at scale plus accuracy
where it matters. Measure the end-to-end accuracy split to decide the routing threshold.

## Worked Example: A hybrid document OCR routing

```text
Scan -> OCR engine (fast) -> confidence high? -> extract text directly
                         \
                          confidence low? -> VLM for layout + handwriting
-> both -> structured JSON (fields, tables) -> downstream app
```

---

## Common Mistakes

- Assuming image understanding is just classification — VQA, segmentation, and temporal reasoning are fundamentally different tasks
- Ignoring computational cost of multiple encoders — a VLM can be 3-10x more expensive than a text-only LLM
- Not preprocessing images consistently — different sizes, normalization, and augmentation across training and inference cause silent failures
- Assuming CLIP embeddings are universal — CLIP is English-centric and has cultural/visual biases from its training data
- Skipping modality alignment when building custom multimodal systems — without alignment, cross-modal retrieval and reasoning fail
- Using too many video frames — processing every frame is computationally prohibitive; sample keyframes strategically
- Not handling missing modalities — real-world inputs are often incomplete; test with partial data
- Ignoring OCR quality as a bottleneck — downstream multimodal understanding is limited by OCR accuracy on low-quality documents
- Forgetting that images consume many tokens — a single 224x224 image can use 256+ tokens, filling the context window fast
- Not evaluating hallucination specifically for multimodal models — text hallucination metrics do not capture visual hallucinations

---

## Chapter Quiz (5 MCQ)

**Q1: What does CLIP learn through contrastive training?**
A. Image classification labels
B. A shared embedding space where matching text-image pairs are close
C. Object bounding boxes
D. Audio-text alignment

**Answer: B**

**Q2: How does Vision Transformer (ViT) process an image?**
A. Uses convolutional layers only
B. Splits the image into patches and processes them as a token sequence with a Transformer
C. Converts the image directly to text tokens
D. Uses a recurrent neural network

**Answer: B**

**Q3: What is the key difference between early and late fusion?**
A. Early fusion is always better
B. Early fusion combines inputs before the model; late fusion combines after separate processing
C. Late fusion is simpler to implement
D. They produce identical results

**Answer: B**

**Q4: What is multimodal hallucination?**
A. The model runs out of GPU memory
B. The model describes objects or relationships not present in the actual image
C. The model cannot process the image format
D. The model generates text in the wrong language

**Answer: B**

**Q5: Why is patch-based tokenization used in ViT instead of pixel-level processing?**
A. It reduces color information
B. It makes the input sequence length manageable for the Transformer
C. It eliminates the need for positional embeddings
D. It only works with grayscale images

**Answer: B**

---

## Summary + Key Takeaways

Multimodal AI integrates vision, text, audio, and video through shared or projected embedding spaces. Key ideas to carry into interviews:

- **Encoders and alignment**: ViT and CLIP-style contrastive learning create a shared space where matching cross-modal pairs are close; alignment is the foundation for retrieval and reasoning.
- **Fusion is a design decision**: early vs late vs cross-attention fusion trades expressiveness against cost and data; modern VLMs use a projection bridge between a frozen vision encoder and an LLM.
- **Speech and documents**: ASR (mel spectrograms to text) and TTS (text to spectrogram to waveform with a vocoder), plus OCR + layout analysis, are the production modalities beyond images.
- **Cost and context**: images and video consume hundreds to thousands of tokens, so sampling, quantization, and caching matter as much as model quality.
- **Missing modalities**: real inputs are incomplete; train and test with modality dropout so the system degrades gracefully.
- **Evaluation differs**: detect/segment/caption metrics, plus hallucination-specific metrics (POPE, CHAIR) and retrieval ranking metrics (recall@K, MRR), because accuracy is not enough for non-text output.

Show that you can build, align, deploy, and evaluate across modalities while respecting the compute and token budget.

---

## Next

- [13-agents/interview/qa.md](../../13-agents/interview/qa.md) — Agents with multimodal capabilities
- [14-fine-tuning/interview/qa.md](../../14-fine-tuning/interview/qa.md) — Fine-tuning multimodal models
- [15-eval/interview/qa.md](../../15-eval/interview/qa.md) — Evaluating multimodal outputs
- [17-security/interview/qa.md](../../17-security/interview/qa.md) — Security for multimodal inputs
- [16-mlops/interview/qa.md](../../16-mlops/interview/qa.md) — Deploying multimodal models at scale
