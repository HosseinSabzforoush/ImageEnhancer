# Image Enhancement with Detail Preservation

**Name:** Hossein Sabzforoush  

به دلیل خوانایی پایین و قاطی شدن متن وقتی که فایل رو به فارسی نوشتم تصمیم گرفتم به زبان انگلیسی بنویسم تا خوانایی بهتری داشته باشد
در نوشتن کد ها و فایل توضیحات همچنین در یافتن الگوریتم ها از هوش مصنوعی استفاده شده است
## 1. Introduction

The goal of this project is to improve the quality of an image affected by poor lighting and low sharpness. Several image processing techniques were tested and compared.

After evaluating different methods, a combination of three techniques was selected:

1. Noise reduction in dark regions.
2. Exposure fusion using the Mertens algorithm.
3. Detail enhancement using Unsharp Mask.

## 2. Input Image Analysis

**[Figure 1](results/img.jpg)**

The input image has the following problems:

- **Poor lighting:** Some areas of the image are too dark.
- **Low sharpness:** Some image details and edges are not sufficiently clear.

## 3. Tested Methods

Several techniques were investigated to improve lighting, reduce noise, and enhance image details.

### 3.1 Lighting and Contrast Enhancement

**Gamma Correction:** This technique adjusts image brightness by changing the gamma value. Values below 1 make the image brighter, while values above 1 make it darker. However, brightening dark areas may also make noise more visible.

**CLAHE:** This method improves local contrast by processing different regions of the image separately. It can reveal details in dark areas, but excessive contrast enhancement may also increase visible noise.

**Exposure Fusion (Mertens):** This technique combines multiple versions of an image with different brightness levels to produce a more balanced result.

### 3.2 Noise Reduction Methods

| Method | Description |
|---|---|
| Gaussian | Reduces noise by averaging neighboring pixels. |
| Median | Replaces each pixel with the median of its neighborhood. |
| Bilateral | Reduces noise while preserving edges. |
| Non-Local Means (NLM) | Compares similar image regions to reduce noise while preserving details. |

### 3.3 Sharpness Enhancement

**Unsharp Mask:** This technique enhances image edges by comparing the original image with a blurred version. It makes details more visible, but excessive sharpening can create unnatural edges.

## 4. Experiments

The tested methods were applied to the original image. Their results were evaluated based on brightness, noise reduction, and detail preservation.

### 4.1 Gamma Correction

**[Figure 2:](results/gamma_comparison.png)**

**Observation:** Changing the gamma value improved the brightness of dark regions. However, noise also became more visible in some areas. 

### 4.2 CLAHE

**[Figure 3](results/clahe_comparison.png)**

**Observation:** More details became visible in dark regions, but the increased contrast also made some noise more noticeable and the parts that had good brightness in the original image got more contrast and the darker parts gor darker.

### 4.3 Noise Reduction Comparison

**[Figure 4](results/denoising_comparison.png)**

**Observation:** Simple methods such as Gaussian and Median may remove some image details. Bilateral filtering preserves edges more effectively, while NLM provides a better balance between noise reduction and detail preservation when properly configured but denoising didn't make that much difference so at the end we keep it minimal

## 5. Final Processing Method

After comparing the different techniques, a combination of three processing stages was selected.

### Processing Pipeline

```text
Original Image
      |
      v
Noise Reduction in Dark Regions
      |
      v
Exposure Fusion (Mertens)
      |
      v
Unsharp Mask
      |
      v
Final Image
```

### Stage 1: Noise Reduction in Dark Regions

First, the image is converted to the Lab color space, which separates brightness information from color information.

A soft mask is then created to identify very dark regions. Noise reduction is applied only to these areas using the Non-Local Means algorithm(NLM).

This approach helps reduce noise while preserving details in brighter regions.

### Stage 2: Exposure Fusion Using Mertens

Five versions of the denoised image are generated using different gamma values:

`0.5, 0.7, 0.8, 1.35, 1.5`
we can change these to get brighter images but personally tested and liked this version most.

The Mertens algorithm combines these versions based on their contrast, saturation, and exposure quality.

The goal is to preserve useful details in both dark and bright regions while producing a more balanced image.

### Stage 3: Sharpness Enhancement

In the final stage, Unsharp Mask is applied to improve edge clarity and make small details more visible.

The selected parameters are:

- Sigma: 0.6
- Amount: 1.35
- Threshold: 1

These values were selected to enhance details without introducing excessive sharpening artifacts.

**[Figure 5](results/final_enhanced.jpg)**

## 6. Final Result Evaluation

**[Figure 6](results/comparison.png)**

By comparing the original image with the final result, the following improvements can be evaluated:

- Dark regions have become brighter.
- Noise in very dark areas has been reduced.
- Image edges and details have become clearer.
- Overall brightness balance has improved.

However, the selected method also has some limitations:

- Some noise may remain in moderately dark regions.
- Gamma-based exposure fusion may also increase the visibility of noise.
- The method does not increase the actual resolution of the image.
- The selected parameters may not work equally well for other images.

## 7. Execution

The code for each algorithm is in the code folder you can run them separately.

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python enhancer.py
```

## 8. Extra task

Computer vision models like object detection are trained on real images that are not enhanced and when we enhance an image we make it look good to human eye and we can add information when we enhance it, so it can hurt the results of a computer vision project if we enhance the images  
  
I tried to test it with local object detection model but because the original photo has no clear objects i didn't get any matches there only a wrong detection so i can't use that for conclusion.

The code and result image is provided in the appropriate folder
