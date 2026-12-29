#!/usr/bin/env python3
"""
Import collage images from ~/Documents/collage into this Jekyll repo.

Canonical SOP: Untangle sops/lanes.md#collage-website

Use --subfolders. Do not use generate_collage_pages.py (flat dump under _creative/).

Disk folders/files may be prefixed (01 juvenile turtles / 01_slug.jpg); prefixes
are stripped before website slugs. New pieces get importance = max in series + 1.
SKIP_SLUGS are not re-imported (hide those with published: false instead).
"""

import argparse
import csv
import re
import shutil
from pathlib import Path


# Configuration
BASE_DIR = Path(__file__).parent.parent
TEMPLATE_PATH = BASE_DIR / "templates" / "collage_template.md"
OUTPUT_MD_DIR = BASE_DIR / "_creative" / "collage"
OUTPUT_IMG_DIR = BASE_DIR / "assets" / "img" / "collage"
SERIES_YML_PATH = BASE_DIR / "_data" / "series.yml"
DEFAULT_SOURCE = Path("/Users/89298/Documents/collage")

# Supported image extensions
IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp'}

# Disk folders that are not a published series (still copied if named offcuts; gitignored)
SKIP_SERIES_DIRS = {'.stfolder', 'inbox', '*inbox'}

# Do not re-import (would wipe published: false). Hide on site with that header.
SKIP_SLUGS = {
    'transcend_bullshit',
    'tanks',
    'pint_of_best',
    'pop_art',
    'pretty_airplane',
    'disc_usa',
}

# Finder sort prefix on disk: "01 juvenile turtles" / "01_take_a_look.jpg"
ORDER_PREFIX = re.compile(r'^\d+[._\-\s]*')


def strip_order_prefix(name):
    """Drop leading NN_ / NN- / NN  so disk order does not become a website slug."""
    return ORDER_PREFIX.sub('', name)


def normalize_filename(filename):
    """
    Normalize filename: lowercase, spaces to underscores, remove special chars.
    Returns filename WITHOUT extension.
    """
    base_name = strip_order_prefix(Path(filename).stem)
    
    # Convert to lowercase
    normalized = base_name.lower()
    
    # Replace spaces with underscores
    normalized = normalized.replace(' ', '_')
    
    # Remove special characters, keep alphanumeric, underscores, and hyphens
    normalized = re.sub(r'[^a-z0-9_-]', '', normalized)
    
    # Remove multiple consecutive underscores
    normalized = re.sub(r'_+', '_', normalized)
    
    # Remove leading/trailing underscores
    normalized = normalized.strip('_')
    
    return normalized


def normalize_series_key(series_name):
    """Folder name on disk -> website series slug."""
    return normalize_filename(series_name)


def get_title_from_filename(filename):
    """
    Convert filename (without extension) to title format.
    Replaces underscores with spaces and strips whitespace.
    """
    base_name = strip_order_prefix(Path(filename).stem)
    title = base_name.replace('_', ' ')
    return title.strip()


def load_series_mapping(mapping_file):
    """
    Load series mapping from CSV file.
    Expected format: filename,series_name[,title]
    Returns dict mapping filename -> {'series': series_name, 'title': title or None}
    """
    mapping = {}
    if not mapping_file.exists():
        return mapping
    
    with open(mapping_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            filename = row.get('filename', '').strip()
            series = row.get('series', '').strip()
            title = row.get('title', '').strip()
            if filename and series:
                mapping[filename] = {
                    'series': series,
                    'title': title if title else None
                }
    
    return mapping


def get_series_name_display(series_key):
    """
    Convert series key (with underscores) to display name (with spaces).
    """
    return series_key.replace('_', ' ')


def update_series_yml(new_series_list):
    """
    Update series.yml file to add new series entries.
    
    Args:
        new_series_list: List of series names (keys) to add if they don't exist
    
    Returns:
        Number of new series added
    """
    if not new_series_list:
        return 0
    
    # Load existing series.yml
    if not SERIES_YML_PATH.exists():
        print(f"Warning: {SERIES_YML_PATH} not found, cannot update series metadata")
        return 0
    
    try:
        with open(SERIES_YML_PATH, 'r', encoding='utf-8') as f:
            content = f.read()
            # Parse YAML, preserving comments is tricky, so we'll use a simple approach
            # Read the file as text to preserve structure
            lines = content.split('\n')
    except Exception as e:
        print(f"Error reading {SERIES_YML_PATH}: {e}")
        return 0
    
    # Get existing series keys from the file
    existing_series = set()
    in_collage_section = False
    in_poem_section = False
    
    for line in lines:
        stripped = line.strip()
        # Check if we're in collage section (before poem section)
        if stripped.startswith('# Poem'):
            in_poem_section = True
            in_collage_section = False
        elif not in_poem_section and stripped and not stripped.startswith('#'):
            # Extract series key (before colon)
            if ':' in stripped and not stripped.startswith(' '):
                series_key = stripped.split(':')[0].strip()
                if series_key:
                    existing_series.add(series_key)
    
    # Find which series are new
    series_to_add = [s for s in new_series_list if s not in existing_series]
    
    if not series_to_add:
        return 0
    
    # Find insertion point (before "# Poem length categories" or at end of collage section)
    insert_index = len(lines)
    for i, line in enumerate(lines):
        if line.strip().startswith('# Poem'):
            insert_index = i
            break
    
    # Prepare new entries
    new_entries = []
    for series_key in sorted(series_to_add):
        display_name = get_series_name_display(series_key)
        new_entries.append(f"{series_key}:")
        new_entries.append(f"  name: {display_name}")
        new_entries.append(f"  layout: grid")
        new_entries.append(f"  priority: 50")
        new_entries.append(f"  show: true")
        new_entries.append("")
    
    # Insert new entries
    if insert_index < len(lines) and lines[insert_index - 1].strip():
        # Add blank line before insertion if needed
        lines.insert(insert_index, "")
        insert_index += 1
    
    for entry in reversed(new_entries):
        lines.insert(insert_index, entry)
    
    # Write back to file
    try:
        with open(SERIES_YML_PATH, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))
        print(f"\nAdded {len(series_to_add)} new series to {SERIES_YML_PATH}:")
        for series_key in sorted(series_to_add):
            print(f"  - {series_key}")
        return len(series_to_add)
    except Exception as e:
        print(f"Error writing to {SERIES_YML_PATH}: {e}")
        return 0


def generate_mapping_template(source_dir, output_file):
    """
    Generate a CSV mapping template file with all image filenames from source directory.
    
    Args:
        source_dir: Path to source directory containing images
        output_file: Path to output CSV file
    
    Returns:
        Number of images found
    """
    # Collect all images from flat source directory
    images = [f for f in source_dir.iterdir() 
              if f.is_file() and f.suffix.lower() in IMAGE_EXTENSIONS]
    
    if not images:
        print("No images found in source directory.")
        return 0
    
    # Sort images by filename for easier editing
    images.sort(key=lambda x: x.name.lower())
    
    # Get existing series for reference
    existing_series = []
    if OUTPUT_IMG_DIR.exists():
        existing_series = [d.name for d in OUTPUT_IMG_DIR.iterdir() if d.is_dir()]
        existing_series.sort()
    
    # Write CSV file
    # If output_file is a relative path, save it in the source directory
    output_path = Path(output_file)
    if not output_path.is_absolute():
        output_path = source_dir / output_path
    
    # Ensure parent directory exists
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    try:
        with open(output_path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            # Write header
            writer.writerow(['filename', 'series', 'title'])
            # Write each image filename with empty series and title columns
            for image_file in images:
                writer.writerow([image_file.name, '', ''])
        
        print(f"Generated mapping template: {output_path.absolute()}")
        print(f"Found {len(images)} images")
        if existing_series:
            print(f"\nAvailable series (for reference):")
            for series in existing_series:
                print(f"  - {series}")
        print(f"\nEdit {output_path.absolute()} to add series assignments and optional titles.")
        print(f"  - If title is provided, it will be used for the filename (spaces -> underscores) and display title")
        print(f"  - If title is empty, filename and title will be derived from the original filename")
        print(f"Then run:")
        print(f"  python scripts/import_collage_images.py {source_dir} --mapping {output_path.absolute()}")
        
        return len(images)
    except Exception as e:
        print(f"Error creating mapping template: {e}")
        return 0


def get_series_interactive(image_file, existing_series):
    """
    Prompt user to select series for an image.
    """
    print(f"\nImage: {image_file.name}")
    print("Available series:")
    for i, series in enumerate(existing_series, 1):
        print(f"  {i}. {series}")
    print(f"  {len(existing_series) + 1}. Skip this image")
    print(f"  {len(existing_series) + 2}. Enter new series name")
    
    while True:
        try:
            choice = input(f"Select series (1-{len(existing_series) + 2}): ").strip()
            choice_num = int(choice)
            
            if 1 <= choice_num <= len(existing_series):
                return existing_series[choice_num - 1]
            elif choice_num == len(existing_series) + 1:
                return None  # Skip
            elif choice_num == len(existing_series) + 2:
                new_series = input("Enter new series name: ").strip()
                if new_series:
                    return new_series
        except (ValueError, KeyboardInterrupt):
            print("\nCancelled.")
            return None


def next_importance(series_md_dir):
    """One past the highest importance already in this series folder."""
    highest = 0
    if not series_md_dir.is_dir():
        return 1
    for md in series_md_dir.glob("*.md"):
        text = md.read_text(encoding="utf-8")
        m = re.search(r"^importance:\s*(\d+)", text, re.M)
        if m:
            highest = max(highest, int(m.group(1)))
    return highest + 1


def process_image(image_file, series_name, regenerate=False, custom_title=None):
    """
    Process a single image: copy to series folder and generate MD file.
    
    Args:
        image_file: Path to source image file
        series_name: Target series name
        regenerate: If True, overwrite existing files
        custom_title: Optional custom title (if provided, used for filename and title)
    
    Returns:
        (processed, skipped) tuple
    """
    original_extension = image_file.suffix.lower()
    
    # Determine filename and title
    if custom_title:
        # Use custom title: convert spaces to underscores for filename
        normalized_name = custom_title.replace(' ', '_').lower()
        # Remove special characters, keep alphanumeric, underscores, and hyphens
        normalized_name = re.sub(r'[^a-z0-9_-]', '', normalized_name)
        # Remove multiple consecutive underscores
        normalized_name = re.sub(r'_+', '_', normalized_name)
        # Remove leading/trailing underscores
        normalized_name = normalized_name.strip('_')
        title = custom_title.strip()
    else:
        # Fall back to original filename-based naming
        normalized_name = normalize_filename(image_file.name)
        title = get_title_from_filename(image_file.name)
    
    if not normalized_name:
        print(f"  Warning: Could not normalize filename: {image_file.name}")
        return False, True

    if normalized_name in SKIP_SLUGS:
        print(f"  Skipping unpublished: {series_name}/{normalized_name}")
        return False, True
    
    # Setup paths
    series_img_dir = OUTPUT_IMG_DIR / series_name
    series_md_dir = OUTPUT_MD_DIR / series_name
    dest_image_path = series_img_dir / f"{normalized_name}{original_extension}"
    md_file_path = series_md_dir / f"{normalized_name}.md"
    
    # Ensure directories exist
    series_img_dir.mkdir(parents=True, exist_ok=True)
    series_md_dir.mkdir(parents=True, exist_ok=True)
    
    # Check if files already exist
    if not regenerate and dest_image_path.exists() and md_file_path.exists():
        return False, False  # Already exists, skip
    
    # Copy image
    try:
        if not dest_image_path.exists() or regenerate:
            shutil.copy2(image_file, dest_image_path)
            print(f"  Copied: {image_file.name} -> {series_name}/{dest_image_path.name}")
    except Exception as e:
        print(f"  Error copying {image_file.name}: {e}")
        return False, True
    
    # Generate MD file
    if not TEMPLATE_PATH.exists():
        print(f"  Error: Template not found at {TEMPLATE_PATH}")
        return False, True
    
    with open(TEMPLATE_PATH, 'r', encoding='utf-8') as f:
        template = f.read()
    
    # Prepare replacements
    img_path = f"assets/img/collage/{series_name}/{normalized_name}{original_extension}"
    
    # Replace template placeholders
    md_content = template
    md_content = re.sub(
        r'title: "[^"]*"(?:\s+#.*)?',
        f'title: "{title}"',
        md_content
    )
    md_content = re.sub(
        r'img: assets/img/collage/[^\s#]*(?:\s+#.*)?',
        f'img: {img_path}',
        md_content
    )
    if md_file_path.exists():
        existing_imp = re.search(
            r"^importance:\s*(\d+)", md_file_path.read_text(encoding="utf-8"), re.M
        )
        importance = int(existing_imp.group(1)) if existing_imp else next_importance(series_md_dir)
    else:
        importance = next_importance(series_md_dir)
    md_content = re.sub(
        r'^importance:\s*\d+',
        f'importance: {importance}',
        md_content,
        flags=re.M,
    )
    
    # Write MD file
    try:
        with open(md_file_path, 'w', encoding='utf-8') as f:
            f.write(md_content)
        print(f"  Created: {series_name}/{normalized_name}.md")
        return True, False
    except Exception as e:
        print(f"  Error creating {normalized_name}.md: {e}")
        return False, True


def process_source_with_subfolders(source_dir, regenerate=False):
    """
    Process source directory with series subfolders.
    Structure: source/{series}/*.jpg
    """
    processed_count = 0
    skipped_count = 0
    existing_count = 0
    series_used = set()
    
    for series_dir in source_dir.iterdir():
        if not series_dir.is_dir():
            continue
        stripped_dir = strip_order_prefix(series_dir.name)
        if series_dir.name.startswith('.') or series_dir.name in SKIP_SERIES_DIRS or stripped_dir in SKIP_SERIES_DIRS:
            continue
        
        series_name = normalize_series_key(series_dir.name)
        if not series_name:
            print(f"  Skipping unnormalisable series folder: {series_dir.name}")
            continue
        print(f"\nProcessing series: {series_dir.name} -> {series_name}")
        series_used.add(series_name)
        
        for image_file in series_dir.iterdir():
            if not image_file.is_file():
                continue
            
            if image_file.suffix.lower() not in IMAGE_EXTENSIONS:
                continue
            
            processed, skipped = process_image(image_file, series_name, regenerate)
            if processed:
                processed_count += 1
            elif skipped:
                skipped_count += 1
            else:
                existing_count += 1
    
    return processed_count, skipped_count, existing_count, series_used


def process_flat_source(source_dir, series_mapping=None, interactive=False, regenerate=False):
    """
    Process flat source directory (all images in one folder).
    Uses mapping file or interactive prompts to determine series.
    """
    # Get existing series
    existing_series = [d.name for d in OUTPUT_IMG_DIR.iterdir() if d.is_dir()]
    existing_series.sort()
    
    processed_count = 0
    skipped_count = 0
    existing_count = 0
    series_used = set()
    
    # Collect all images
    images = [f for f in source_dir.iterdir() 
              if f.is_file() and f.suffix.lower() in IMAGE_EXTENSIONS]
    
    if not images:
        print("No images found in source directory.")
        return processed_count, skipped_count, existing_count, series_used
    
    print(f"\nFound {len(images)} images in source directory.")
    
    for image_file in images:
        # Determine series and title
        series_name = None
        custom_title = None
        
        if series_mapping:
            # Use mapping file
            mapping_data = series_mapping.get(image_file.name)
            if not mapping_data:
                print(f"  Skipping {image_file.name} (no mapping found)")
                skipped_count += 1
                continue
            # Handle both old format (string) and new format (dict)
            if isinstance(mapping_data, dict):
                series_name = mapping_data.get('series')
                custom_title = mapping_data.get('title')
            else:
                # Backward compatibility: old format was just a string
                series_name = mapping_data
        elif interactive:
            # Interactive prompt
            series_name = get_series_interactive(image_file, existing_series)
            if not series_name:
                skipped_count += 1
                continue
        else:
            print(f"  Error: No series mapping or interactive mode for {image_file.name}")
            skipped_count += 1
            continue
        
        series_used.add(series_name)
        processed, skipped = process_image(image_file, series_name, regenerate, custom_title)
        if processed:
            processed_count += 1
        elif skipped:
            skipped_count += 1
        else:
            existing_count += 1
    
    return processed_count, skipped_count, existing_count, series_used


def main():
    parser = argparse.ArgumentParser(
        description="Import collage images from external folder and generate MD pages. "
                    "Can also generate a CSV mapping template for batch assignment.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate mapping template (prefill CSV with filenames)
  %(prog)s /path/to/source --generate-mapping mapping.csv
  
  # Disk library (default ~/Documents/collage) with series subfolders
  %(prog)s --subfolders
  
  # Flat source folder with mapping file
  %(prog)s /path/to/source --mapping mapping.csv
  
  # Flat source folder with interactive prompts
  %(prog)s /path/to/source --interactive
  
  # Overwrite existing files
  %(prog)s /path/to/source --subfolders --regenerate
        """
    )
    parser.add_argument(
        'source',
        nargs='?',
        default=str(DEFAULT_SOURCE),
        help=f'Path to source directory (default: {DEFAULT_SOURCE})'
    )
    parser.add_argument(
        '--subfolders',
        action='store_true',
        help='Source folder has series subfolders (source/{series}/*)'
    )
    parser.add_argument(
        '--mapping',
        type=str,
        help='CSV file mapping filenames to series (columns: filename,series,title). Title is optional and used for custom filename and display title.'
    )
    parser.add_argument(
        '--interactive',
        action='store_true',
        help='Interactive mode: prompt for series for each image'
    )
    parser.add_argument(
        '--regenerate',
        action='store_true',
        help='Regenerate all files, overwriting existing ones'
    )
    parser.add_argument(
        '--generate-mapping',
        type=str,
        metavar='FILE',
        help='Generate a CSV mapping template with all image filenames (output filename)'
    )
    
    args = parser.parse_args()
    
    # Validate arguments
    source_dir = Path(args.source)
    if not source_dir.exists():
        print(f"Error: Source directory not found: {source_dir}")
        return
    
    if not source_dir.is_dir():
        print(f"Error: Source path is not a directory: {source_dir}")
        return
    
    # Handle --generate-mapping as standalone operation
    if args.generate_mapping:
        if args.subfolders or args.mapping or args.interactive:
            print("Error: --generate-mapping cannot be used with other processing modes")
            return
        count = generate_mapping_template(source_dir, args.generate_mapping)
        if count > 0:
            print(f"\n{'='*60}")
            print(f"Template generation complete!")
            print(f"  Found: {count} images")
            print(f"{'='*60}")
        return
    
    # Determine processing mode
    if args.subfolders:
        mode = 'subfolders'
    elif args.mapping:
        mode = 'mapping'
        mapping_file = Path(args.mapping)
        # If mapping file is a relative path, check in source directory first, then current directory
        if not mapping_file.is_absolute():
            # Try source directory first
            source_mapping = source_dir / mapping_file
            if source_mapping.exists():
                mapping_file = source_mapping
            elif not mapping_file.exists():
                print(f"Error: Mapping file not found: {mapping_file}")
                print(f"  Checked: {source_dir / mapping_file}")
                print(f"  Checked: {mapping_file.resolve()}")
                return
        elif not mapping_file.exists():
            print(f"Error: Mapping file not found: {mapping_file}")
            return
    elif args.interactive:
        mode = 'interactive'
    else:
        print("Error: Must specify one of --subfolders, --mapping, --interactive, or --generate-mapping")
        return
    
    # Ensure base directories exist
    OUTPUT_MD_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_IMG_DIR.mkdir(parents=True, exist_ok=True)
    
    if args.regenerate:
        print("Regenerate mode: Will overwrite existing files.")
    else:
        print("Incremental mode: Skipping existing files.")
    print()
    
    # Process based on mode
    if mode == 'subfolders':
        processed, skipped, existing, series_used = process_source_with_subfolders(source_dir, args.regenerate)
    elif mode == 'mapping':
        series_mapping = load_series_mapping(mapping_file)
        print(f"Loaded {len(series_mapping)} mappings from {mapping_file}")
        processed, skipped, existing, series_used = process_flat_source(
            source_dir, series_mapping, False, args.regenerate
        )
    else:  # interactive
        processed, skipped, existing, series_used = process_flat_source(
            source_dir, None, True, args.regenerate
        )
    
    # Update series.yml with any new series
    if series_used:
        update_series_yml(list(series_used))
    
    print(f"\n{'='*60}")
    print(f"Processing complete!")
    print(f"  Processed: {processed} images")
    if not args.regenerate:
        print(f"  Skipped (existing): {existing} files")
    print(f"  Skipped (errors/no mapping): {skipped} files")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
