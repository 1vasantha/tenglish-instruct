"""huggingface-cli login first.   python scripts/push_to_hub.py --repo YOURNAME/tenglish-qwen2.5-1.5b-lora"""
import argparse
from huggingface_hub import HfApi
ap = argparse.ArgumentParser()
ap.add_argument("--repo", required=True)
ap.add_argument("--adapter", default="outputs/tenglish-lora")
ap.add_argument("--card", default="MODEL_CARD.md")
a = ap.parse_args()
api = HfApi()
api.create_repo(a.repo, exist_ok=True)
api.upload_folder(folder_path=a.adapter, repo_id=a.repo)
api.upload_file(path_or_fileobj=a.card, path_in_repo="README.md", repo_id=a.repo)
print("https://huggingface.co/" + a.repo)
