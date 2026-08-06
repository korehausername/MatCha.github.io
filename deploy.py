import os
import shutil

base = r"c:\Users\林正澔\Desktop\myweb"
deploy = os.path.join(base, "deploy")

# 清空部署目录
if os.path.exists(deploy):
    shutil.rmtree(deploy)
os.makedirs(deploy)

# 1. 根目录 index.html（已经是最新版）
shutil.copy(os.path.join(base, "index.html"), os.path.join(deploy, "index.html"))
print("Copied: index.html")

# 2. .nojekyll
nojekyll = os.path.join(base, ".nojekyll")
if os.path.exists(nojekyll):
    shutil.copy(nojekyll, os.path.join(deploy, ".nojekyll"))
    print("Copied: .nojekyll")

# 3. intro/ 下的所有文件
intro_dir = os.path.join(base, "intro")
for fname in os.listdir(intro_dir):
    src = os.path.join(intro_dir, fname)
    dst = os.path.join(deploy, fname)
    if os.path.isfile(src):
        shutil.copy2(src, dst)
        print(f"Copied: {fname}")

# 4. passage/ 下的所有文件
passage_dir = os.path.join(base, "passage")
for fname in os.listdir(passage_dir):
    src = os.path.join(passage_dir, fname)
    dst = os.path.join(deploy, fname)
    if os.path.isfile(src):
        shutil.copy2(src, dst)
        print(f"Copied: {fname}")

print(f"\n部署目录: {deploy}")
print("将这个目录里的所有文件上传到 GitHub 仓库根目录即可！")