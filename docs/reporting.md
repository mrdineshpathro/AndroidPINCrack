# Reports and schema

Reports are educational summaries of synthetic exercises, not security assessments of Android devices. The current JSON document carries a report ID, UTC timestamp, application version, schema version (`1.0`), scope, findings, severity, methodology, limitations, recommendations, and disclaimer.

Available renderers are JSON, CSV, Markdown, TXT, HTML, and optional PDF. PDF rendering requires the `pdf` extra. HTML output escapes text. Credential-looking field names (for example `password`, `pin`, `secret`, `hash`, and `token`) are recursively replaced with `[REDACTED]` in report results.

Redaction is a defense-in-depth field-name filter, not a data-loss prevention system. Do not pass plaintext credentials, device identifiers, or private data into arbitrary result dictionaries. Internal CLI report generation uses fixed synthetic metadata and never asks for credential values.

The schema is currently a code-level version constant, not yet a published JSON Schema or a cross-version compatibility guarantee. A future compatible schema migration process is planned.
