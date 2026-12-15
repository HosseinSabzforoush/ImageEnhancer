import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("results/img.jpg")

if img is None:
    raise FileNotFoundError("Could not find img.jpg")

gamma = 0.6

def gamma_correction(image, gamma):
    corrected = 255 * (
        image.astype(np.float32) / 255.0
    ) ** gamma

    return np.clip(corrected, 0, 255).astype(np.uint8)


gamma_only = gamma_correction(img, gamma)


bilateral = cv2.bilateralFilter(
    img,
    d=9,
    sigmaColor=75,
    sigmaSpace=75
)

bilateral_gamma = gamma_correction(bilateral, gamma)


nlm = cv2.fastNlMeansDenoisingColored(
    img,
    None,
    h=10,
    hColor=10,
    templateWindowSize=7,
    searchWindowSize=21
)

nlm_gamma = gamma_correction(nlm, gamma)


lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)

l, a, b = cv2.split(lab)

low_threshold = 40
high_threshold = 120

t = np.clip(
    (l.astype(np.float32) - low_threshold) /
    (high_threshold - low_threshold),
    0, 1
)

smooth = t * t * (3 - 2 * t)

mask = 1 - smooth

nlm_selective = cv2.fastNlMeansDenoisingColored(
    img,
    None,
    h=10,
    hColor=10,
    templateWindowSize=7,
    searchWindowSize=21
)

mask = mask[:, :, np.newaxis]

selective = (
    img.astype(np.float32) * (1 - mask) +
    nlm_selective.astype(np.float32) * mask
)

selective = np.clip(
    selective, 0, 255
).astype(np.uint8)

selective_gamma = gamma_correction(selective, gamma)


images = [
    img,
    gamma_only,
    bilateral_gamma,
    nlm_gamma,
    selective_gamma
]

titles = [
    "Original",
    "Gamma Only",
    "Bilateral + Gamma",
    "NLM + Gamma",
    "Selective NLM + Gamma"
]


fig, axes = plt.subplots(1, 5, figsize=(23, 5))

for i in range(5):

    rgb = cv2.cvtColor(
        images[i],
        cv2.COLOR_BGR2RGB
    )

    axes[i].imshow(rgb)
    axes[i].set_title(titles[i], fontsize=11)
    axes[i].axis("off")


fig.suptitle(
    "Image Denoising Comparison",
    fontsize=16
)

plt.tight_layout()

plt.savefig(
    "results/denoising_comparison.png",
    dpi=200,
    bbox_inches="tight"
)

plt.show()
