<!--
PRESENTATION TEMPLATE — not a requirement file.
Use the canonical JSON to render this structure on demand. Do not save a rendered
Markdown copy unless the user requests an export.
Notation (interpreted by the AI, not tied to a template engine):
  {{path}}: exact JSON value at that path (relative to the current each block).
  {{list path}}: render all array items as an ordered-in-source bullet list.
  {{json path}}: render the complete object as formatted JSON.
  {{#each path}} ... {{/each}}: repeat block for every array entry, in source order.
  {{gherkin path Given|Then}}: first step gets the supplied keyword; remaining
  entries get And. If no entries exist, emit no step (no artificial precondition).
When a path is absent, show Not specified; null = Not set; empty string = Not set;
empty arrays/objects = None recorded. For an empty/absent repeated collection,
show its appropriate empty-state label instead of a blank repeated block.
For an empty Gherkin given list, note None recorded outside the Gherkin code block
if necessary; never turn an empty-state label into a test step.
Display literal values safely (escape Markdown delimiters or use code fences as
needed); use a longer fence if a value contains a fence. Do not change meaning,
add facts, leave placeholders, or reproduce these template instructions.
If the JSON contains an authorized extension, render its complete content with its
JSON path in an Additional fields section so no present data is lost.
-->

# {{metadata.id}} — {{metadata.title}}

{{metadata.description}}

| Metadata | Value |
|---|---|
| Version | {{metadata.version}} |
| Status | {{metadata.status}} |
| Priority | {{metadata.priority}} |
| Created | {{metadata.created_at}} |
| Updated | {{metadata.updated_at}} |
| Implemented | {{metadata.implemented_at}} |

## Objective

{{objective}}

## Scope

### Included

{{list scope.included}}

### Excluded

{{list scope.excluded}}

## Requirements (EARS)

{{#each requirements}}
### {{id}}

**Type:** {{type}}

{{statement}}

{{/each}}

## Acceptance criteria (Gherkin)

{{#each acceptance_criteria}}
### {{id}} — {{scenario}}

**Requirement references:**

{{list requirement_ids}}

```gherkin
{{gherkin given Given}}
When {{when}}
{{gherkin then Then}}
```

{{/each}}

## Design specification

### Overview

{{design_specification.overview}}

### Architecture

{{design_specification.architecture}}

### Components

{{list design_specification.components}}

### Interfaces

{{list design_specification.interfaces}}

### User experience

{{design_specification.user_experience}}

### Data model

{{design_specification.data_model}}

### Assets

{{#each design_specification.assets}}
#### {{id}}

{{description}}

**Status:** {{status}}

**Path:** {{path}}

**Specifications:**

{{json specifications}}

{{/each}}

### Design decisions

{{list design_specification.design_decisions}}

## Constraints

{{list constraints}}

## Dependencies

{{list dependencies}}

## Assumptions

{{list assumptions}}

## Open questions

{{list open_questions}}

## Implementation

### Summary

{{implementation.summary}}

### Technical decisions

{{list implementation.technical_decisions}}

### Files created

{{list implementation.files_created}}

### Files modified

{{list implementation.files_modified}}

### Deviations

{{list implementation.deviations}}

### Known limitations

{{list implementation.known_limitations}}

### Commit references

{{list implementation.commit_references}}

## Verification

### Results

{{#each verification.results}}
#### {{acceptance_criteria_id}}

**Status:** {{status}}

**Method:** {{method}}

**Evidence:**

{{list evidence}}

{{/each}}

### Human approval

| Field | Value |
|---|---|
| Status | {{verification.human_approval.status}} |
| Date | {{verification.human_approval.date}} |

**Notes:** {{verification.human_approval.notes}}
