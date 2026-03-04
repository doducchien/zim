from huggingface_hub import snapshot_download
import os

# Tạo thư mục results nếu chưa có
os.makedirs("results", exist_ok=True)

print("Đang tải model zim_vit_l_2092...")
# Tải model vào thư mục results/zim_vit_l_2092
snapshot_download(
    repo_id="naver-iv/zim-anything-vitl",
    local_dir="results/zim_vit_l_2092",
    local_dir_use_symlinks=False
)
print("Đã tải xong!")