# Data schema and research guide

## Entity object — field rules

| Field | Type | Required | Rule |
|---|---|---|---|
| `id` | string | yes | Lowercase snake_case, unique. Used by `parents` to draw arrows. Never reuse an id. |
| `name` | string | yes | Display name as it should appear on the node. |
| `org` | string | yes | Organization or author. Keep short; it appears in the node's second line. |
| `date` | string | yes | `YYYY-MM` exactly. Drives horizontal position. Must sortable lexicographically. |
| `category` | string | yes | One of the 4 agreed stage keys. Defaults: `align / fusion / unify / reason`. |
| `parents` | string[] | yes | Array of `id`s this entity builds on. `[]` for origin nodes. Arrows point parent → child. |
| `why` | string | yes | 30–60 chars. The pain point this entity solved. Shown in detail panel. |
| `core` | string | yes | 30–60 chars. Core capability after evolution. Shown in detail panel. |
| `openSource` | boolean | yes | Drives the green/gray dot and the repo link. |
| `repo` | string | yes | Repository URL, `""` if closed-source or unknown. |
| `paper` | string | yes | Paper URL, `""` if none. |
| `videos` | array | no | Tutorial/deployment videos. Each: `{title, url, up, desc}`. `up` may be `""`. |
| `region` | string | no | `cn` / `global`. Only include when region filtering is wanted; then all entities must have it. |

## Designing the capability stages

The 4 stages are the vertical backbone of the atlas. Good stages:
- Are **chronologically progressive** (later stages tend to appear later in time).
- Answer "what changed in capability", not "who made it".
- Have short labels (2–6 Chinese characters or 1–2 English words) for the band label.

Examples from past atlases:
- Multimodal models: `align` → `fusion` → `unify` → `reason`
- General AI: `perception` → `reasoning` → `agent` → `autonomy`
- Frontend frameworks: `dom` → `component` → `reactive` → `fullstack`

If an entity does not fit cleanly, pick the stage of its primary contribution, not its latest feature.

## Lineage (`parents`) guidance

- Prefer **technical influence** over temporal adjacency. A model that inspired another should be a parent even if years apart.
- Cross-stage arrows are expected and useful — they show capability jumps.
- Keep 1–3 parents per node; more creates visual clutter.
- A node with multiple parents means convergence of two lineages — this is a feature, not an error.

## Research prompt template

Dispatch parallel research tasks with this template, replacing bracketed parts:

```
I am building an "evolution atlas" visualization. Research [DOMAIN/REGION] entities
from [START_YEAR] to [END_YEAR]. Pure research — do not modify files, just return results.

Use WebSearch/WebFetch to verify dates, organizations, repo URLs, and paper URLs.

Entities to cover (add important ones as needed, target 15–25 total):
- [EXAMPLE LIST]

Return STRICTLY a JSON array in this schema:
{
  "id": "lower_snake_case_unique",
  "name": "Display Name",
  "org": "Organization",
  "date": "YYYY-MM",
  "category": "one_of_the_4_stage_keys",
  "parents": ["predecessor_id"],
  "why": "30-60 chars: pain point solved",
  "core": "30-60 chars: core capability",
  "openSource": true/false,
  "repo": "URL or empty string",
  "paper": "URL or empty string",
  "region": "cn|global",
  "videos": []
}

Rules:
- Never fabricate URLs. Leave empty if unverified.
- `parents` must reference ids that exist in the combined dataset — stick to id names given here.
- Begin with a 1-sentence summary of the evolution thread, then the JSON array.
```

For video research, use a separate task and require real B站/YouTube URLs with the correct host pattern. Explicitly tell the researcher: leave the array empty rather than invent a video ID.

## Merging and validation checklist

- [ ] All ids unique.
- [ ] Every `parents` id resolves to an entity.
- [ ] All dates match `YYYY-MM` and fall within the intended range.
- [ ] All `category` values are within the agreed 4 stages.
- [ ] All `repo`/`paper`/`videos[].url` are either valid URLs or empty.
- [ ] `openSource: false` entities have empty `repo`.
- [ ] `region` present on all entities if region filtering is enabled.
- [ ] No duplicate video URLs across entities unless intentionally shared.

## Rendering customization points in the template

| What to change | Where |
|---|---|
| Stage keys, labels, colors | `const CAT` and `const ORDER` near the top of `<script>` |
| Stage description cards | The four `.stage` divs in the HTML header |
| Column density | `MONTH_W` (default 30px per month) |
| Node size | `NODE_W`, `NODE_H` |
| Vertical band spacing | `ROW_H`, `BAND_PAD`, `BAND_GAP` |
| Edge color/width | `.edge` CSS rule |
| Detail panel width | `#drawer` CSS `width` |
