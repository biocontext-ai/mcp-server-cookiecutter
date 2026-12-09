# /// script
# dependencies = ["cookiecutter"]
# ///

import os
import shutil

from cookiecutter.main import cookiecutter

# from cookiecutter.log import configure_logger
# configure_logger(stream_level="DEBUG")

BASE_DIR = os.path.dirname(__file__)

OUTPUT_DIR = os.path.join(BASE_DIR, "temp")

PROJECT_NAME = "test-mcp-server"
PACKAGE_NAME = "different-package-name"  # Can differ from project_name if needed

if not os.path.isdir(OUTPUT_DIR):
    # Create output dir
    os.mkdir(OUTPUT_DIR)


if os.path.isdir(os.path.join(OUTPUT_DIR, PROJECT_NAME)):
    # Remove old code from temp dir
    shutil.rmtree(os.path.join(OUTPUT_DIR, PROJECT_NAME))


cookiecutter(
    template=BASE_DIR,
    output_dir=OUTPUT_DIR,
    extra_context={
        "project_name": PROJECT_NAME,
        "package_name": PACKAGE_NAME,
        "project_description": "This is a generated test mcp package.",
        "author_full_name": "Author1",
        "author_email": "author1@example.com",
        "github_user": "author1",
        "github_repo": PROJECT_NAME,
    },
    no_input=True,
    overwrite_if_exists=True,
)
