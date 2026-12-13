# services/filehandler.py
"""File handling service utilities.
Provides complete document content extraction, PII masking, and translation.
"""

import os
import csv
import io
from tempfile import TemporaryDirectory
from xml.sax.saxutils import escape
import docx
import openpyxl
from pypdf import PdfReader, PdfWriter
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer
from services.translatorr import translate_text

def check_translatable_content(filepath):
    """
    Check if the file exists, has size > 0, and contains any translatable text.
    Returns (is_valid, error_message)
    """
    if not os.path.exists(filepath):
        return False, "The selected file does not exist."
    
    if os.path.getsize(filepath) == 0:
        return False, "The selected file is empty. Please upload a valid document."
        
    ext = os.path.splitext(filepath)[1].lower()
    
    if ext == '.txt':
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            if not content.strip():
                return False, "No translatable content found in the uploaded file."
        except Exception as e:
            return False, f"Error reading file: {e}"
            
    elif ext == '.csv':
        try:
            has_content = False
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                reader = csv.reader(f)
                for row in reader:
                    for cell in row:
                        if cell.strip():
                            has_content = True
                            break
                    if has_content:
                        break
            if not has_content:
                return False, "No translatable content found in the uploaded file."
        except Exception as e:
            return False, f"Error reading file: {e}"
            
    elif ext == '.docx':
        try:
            has_content = False
            doc = docx.Document(filepath)
            for p in doc.paragraphs:
                if p.text.strip():
                    has_content = True
                    break
            if not has_content:
                for table in doc.tables:
                    for row in table.rows:
                        for cell in row.cells:
                            for p in cell.paragraphs:
                                if p.text.strip():
                                    has_content = True
                                    break
                            if has_content:
                                break
                        if has_content:
                            break
                    if has_content:
                        break
            if not has_content:
                return False, "No translatable content found in the uploaded file."
        except Exception as e:
            return False, f"Error reading file: {e}"
            
    elif ext == '.xlsx':
        try:
            wb = openpyxl.load_workbook(filepath, read_only=True)
            try:
                has_content = any(
                    value is not None and str(value).strip()
                    for sheet in wb.worksheets
                    for row in sheet.iter_rows(values_only=True)
                    for value in row
                )
            finally:
                wb.close()
            if not has_content:
                return False, "No translatable content found in the uploaded file."
        except Exception as e:
            return False, f"Error reading file: {e}"
            
    elif ext == '.pdf':
        try:
            has_content = False
            reader = PdfReader(filepath)
            for page in reader.pages:
                text = page.extract_text()
                if text and text.strip():
                    has_content = True
                    break
            if not has_content:
                return False, "No translatable content found in the uploaded file."
        except Exception as e:
            return False, f"Error reading file: {e}"
            
    return True, ""


def translated_pdf_page(text, width, height):
    stream = io.BytesIO()
    margin = min(36, width / 8, height / 8)
    document = SimpleDocTemplate(
        stream, pagesize=(width, height), leftMargin=margin, rightMargin=margin,
        topMargin=margin, bottomMargin=margin,
    )
    style = ParagraphStyle("TranslatedBody", fontSize=10, leading=14, spaceAfter=6)
    story = [
        Paragraph(escape(line.strip()), style) if line.strip() else Spacer(1, 8)
        for line in text.splitlines()
    ]
    document.build(story or [Spacer(1, 8)])
    stream.seek(0)
    return PdfReader(stream)

def translate_file(input_path, output_path, direction, engine, department, glossary_rules, custom_words=None, protected_terms=None):
    with TemporaryDirectory(dir=os.path.dirname(os.path.abspath(output_path))) as directory:
        temporary_output = os.path.join(directory, os.path.basename(output_path))
        metrics = _translate_file(
            input_path, temporary_output, direction, engine, department,
            glossary_rules, custom_words, protected_terms,
        )
        os.replace(temporary_output, output_path)
        return metrics


def _translate_file(input_path, output_path, direction, engine, department, glossary_rules, custom_words, protected_terms):
    """File translation handler.
    Extracts text from txt, csv, docx, xlsx files, performs PII masking + translation,
    and writes the translated content back while preserving structure.
    Returns: word_count, masked_count, glossary_matches, confidence, cost.
    """
    ext = os.path.splitext(input_path)[1].lower()
    word_count = 0
    masked_count = 0
    glossary_count = 0
    confidence = 95.0
    cost_val = 0.0

    if ext == '.txt':
        with open(input_path, 'r', encoding='utf-8-sig', newline='') as f:
            text = f.read()

        if text.strip():
            translated, word_count, masked_count, glossary_count, confidence, _, cost_val = translate_text(
                text, direction, engine, department, glossary_rules, custom_words, protected_terms
            )
        else:
            translated = ''

        with open(output_path, 'w', encoding='utf-8', newline='') as out_f:
            out_f.write(translated)

    elif ext == '.csv':
        with open(input_path, 'r', encoding='utf-8-sig', newline='') as source, \
             open(output_path, 'w', encoding='utf-8', newline='') as destination:
            writer = csv.writer(destination)
            for row in csv.reader(source):
                translated_row = []
                for cell in row:
                    if cell.strip():
                        translated, w_c, m_c, g_c, _, _, c_v = translate_text(
                            cell, direction, engine, department, glossary_rules, custom_words, protected_terms
                        )
                        translated_row.append(translated)
                        word_count += w_c
                        masked_count += m_c
                        glossary_count += g_c
                        cost_val += c_v
                    else:
                        translated_row.append(cell)
                writer.writerow(translated_row)

    elif ext == '.docx':
        doc = docx.Document(input_path)

        def translate_paragraph_preserving_format(p, direction, engine, department, glossary_rules, custom_words, protected_terms):
            """Translate a paragraph while preserving run-level formatting."""
            nonlocal word_count, masked_count, glossary_count, cost_val
            full_text = p.text
            if not full_text.strip():
                return
            translated, w_c, m_c, g_c, _, _, c_v = translate_text(
                full_text, direction, engine, department, glossary_rules, custom_words, protected_terms
            )
            word_count += w_c
            masked_count += m_c
            glossary_count += g_c
            cost_val += c_v

            # Distribute translated text across runs proportionally, preserving formatting
            runs = p.runs
            if not runs:
                return
            orig_total_len = len(full_text)
            trans_total_len = len(translated)
            if orig_total_len == 0:
                return

            trans_pos = 0
            for i, run in enumerate(runs):
                orig_len = len(run.text)
                if orig_len == 0:
                    continue
                if i == len(runs) - 1:
                    # Last run gets the remainder
                    run.text = translated[trans_pos:]
                else:
                    # Proportional split
                    proportion = orig_len / orig_total_len
                    trans_len = max(1, round(trans_total_len * proportion))
                    # Try to break at a word boundary
                    chunk = translated[trans_pos:trans_pos + trans_len]
                    if trans_pos + trans_len < trans_total_len:
                        # Find last space to avoid mid-word split
                        last_space = chunk.rfind(' ')
                        if last_space > 0:
                            trans_len = last_space + 1
                            chunk = translated[trans_pos:trans_pos + trans_len]
                    run.text = chunk
                    trans_pos += len(chunk)

        # Translate paragraphs preserving formatting
        for p in doc.paragraphs:
            if p.text.strip():
                translate_paragraph_preserving_format(p, direction, engine, department, glossary_rules, custom_words, protected_terms)

        # Translate tables preserving formatting
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for p in cell.paragraphs:
                        if p.text.strip():
                            translate_paragraph_preserving_format(p, direction, engine, department, glossary_rules, custom_words, protected_terms)

        doc.save(output_path)

    elif ext == '.xlsx':
        wb = openpyxl.load_workbook(input_path)
        for sheet in wb.worksheets:
            for row in sheet.iter_rows():
                for cell in row:
                    if cell.data_type not in ('s', 'inlineStr') or not isinstance(cell.value, str) or not cell.value.strip():
                        continue
                    translated, w_c, m_c, g_c, _, _, c_v = translate_text(
                        cell.value, direction, engine, department, glossary_rules, custom_words, protected_terms
                    )
                    cell.value = translated
                    cell.data_type = 's'
                    word_count += w_c
                    masked_count += m_c
                    glossary_count += g_c
                    cost_val += c_v
        wb.save(output_path)

    elif ext == '.pdf':
        reader = PdfReader(input_path)
        writer = PdfWriter()
        for page in reader.pages:
            page_text = page.extract_text() or ""
            if not page_text.strip():
                writer.add_page(page)
                continue

            translated, w_c, m_c, g_c, conf, _, c_v = translate_text(
                page_text, direction, engine, department, glossary_rules, custom_words, protected_terms
            )
            # Keep each source page separate. Long translations can flow onto continuation pages.
            rendered = translated_pdf_page(translated, float(page.mediabox.width), float(page.mediabox.height))
            writer.append_pages_from_reader(rendered)
            word_count += w_c
            masked_count += m_c
            glossary_count += g_c
            cost_val += c_v
            confidence = min(confidence, conf)

        with open(output_path, 'wb') as output_file:
            writer.write(output_file)

    else:
        raise ValueError(f"Unsupported file type: {ext}")

    return word_count, masked_count, glossary_count, confidence, cost_val
