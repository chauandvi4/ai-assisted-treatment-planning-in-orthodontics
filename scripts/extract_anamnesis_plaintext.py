import re
import io
import os
import sys
from zipfile import ZipFile
from lxml import etree

def extract_anamnesis_from_docx(docx_path, output_path=None):
    """
    Extract anamnesis data from a DOCX file, keeping only table data and 
    removing everything from the problem list to the end.
    
    Args:
        docx_path (str): Path to the DOCX file
        output_path (str, optional): Path to save the output text file
    
    Returns:
        str: The extracted anamnesis text
    """
    print(f"Processing file: {docx_path}")
    
    # If output path not specified, create one based on input filename
    if output_path is None:
        base_name = os.path.splitext(docx_path)[0]
        output_path = f"{base_name}_anamnesis_extracted.txt"
    
    try:
        # DOCX files are ZIP archives containing XML files
        # We'll extract the document.xml which contains the content
        docx_zip = ZipFile(docx_path)
        xml_content = docx_zip.read('word/document.xml')
        docx_zip.close()
        
        # Parse the XML
        namespace = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        root = etree.fromstring(xml_content)
        
        # Find all tables
        tables = root.xpath('//w:tbl', namespaces=namespace)
        
        # Extract text from tables
        table_data = []
        
        for table in tables:
            rows = table.xpath('.//w:tr', namespaces=namespace)
            for row in rows:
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
                    
                    # Clean up cell text
                    cell_text = cell_text.strip()
                    # Remove any asterisks, underlines, or other markers
                    cell_text = re.sub(r'\*+|\[|\]|{\.underline}', '', cell_text)
                    row_data.append(cell_text)
                
                # Add row to table data
                table_data.append(row_data)
        
        # Format table data into plain text
        result = ""
        for row in table_data:
            # Skip empty rows
            if not any(cell.strip() for cell in row):
                continue
            result += " | ".join(row) + "\n"
        
        # Find where the problem list starts and cut everything after it
        problem_list_match = re.search(r'Problemliste', result, re.IGNORECASE)
        if problem_list_match:
            result = result[:problem_list_match.start()].strip()
        
        # Write to file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(result)
        
        print(f"Anamnesis data extracted and saved to: {output_path}")
        return result
        
    except Exception as e:
        print(f"Error processing file: {e}")
        return None

def main():
    """
    Main function to process the document
    """
    if len(sys.argv) < 2:
        print("Usage: python scripts/extract_anamnesis_plaintext.py <docx_file_path> [output_file_path]")
        sys.exit(1)
    
    docx_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    
    extracted_text = extract_anamnesis_from_docx(docx_path, output_path)
    if extracted_text:
        print("\nExtracted content:")
        print(extracted_text)

if __name__ == "__main__":
    main()
