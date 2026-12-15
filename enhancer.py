import cv2
import numpy as np

img = cv2.imread("results/img.jpg")

lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)
t = np.clip((lab[..., 0] - 8) / 27, 0, 1)
mask = (1 - t * t * (3 - 2 * t))[..., None]

nlm = cv2.fastNlMeansDenoisingColored(img, None, 1.5, 5, 5, 15)
nlm_lab = cv2.cvtColor(nlm, cv2.COLOR_BGR2LAB).astype(np.float32)
cleaned = cv2.cvtColor(
    (lab * (1 - mask) + nlm_lab * mask).clip(0, 255).astype(np.uint8),
    cv2.COLOR_LAB2BGR,
)

norm = cleaned.astype(np.float32) / 255
exposures = [
    (255 * norm**g).clip(0, 255).astype(np.uint8)
    for g in (0.5, 0.7, 0.8, 1.35, 1.5)
]
fused = cv2.createMergeMertens(1.1, 1.0, 1.0).process(exposures)
fused = (fused * 255).clip(0, 255).astype(np.uint8)

detail = fused.astype(np.float32) - cv2.GaussianBlur(fused, (0, 0), 0.6).astype(np.float32)
enhanced = fused + 1.35 * detail * (np.abs(detail) >= 1)

cv2.imwrite("results/final_enhanced.jpg", enhanced.clip(0, 255).astype(np.uint8))