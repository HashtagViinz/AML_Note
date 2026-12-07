# Slide Audit Agent

The `slide-auditor` agent is an independent, read-only reviewer. It checks a book chapter against every page of its PDF deck, including content that exists only in images: formulas, architecture diagrams, arrows, axes, legends, tables, and small annotations.

## Why it exists

Reading `pdftotext` alone is not a sufficient audit. Many AML slides encode the actual concept in a diagram or in an equation rendered as an image. The auditor must render the deck and **look at the pages**.

## Files

| Path | Purpose |
|---|---|
| `.opencode/agents/slide-auditor.md` | Agent definition, model, permissions, and full audit protocol. |
| `.opencode/commands/audit-slides.md` | `/audit-slides <deck.pdf> <chapter.tex>` command. |
| `Notes/KnowledgeBase/tools/render_slides.py` | Renders every page and builds labelled 2x2 contact sheets. |

## Usage

From the TUI:

```text
/audit-slides AML/14_AML_GCN.pdf Notes/Chapters/Chapter11.tex
```

Or ask the main agent:

```text
Use the slide-auditor subagent to audit Chapter 11 against AML/14_AML_GCN.pdf.
```

The agent returns a report with:

- a verdict and the number of sheets inspected;
- a **Vision verification** section proving it used the images;
- Missing / Partial / Visual-only findings with PDF page numbers;
- exam-critical gaps and concrete fixes.

## Manual render

```sh
python3 Notes/KnowledgeBase/tools/render_slides.py AML/14_AML_GCN.pdf /tmp/slide-audit/gcn 140
```

Outputs:

```text
/tmp/slide-audit/gcn/
├── pages/slide-001.png ...   full-resolution page images
├── sheets/sheet-001.jpg ...  2x2 labelled contact sheets
├── slides_text.txt           text dump, reference only
└── README.txt
```

## Audit standard

A chapter is only declared complete after:

1. every contact sheet has been inspected;
2. every page with a diagram, formula, table, plot, or little text has been opened at full resolution;
3. the visible concept has been found in the chapter body, not only in a figure caption;
4. the recap table contains the exam-critical concepts.

If a page could not be inspected, the auditor must say so instead of claiming coverage.

## Model and vision

The agent uses a low-cost vision-capable chat model (`opencode-go/deepseek-v4.1-flash`). The `read` tool returns the rendered PNG/JPG directly to the model. The mandatory **Vision verification** section exists to catch a text-only audit: the agent must name visual details that are not present in `pdftotext` output.

## Known limitation

Contact sheets make every page visible, but very small formulas may require the full-resolution page. The protocol therefore requires opening dense pages individually. The report must state the number of sheets and full pages inspected.
