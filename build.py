
import os
import shutil

SOURCE_DIR = "src"
BUILD_DIR = "dist"

# Remove previous build output
if os.path.exists(BUILD_DIR):
    shutil.rmtree(BUILD_DIR)

# Create build directory
os.makedirs(BUILD_DIR)

# Copy application files
shutil.copytree(
    SOURCE_DIR,
    BUILD_DIR,
    dirs_exist_ok=True
)

print("Application build completed successfully!")
