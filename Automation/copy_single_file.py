#!/usr/bin/env python3
"""
Script to copy a single file from source to destination.
Both source file and destination folder are prompted at runtime.
"""

import shutil
from pathlib import Path


def get_source_file():
    """Prompt user for the source file path."""
    while True:
        source_file = input("\nEnter the source file path (e.g., C:\\folder\\file.txt): ").strip()
        if not source_file:
            print("Source file path cannot be empty. Please try again.")
            continue
        
        try:
            path = Path(source_file)
            if not path.exists():
                print(f"Error: File does not exist: {source_file}")
                print("Please check the path and try again.")
                continue
            if not path.is_file():
                print(f"Error: Path is not a file: {source_file}")
                continue
            return str(path)
        except Exception as e:
            print(f"Error: {e}")
            print("Please enter a valid file path.")
            continue


def get_destination_folder():
    """Prompt user for the destination folder path."""
    while True:
        dest_folder = input("\nEnter the destination folder path: ").strip()
        if not dest_folder:
            print("Destination folder path cannot be empty. Please try again.")
            continue
        
        try:
            path = Path(dest_folder)
            # Create destination folder if it doesn't exist
            path.mkdir(parents=True, exist_ok=True)
            return str(path)
        except Exception as e:
            print(f"Error: {e}")
            print("Please enter a valid folder path.")
            continue


def copy_file(source_file, destination_folder):
    """
    Copy a file to the destination folder.
    
    Args:
        source_file (str): Source file path
        destination_folder (str): Destination folder path
    """
    source_path = Path(source_file)
    dest_path = Path(destination_folder)
    dest_file = dest_path / source_path.name
    
    try:
        print(f"\nCopying file from: {source_file}")
        print(f"Copying to: {destination_folder}")
        print("-" * 60)
        
        # Copy the file
        shutil.copy2(source_path, dest_file)
        
        # Get file size for confirmation
        file_size = source_path.stat().st_size
        size_kb = file_size / 1024
        
        print("-" * 60)
        print(f"\n✓ File copied successfully!")
        print(f"File name: {source_path.name}")
        print(f"File size: {size_kb:.2f} KB")
        print(f"Destination: {dest_file}")
        
        return True
        
    except Exception as e:
        print(f"\nError during copy operation: {e}")
        return False


def main():
    """Main function."""
    print("=" * 60)
    print("Copy Single File")
    print("=" * 60)
    
    try:
        # Get source file path
        source_file = get_source_file()
        
        # Get destination folder path
        dest_folder = get_destination_folder()
        
        # Confirm before copying
        print(f"\nSource file: {source_file}")
        print(f"Destination folder: {dest_folder}")
        confirm = input("\nProceed with copying? (yes/no): ").strip().lower()
        
        if confirm not in ['yes', 'y']:
            print("Operation cancelled.")
            return
        
        # Copy file
        success = copy_file(source_file, dest_folder)
        
        if success:
            print("\n✓ All done!")
        else:
            print("\n✗ Copy operation failed.")
            
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
    except Exception as e:
        print(f"\nUnexpected error: {e}")


if __name__ == "__main__":
    main()
