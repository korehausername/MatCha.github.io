import os
import re

base = r"c:\Users\林正澔\Desktop\myweb"

# 1. Fix all article files in passage/
passage_dir = os.path.join(base, "passage")
for fname in os.listdir(passage_dir):
    if not fname.endswith(".html"):
        continue
    fpath = os.path.join(passage_dir, fname)
    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()
    # Replace ../intro/favicon.jpg -> favicon.jpg
    content = content.replace("../intro/favicon.jpg", "favicon.jpg")
    # Replace ../intro/index.html -> index.html
    content = content.replace("../intro/index.html", "index.html")
    with open(fpath, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Fixed: passage/{fname}")

# 2. Fix intro/index.html: ../passage/article_ -> article_
intro_idx = os.path.join(base, "intro", "index.html")
with open(intro_idx, "r", encoding="utf-8") as f:
    content = f.read()
content = content.replace("../passage/article_", "article_")
with open(intro_idx, "w", encoding="utf-8") as f:
    f.write(content)
print("Fixed: intro/index.html")

# 3. Fix intro/passage.html if exists
passage_html = os.path.join(base, "intro", "passage.html")
if os.path.exists(passage_html):
    with open(passage_html, "r", encoding="utf-8") as f:
        content = f.read()
    content = content.replace("../intro/", "")
    with open(passage_html, "w", encoding="utf-8") as f:
        f.write(content)
    print("Fixed: intro/passage.html")

# 4. Overwrite root index.html as a direct copy of intro/index.html (for flat deploy)
root_idx = os.path.join(base, "index.html")
with open(intro_idx, "r", encoding="utf-8") as f:
    homepage = f.read()
# Change favicon path for root level
homepage = homepage.replace('href="favicon.jpg"', 'href="favicon.jpg"')  # already correct
with open(root_idx, "w", encoding="utf-8") as f:
    f.write(homepage)
print("Overwritten: index.html (root) from intro/index.html")

print("\nAll done! Files ready for flat GitHub Pages deploy.")