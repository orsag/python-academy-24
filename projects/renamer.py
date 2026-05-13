import os
from pathlib import Path


def rename_files(folder_path, cut_count=0, replace_str=None, new_val=""):
    target_dir = Path(folder_path)
    MIN_KEEP = 5 

    for file_path in target_dir.iterdir():
        # Ignore directories and hidden files
        if file_path.is_dir() or file_path.name.startswith('.'):
            continue

        name_stem = file_path.stem
        extension = file_path.suffix
        
        # --- STEP 1: CUT LOGIC (Keep last 5) ---
        max_allowable_cut = max(0, len(name_stem) - MIN_KEEP)
        actual_cut = min(cut_count, max_allowable_cut)
        
        new_name_stem = name_stem[actual_cut:]

        # --- STEP 2: REPLACE LOGIC ---
        if replace_str:
            new_name_stem = new_name_stem.replace(replace_str, new_val)
        
        # Reconstruct the filename
        new_filename = f"{new_name_stem}{extension}"
        new_file_path = target_dir / new_filename

        # --- STEP 3: EXECUTION ---
        try:
            # Prevent overwriting existing files or renaming to the same name
            if new_file_path.exists() and file_path != new_file_path:
                print(f"Skipped: '{new_filename}' already exists.")
            elif file_path == new_file_path:
                print(f"No change: '{file_path.name}' fits all rules already.")
            else:
                file_path.rename(new_file_path)
                print(f"Success: {file_path.name} -> {new_filename}")
        except Exception as e:
            print(f"Error on {file_path.name}: {e}")

# --- CONFIGURATION ---
# Since you are ALREADY in the folder in Terminal, 
# you can use "." to represent the current directory.
target_folder = "/Users/martinorsag/Downloads/money/miku_ohyabu" 

# --- SETTINGS ---
rename_files(
    target_folder,
    cut_count=10,        # Number of characters to try to cut from the start
    replace_str="",    # Character to find
    new_val=""         # Character to replace it with
)
