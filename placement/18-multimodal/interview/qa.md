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

## Next

- [13-agents/interview/qa.md](../13-agents/interview/qa.md) — Agents with multimodal capabilities
- [14-fine-tuning/interview/qa.md](../14-fine-tuning/interview/qa.md) — Fine-tuning multimodal models
- [15-eval/interview/qa.md](../15-eval/interview/qa.md) — Evaluating multimodal outputs
- [17-security/interview/qa.md](../17-security/interview/qa.md) — Security for multimodal inputs
- [16-mlops/interview/qa.md](../16-mlops/interview/qa.md) — Deploying multimodal models at scale
