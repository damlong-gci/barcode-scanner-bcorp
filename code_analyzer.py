#!/usr/bin/env python3
"""
Code Metadata Analyzer using AST
Analyzes Python code to extract detailed metadata
"""

import ast
import inspect
import json
from pathlib import Path
from typing import Dict, List, Any

class CodeMetadataAnalyzer:
    """Analyze Python code and extract comprehensive metadata"""
    
    def __init__(self):
        self.metadata = {}
    
    def analyze_file(self, file_path: str) -> Dict[str, Any]:
        """Analyze a Python file and extract metadata"""
        with open(file_path, 'r') as f:
            source_code = f.read()
        
        tree = ast.parse(source_code)
        file_metadata = {
            'file_path': file_path,
            'functions': [],
            'classes': [],
            'imports': [],
            'constants': [],
            'complexity_score': 0,
        }
        
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                file_metadata['functions'].append({
                    'name': node.name,
                    'line_number': node.lineno,
                    'args': [arg.arg for arg in node.args.args],
                    'decorators': [ast.get_source_segment(source_code, d) for d in node.decorator_list],
                    'docstring': ast.get_docstring(node),
                    'returns': bool(any(isinstance(n, ast.Return) for n in ast.walk(node))),
                })
            
            elif isinstance(node, ast.ClassDef):
                file_metadata['classes'].append({
                    'name': node.name,
                    'line_number': node.lineno,
                    'methods': [n.name for n in node.body if isinstance(n, ast.FunctionDef)],
                    'docstring': ast.get_docstring(node),
                })
            
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    file_metadata['imports'].append({
                        'type': 'import',
                        'name': alias.name,
                        'alias': alias.asname,
                        'line': node.lineno,
                    })
            
            elif isinstance(node, ast.ImportFrom):
                file_metadata['imports'].append({
                    'type': 'from_import',
                    'module': node.module,
                    'names': [alias.name for alias in node.names],
                    'line': node.lineno,
                })
        
        return file_metadata
    
    def analyze_project(self, project_dir: str) -> Dict[str, Any]:
        """Analyze entire project directory"""
        project_path = Path(project_dir)
        project_metadata = {
            'project_path': project_dir,
            'total_files': 0,
            'total_functions': 0,
            'total_classes': 0,
            'files': {},
        }
        
        for py_file in project_path.glob('*.py'):
            file_meta = self.analyze_file(str(py_file))
            project_metadata['files'][py_file.name] = file_meta
            project_metadata['total_files'] += 1
            project_metadata['total_functions'] += len(file_meta['functions'])
            project_metadata['total_classes'] += len(file_meta['classes'])
        
        return project_metadata

if __name__ == "__main__":
    analyzer = CodeMetadataAnalyzer()
    
    # Analyze your barcode scanner project
    project_metadata = analyzer.analyze_project('/Users/damianlong/Downloads/GCI_stuff-1')
    
    # Save metadata to file
    with open('code_metadata.json', 'w') as f:
        json.dump(project_metadata, f, indent=2)
    
    print("📊 Code Metadata Analysis Complete!")
    print(f"   📁 Total Files: {project_metadata['total_files']}")
    print(f"   🔧 Total Functions: {project_metadata['total_functions']}")
    print(f"   🏗️ Total Classes: {project_metadata['total_classes']}")