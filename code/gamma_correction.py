import numpy as np
import matplotlib.pyplot as plt
import cv2

img_array = cv2.cvtColor(cv2.imread("results/img.jpg"), cv2.COLOR_BGR2RGB)


gammas = [0.3, 0.5, 0.7, 1.5]


images = [img_array]
titles = ["Original"]

for gamma in gammas:
    corrected = 255 * (img_array / 255.0) ** gamma
    corrected = np.clip(corrected, 0, 255).astype(np.uint8)

    images.append(corrected)
    titles.append(f"Gamma = {gamma}")


fig, axes = plt.subplots(1, 5, figsize=(20, 5))

for i in range(5):
    axes[i].imshow(images[i])
    axes[i].set_title(titles[i], fontsize=12)
    axes[i].axis("off")

fig.suptitle("Gamma Correction Comparison", fontsize=16)
plt.tight_layout()


plt.savefig("results/gamma_comparison.png", dpi=200, bbox_inches="tight")
plt.show()