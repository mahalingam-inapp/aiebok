# 6.2 — Document Ingestion

<p class="study-position" data-course="06-knowledge-and-retrieval-systems" data-lecture="02-document-ingestion.md">Knowledge strategy and ingestion · Lecture 2 of 6</p>

[← Knowledge Outside the Model](01-knowledge-outside-the-model.md) · [Course outline](index.md#course-outline){ .study-overview } · [Retrieval →](03-retrieval.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Knowledge strategy and ingestion**

    - [Knowledge Outside the Model](01-knowledge-outside-the-model.md)
    - **Document Ingestion** (current)

    **Retrieval and reranking**

    - [Retrieval](03-retrieval.md)
    - [Ranking and Context Selection](04-ranking-and-context-selection.md)

    **Grounded answers and enterprise constraints**

    - [RAG Generation and Citations](05-rag-generation-and-citations.md)
    - [Advanced and Enterprise RAG](06-advanced-and-enterprise-rag.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ download } · Use the exercise under **Lecture 02**.

## Before you begin

- Courses 03–05 or equivalent experience
- Embeddings and search
- Structured model output

## Why this chapter exists

Preserve provenance while parsing documents, OCR, tables, images, metadata, permissions, versions, and deletions.

## A chunk starts halfway through an exception

The parser separates ‘except for approved field work’ from the limit it qualifies. Staff get a clean passage that omits the condition.

Retain document hierarchy and provenance while chunking. Test retrieval of a paragraph containing both the limit and its exception, then confirm that the assembly step keeps them together.

!!! note "Enduring principle"
    Retrieval cannot recover content or permissions lost during ingestion.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Source revision</li><li>Parse and chunk</li><li>Attach provenance and scope</li><li>Publish the index</li></ol>

## Core concepts

### Parsing

Parsing converts documents—PDF, HTML, DOCX—into clean text and structure for indexing. Bad parsing loses tables, headings, and lists that retrieval cannot recover. See the [Parsing concept card](../../concepts/cards/parsing.md).

**Example:** OCR garbling a table of limits makes correct retrieval impossible regardless of embedding quality.

**Evidence of understanding:** Measure character-error rate and table cell accuracy on 50 representative documents.

### OCR

OCR extracts text from scanned images and photos, introducing recognition errors that propagate to chunks and answers. Confidence scores help gate low-quality extractions. See the [OCR concept card](../../concepts/cards/ocr.md).

**Example:** Scanned contracts with skewed pages need deskew preprocessing before OCR.

**Evidence of understanding:** Report word-error rate on ten scanned pages and abstain when mean confidence < threshold.

### Chunking

Chunking splits documents into index units sized for retrieval precision and generation context. Boundaries should respect sections, not arbitrary token counts alone. See the [Chunking concept card](../../concepts/cards/chunking.md).

**Example:** Splitting mid-table separates headers from values, producing useless retrieval hits.

**Evidence of understanding:** Compare recall@5 with fixed-size versus section-aware chunking on table-heavy docs.

### Metadata

Metadata tags documents with tenant, date, author, permissions, and type for filtering and ranking. Rich metadata enables policy enforcement beyond vector similarity. See the [Metadata concept card](../../concepts/cards/metadata.md).

**Example:** Filtering by effective_date prevents superseded policies from ranking above current ones.

**Evidence of understanding:** Verify every indexed chunk carries required metadata fields in ingest validation.

### Provenance

Provenance for generated media records model, prompt, timestamp, and user for copyright and authenticity disputes. See the [Provenance concept card](../../concepts/cards/provenance.md).

**Example:** C2PA metadata embeds creation tool and prompt hash in exported campaign image.

**Evidence of understanding:** Verify provenance survives export format and is readable by audit tool.

## Worked example

**Situation:** Policy PDFs include tables, footnotes, and permission labels; bad ingestion loses rows counsel needs for audits.

**Baseline:** Plain-text dump of PDF—tables collapse, page numbers lost.

**Application:** Build ingestion manifest tracking source URI, checksum, parse method, OCR confidence, chunk boundaries, ACL labels; measure field recovery on table-heavy pages.

**Test cases:** (1) Normal: digital PDF with text layer. (2) Boundary: scanned page OCR 85% confidence. (3) Adversarial: document marked confidential ingested into general index.

**Measurement:** Table cell recovery F1, provenance completeness score, ACL leak count (must be zero).

**Design question:** Which metadata field prevents a confidential chunk appearing in general retrieval?

## Worked walkthrough

### Preserve the identity of a value as you ingest it

Two policy scans contain a table with different meal limits. When a parser flattens the table, “local” and “international” might no longer be attached to the right amounts. A clean numeric string is insufficient if the row it came from vanished. Keep each value's row label, page and source coordinates where available.

Give the policy a stable document ID and each published revision its own version ID. Record effective dates and access rules on the chunks or maintain a verifiable mapping to the source policy. When a document is superseded or removed, the indexing pipeline must be able to find and retire its derived chunks.

Check one table with deliberately different values, one heading split awkwardly across pages, and one chunk whose source access is restricted. Inspect the manifest before evaluating retrieval. An excellent search system cannot recover a row association or an access rule that ingestion threw away.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
manifest = {
    "doc_id": "POL-441",
    "pages": 12,
    "acl": "HR-ONLY",
    "chunks": [{"id": 1, "page": 3, "text_hash": "abc123"}],
}
def allowed(chunk, user_groups):
    required = manifest["acl"]
    return required in user_groups
user = {"groups": ["ALL-STAFF"]}
print({"access": allowed(manifest["chunks"][0], user["groups"])})
```

## Engineering practice

Draw two versions of the same policy table. Give each indexed chunk a version, source, location, and effective access rule. Mark which records an unauthorized user may retrieve.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 6.2](../../labs/0602-document-ingestion.md) for the local commands and test scaffold.

## Knowledge check

1. Two policy revisions give different allowances. What does each indexed passage need to identify?
2. A user can read the document title but cannot read its text. May that text enter the answer prompt?
3. What test detects swapped table columns early?

??? question "Answer guidance"
    1. The source document, version, and location within it.
    2. No. Apply the effective passage or document scope before returning evidence.
    3. Use a table with distinct known values and assert the extracted value stays associated with the correct row and column.

## Failure clinic

**Diagnosis exercise:** A user can read the document title but cannot read its text. May that text enter the answer prompt?

??? question "Diagnosis guidance"
    No. Apply the effective passage or document scope before returning evidence.

## Evidence and further study

- Lewis et al. — [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)
- Karpukhin et al. — [Dense Passage Retrieval](https://arxiv.org/abs/2004.04906)
- Cormack, Clarke, and Büttcher — [Reciprocal Rank Fusion](https://doi.org/10.1145/1571941.1572114)

## Continue

[← Knowledge Outside the Model](01-knowledge-outside-the-model.md) · [Course outline](index.md#course-outline){ .study-overview } · [Retrieval →](03-retrieval.md)
{: .study-directions .study-directions--footer }
