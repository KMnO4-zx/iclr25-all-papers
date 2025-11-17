#!/usr/bin/env python3
"""
ICLR 2025 Papers Merger

This script merges the three ICLR 2025 paper files (oral, spotlight, poster)
and adds 'type' and 'type_order' fields to each paper.

- type: 'oral', 'spotlight', or 'poster'
- type_order: 1 for oral, 2 for spotlight, 3 for poster
"""

import json
import os
from typing import List, Dict

# Configuration
PAPER_TYPES = {
    'oral': {
        'file': 'iclr25_oral_papers.json',
        'type_order': 1
    },
    'spotlight': {
        'file': 'iclr25_spotlight_papers.json',
        'type_order': 2
    },
    'poster': {
        'file': 'iclr25_poster_papers.json',
        'type_order': 3
    }
}

OUTPUT_FILE = 'iclr25_all_papers.json'


def load_json_file(filepath: str) -> List[Dict]:
    """Load JSON data from file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"⚠️  Warning: File {filepath} not found, skipping...")
        return []
    except json.JSONDecodeError as e:
        print(f"❌ Error parsing JSON from {filepath}: {e}")
        return []
    except Exception as e:
        print(f"❌ Error loading {filepath}: {e}")
        return []


def merge_papers() -> List[Dict]:
    """
    Merge all ICLR 2025 papers and add type information

    Returns:
        List of merged papers with type and type_order fields
    """
    all_papers = []
    total_count = 0

    print("🔄 Starting ICLR 2025 papers merge process...")
    print("=" * 60)

    for paper_type, config in PAPER_TYPES.items():
        filepath = config['file']
        type_order = config['type_order']

        print(f"📄 Processing {paper_type} papers from {filepath}...")

        # Load papers from file
        papers = load_json_file(filepath)

        if papers:
            # Add type and type_order to each paper
            for paper in papers:
                paper['type'] = paper_type
                paper['type_order'] = type_order

            # Add to merged collection
            all_papers.extend(papers)
            count = len(papers)
            total_count += count

            print(f"   ✅ Added {count} {paper_type} papers")
        else:
            print(f"   ⚠️  No papers found for {paper_type}")

    print("=" * 60)
    print(f"✅ Merge completed! Total papers: {total_count}")

    return all_papers


def save_merged_papers(papers: List[Dict]) -> bool:
    """Save merged papers to output file"""
    try:
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            json.dump(papers, f, indent=2, ensure_ascii=False)

        # Calculate file size
        file_size = os.path.getsize(OUTPUT_FILE)
        print(f"💾 Saved merged papers to {OUTPUT_FILE}")
        print(f"   File size: {file_size / 1024:.2f} KB")
        print(f"   Total papers: {len(papers)}")

        # Show type distribution
        type_counts = {}
        for paper in papers:
            paper_type = paper.get('type', 'unknown')
            type_counts[paper_type] = type_counts.get(paper_type, 0) + 1

        print("\n📊 Type distribution:")
        for paper_type, count in sorted(type_counts.items()):
            print(f"   {paper_type}: {count} papers")

        return True

    except Exception as e:
        print(f"❌ Error saving merged papers: {e}")
        return False


def validate_merged_data(papers: List[Dict]) -> bool:
    """Validate the merged data"""
    if not papers:
        print("❌ No papers to validate")
        return False

    print("\n🔍 Validating merged data...")

    # Check required fields
    required_fields = ['type', 'type_order']
    missing_fields = 0

    for i, paper in enumerate(papers):
        for field in required_fields:
            if field not in paper:
                print(f"❌ Paper {i} missing field '{field}': {paper.get('title', 'Unknown title')}")
                missing_fields += 1

    if missing_fields > 0:
        print(f"❌ Validation failed: {missing_fields} missing fields found")
        return False

    # Check type values
    valid_types = set(PAPER_TYPES.keys())
    invalid_types = set()

    for paper in papers:
        paper_type = paper.get('type')
        if paper_type not in valid_types:
            invalid_types.add(paper_type)

    if invalid_types:
        print(f"❌ Invalid type values found: {invalid_types}")
        return False

    # Check type_order values
    valid_orders = {config['type_order'] for config in PAPER_TYPES.values()}
    invalid_orders = set()

    for paper in papers:
        order = paper.get('type_order')
        if order not in valid_orders:
            invalid_orders.add(order)

    if invalid_orders:
        print(f"❌ Invalid type_order values found: {invalid_orders}")
        return False

    print("✅ Validation passed!")
    return True


def main():
    """Main function"""
    try:
        # Merge papers
        merged_papers = merge_papers()

        if not merged_papers:
            print("❌ No papers to merge")
            return 1

        # Validate merged data
        if not validate_merged_data(merged_papers):
            return 1

        # Save merged papers
        if not save_merged_papers(merged_papers):
            return 1

        print("\n🎉 All tasks completed successfully!")
        return 0

    except KeyboardInterrupt:
        print("\n\n❌ User interrupted")
        return 1
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    exit(main())