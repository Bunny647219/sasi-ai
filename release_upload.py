import os
import subprocess
import sys
from pathlib import Path

def get_version():
    sys.path.append(os.path.abspath("."))
    try:
        from interview_corvus import __version__
        return __version__
    except ImportError:
        print("Could not import version, using 'dev'")
        return "dev"

def create_github_release(version, repo):
    tag_name = f"v{version}"
    release_name = f"Interview Corvus {version}"
    print(f"Creating GitHub release {release_name}...")

    try:
        subprocess.run([
            "gh", "release", "create", tag_name,
            "--repo", repo,
            "--title", release_name,
            "--notes", f"Release {release_name}"
        ], check=True)
        print("GitHub release created successfully.")
    except subprocess.CalledProcessError as e:
        print(f"Failed to create GitHub release: {e}")
        sys.exit(1)

def upload_assets(version, repo):
    dist_path = Path("dist")
    if not dist_path.exists():
        print("dist directory does not exist. Please run the build script first.")
        sys.exit(1)

    assets = list(dist_path.glob(f"Interview_Corvus-{version}-*"))
    if not assets:
        print(f"No build artifacts found for version {version} in dist/.")
        sys.exit(1)

    for asset in assets:
        print(f"Uploading asset {asset}...")
        try:
            subprocess.run([
                "gh", "release", "upload", f"v{version}",
                str(asset),
                "--repo", repo,
                "--clobber"
            ], check=True)
            print(f"Uploaded {asset.name} successfully.")
        except subprocess.CalledProcessError as e:
            print(f"Failed to upload {asset.name}: {e}")

def main():
    repo = "bunny647219/sasi-ai"
    version = get_version()

    create_github_release(version, repo)
    upload_assets(version, repo)

if __name__ == "__main__":
    main()
