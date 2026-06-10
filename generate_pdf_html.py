import re
import os

# Define Paths
MD_PATH = r"C:\Users\sahad\.gemini\antigravity-ide\brain\78ad460f-a145-4a8e-aa08-e2f07cd6b51a\presentation_prep_guide.md"
HTML_OUTPUT = r"c:\Users\sahad\OneDrive\Desktop\deepfake_project\Presentation_Prep_Guide.html"

def parse_markdown(md_content):
    # Split into lines
    lines = md_content.split('\n')
    html_output = []
    
    in_code_block = False
    in_list = False
    in_ordered_list = False
    code_content = []
    code_lang = ""
    
    for line in lines:
        # Code block handling
        if line.strip().startswith('```'):
            if in_code_block:
                in_code_block = False
                escaped_code = "".join(code_content).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                html_output.append(f'<pre><code class="language-{code_lang}">{escaped_code}</code></pre>')
                code_content = []
            else:
                in_code_block = True
                code_lang = line.strip()[3:].strip()
                if not code_lang:
                    code_lang = "text"
            continue
            
        if in_code_block:
            code_content.append(line + '\n')
            continue
            
        # Headers
        if line.startswith('# '):
            if in_list: html_output.append('</ul>'); in_list = False
            if in_ordered_list: html_output.append('</ol>'); in_ordered_list = False
            title = line[2:].strip()
            # If it is the main title, make it a cover page style element
            if title == "Presentation & Viva Preparation Guide":
                html_output.append(f'<div class="cover-page">')
                html_output.append(f'<h1>{title}</h1>')
                html_output.append(f'<p class="subtitle">Deepfake Detection & Emotion Analysis System</p>')
                html_output.append(f'<p class="meta">Created for Tomorrow\'s Presentation</p>')
                html_output.append(f'</div>')
                html_output.append(f'<div class="page-break"></div>')
            else:
                html_output.append(f'<h1>{title}</h1>')
            continue
        elif line.startswith('## '):
            if in_list: html_output.append('</ul>'); in_list = False
            if in_ordered_list: html_output.append('</ol>'); in_ordered_list = False
            title = line[3:].strip()
            # Add page break before major section headers (except the first one)
            if title in ["2. Line-by-Line Code Explanations", "3. High-Yield Viva (Oral Exam) Questions & Answers", "4. Key Performance Highlights of Your Model", "5. Tips for Tomorrow's Presentation"]:
                html_output.append(f'<div class="page-break"></div>')
            html_output.append(f'<h2>{title}</h2>')
            continue
        elif line.startswith('### '):
            if in_list: html_output.append('</ul>'); in_list = False
            if in_ordered_list: html_output.append('</ol>'); in_ordered_list = False
            html_output.append(f'<h3>{line[4:].strip()}</h3>')
            continue
        elif line.startswith('#### '):
            if in_list: html_output.append('</ul>'); in_list = False
            if in_ordered_list: html_output.append('</ol>'); in_ordered_list = False
            html_output.append(f'<h4>{line[5:].strip()}</h4>')
            continue
            
        # Horizontal rule
        if line.strip() == '---':
            if in_list: html_output.append('</ul>'); in_list = False
            if in_ordered_list: html_output.append('</ol>'); in_ordered_list = False
            html_output.append('<hr/>')
            continue
            
        # Mermaid block handling
        if line.strip().startswith('```mermaid'):
            # Just ignore the start/end lines since we parsed standard code block above
            continue
            
        # Bullet list
        if line.strip().startswith('* ') or line.strip().startswith('- '):
            if in_ordered_list: html_output.append('</ol>'); in_ordered_list = False
            if not in_list:
                html_output.append('<ul>')
                in_list = True
            content = line.strip()[2:].strip()
            # Process inline formatting
            content = process_inline(content)
            html_output.append(f'<li>{content}</li>')
            continue
            
        # Numbered list
        match_ol = re.match(r'^(\d+)\.\s+(.*)', line.strip())
        if match_ol:
            if in_list: html_output.append('</ul>'); in_list = False
            if not in_ordered_list:
                html_output.append('<ol>')
                in_ordered_list = True
            content = match_ol.group(2).strip()
            content = process_inline(content)
            html_output.append(f'<li>{content}</li>')
            continue
            
        # Blank line
        if not line.strip():
            if in_list: html_output.append('</ul>'); in_list = False
            if in_ordered_list: html_output.append('</ol>'); in_ordered_list = False
            continue
            
        # Regular paragraph
        if in_list: html_output.append('</ul>'); in_list = False
        if in_ordered_list: html_output.append('</ol>'); in_ordered_list = False
        
        content = process_inline(line.strip())
        html_output.append(f'<p>{content}</p>')
        
    # Close any open lists
    if in_list: html_output.append('</ul>')
    if in_ordered_list: html_output.append('</ol>')
    
    return "\n".join(html_output)

def process_inline(text):
    # Convert bold **text**
    text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
    # Convert inline code `code`
    text = re.sub(r'`(.*?)`', r'<code>\1</code>', text)
    # Convert latex/math formulas $formula$
    text = re.sub(r'\$(.*?)\$', r'<span class="math">\1</span>', text)
    # Convert markdown links [text](url)
    text = re.sub(r'\[(.*?)\]\((.*?)\)', r'<a href="\2" target="_blank">\1</a>', text)
    return text

def main():
    if not os.path.exists(MD_PATH):
        print(f"Error: Markdown file not found at {MD_PATH}")
        return
        
    with open(MD_PATH, 'r', encoding='utf-8') as f:
        md_content = f.read()
        
    body_html = parse_markdown(md_content)
    
    html_document = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Presentation & Viva Prep Guide</title>
    <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&family=Roboto:wght@300;400;500;700&family=Fira+Code:wght@400;500&display=swap" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/mermaid/dist/mermaid.min.js"></script>
    <script>
        mermaid.initialize({{ startOnLoad: true, theme: 'dark' }});
    </script>
    <style>
        :root {{
            --bg-color: #0b0b0f;
            --card-bg: rgba(22, 22, 33, 0.9);
            --primary-color: #6366f1;
            --secondary-color: #06b6d4;
            --accent-color: #f43f5e;
            --text-color: #f1f5f9;
            --text-secondary: #94a3b8;
            --border-color: rgba(255, 255, 255, 0.08);
            --code-bg: #1e1e2e;
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Roboto', sans-serif;
            background-color: var(--bg-color);
            color: var(--text-color);
            line-height: 1.6;
            padding: 40px 20px;
        }}

        .container {{
            max-width: 900px;
            margin: 0 auto;
            background: var(--card-bg);
            border: 1px solid var(--border-color);
            border-radius: 16px;
            padding: 50px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.5);
            backdrop-filter: blur(12px);
        }}

        .cover-page {{
            text-align: center;
            padding: 100px 20px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            min-height: 500px;
        }}

        .cover-page h1 {{
            font-family: 'Orbitron', sans-serif;
            font-size: 3rem;
            color: #fff;
            margin-bottom: 20px;
            letter-spacing: 2px;
            background: linear-gradient(135deg, #fff 30%, var(--secondary-color));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-shadow: 0 0 15px rgba(6, 182, 212, 0.2);
        }}

        .cover-page .subtitle {{
            font-size: 1.5rem;
            color: var(--secondary-color);
            margin-bottom: 40px;
            font-weight: 300;
        }}

        .cover-page .meta {{
            font-size: 1rem;
            color: var(--text-secondary);
            text-transform: uppercase;
            letter-spacing: 3px;
        }}

        h1, h2, h3, h4 {{
            font-family: 'Orbitron', sans-serif;
            color: #fff;
            margin-top: 40px;
            margin-bottom: 20px;
            letter-spacing: 1px;
        }}

        h1 {{
            font-size: 2.2rem;
            border-bottom: 2px solid var(--border-color);
            padding-bottom: 10px;
            color: var(--secondary-color);
        }}

        h2 {{
            font-size: 1.75rem;
            border-bottom: 1px solid var(--border-color);
            padding-bottom: 8px;
            margin-top: 50px;
            color: #e2e8f0;
        }}

        h3 {{
            font-size: 1.3rem;
            color: var(--primary-color);
        }}

        h4 {{
            font-size: 1.1rem;
            color: #38bdf8;
        }}

        p {{
            margin-bottom: 18px;
            color: #e2e8f0;
            font-size: 1.05rem;
            font-weight: 300;
        }}

        a {{
            color: var(--secondary-color);
            text-decoration: none;
            border-bottom: 1px dashed var(--secondary-color);
            transition: all 0.2s;
        }}

        a:hover {{
            color: #22d3ee;
            border-bottom-style: solid;
        }}

        ul, ol {{
            margin-bottom: 20px;
            padding-left: 25px;
            color: #e2e8f0;
        }}

        li {{
            margin-bottom: 10px;
            font-size: 1.05rem;
            font-weight: 300;
        }}

        /* Strong styles */
        strong {{
            color: #fff;
            font-weight: 500;
        }}

        /* Inline code */
        code {{
            font-family: 'Fira Code', 'Courier New', monospace;
            background-color: rgba(255,255,255,0.08);
            color: #f43f5e;
            padding: 2px 6px;
            border-radius: 4px;
            font-size: 0.9em;
        }}

        /* Blocks of code */
        pre {{
            background-color: var(--code-bg);
            border: 1px solid rgba(255,255,255,0.05);
            border-radius: 8px;
            padding: 20px;
            overflow-x: auto;
            margin-bottom: 25px;
        }}

        pre code {{
            background-color: transparent;
            color: #e2e8f0;
            padding: 0;
            border-radius: 0;
            font-size: 0.9rem;
            line-height: 1.5;
            display: block;
        }}

        /* Latex style formula display */
        .math {{
            font-family: 'Courier New', Courier, monospace;
            background: rgba(6, 182, 212, 0.1);
            color: var(--secondary-color);
            padding: 1px 4px;
            border-radius: 3px;
        }}

        /* Page break class for printing */
        .page-break {{
            page-break-after: always;
            height: 0;
            margin: 0;
            border: 0;
        }}

        .print-btn-container {{
            text-align: center;
            margin-bottom: 30px;
        }}

        .print-btn {{
            background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
            color: white;
            border: none;
            padding: 12px 35px;
            font-family: 'Orbitron', sans-serif;
            font-size: 1rem;
            font-weight: bold;
            border-radius: 30px;
            cursor: pointer;
            box-shadow: 0 4px 15px rgba(99, 102, 241, 0.4);
            transition: all 0.3s ease;
        }}

        .print-btn:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(99, 102, 241, 0.6);
        }}

        hr {{
            border: 0;
            height: 1px;
            background: linear-gradient(to right, transparent, var(--border-color), transparent);
            margin: 40px 0;
        }}

        /* Print Media Styles */
        @media print {{
            body {{
                background-color: #ffffff !important;
                color: #000000 !important;
                padding: 0 !important;
                font-size: 11pt !important;
            }}

            .container {{
                max-width: 100% !important;
                width: 100% !important;
                border: none !important;
                box-shadow: none !important;
                background: transparent !important;
                padding: 0 !important;
                margin: 0 !important;
            }}

            .print-btn-container, .no-print {{
                display: none !important;
            }}

            .cover-page {{
                height: 100vh !important;
                display: flex !important;
                flex-direction: column !important;
                justify-content: center !important;
                align-items: center !important;
                page-break-after: always !important;
            }}

            .cover-page h1 {{
                color: #000000 !important;
                -webkit-text-fill-color: #000000 !important;
                font-size: 32pt !important;
                text-shadow: none !important;
            }}

            .cover-page .subtitle {{
                color: #555555 !important;
                font-size: 18pt !important;
            }}

            h1, h2, h3, h4 {{
                color: #000000 !important;
                page-break-inside: avoid;
                page-break-after: avoid;
            }}

            h1 {{
                border-bottom: 2px solid #333333 !important;
                font-size: 20pt !important;
                margin-top: 30pt !important;
            }}

            h2 {{
                border-bottom: 1px solid #666666 !important;
                font-size: 16pt !important;
                margin-top: 25pt !important;
            }}

            h3 {{
                font-size: 13pt !important;
            }}

            p, li {{
                color: #000000 !important;
                font-size: 11pt !important;
            }}

            pre {{
                background-color: #f4f4f5 !important;
                border: 1px solid #e4e4e7 !important;
                page-break-inside: avoid !important;
            }}

            pre code {{
                color: #000000 !important;
            }}

            code {{
                background-color: #f4f4f5 !important;
                color: #d0173e !important;
                border: 1px solid #e4e4e7 !important;
            }}

            .math {{
                background: #f0fdfa !important;
                color: #0d9488 !important;
                border: 1px solid #ccfbf1 !important;
            }}

            a {{
                color: #0000ff !important;
                text-decoration: underline !important;
            }}

            .page-break {{
                page-break-after: always !important;
                display: block !important;
            }}

            .mermaid {{
                page-break-inside: avoid !important;
            }}
        }}
    </style>
</head>
<body>

    <div class="print-btn-container no-print">
        <button class="print-btn" onclick="window.print()">Export / Save as PDF</button>
        <p style="margin-top: 10px; font-size: 0.9rem; color: var(--text-secondary);">
            Tip: Press the button above to print. In the printer dialogue, select <strong>"Save as PDF"</strong> as the destination.
        </p>
    </div>

    <div class="container">
        {body_html}
    </div>

    <div class="print-btn-container no-print" style="margin-top: 40px;">
        <button class="print-btn" onclick="window.print()">Export / Save as PDF</button>
    </div>

</body>
</html>"""

    with open(HTML_OUTPUT, 'w', encoding='utf-8') as f:
        f.write(html_document)
        
    print(f"Success! Beautiful print-ready HTML page created at:\n{HTML_OUTPUT}")

if __name__ == "__main__":
    main()
