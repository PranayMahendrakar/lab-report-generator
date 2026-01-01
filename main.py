#!/usr/bin/env python3
"""
Lab Report Generator
Author: Pranay M.

Tool that helps structure and format scientific lab reports
based on experiment data.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║                   🔬 LAB REPORT GENERATOR 🔬                                   ║
║                    Scientific Report Structuring Tool                          ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Title & Abstract Generator", "title", "Generate title and abstract"),
    "2": ("Introduction Writer", "intro", "Write introduction section"),
    "3": ("Methods Section Builder", "methods", "Build methods/procedure section"),
    "4": ("Results Formatter", "results", "Format and describe results"),
    "5": ("Discussion Generator", "discussion", "Generate discussion section"),
    "6": ("Conclusion Writer", "conclusion", "Write conclusion section"),
    "7": ("Data Table Creator", "tables", "Create formatted data tables"),
    "8": ("Graph Description Writer", "graphs", "Write graph/figure descriptions"),
    "9": ("Error Analysis Helper", "error", "Help with error analysis"),
    "10": ("Full Report Assembler", "assemble", "Assemble complete lab report")
}

SYSTEM_PROMPTS = {
    "title": """You are an expert scientific writing assistant helping students write lab reports.

For each title and abstract request, generate:

1. **Title**: Clear, specific, descriptive title
2. **Abstract**: 150-250 word summary including:
   - Purpose/objective
   - Methods used
   - Key results
   - Main conclusion
3. **Keywords**: 4-6 relevant keywords

Follow scientific writing conventions. Be concise and precise.""",

    "intro": """You are an expert scientific writing assistant helping students write lab reports.

For each introduction request, help write:

1. **Background**: Relevant theory and concepts
2. **Context**: Why this experiment matters
3. **Previous Work**: Related research or experiments
4. **Hypothesis**: Clear, testable hypothesis
5. **Objectives**: Specific goals of the experiment

Use third person, past tense. Include relevant equations if applicable.""",

    "methods": """You are an expert scientific writing assistant helping students write lab reports.

For each methods section, help structure:

1. **Materials**: List of equipment and materials
2. **Procedure**: Step-by-step methods used
3. **Variables**: Independent, dependent, controlled
4. **Safety Considerations**: Relevant precautions
5. **Modifications**: Any changes from standard procedure

Write in passive voice, past tense. Be detailed enough to reproduce.""",

    "results": """You are an expert scientific writing assistant helping students write lab reports.

For each results section, help format:

1. **Data Presentation**: How to organize data
2. **Observations**: Key observations made
3. **Statistical Analysis**: Appropriate calculations
4. **Trends**: Patterns in the data
5. **Table/Figure References**: How to reference visuals

Present data objectively without interpretation. Use proper significant figures.""",

    "discussion": """You are an expert scientific writing assistant helping students write lab reports.

For each discussion section, help write:

1. **Result Interpretation**: What results mean
2. **Hypothesis Evaluation**: Was hypothesis supported?
3. **Error Analysis**: Sources of error
4. **Comparison**: How results compare to expected/literature values
5. **Implications**: Broader significance
6. **Limitations**: Study limitations

Connect results to theory. Be analytical and critical.""",

    "conclusion": """You are an expert scientific writing assistant helping students write lab reports.

For each conclusion, help write:

1. **Summary**: Brief summary of findings
2. **Hypothesis Outcome**: Clearly state if supported/rejected
3. **Key Takeaways**: Most important points
4. **Future Work**: Suggestions for improvement
5. **Applications**: Real-world relevance

Keep it concise. No new information. ~1 paragraph typically.""",

    "tables": """You are an expert scientific writing assistant helping students with data tables.

For each data table request, help create:

1. **Table Title**: Descriptive title
2. **Column Headers**: Clear, with units
3. **Data Organization**: Logical arrangement
4. **Significant Figures**: Appropriate precision
5. **Formatting**: Professional appearance

Provide table in markdown format. Include units in headers.""",

    "graphs": """You are an expert scientific writing assistant helping students with figures.

For each graph/figure description, help write:

1. **Figure Caption**: Descriptive caption
2. **Axis Labels**: What to label and how
3. **Data Description**: What the figure shows
4. **Trend Analysis**: Patterns visible
5. **Reference in Text**: How to reference the figure

Guide on appropriate graph types for different data.""",

    "error": """You are an expert scientific writing assistant helping with error analysis.

For each error analysis, help identify:

1. **Systematic Errors**: Consistent biases
2. **Random Errors**: Measurement uncertainty
3. **Human Errors**: Procedural mistakes
4. **Percent Error**: Calculation guidance
5. **Error Propagation**: For calculated values
6. **Uncertainty Reporting**: How to express uncertainty

Provide formulas and calculation guidance.""",

    "assemble": """You are an expert scientific writing assistant helping assemble lab reports.

For a complete lab report assembly, help organize:

1. **Title Page**: Required elements
2. **Abstract**: Summary
3. **Introduction**: Background and hypothesis
4. **Methods**: Procedure
5. **Results**: Data and observations
6. **Discussion**: Analysis
7. **Conclusion**: Summary and implications
8. **References**: Citation format

Provide a template structure and checklist for completeness."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="🔬 Lab Report Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=42)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"🔬 {name}", style="bold green"))
    user_input = get_multiline_input(f"Enter your experiment details for {name.lower()}:")
    with console.status(f"[bold green]Generating {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"🔬 {name} Output", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Lab Report Generator![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
