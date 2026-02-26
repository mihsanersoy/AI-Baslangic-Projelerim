from transformers import pipeline

image_classifier = pipeline(
    task ="image-classification", model="google/vit-base-patch16-224"
)
result = image_classifier(
    "https://chevrolet.com.ph/wp-content/uploads/2024/04/What-Makes-a-Car-a-%E2%80%98Sports-Car-1024x512.png"
)
print(result)