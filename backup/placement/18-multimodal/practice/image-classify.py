# Image Classification — runs anywhere
# Preferred path: PyTorch + torchvision (pip install torch torchvision)
#   loads ResNet18, preprocesses, returns top-5 predictions with confidence.
# Fallback path (no torch installed): a fully self-contained nearest-centroid
# classifier over synthetic 8x8 "images" so the pipeline (preprocess ->
# predict -> top-k) is runnable on a fresh machine. Same API in both cases.
#
# Run: python image-classify.py

import math
import random

try:
    import torch
    import torchvision.transforms as T
    from torchvision.models import resnet18, ResNet18_Weights
    HAS_TORCH = True
except ImportError:
    HAS_TORCH = False


# ---------------------------------------------------------------------------
# Preferred: real ResNet18 over torchvision
# ---------------------------------------------------------------------------
def torch_classify(image_path: str, top_k: int = 5):
    """Preprocess -> inference -> top-k labels. Needs PIL to open images."""
    from PIL import Image  # shipped with torchvision

    weights = ResNet18_Weights.IMAGENET1K_V1
    model = resnet18(weights=weights)
    model.eval()

    transform = T.Compose([
        T.Resize(256),
        T.CenterCrop(224),
        T.ToTensor(),
        T.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])
    with torch.no_grad():
        logits = model(transform(Image.open(image_path)).unsqueeze(0))
    probs = torch.softmax(logits, dim=1)[0]

    top = probs.topk(top_k)
    return [(weights.meta["categories"][idx], round(prob.item(), 4))
            for prob, idx in zip(top.values, top.indices)]


# ---------------------------------------------------------------------------
# Fallback: nearest-centroid on 8x8 grayscale images (pure stdlib)
# ---------------------------------------------------------------------------
def _draw_shape(pixels, cx, cy, kind, val=255):
    for dx in range(-2, 3):
        for dy in range(-2, 3):
            if kind == "circle" and dx * dx + dy * dy <= 4:
                pixels[cy + dy][cx + dx] = val
            elif kind == "square" and abs(dx) <= 2 and abs(dy) <= 2:
                pixels[cy + dy][cx + dx] = val


def _synthetic_image(label):
    """Noise + a shape: 0=circle, 1=square, 2=empty. Returns 64-float list."""
    px = [[random.gauss(0, 6) for _ in range(8)] for _ in range(8)]
    cx, cy = random.randint(2, 5), random.randint(2, 5)
    if label == 0:
        _draw_shape(px, cx, cy, "circle")
    elif label == 1:
        _draw_shape(px, cx, cy, "square")
    return [v for row in px for v in row]


def centroid_classifier(num_classes=3, samples_per_class=60):
    """Train: mean vector per class. Predict: nearest centroid by L2."""
    random.seed(4)
    centroids = []
    for label in range(num_classes):
        xs = [_synthetic_image(label) for _ in range(samples_per_class)]
        centroids.append([sum(x[i] for x in xs) / len(xs) for i in range(len(xs[0]))])
    return centroids


def fallback_predict(centroids, features):
    dists = [sum((a - b) ** 2 for a, b in zip(features, c)) for c in centroids]
    return dists.index(min(dists)), dists


def main():
    if HAS_TORCH:
        print("PyTorch path: resize -> center-crop -> normalize -> ResNet18 -> top-5")
        print("  e.g. torch_classify('cat.jpg', top_k=5)  ->  [('tabby cat', 0.83), ...]")
        print("  (add an image file to try it live)")
        return

    print("Fallback path (no torch installed) — same preprocess/predict API:\n")
    centroids = centroid_classifier()
    correct = 0
    trials = 90
    for _ in range(trials):
        true_label = random.randrange(3)
        features = _synthetic_image(true_label)
        pred, dists = fallback_predict(centroids, features)
        if pred == true_label:
            correct += 1
    print(f"nearest-centroid on 8x8 synthetic images: {correct}/{trials} "
          f"({100.0 * correct / trials:.0f}% accuracy)")

    print("\nTop-3 confidence view for one sample:")
    features = _synthetic_image(0)
    dists = fallback_predict(centroids, features)[1]
    ranked = sorted(enumerate(dists), key=lambda t: t[1])
    names = {0: "circle", 1: "square", 2: "empty"}
    # Distance -> probability: softmax over distances scaled to [0,1].
    dmin, dmax = min(dists), max(dists)
    rel = [(d - dmin) / (dmax - dmin + 1e-12) for d in dists]
    w = [math.exp(-3.0 * r) for r in rel]  # best -> exp(0)=1, worst -> ~0
    total = sum(w)
    for i, (label, _) in enumerate(ranked[:3]):
        confidence = w[label] / total
        print(f"  {i + 1}. {names[label]:6s} conf={confidence:.3f}")

    print("\nProduction answer: torchvision ResNet18 (see top of file). The")
    print("pipeline is identical: preprocess -> model -> softmax -> top-k.")


if __name__ == "__main__":
    main()
