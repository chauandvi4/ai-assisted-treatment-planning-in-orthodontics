import re
import os
import sys
from zipfile import ZipFile
from lxml import etree
from datetime import datetime

def clean_text(text):
    """Clean and format text content"""
    if not text:
        return ""
    
    # Remove formatting markers
    text = re.sub(r'\*+|\[|\]|{\.underline}', '', text)
    # Clean up extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def format_cell_content_for_markdown(content):
    """Format cell content for markdown display"""
    if not content:
        return ""
    
    content = clean_text(content)
    
    # Convert bullet points to markdown format
    content = re.sub(r'^-\s+', '- ', content, flags=re.MULTILINE)
    
    # Handle italic text (content between asterisks)
    content = re.sub(r'\*([^*]+)\*', r'*\1*', content)
    
    # Handle bold text markers
    content = re.sub(r'\*\*([^*]+)\*\*', r'**\1**', content)
    
    # Break long lines for better readability
    if len(content) > 100:
        # Add line breaks after sentences or major punctuation
        content = re.sub(r'([.!?:;])\s+([A-Z])', r'\1\n\n\2', content)
    
    return content

def extract_anamnesis_to_markdown(docx_path, output_path=None):
    """
    Extract anamnesis data from a DOCX file and output as a formatted Markdown file.
    
    Args:
        docx_path (str): Path to the DOCX file
        output_path (str, optional): Path to save the output markdown file
    
    Returns:
        str: The extracted anamnesis text in markdown format
    """
    print(f"Processing file: {docx_path}")
    
    # If output path not specified, create one based on input filename
    if output_path is None:
        base_name = os.path.splitext(docx_path)[0]
        output_path = f"{base_name}_anamnesis_extracted.md"
    
    try:
        # DOCX files are ZIP archives containing XML files
        docx_zip = ZipFile(docx_path)
        xml_content = docx_zip.read('word/document.xml')
        docx_zip.close()
        
        # Parse the XML
        namespace = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        root = etree.fromstring(xml_content)
        
        # Find all tables
        tables = root.xpath('//w:tbl', namespaces=namespace)
        
        # Start building markdown content
        markdown_content = []
        
        # Add header
        markdown_content.append("# Anamnesis Report")
        markdown_content.append(f"\n*Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*")
        markdown_content.append("\n---\n")
        
        # Extract text from tables
        table_count = 0
        
        for table in tables:
            table_count += 1
            rows = table.xpath('.//w:tr', namespaces=namespace)
            
            # Check if we've reached the problem list
            table_text = ""
            for row in rows:
                cells = row.xpath('.//w:tc', namespaces=namespace)
                for cell in cells:
                    paragraphs = cell.xpath('.//w:p', namespaces=namespace)
                    for p in paragraphs:
                        runs = p.xpath('.//w:t', namespaces=namespace)
                        for run in runs:
                            if run.text:
                                table_text += run.text.lower()
            
            # Stop processing if we find "problemliste"
            if "problemliste" in table_text:
                break
            
            # Process each row in the table
            for row_idx, row in enumerate(rows):
                row_data = []
                cells = row.xpath('.//w:tc', namespaces=namespace)
                
                for cell in cells:
                    # Extract text from cell
                    cell_text = ""
                    paragraphs = cell.xpath('.//w:p', namespaces=namespace)
                    
                    for p in paragraphs:
                        runs = p.xpath('.//w:t', namespaces=namespace)
                        for run in runs:
                            if run.text:
                                cell_text += run.text
                    
                    # Format cell content for markdown
                    formatted_content = format_cell_content_for_markdown(cell_text)
                    row_data.append(formatted_content)
                
                # Process the row data
                if len(row_data) >= 2 and any(cell.strip() for cell in row_data):
                    category = row_data[0]
                    content = row_data[1] if len(row_data) > 1 else ""
                    
                    if category.strip() and content.strip():
                        # Add section header
                        markdown_content.append(f"## {category}")
                        markdown_content.append("")
                        
                        # Add content
                        if '\n' in content:
                            # Multi-line content
                            lines = content.split('\n')
                            for line in lines:
                                if line.strip():
                                    if line.strip().startswith('-'):
                                        markdown_content.append(line)
                                    else:
                                        markdown_content.append(line)
                            markdown_content.append("")
                        else:
                            # Single line content
                            markdown_content.append(content)
                            markdown_content.append("")
        
        # Join all markdown content
        final_markdown = '\n'.join(markdown_content)
        
        # Write to file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(final_markdown)
        
        print(f"Anamnesis data extracted and saved to: {output_path}")
        return final_markdown
        
    except Exception as e:
        print(f"Error processing file: {e}")
        return None

def extract_anamnesis_to_markdown_simple(docx_path, output_path=None):
    """
    Simplified version that works with the document content directly.
    """
    print(f"Processing file: {docx_path}")
    
    if output_path is None:
        base_name = os.path.splitext(docx_path)[0]
        output_path = f"{base_name}_anamnesis_extracted.md"
    
    try:
        # Read the document using python-docx
        import docx
        
        doc = docx.Document(docx_path)
        
        # Start building markdown content
        markdown_content = []
        
        # Add header
        markdown_content.append("# Anamnesis Report")
        markdown_content.append(f"\n*Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*")
        markdown_content.append("\n---\n")
        
        # Process tables
        for table in doc.tables:
            for row in table.rows:
                row_data = []
                for cell in row.cells:
                    cell_text = format_cell_content_for_markdown(cell.text)
                    row_data.append(cell_text)
                
                # Check if we've reached the problem list
                full_row_text = ' '.join(row_data).lower()
                if 'problemliste' in full_row_text:
                    break
                
                # Process the row if it has meaningful content
                if len(row_data) >= 2 and any(cell.strip() for cell in row_data):
                    category = row_data[0].strip()
                    content = row_data[1].strip() if len(row_data) > 1 else ""
                    
                    if category and content:
                        # Add section header
                        markdown_content.append(f"## {category}")
                        markdown_content.append("")
                        
                        # Add content with proper formatting
                        if any(marker in content for marker in ['-', '•', '*']):
                            # List content
                            lines = content.split('\n')
                            for line in lines:
                                line = line.strip()
                                if line:
                                    if line.startswith(('-', '•', '*')):
                                        markdown_content.append(f"- {line[1:].strip()}")
                                    else:
                                        markdown_content.append(f"- {line}")
                        else:
                            # Regular content
                            markdown_content.append(content)
                        
                        markdown_content.append("")
        
        # Join all markdown content
        final_markdown = '\n'.join(markdown_content)
        
        # Write to file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(final_markdown)
        
        print(f"Anamnesis data extracted and saved to: {output_path}")
        return final_markdown
        
    except Exception as e:
        print(f"Error processing file: {e}")
        return None

def main():
    """
    Main function to process the document
    """
    if len(sys.argv) < 2:
        print("Usage: python scripts/extract_anamnesis_markdown.py <docx_file_path> [output_file_path]")
        print("Example: python scripts/extract_anamnesis_markdown.py Fallvorstellung_XX.docx")
        sys.exit(1)
    
    docx_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    # Try the advanced method first, fall back to simple if needed
    try:
        extracted_text = extract_anamnesis_to_markdown(docx_path, output_path)
    except ImportError:
        print("lxml not available, trying simple method with python-docx...")
        extracted_text = extract_anamnesis_to_markdown_simple(docx_path, output_path)
    
    if extracted_text:
        print("\n✅ Extraction completed successfully!")
        print(f"📄 Markdown file created: {output_path or docx_path.replace('.docx', '_anamnesis_extracted.md')}")
    else:
        print("❌ Extraction failed")

if __name__ == "__main__":
    main()
