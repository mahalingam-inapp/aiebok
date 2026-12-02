# Document Ingestion

**Lesson ID:** `06-knowledge-systems-02`

## Objective

Preserve provenance while parsing documents, OCR, tables, images, metadata, permissions, versions, and deletions.

## Read

- Primary: [Document Ingestion](../books/06-knowledge-and-retrieval-systems/02-document-ingestion.md)

## Core concepts

- [parsing](../concepts/cards/parsing.md)
- [OCR](../concepts/cards/ocr.md)
- [chunking](../concepts/cards/chunking.md)

## Exercise

Draw two versions of the same policy table. Give each indexed chunk a version, source, location, and effective access rule. Mark which records an unauthorized user may retrieve.

## Practice

- [Run the matching lab](../labs/0602-document-ingestion.md).

## Check yourself

1. Two policy revisions give different allowances. What does each indexed passage need to identify?
2. A user can read the document title but cannot read its text. May that text enter the answer prompt?
3. What test detects swapped table columns early?

??? question "Answer guidance"
    1. The source document, version, and location within it.
    2. No. Apply the effective passage or document scope before returning evidence.
    3. Use a table with distinct known values and assert the extracted value stays associated with the correct row and column.
