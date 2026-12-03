# Export fields
| Column | Description / caution |
|---|---|
| annotation_id | Exported annotation identifier; unique in this file |
| annotator | Local annotator identifier; not a person's name or an agreement score |
| created_at | Exported annotation creation timestamp |
| filename | Source-relative review filename; not a file included separately here |
| id | Exported task/source identifier; do not assume globally unique |
| lead_time | Exported interaction timing; not a validated reading-speed measure |
| review | Source movie-review text; may contain HTML markup |
| sentiment | Assigned Positive or Negative label |
| stars | Source metadata; all zero, not usable ground-truth sentiment |
| type | Source split metadata, all Train |
| uid | Source identifier; distinct in this export |
| updated_at | Exported update timestamp |
| url | Source IMDb movie user-comments URL; not necessarily an individual review permalink |
