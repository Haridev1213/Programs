#!/usr/bin/env python3
"""
Script to copy all files from a network share path to a destination folder.
Both source and destination paths are prompted at runtime.
"""

import os
import shutil
from pathlib import Path


def get_share_path():
    """Prompt user for the source share path."""
    while True:
        share_path = input("\nEnter the source share path (e.g., \\\\server\\share or S:\\folder): ").strip()
        if not share_path:
            print("Share path cannot be empty. Please try again.")
            continue
        
        # Convert to Path object for validation
        try:
            path = Path(share_path)
            if not path.exists():
                print(f"Error: Path does not exist or is not accessible: {share_path}")
                print("Please check the path and try again.")
                continue
            if not path.is_dir():
                print(f"Error: Path is not a directory: {share_path}")
                continue
            return str(path)
        except Exception as e:
            print(f"Error: {e}")
            print("Please enter a valid path.")
            continue


def get_destination_path():
    """Prompt user for the destination path."""
    while True:
        dest_path = input("\nEnter the destination folder path: ").strip()
        if not dest_path:
            print("Destination path cannot be empty. Please try again.")
            continue
        
        try:
            path = Path(dest_path)
            # Create destination folder if it doesn't exist
            path.mkdir(parents=True, exist_ok=True)
            return str(path)
        except Exception as e:
            print(f"Error: {e}")
            print("Please enter a valid path.")
            continue


def copy_files(source, destination):
    """
    Copy all files from source to destination recursively.
    
    Args:
        source (str): Source directory path
        destination (str): Destination directory path
    """
    source_path = Path(source)
    dest_path = Path(destination)
    
    try:
        total_files = 0
        total_dirs = 0
        failed_items = []
        
        print(f"\nCopying files from: {source}")
        print(f"Copying to: {destination}")
        print("-" * 60)
        
        # Walk through all directories and files
        for root, dirs, files in os.walk(source):
            # Calculate relative path
            rel_root = Path(root).relative_to(source_path)
            target_dir = dest_path / rel_root
            
            # Create subdirectories in destination
            for dir_name in dirs:
                try:
                    new_dir = target_dir / dir_name
                    new_dir.mkdir(parents=True, exist_ok=True)
                    total_dirs += 1
                except Exception as e:
                    failed_items.append(f"Directory: {os.path.join(root, dir_name)} - {e}")
            
            # Copy files
            for file_name in files:
                try:
                    source_file = Path(root) / file_name
                    target_file = target_dir / file_name
                    
                    shutil.copy2(source_file, target_file)
                    total_files += 1
                    print(f"✓ {source_file.relative_to(source_path)}")
                except Exception as e:
                    failed_items.append(f"File: {os.path.join(root, file_name)} - {e}")
        
        print("-" * 60)
        print(f"\nCopy completed!")
        print(f"Total files copied: {total_files}")
        print(f"Total directories created: {total_dirs}")
        
        if failed_items:
            print(f"\nFailed items ({len(failed_items)}):")
            for item in failed_items:
                print(f"  ✗ {item}")
            return False
        
        return True
        
    except Exception as e:
        print(f"\nError during copy operation: {e}")
        return False


def main():
    """Main function."""
    print("=" * 60)
    print("File Copy from Share Path")
    print("=" * 60)
    
    try:
        # Get source share path
        source_path = get_share_path()
        
        # Get destination path
        dest_path = get_destination_path()
        
        # Confirm before copying
        print(f"\nSource: {source_path}")
        print(f"Destination: {dest_path}")
        confirm = input("\nProceed with copying? (yes/no): ").strip().lower()
        
        if confirm not in ['yes', 'y']:
            print("Operation cancelled.")
            return
        
        # Copy files
        success = copy_files(source_path, dest_path)
        
        if success:
            print("\n✓ All files copied successfully!")
        else:
            print("\n⚠ Copy operation completed with some errors.")
            
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
    except Exception as e:
        print(f"\nUnexpected error: {e}")


if __name__ == "__main__":
    main()
