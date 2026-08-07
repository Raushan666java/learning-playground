# 18 — Multimodal AI & Voice (6 chapters)

## Modalities

| Modality | Tool | Use Case |
|----------|------|----------|
| Vision | CLIP, DINOv2 | Image classification, similarity |
| Object Detection | YOLOv8 | Real-time detection |
| Segmentation | SAM | Pixel-level segmentation |
| OCR | Tesseract, DocTR | Document extraction |
| Speech-to-Text | Whisper | Audio transcription |
| Voice | ElevenLabs, TTS | Text-to-speech |

## Practice

```python
practice/image-classify.py     # Vision model inference
practice/object-detection.py   # YOLO detection
practice/ocr-pipeline.py       # Document OCR
practice/voice-agent.py        # STT + LLM + TTS
```

## Voice Agent Pipeline

```python
import whisper
model = whisper.load_model("base")
result = model.transcribe("audio.mp3")
text = result["text"]
response = llm_call(text)
# TTS: ElevenLabs / pyttsx3
```
