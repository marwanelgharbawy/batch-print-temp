# Automating first-page printing for a finance workflow

**Context:** Internship project at a food company

**Role:** Identified the workflow problem, developed and tested three implementations, and packaged them as Windows executables

**Technologies:** Python, Tkinter, PyMuPDF, Pillow, pywin32, pypdf

## The problem

The finance team regularly downloaded batches of PDF documents but needed to print only the first page of each. Their workflow involved either printing complete documents, including unwanted pages, or opening each file individually to select its first page.

I offered to create a small tool that let staff select several PDFs at once and print only the page they needed from each file.

## The solution

I built a Windows utility with a familiar file-selection dialog and packaged it as an executable so users could launch it without managing a Python installation.

I tested three approaches. Two extracted the first page into a temporary PDF and asked the default PDF application to print it. Those approaches depended on the installed reader's printing behavior.

The preferred implementation renders the first page to an image at 300 DPI and submits it through Windows' printing interface. It accounts for the printer's resolution and margin offsets. In my testing, this worked more consistently across machines than relying on the default PDF reader.

## Outcome

I delivered executable versions and tested the tool successfully. IT users used it, gave enthusiastic feedback, and recommended it to finance after I had left the company.

The tool replaces repeated per-document page selection with one batch selection. Finance adoption and measured time or paper savings were not tracked, so no numerical impact is claimed.

## Engineering takeaway

The main challenge was compatibility with the software already installed on users' computers. Comparing PDF-reader-based printing with image rendering helped me choose an approach that worked more consistently in the environments tested.

This project demonstrates identifying a practical office workflow, implementing focused Python automation, testing alternatives, and delivering an executable for non-technical users.

## Short portfolio description

Developed a Windows utility during an internship to batch-print only the first page of selected PDFs. Implemented and tested three approaches, selecting image-based printing to reduce dependence on the default PDF reader. Packaged the tools as executables; IT users tried the solution, gave positive feedback, and recommended it to finance.
