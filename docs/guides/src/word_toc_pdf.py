# -*- coding: utf-8 -*-
"""Open a .docx in Microsoft Word, update the table of contents / fields, save, and export a PDF next to it.
Run: python docs/guides/src/word_toc_pdf.py <file.docx>"""
import os, sys
import win32com.client as win32

src = os.path.abspath(sys.argv[1]); pdf = os.path.splitext(src)[0] + ".pdf"
word = win32.DispatchEx("Word.Application"); word.Visible = False; word.DisplayAlerts = 0
try:
    doc = word.Documents.Open(src)
    for toc in doc.TablesOfContents: toc.Update()
    doc.Fields.Update()
    for toc in doc.TablesOfContents: toc.Update()   # page numbers after the TOC itself took space
    doc.Save()
    doc.ExportAsFixedFormat(pdf, 17)               # wdExportFormatPDF
    print("pages", doc.ComputeStatistics(2))      # wdStatisticPages
    doc.Close(False)
    print("saved", pdf)
finally:
    word.Quit()
