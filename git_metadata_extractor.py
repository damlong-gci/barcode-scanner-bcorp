#!/usr/bin/env python3
"""
Git Metadata Extractor
Extract metadata from git history for code analysis
"""

import subprocess
import json
from datetime import datetime
from typing import Dict, List

class GitMetadataExtractor:
    """Extract metadata from git repository"""
    
    def __init__(self, repo_path: str = "."):
        self.repo_path = repo_path
    
    def get_file_history(self, file_path: str) -> List[Dict]:
        """Get commit history for a specific file"""
        cmd = [
            'git', 'log', '--follow', '--pretty=format:%H|%an|%ae|%ad|%s', 
            '--date=iso', '--', file_path
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, cwd=self.repo_path)
            commits = []
            
            for line in result.stdout.strip().split('\n'):
                if line:
                    parts = line.split('|')
                    if len(parts) >= 5:
                        commits.append({
                            'hash': parts[0],
                            'author': parts[1],
                            'email': parts[2],
                            'date': parts[3],
                            'message': '|'.join(parts[4:]),
                        })
            return commits
        except Exception as e:
            return [{'error': str(e)}]
    
    def get_file_stats(self, file_path: str) -> Dict:
        """Get file statistics from git"""
        try:
            # Get file size and line count
            lines_cmd = ['git', 'ls-files', '-z', file_path]
            lines_result = subprocess.run(['wc', '-l'], input=subprocess.run(lines_cmd, capture_output=True, text=True, cwd=self.repo_path).stdout, capture_output=True, text=True)
            
            # Get last modification
            last_mod_cmd = ['git', 'log', '-1', '--pretty=format:%ad', '--date=iso', '--', file_path]
            last_mod = subprocess.run(last_mod_cmd, capture_output=True, text=True, cwd=self.repo_path).stdout.strip()
            
            # Get contributors
            contributors_cmd = ['git', 'shortlog', '-sn', '--', file_path]
            contributors_result = subprocess.run(contributors_cmd, capture_output=True, text=True, cwd=self.repo_path)
            contributors = []
            for line in contributors_result.stdout.strip().split('\n'):
                if line.strip():
                    parts = line.strip().split('\t')
                    if len(parts) == 2:
                        contributors.append({
                            'commits': int(parts[0]),
                            'name': parts[1]
                        })
            
            return {
                'last_modified': last_mod,
                'contributors': contributors,
                'total_commits': len(self.get_file_history(file_path)),
            }
        except Exception as e:
            return {'error': str(e)}

if __name__ == "__main__":
    extractor = GitMetadataExtractor()
    
    # Analyze key files
    files_to_analyze = [
        'realtime_scanner.py',
        'barcode_scanner.py',
        'store_database.json',
    ]
    
    metadata = {}
    for file in files_to_analyze:
        print(f"📊 Analyzing {file}...")
        metadata[file] = {
            'history': extractor.get_file_history(file)[:5],  # Last 5 commits
            'stats': extractor.get_file_stats(file),
        }
    
    # Save to file
    with open('git_metadata.json', 'w') as f:
        json.dump(metadata, f, indent=2)
    
    print("✅ Git metadata analysis complete!")