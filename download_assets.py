import os
from huggingface_hub import HfApi, hf_hub_download

def download():
    api = HfApi()
    repo_id = "BestWJH/PEAR"
    repo_type = "space"
    
    print("Listing space files...")
    files = api.list_repo_files(repo_id=repo_id, repo_type=repo_type)
    
    assets_files = [f for f in files if f.startswith("assets/FLAME") or f.startswith("assets/MANO") or f.startswith("assets/SMPLX")]
    print(f"Found {len(assets_files)} asset files to download.")
    
    for f in assets_files:
        local_path = os.path.join("/content/PEAR_code", f)
        if os.path.exists(local_path):
            print(f"Already exists: {f}")
            continue
        print(f"Downloading {f}...")
        hf_hub_download(
            repo_id=repo_id,
            filename=f,
            repo_type=repo_type,
            local_dir="/content/PEAR_code",
            local_dir_use_symlinks=False
        )
    print("All assets downloaded successfully.")

if __name__ == "__main__":
    download()
