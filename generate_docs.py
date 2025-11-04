"""
Documentation Generator for Orchestration Patterns
Generates detailed .md files with line-by-line explanations for each pattern.
"""
import os
import ast
from pathlib import Path


def analyze_python_file(filepath):
    """Analyze a Python file and extract its structure."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    try:
        tree = ast.parse(content)
    except:
        return None
    
    analysis = {
        'imports': [],
        'classes': [],
        'functions': [],
        'docstring': ast.get_docstring(tree),
        'lines': content.split('\n')
    }
    
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                analysis['imports'].append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ''
            for alias in node.names:
                analysis['imports'].append(f"{module}.{alias.name}")
        elif isinstance(node, ast.ClassDef):
            analysis['classes'].append({
                'name': node.name,
                'lineno': node.lineno,
                'docstring': ast.get_docstring(node)
            })
        elif isinstance(node, ast.FunctionDef):
            analysis['functions'].append({
                'name': node.name,
                'lineno': node.lineno,
                'docstring': ast.get_docstring(node),
                'args': [arg.arg for arg in node.args.args]
            })
    
    return analysis


def generate_markdown_doc(pattern_file, output_dir):
    """Generate detailed markdown documentation for a pattern file."""
    
    # Read the file
    with open(pattern_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Analyze the file
    analysis = analyze_python_file(pattern_file)
    if not analysis:
        print(f"❌ Could not parse {pattern_file}")
        return
    
    # Get pattern info from path
    parts = Path(pattern_file).parts
    category = parts[-2]
    filename = parts[-1]
    pattern_name = filename.replace('.py', '').replace('_', ' ').title()
    
    # Create markdown content
    md_content = f"""# {pattern_name} Pattern - Detailed Documentation

## Overview

**File**: `{category}/{filename}`  
**Pattern Category**: {category.replace('_', ' ').title()}  
**Implementation**: LangGraph/CrewAI

## Pattern Description

{analysis['docstring'] or 'Orchestration pattern implementation using LangGraph.'}

---

## Code Structure

### Imports

"""
    
    # Document imports
    if analysis['imports']:
        md_content += "```python\n"
        for i, line in enumerate(lines):
            line = line.rstrip()
            if line.startswith('import ') or line.startswith('from '):
                md_content += f"{line}\n"
            if i > 20 and not line.startswith('import') and not line.startswith('from'):
                break
        md_content += "```\n\n"
        
        md_content += "**Purpose of imports**:\n"
        if any('TypedDict' in imp for imp in analysis['imports']):
            md_content += "- `TypedDict`: For type-safe state definitions\n"
        if any('StateGraph' in imp for imp in analysis['imports']):
            md_content += "- `StateGraph`: LangGraph's graph-based workflow orchestration\n"
        if any('ChatOpenAI' in imp for imp in analysis['imports']):
            md_content += "- `ChatOpenAI`: OpenAI LLM integration\n"
        if any('HumanMessage' in imp for imp in analysis['imports']):
            md_content += "- `HumanMessage`: LangChain message formatting\n"
        if any('crewai' in imp for imp in analysis['imports']):
            md_content += "- `crewai`: Multi-agent collaboration framework\n"
        md_content += "\n"
    
    # Document classes (State definitions)
    md_content += "### State Definition\n\n"
    for cls in analysis['classes']:
        md_content += f"```python\n"
        start_line = cls['lineno'] - 1
        in_class = False
        for i in range(start_line, min(start_line + 20, len(lines))):
            line = lines[i].rstrip()
            if line.startswith('class '):
                in_class = True
            if in_class:
                md_content += f"{line}\n"
                if line and not line[0].isspace() and i > start_line:
                    break
        md_content += "```\n\n"
        md_content += f"**{cls['name']}**: {cls['docstring'] or 'State container for the pattern workflow.'}\n\n"
        md_content += "**State Fields**:\n"
        # Extract fields from class definition
        for i in range(cls['lineno'], min(cls['lineno'] + 15, len(lines))):
            line = lines[i].strip()
            if ':' in line and not line.startswith('"""') and not line.startswith('#'):
                field = line.split(':')[0].strip()
                if field and field[0].isalpha():
                    md_content += f"- `{field}`: Stores {field.replace('_', ' ')}\n"
        md_content += "\n"
    
    # Document functions
    md_content += "---\n\n## Functions\n\n"
    for func in analysis['functions']:
        md_content += f"### `{func['name']}()`\n\n"
        md_content += f"**Line**: {func['lineno']}  \n"
        md_content += f"**Arguments**: `{', '.join(func['args'])}`\n\n"
        md_content += f"{func['docstring'] or 'Function implementation.'}\n\n"
        
        # Show function code
        md_content += "```python\n"
        start_line = func['lineno'] - 1
        indent_level = None
        for i in range(start_line, min(start_line + 30, len(lines))):
            line = lines[i].rstrip()
            if i == start_line:
                # First line - get indent level
                indent_level = len(lines[i]) - len(lines[i].lstrip())
            md_content += f"{line}\n"
            # Stop at next function or class
            if i > start_line and line and not line[0].isspace():
                break
            if i > start_line and line.startswith('def ') and len(line) - len(line.lstrip()) <= indent_level:
                break
        md_content += "```\n\n"
    
    md_content += "---\n\n## Line-by-Line Explanation\n\n"
    
    # Line by line explanation
    current_section = "imports"
    line_num = 1
    
    for line in lines:
        line = line.rstrip()
        
        if not line or line.strip().startswith('#'):
            line_num += 1
            continue
        
        # Section headers
        if line.startswith('"""') or line.strip().startswith('"""'):
            if '"""' in line[3:]:
                md_content += f"**Line {line_num}**: Module docstring\n"
                md_content += f"```python\n{line}\n```\n"
                md_content += "Describes the pattern and its purpose.\n\n"
            line_num += 1
            continue
        
        if line.startswith('from ') or line.startswith('import '):
            md_content += f"**Line {line_num}**: Import statement\n"
            md_content += f"```python\n{line}\n```\n"
            if 'TypedDict' in line:
                md_content += "Imports `TypedDict` for creating type-safe state dictionaries.\n\n"
            elif 'StateGraph' in line:
                md_content += "Imports `StateGraph` - the core LangGraph class for building workflows.\n\n"
            elif 'ChatOpenAI' in line:
                md_content += "Imports `ChatOpenAI` for LLM interactions.\n\n"
            elif 'HumanMessage' in line:
                md_content += "Imports `HumanMessage` for formatting prompts to the LLM.\n\n"
            else:
                md_content += "Required import for the pattern implementation.\n\n"
            line_num += 1
            continue
        
        if line.startswith('class '):
            current_section = "class"
            md_content += f"**Line {line_num}**: Class definition\n"
            md_content += f"```python\n{line}\n```\n"
            md_content += "Defines the state structure using TypedDict for type safety.\n\n"
            line_num += 1
            continue
        
        if line.startswith('def '):
            current_section = "function"
            func_name = line.split('(')[0].replace('def ', '').strip()
            md_content += f"**Line {line_num}**: Function `{func_name}` definition\n"
            md_content += f"```python\n{line}\n```\n"
            md_content += f"Defines the `{func_name}` function that processes the workflow state.\n\n"
            line_num += 1
            continue
        
        line_num += 1
    
    # Usage example
    md_content += "---\n\n## Usage Example\n\n"
    md_content += "```python\n"
    in_main = False
    for line in lines:
        if 'if __name__ ==' in line:
            in_main = True
        if in_main:
            md_content += line
    md_content += "```\n\n"
    
    md_content += "---\n\n## Key Concepts\n\n"
    md_content += "1. **State Management**: Uses TypedDict to maintain workflow state\n"
    md_content += "2. **Graph-Based Flow**: LangGraph orchestrates execution flow\n"
    md_content += "3. **Agent Functions**: Each node processes and updates state\n"
    md_content += "4. **LLM Integration**: Uses ChatOpenAI for intelligent processing\n\n"
    
    md_content += "## Pattern Benefits\n\n"
    md_content += "- ✅ Type-safe state management\n"
    md_content += "- ✅ Clear workflow visualization\n"
    md_content += "- ✅ Modular and reusable components\n"
    md_content += "- ✅ Easy to test and debug\n"
    md_content += "- ✅ Scalable architecture\n\n"
    
    md_content += "## Related Patterns\n\n"
    md_content += "- See other patterns in the same category\n"
    md_content += "- Explore combination possibilities\n"
    md_content += "- Check the main documentation for pattern relationships\n"
    
    # Write to file
    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, filename.replace('.py', '.md'))
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(md_content)
    
    print(f"✅ Generated: {output_file}")


def generate_all_docs():
    """Generate documentation for all pattern files."""
    patterns_dir = "patterns"
    docs_dir = "docs"
    
    total_files = 0
    
    for category in sorted(os.listdir(patterns_dir)):
        category_path = os.path.join(patterns_dir, category)
        if not os.path.isdir(category_path):
            continue
        
        # Create category folder in docs
        category_docs_dir = os.path.join(docs_dir, category)
        os.makedirs(category_docs_dir, exist_ok=True)
        
        print(f"\n📁 Processing {category}...")
        
        for filename in sorted(os.listdir(category_path)):
            if filename.endswith('.py'):
                pattern_file = os.path.join(category_path, filename)
                generate_markdown_doc(pattern_file, category_docs_dir)
                total_files += 1
    
    # Generate index
    generate_docs_index(docs_dir)
    
    print(f"\n🎉 Documentation generation complete!")
    print(f"📊 Total files documented: {total_files}")
    print(f"📂 Output directory: {docs_dir}/")


def generate_docs_index(docs_dir):
    """Generate an index file for all documentation."""
    index_content = """# Pattern Documentation Index

This directory contains detailed line-by-line documentation for all 123+ orchestration patterns.

## Documentation Structure

Each pattern has its own `.md` file with:
- Overview and description
- Code structure analysis
- Import explanations
- State definition details
- Function documentation
- Line-by-line code explanation
- Usage examples
- Key concepts and benefits

## Categories

"""
    
    for category in sorted(os.listdir(docs_dir)):
        category_path = os.path.join(docs_dir, category)
        if os.path.isdir(category_path):
            index_content += f"\n### {category.replace('_', ' ').title()}\n\n"
            files = sorted([f for f in os.listdir(category_path) if f.endswith('.md')])
            for filename in files:
                pattern_name = filename.replace('.md', '').replace('_', ' ').title()
                index_content += f"- [{pattern_name}](./{category}/{filename})\n"
    
    index_content += "\n---\n\n"
    index_content += "## How to Use This Documentation\n\n"
    index_content += "1. Browse by category to find patterns\n"
    index_content += "2. Read the overview to understand the pattern\n"
    index_content += "3. Study the line-by-line explanations\n"
    index_content += "4. Try the usage examples\n"
    index_content += "5. Adapt patterns for your use case\n\n"
    index_content += "## Quick Links\n\n"
    index_content += "- [Main README](../README.md)\n"
    index_content += "- [Pattern Catalog](../ORCHESTRATION_PATTERNS.md)\n"
    index_content += "- [Quick Start Guide](../QUICKSTART.md)\n"
    
    with open(os.path.join(docs_dir, 'README.md'), 'w', encoding='utf-8') as f:
        f.write(index_content)
    
    print(f"✅ Generated: {docs_dir}/README.md (index)")


if __name__ == "__main__":
    print("🚀 Starting documentation generation...\n")
    generate_all_docs()
