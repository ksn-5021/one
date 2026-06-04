import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_python_roadmap():
    doc = docx.Document()
    
    # Page setup
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # Color Palette Definitions
    COLOR_PRIMARY = RGBColor(0x1F, 0x4E, 0x79)   # Steel Blue
    COLOR_SECONDARY = RGBColor(0x59, 0x59, 0x59) # Slate Grey
    COLOR_TEXT = RGBColor(0x26, 0x26, 0x26)      # Charcoal

    # Base Typography Settings
    style_normal = doc.styles['Normal']
    font_normal = style_normal.font
    font_normal.name = 'Arial'
    font_normal.size = Pt(11)
    font_normal.color.rgb = COLOR_TEXT

    # Helper function for adding headings
    def add_custom_heading(text, level, color, size_pt, space_before=12, space_after=6):
        heading = doc.add_heading(text, level=level)
        heading.paragraph_format.space_before = Pt(space_before)
        heading.paragraph_format.space_after = Pt(space_after)
        heading.paragraph_format.keep_with_next = True
        run = heading.runs[0]
        run.font.name = 'Arial'
        run.font.size = Pt(size_pt)
        run.font.bold = True
        run.font.color.rgb = color
        return heading

    # Document Header Title
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(24)
    run_title = title.add_run("PYTHON REFRESHER STUDY PLAN")
    run_title.font.name = 'Arial'
    run_title.font.size = Pt(24)
    run_title.font.bold = True
    run_title.font.color.rgb = COLOR_PRIMARY

    # Subtitle
    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.paragraph_format.space_after = Pt(36)
    run_sub = subtitle.add_run("A 4-Week Track Optimized for Automation & Data Visualization in VS Code")
    run_sub.font.name = 'Arial'
    run_sub.font.size = Pt(14)
    run_sub.font.italic = True
    run_sub.font.color.rgb = COLOR_SECONDARY

    # Detailed Schedule Data Array
    schedule_data = [
        {
            "week": "Week 1: Python Fundamentals & VS Code Setup",
            "days": [
                ("Day 1", "Install the Python Extension Pack and Jupyter extension in VS Code."),
                ("Day 2", "Variables, primitive data types, and using f-strings for dynamic file paths."),
                ("Day 3", "Conditional statements (if/else) to build logic gates for automation scripts."),
                ("Day 4", "for and while loops to iterate through file directories and data lists."),
                ("Day 5", "Functions, local/global scope, and writing reusable script blocks."),
                ("Day 6", "Set up an isolated virtual environment (venv) directly inside your VS Code terminal."),
                ("Day 7", "Project Day: Write a functional script to automatically sort a messy downloads folder.")
            ]
        },
        {
            "week": "Week 2: File Automation & OS Scripting",
            "days": [
                ("Day 8", "Use the built-in 'os' and 'pathlib' modules to map and manage folders."),
                ("Day 9", "Read, edit, filter, and write plain text and CSV files automatically."),
                ("Day 10", "Master try/except blocks to prevent your automation scripts from crashing unexpectedly."),
                ("Day 11", "Use the 'shutil' module to programmatically copy, move, and archive files."),
                ("Day 12", "Use the 'subprocess' module to trigger system terminal commands directly from Python."),
                ("Day 13", "Use 'time' and 'schedule' libraries to delay tasks or loop routines indefinitely."),
                ("Day 14", "Project Day: Build a background script that archives server logs and emails a status report.")
            ]
        },
        {
            "week": "Week 3: Web Scraping & API Automation",
            "days": [
                ("Day 15", "Install the requests library to query and fetch raw data from public web APIs."),
                ("Day 16", "Parse API-returned data streams using the built-in json module to extract nested values."),
                ("Day 17", "Learn BeautifulSoup to target and extract specific HTML data from static web pages."),
                ("Day 18", "Handle query pagination links to automatically scrape multi-page websites."),
                ("Day 19", "Learn the basics of Selenium or Playwright for automating manual browser actions."),
                ("Day 20", "Use openpyxl to automate writing and cellular formatting within Microsoft Excel spreadsheets."),
                ("Day 21", "Project Day: Scrape real-time stock or weather metrics and compile them into a styled Excel file.")
            ]
        },
        {
            "week": "Week 4: Data Manipulation & Visualization",
            "days": [
                ("Day 22", "Introduction to pandas DataFrames using interactive VS Code Jupyter Notebooks (.ipynb)."),
                ("Day 23", "Clean messy raw datasets: filter rows, drop missing values, and align datatypes."),
                ("Day 24", "Group, pivot, and aggregate unstructured data tables with pandas to compute statistics."),
                ("Day 25", "Generate clean line charts, histograms, and bar charts using matplotlib."),
                ("Day 26", "Create highly stylized, customizable visualizations using seaborn and plotly graph engines."),
                ("Day 27", "Combine processing pipelines and charting frameworks to export automated PDF metric reports."),
                ("Day 28", "Project Day: Fetch live data via an API endpoint, clean it with pandas, and plot historical trends.")
            ]
        }
    ]

    # Populating Document Body Layout
    for period in schedule_data:
        add_custom_heading(period["week"], level=1, color=COLOR_PRIMARY, size_pt=16, space_before=18, space_after=12)
        
        for day, instruction in period["days"]:
            add_custom_heading(day, level=2, color=COLOR_SECONDARY, size_pt=12, space_before=8, space_after=4)
            
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.left_indent = Inches(0.25)
            p.add_run(instruction)
            
            # Workspace note pad section for physical/digital writing
            note_p = doc.add_paragraph()
            note_p.paragraph_format.space_after = Pt(12)
            note_p.paragraph_format.left_indent = Inches(0.25)
            run_note = note_p.add_run("Notes / Code Snippets:\n__________________________________________________________________")
            run_note.font.italic = True
            run_note.font.color.rgb = RGBColor(0x99, 0x99, 0x99)
            
        doc.add_page_break()

    doc.save("Python_Automation_Visualization_Plan.docx")
    print("Success: Document generated safely as 'Python_Automation_Visualization_Plan.docx'")

if __name__ == "__main__":
    create_python_roadmap()