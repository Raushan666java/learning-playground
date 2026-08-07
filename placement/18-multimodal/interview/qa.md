# Multimodal AI Interview Questions

## Q1: What is multimodal AI and what are its key modalities?
**A**: Multimodal AI processes and integrates multiple data types: text, image, audio, video, and sensor data. Key challenge is aligning representations across modalities (e.g., CLIP aligns text and image embeddings in a shared space).

## Q2: How does CLIP work for image-text understanding?
**A**: CLIP trains a vision encoder (ViT) and text encoder (Transformer) with contrastive learning on 400M image-text pairs. Maximizes cosine similarity between matching pairs, minimizes for non-matching. Enables zero-shot image classification and retrieval.

## Q3: How do object detection models like YOLO work?
**A**: YOLO divides the image into a grid, each cell predicts bounding boxes and class probabilities in one forward pass. Real-time capable. Modern versions (YOLOv8+) support instance segmentation and pose estimation.

## Q4: What is speech-to-text (STT) and how do whisper models work?
**A**: OpenAI Whisper is a Transformer-based STT model trained on 680K hours of multilingual audio. Encoder processes log-Mel spectrograms, decoder generates text tokens. Supports transcription and translation. Robust to noise and accents.

## Q5: How do you build a system that processes both images and text?
**A**: Use separate encoders per modality (ViT for images, Transformer for text) with a fusion layer (cross-attention, concatenation, or multimodal adapter). Models like LLaVA, GPT-4V, and Gemini handle interleaved image-text inputs natively.

## Q6: What is visual question answering (VQA)?
**A**: Model takes an image + question and outputs an answer. Requires understanding both visual content and language. Modern VQA uses vision-language models (VLMs) that can reason about objects, relationships, and scene context.

## Q7: How do you handle text-to-speech (TTS) in production?
**A**: Use models like ElevenLabs, Bark, or Coqui AI. Pipeline: text → phoneme encoding → spectrogram generation → vocoder → audio waveform. Key metrics: MOS (mean opinion score), latency, voice naturalness. Cache common phrases for performance.

## Q8: What is image segmentation and what architectures are used?
**A**: Semantic segmentation assigns a class to each pixel. U-Net (encoder-decoder with skip connections) and SAM (Segment Anything Model, promptable segmentation) are common. Applications: medical imaging, autonomous driving, background removal.

## Q9: How do you evaluate multimodal models?
**A**: Task-specific: accuracy for classification, mAP for detection, IoU for segmentation, BLEU/METEOR for captioning. For VLMs: VQAv2, MMMU, MMBench. Also test cross-modal retrieval recall@K and hallucination in generated captions.

## Q10: What are the main challenges in multimodal training?
**A**: Aligning different modalities, handling missing modalities, computational cost (multiple encoders), data scarcity for paired multimodal data, modality imbalance (one modality dominates learning), and evaluation complexity.

## Practice Checklist
- [ ] Can build a CLIP-based image search system
- [ ] Can deploy a YOLO object detection model
- [ ] Can implement STT with Whisper
- [ ] Can build a multimodal chatbot (image + text)
- [ ] Can evaluate multimodal model performance
