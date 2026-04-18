import os
import shutil
import kagglehub

def main():
    # Download dataset
    path = kagglehub.dataset_download("praanj/limit-orderbook-data")
    print(f"Downloaded to: {path}")

    # Target directory
    target_dir = os.path.join(os.getcwd(), "data", "raw")
    os.makedirs(target_dir, exist_ok=True)

    # Copy files
    for file_name in os.listdir(path):
        src = os.path.join(path, file_name)
        dst = os.path.join(target_dir, file_name)
        if os.path.isfile(src):
            shutil.copy(src, dst)

    print(f"Dataset moved to: {target_dir}")

if __name__ == "__main__":
    main()