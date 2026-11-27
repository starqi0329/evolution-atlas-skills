---
name: evolution-atlas
description: Build an interactive "evolution atlas" HTML page that visualizes how entities evolve along a timeline and capability stages, with technical lineage arrows. Use when a user asks to visualize an evolution chain / lineage / family tree / development history of models, technologies, languages, products, or companies; when they want to add a new node to an existing atlas; or when they want to research a new entity and add it to the atlas. Handles research, data normalization, rendering, and iterative interaction tweaks.
agent_created: true
---

# Evolution Atlas

## Overview

Generate a self-contained interactive HTML page that maps entities (models, technologies, products, etc.) along two axes — **time (horizontal)** and **capability stage (vertical bands)** — with arrowed edges representing lineage/inheritance. The page is data-driven and extensible: adding a node only requires appending one object to the data array.

The workflow has two entry points:
- **Create from scratch** — research entities, normalize data, render page.
- **Update existing** — add/modify nodes in an existing atlas without touching anything else.

## Core principles

1. **Data and presentation are strictly separated.** All entity data lives in a single `MODELS` array at the top of the `<script>` block. Never hardcode entity info elsewhere in the HTML.
2. **Never change data when the user asks for an interaction tweak.** Verify by hashing the data block before and after (see Validation).
3. **One file, no external dependencies.** The output must be a single HTML file openable offline. No CDN, no build step.
4. **Incremental changes only.** When the user requests a UI change, edit only the relevant CSS/JS block. Re-render and verify the data hash is unchanged.

## Workflow

### Step 1 — Establish the schema (before any research)

Every entity must be normalized into this exact shape. See `references/data-schema.md` for field rules and examples.

```js
{
  id: "unique_lower_snake_case",   // node identifier, used by parents
  name: "Display Name",
  org: "Organization",
  date: "YYYY-MM",
  category: "stage1|stage2|stage3|stage4",  // exactly 4 capability bands
  parents: ["id_of_predecessor"],  // lineage arrows; [] if none
  why: "Why it emerged — the pain point it solved",
  core: "Core capability after evolution",
  openSource: true/false,
  repo: "URL or empty string",
  paper: "URL or empty string",
  videos: [{title, url, up, desc}], // optional tutorial videos
  region: "cn|global"               // optional; omit if not relevant
}
```

Before researching, agree with the user on:
- The 4 capability stage names and their approximate time ranges (these become the vertical bands).
- Timeline start point.
- Visual form: default is **phylogenetic tree** (horizontal timeline + lineage arrows). Alternatives are force-directed graph or layered staircase — offer these only if the user is undecided.
- Interaction model: hover highlights lineage, click opens detail panel.

Ask these as a batch with a question tool if available; otherwise state reasonable defaults and proceed.

### Step 2 — Research and normalize

For "research + render" requests, dispatch parallel research tasks:
- One per geographic/grouping split (e.g. international models, domestic models).
- One for tutorial videos (Bilibili, YouTube, etc.) if the user wants videos attached.

Give each researcher the **exact schema** from Step 1 and require a JSON array as output. Emphasize: never fabricate URLs; leave fields empty when unverified. Target 15–25 entities per split by default.

After collecting results:
- Merge into one array, deduplicate ids.
- Validate every `parents` id resolves to an existing node.
- Validate dates match `YYYY-MM`, categories are within the agreed 4 stages.
- Verify all video URLs match the expected host pattern.

### Step 3 — Render

Copy `assets/atlas-template.html` to the target path, then replace the `MODELS` array with the normalized data. The template already implements:

- **Layout**: X = month index × 30px; Y = capability band, with greedy sub-row packing to avoid overlap. Column gridlines + year labels.
- **Edges**: SVG cubic Bezier curves from parent's right-center to child's left-center, arrow marker at the end.
- **Hover**: `highlight(m)` adds `.rel` to connected nodes/edges and `.dim` to all others; `clearHi()` resets. No tooltip cards.
- **Click**: `openDrawer(m)` opens a right-side detail panel with evolution reason, core capability, parents/children pills (clickable to navigate), and resource links. Clicking canvas blank space closes it.
- **Canvas drag**: mousedown + 4px threshold; dragging pans via scrollLeft/scrollTop and suppresses accidental node clicks.
- **Collapsible intro**: button toggles `body.intro-collapsed`; viewport height expands automatically.
- **Filters**: stage chips, region chips, open-source-only toggle, text search.
- **Zoom**: +/- buttons and fit-to-width.
- **Data panel**: "数据" button opens a JSON editor to import/export/modify all data without editing code.

To customize stage names/colors, edit the `CAT` object and the four `.stage` blocks in the HTML header. To change the number of stages, update `ORDER`, `CAT`, and the layout loop together.

### Step 4 — Validate

Run these checks before presenting:

```bash
# Syntax check the embedded script
python -c "import re; s=open('PAGE.html',encoding='utf-8').read(); open('_c.js','w',encoding='utf-8').write(re.findall(r'<script>(.*?)</script>',s,re.S)[-1])"
node --check _c.js && rm _c.js

# Data integrity via Node
node -e "
const s=require('fs').readFileSync('PAGE.html','utf8');
const a=s.indexOf('const MODELS = ')+15, b=s.indexOf('\n];',a)+2;
const d=eval(s.slice(a,b)); const ids=new Set(d.map(x=>x.id));
console.log('models',d.length,'orphan parents',d.flatMap(x=>x.parents.filter(p=>!ids.has(p))));
"
```

For interaction-only tweaks, hash the data block before and after to prove nothing changed:

```bash
python -c "
import hashlib; s=open('PAGE.html',encoding='utf-8').read()
i=s.index('const MODELS = '); j=s.index('\n];',i)+2
print(hashlib.sha256(s[i:j].encode()).hexdigest()[:20])
"
```

Finally, open the generated HTML file for the user to preview — use whatever preview mechanism the current agent provides; if none is available, just report the file path.

## Updating an existing atlas

When the user says "add model X" or "research Y and add it":

1. Read the existing HTML and locate the `MODELS` array.
2. If research is needed, follow Step 2 for just the new entity, using existing entries as the schema reference.
3. Append the new object(s) before the closing `];`. Do not reformat or reorder existing entries.
4. If the new entity belongs to a stage not yet present, add that stage to `CAT`/`ORDER` and the header — but confirm with the user first.
5. Validate and present. The page re-renders from the data automatically on load.

## Common interaction tweaks (quick reference)

| User request | Where to edit |
|---|---|
| Remove hover highlight | Delete `.node.dim/.edge.dim/.node.rel/.edge.rel` CSS and `highlight/clearHi` JS + their `mouseenter/mouseleave` bindings |
| Restore hover highlight | Add back the CSS rules and the two functions; bind on node creation; call `clearHi()` in drag handler |
| Remove tooltip cards | Remove tooltip CSS block, `#tooltip` element, and `showTip/moveTip/hideTip` functions + bindings |
| Click blank to close detail | Add `viewport` click listener: if `e.target.closest('.node')` is false, remove `.open` from drawer |
| Canvas dragging | mousedown on viewport → track dx/dy → set scrollLeft/scrollTop past 4px threshold → suppress the subsequent click |
| Collapsible intro | Toggle `body.intro-collapsed`; CSS hides intro and expands viewport height |

## Resources

- `assets/atlas-template.html` — Full working reference implementation. Copy and customize; contains all interaction logic described above.
- `references/data-schema.md` — Detailed field rules, stage-design guidance, and research prompt templates.
