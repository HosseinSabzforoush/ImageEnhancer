import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("results/img.jpg")

if img is None:
    raise FileNotFoundError("Could not find img.jpg")

img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

lab = cv2.cvtColor(img, cv2.COLOR_RGB2LAB)

l, a, b = cv2.split(lab)

configs = [
    (1.0, (8, 8)),
    (2.0, (8, 8)),
    (4.0, (8, 8)),
    (2.0, (16, 16))
]

images = [img]
titles = ["Original"]

for clip, grid in configs:

    clahe = cv2.createCLAHE(
        clipLimit=clip,
        tileGridSize=grid
    )

    enhanced_l = clahe.apply(l)

    enhanced_lab = cv2.merge((enhanced_l, a, b))

    enhanced = cv2.cvtColor(
        enhanced_lab,
        cv2.COLOR_LAB2RGB
    )

    images.append(enhanced)
    titles.append(f"Clip={clip}, Grid={grid}")

fig, axes = plt.subplots(1, 5, figsize=(23, 5))

for i in range(5):
    axes[i].imshow(images[i])
    axes[i].set_title(titles[i], fontsize=11)
    axes[i].axis("off")

fig.suptitle("CLAHE Comparison", fontsize=16)

plt.tight_layout()

plt.savefig(
    "results/clahe_comparison.png",
    dpi=200,
    bbox_inches="tight"
)

plt.show()