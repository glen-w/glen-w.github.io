#!/usr/bin/env python3
"""
ZipArchiveGenerator class for process_papers.py
Generates zip archives containing all attachments for each library item.

Archives live under assets/zips/ for local packaging only — they are excluded
from the Pages build and are not linked publicly (docs/dev/library-zips.md).
"""

import os
import zipfile
from pathlib import Path
from typing import Dict, List, Optional, Any

from processing.config import Configuration
from processing.core.text_processor import TextProcessor


class ZipArchiveGenerator:
    """Generates zip archives for library items with organized folder structure."""
    
    def __init__(self, config: Configuration = None, text_processor: TextProcessor = None):
        """Initialize with configuration and text processor."""
        self.config = config or Configuration()
        self.text_processor = text_processor or TextProcessor(self.config)
        
        # Ensure zip directory exists
        os.makedirs(self.config.ZIP_DIR, exist_ok=True)
    
    def create_archive(self, citation_key: str, fields: Dict, skip_if_exists: bool = False) -> Optional[Dict[str, Any]]:
        """
        Create a zip archive containing all processed files for an entry.

        Args:
            citation_key: The BibTeX citation key
            fields: Dictionary of BibTeX fields containing processed file references
            skip_if_exists: If True and zip already exists, return existing metadata without overwriting (default: skip when zip exists unless regenerate)

        Returns:
            Dictionary with 'filename', 'file_count', and 'file_size_mb' if archive was created or already existed, None otherwise
        """
        # Prefer a stable base name (no letter suffixes). Letter suffixes were meant for
        # multi-PDF collisions within one entry; for zips they only create duplicates across runs.
        base_filename = self._get_zip_filename(citation_key, fields, check_collisions=False)
        if not base_filename:
            print(f"  ⚠️  Could not generate zip filename for {citation_key}")
            return None

        zip_filename = None
        # 1) Explicit zip_archive field if the file still exists
        if skip_if_exists and fields.get('zip_archive'):
            existing_name = (fields.get('zip_archive') or '').strip()
            if existing_name and not existing_name.startswith(('http', '/')):
                existing_name = os.path.basename(existing_name.replace('\\', '/'))
                existing_path = os.path.join(self.config.ZIP_DIR, existing_name)
                if os.path.exists(existing_path) and os.path.getsize(existing_path) > 0:
                    zip_filename = existing_name
        # 2) Any on-disk zip for this base (base.zip or leftover base_a.zip …)
        if skip_if_exists and not zip_filename:
            zip_filename = self._find_existing_zip_for_base(base_filename)
        if not zip_filename:
            zip_filename = base_filename
        zip_path = os.path.join(self.config.ZIP_DIR, zip_filename)

        if skip_if_exists and os.path.exists(zip_path) and os.path.getsize(zip_path) > 0:
            try:
                with zipfile.ZipFile(zip_path, 'r') as zipf:
                    file_count = sum(1 for n in zipf.namelist() if not n.endswith('/'))
                # Legacy zips may predate the >3 threshold; do not keep advertising them.
                if file_count <= 3:
                    return None
                file_size_mb = self._format_file_size(os.path.getsize(zip_path))
                return {'filename': zip_filename, 'file_count': file_count, 'file_size_mb': file_size_mb}
            except Exception:
                pass
        # When (re)creating, always write the stable base name so we don't keep inventing _a/_b/…
        zip_filename = base_filename
        zip_path = os.path.join(self.config.ZIP_DIR, zip_filename)

        # Collect all files organized by folder
        file_map = self._collect_files(fields)
        total_files = sum(len(files) for files in file_map.values())
        if total_files == 0:
            return None
        # Only create zip when there are more than 3 attached PDFs/images/audio etc.
        if total_files <= 3:
            return None

        # Create zip archive
        try:
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                # Add main PDF to root
                for filename in file_map.get('root', []):
                    source_path = os.path.join(self.config.PDF_DIR, filename)
                    if os.path.exists(source_path):
                        zipf.write(source_path, filename)
                        print(f"  ✅ Added to zip (root): {filename}")
                    else:
                        print(f"  ⚠️  File not found for zip: {source_path}")
                
                # Add documents to documents/ folder
                for filename in file_map.get('documents', []):
                    source_path = os.path.join(self.config.PDF_DIR, filename)
                    if os.path.exists(source_path):
                        zip_path_in_archive = os.path.join('documents', filename)
                        zipf.write(source_path, zip_path_in_archive)
                        print(f"  ✅ Added to zip (documents): {filename}")
                    else:
                        print(f"  ⚠️  File not found for zip: {source_path}")
                
                # Add photos to photos/ folder
                for filename in file_map.get('photos', []):
                    source_path = os.path.join(self.config.IMAGES_DIR, filename)
                    if os.path.exists(source_path):
                        zip_path_in_archive = os.path.join('photos', filename)
                        zipf.write(source_path, zip_path_in_archive)
                        print(f"  ✅ Added to zip (photos): {filename}")
                    else:
                        print(f"  ⚠️  File not found for zip: {source_path}")
                
                # Add figures to figures/ folder
                for filename in file_map.get('figures', []):
                    source_path = os.path.join(self.config.IMAGES_DIR, filename)
                    if os.path.exists(source_path):
                        zip_path_in_archive = os.path.join('figures', filename)
                        zipf.write(source_path, zip_path_in_archive)
                        print(f"  ✅ Added to zip (figures): {filename}")
                    else:
                        print(f"  ⚠️  File not found for zip: {source_path}")
                
                # Add audio files to audio/ folder
                for filename in file_map.get('audio', []):
                    source_path = os.path.join(self.config.AUDIO_DIR, filename)
                    if os.path.exists(source_path):
                        zip_path_in_archive = os.path.join('audio', filename)
                        zipf.write(source_path, zip_path_in_archive)
                        print(f"  ✅ Added to zip (audio): {filename}")
                    else:
                        print(f"  ⚠️  File not found for zip: {source_path}")

                # Add video files to video/ folder
                for filename in file_map.get('video', []):
                    source_path = os.path.join(self.config.VIDEO_DIR, filename)
                    if os.path.exists(source_path):
                        zip_path_in_archive = os.path.join('video', filename)
                        zipf.write(source_path, zip_path_in_archive)
                        print(f"  ✅ Added to zip (video): {filename}")
                    else:
                        print(f"  ⚠️  File not found for zip: {source_path}")

                for filename in file_map.get('spreadsheets', []):
                    source_path = os.path.join(self.config.XLSX_DIR, filename)
                    if os.path.exists(source_path):
                        zip_path_in_archive = os.path.join('spreadsheets', filename)
                        zipf.write(source_path, zip_path_in_archive)
                        print(f"  ✅ Added to zip (spreadsheets): {filename}")
                    else:
                        print(f"  ⚠️  File not found for zip: {source_path}")

                for filename in file_map.get('readmes', []):
                    source_path = os.path.join(self.config.README_DIR, filename)
                    if os.path.exists(source_path):
                        zip_path_in_archive = os.path.join('readmes', filename)
                        zipf.write(source_path, zip_path_in_archive)
                        print(f"  ✅ Added to zip (readmes): {filename}")
                    else:
                        print(f"  ⚠️  File not found for zip: {source_path}")
            
            # Validate zip file was created
            if os.path.exists(zip_path) and os.path.getsize(zip_path) > 0:
                print(f"  ✅ Created zip archive: {zip_filename}")
                
                # Calculate metadata: file count and size
                file_count = 0
                file_size_bytes = os.path.getsize(zip_path)
                file_size_mb = self._format_file_size(file_size_bytes)
                
                # Count files in zip (excluding directories)
                with zipfile.ZipFile(zip_path, 'r') as zipf:
                    for name in zipf.namelist():
                        # Only count actual files, not directories
                        if not name.endswith('/'):
                            file_count += 1
                
                return {
                    'filename': zip_filename,
                    'file_count': file_count,
                    'file_size_mb': file_size_mb
                }
            else:
                print(f"  ❌ Zip archive creation failed: {zip_filename}")
                return None
                
        except Exception as e:
            print(f"  ❌ Error creating zip archive: {e}")
            # Clean up partial zip file if it exists
            if os.path.exists(zip_path):
                try:
                    os.remove(zip_path)
                except:
                    pass
            return None
    
    def _format_file_size(self, size_bytes: int) -> str:
        """
        Convert file size from bytes to human-readable MB format.
        
        Args:
            size_bytes: File size in bytes
            
        Returns:
            Formatted string with 1 decimal place (e.g., "2.3")
        """
        size_mb = size_bytes / (1024 * 1024)
        return f"{size_mb:.1f}"
    
    def _collect_files(self, fields: Dict) -> Dict[str, List[str]]:
        """
        Collect all processed files from BibTeX fields and organize by folder.
        
        Args:
            fields: Dictionary of BibTeX fields
            
        Returns:
            Dictionary mapping folder names to lists of filenames:
            {
                'root': [main_pdf_filename],
                'documents': [agenda_filename, slides_filename, ...],
                'photos': [photo_filenames],
                'figures': [figure_filenames],
                'audio': [audio_filenames],
                'video': [video_filenames],
            }
        """
        file_map: Dict[str, List[str]] = {
            'root': [],
            'documents': [],
            'photos': [],
            'figures': [],
            'audio': [],
            'video': [],
            'spreadsheets': [],
            'readmes': [],
        }
        
        # Main PDF goes in root
        if 'pdf' in fields and fields['pdf']:
            file_map['root'].append(fields['pdf'])
        
        # Agenda and slides go in documents folder
        if 'agenda' in fields and fields['agenda']:
            file_map['documents'].append(fields['agenda'])
        
        if 'slides' in fields and fields['slides']:
            file_map['documents'].append(fields['slides'])
        
        # Photos go in photos folder
        if 'photos' in fields and fields['photos']:
            # Photos field is comma-separated list
            photos = [p.strip() for p in fields['photos'].split(',')]
            file_map['photos'].extend(photos)
        
        # Figures go in figures folder
        if 'figures' in fields and fields['figures']:
            # Figures field is comma-separated list
            figures = [f.strip() for f in fields['figures'].split(',')]
            file_map['figures'].extend(figures)
        
        # Audio/video files - extract from annote field
        if 'annote' in fields and fields['annote']:
            file_map['audio'].extend(self._extract_audio_from_annote(fields['annote']))
            file_map['video'].extend(self._extract_video_from_annote(fields['annote']))

        if 'readme' in fields and fields['readme']:
            readmes = [s.strip() for s in fields['readme'].split(',') if s.strip()]
            file_map['readmes'].extend(readmes)

        if 'xlsx' in fields and fields['xlsx']:
            sheets = [s.strip() for s in fields['xlsx'].split(',') if s.strip()]
            file_map['spreadsheets'].extend(sheets)
        
        return file_map
    
    def _extract_audio_from_annote(self, annote: Optional[str]) -> List[str]:
        """
        Extract audio filenames from annote field.
        
        The annote field may contain audio references in format:
        [audio]
        assets/audio/filename1.mp3
        assets/audio/filename2.mp3
        
        Returns:
            List of audio filenames (just the filename, not the full path)
        """
        audio_files: List[str] = []
        
        if not annote:
            return audio_files
        
        # Look for [audio] section
        lines = annote.split('\n')
        in_audio_section = False
        
        for line in lines:
            line = line.strip()
            if line == '[audio]':
                in_audio_section = True
                continue
            
            if in_audio_section:
                # Check if line is empty or starts a new section
                if not line or (line.startswith('[') and line.endswith(']')):
                    break
                
                # Extract filename from path like "assets/audio/filename.mp3"
                if 'assets/audio/' in line:
                    filename = os.path.basename(line)
                    if filename:
                        audio_files.append(filename)
        
        return audio_files

    def _extract_video_from_annote(self, annote: Optional[str]) -> List[str]:
        """Extract local video filenames from the annote [video] section."""
        video_files: List[str] = []
        if not annote:
            return video_files

        in_video_section = False
        for line in annote.split('\n'):
            line = line.strip()
            if line == '[video]':
                in_video_section = True
                continue
            if in_video_section:
                if not line or (line.startswith('[') and line.endswith(']')):
                    break
                if 'assets/video/' in line:
                    filename = os.path.basename(line)
                    if filename:
                        video_files.append(filename)

        return video_files
    
    def _find_existing_zip_for_base(self, base_filename: str) -> Optional[str]:
        """
        Find an existing zip for this base name (exact match, or leftover letter-suffixed duplicates).

        Prefers the unsuffixed base name, then the earliest letter suffix (_a before _l).
        """
        if not base_filename:
            return None
        zip_dir = self.config.ZIP_DIR
        if not os.path.isdir(zip_dir):
            return None

        stem = base_filename[:-4] if base_filename.endswith('.zip') else base_filename
        exact_path = os.path.join(zip_dir, f"{stem}.zip")
        if os.path.exists(exact_path) and os.path.getsize(exact_path) > 0:
            return f"{stem}.zip"

        matches = []
        prefix = f"{stem}_"
        for name in os.listdir(zip_dir):
            if not name.endswith('.zip'):
                continue
            if name == f"{stem}.zip":
                continue
            # Match only single-letter suffixes like stem_a.zip (legacy duplicates)
            if name.startswith(prefix) and len(name) == len(prefix) + 1 + 4:
                letter = name[len(prefix):-4]
                if len(letter) == 1 and letter.isalpha():
                    path = os.path.join(zip_dir, name)
                    if os.path.getsize(path) > 0:
                        matches.append(name)
        if not matches:
            return None
        matches.sort()
        return matches[0]

    def _get_zip_filename(self, citation_key: str, fields: Dict, check_collisions: bool = False) -> Optional[str]:
        """
        Generate zip filename using same naming convention as other files.

        Args:
            citation_key: The BibTeX citation key
            fields: Dictionary of BibTeX fields
            check_collisions: If True, append letter suffixes when the base name already
                exists on disk. Default False — zips are one-per-entry and should reuse
                a stable base name (letter suffixes previously caused runaway duplicates).

        Returns:
            Zip filename with .zip extension, or None if generation fails
        """
        # Use the same filename generation logic as PDFs
        filename = self.text_processor.generate_filename(
            citation_key, fields, 'zip',
            check_directory=self.config.ZIP_DIR if check_collisions else None,
        )
        
        if filename:
            # Ensure it has .zip extension
            if not filename.endswith('.zip'):
                filename = filename.replace('.zip', '') + '.zip'
            return filename
        
        return None
