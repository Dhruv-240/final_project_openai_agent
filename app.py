import os
import shutil
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variable
openai_api_key = os.getenv("OPENAI_API_KEY")

if not openai_api_key:
    raise ValueError("Please set your OPENAI_API_KEY environment variable")

client = OpenAI(api_key=openai_api_key)

input_dir = "input_files"
output_dir = "organized_files"

def get_file_category(filename):
    prompt = (
        f"Return only a simple, short folder name (1-3 words, no quotes or punctuation) "
        f"to categorize the file named '{filename}', based on its type or purpose. "
        f"Examples: 'Documents', 'Images', 'Music', 'Code', 'Spreadsheets', 'Web Files'."
    )
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=10,
        temperature=0
    )
    folder = response.choices[0].message.content.strip().splitlines()[0]
    folder = folder.replace(" ", "_").replace("/", "_")  # Make filesystem-safe
    return folder


def organize_files(input_dir, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    for fname in os.listdir(input_dir):
        fpath = os.path.join(input_dir, fname)
        if os.path.isfile(fpath):
            print(f"Organizing: {fname}")
            folder = get_file_category(fname)
            target_folder = os.path.join(output_dir, folder)
            os.makedirs(target_folder, exist_ok=True)
            shutil.move(fpath, os.path.join(target_folder, fname))
            print(f"Moved to: {folder}/")

if __name__ == "__main__":
    organize_files(input_dir, output_dir)
    print("File organization complete!")