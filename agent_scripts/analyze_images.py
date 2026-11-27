import os

backend_public = r"E:\Freelance\madhura-cafe-backend\public"
frontend_public = r"E:\Freelance\madhura-cafe-frontend\public"
frontend_assets = r"E:\Freelance\madhura-cafe-frontend\src\assets"

paths = [
    ("Backend Public", backend_public),
    ("Frontend Public", frontend_public),
    ("Frontend Assets", frontend_assets),
]

image_exts = ('.jpg', '.jpeg', '.png', '.webp', '.gif')

all_images = []

for label, root_dir in paths:
    if not os.path.exists(root_dir):
        continue
    for root, dirs, files in os.walk(root_dir):
        for f in files:
            if f.lower().endswith(image_exts):
                full_path = os.path.join(root, f)
                size = os.path.getsize(full_path)
                rel_path = os.path.relpath(full_path, root_dir)
                all_images.append({
                    "section": label,
                    "rel_path": rel_path,
                    "full_path": full_path,
                    "size": size,
                    "ext": os.path.splitext(f)[1].lower()
                })

all_images.sort(key=lambda x: x["size"], reverse=True)

total_size = sum(x["size"] for x in all_images)
print(f"Total images found: {len(all_images)}")
print(f"Total size: {total_size / (1024 * 1024):.2f} MB\n")

print("Top 40 largest images:")
for i, item in enumerate(all_images[:40]):
    print(f"{i+1:2d}. [{item['section']}] {item['rel_path']} - {item['size'] / 1024:.1f} KB")
