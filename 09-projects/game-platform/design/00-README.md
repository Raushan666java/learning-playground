# Design pack — Game Platform + Fantasy XI

The document set a real designer/architect hands over before code: scope,
architecture, data model, contracts, engine design, UX, non-functionals,
decisions. Written Nov 19, 2026, by the engineer who will build it.

**Read in this order.** Each file is standalone, but later ones assume the
earlier vocabulary.

| # | File | Answers |
|---|---|---|
| 1 | [01-product-and-scope.md](01-product-and-scope.md) | What we're building, for whom, what we refuse to build |
| 2 | [02-architecture.md](02-architecture.md) | C4 context → containers → components, why the box lines fall where they do |
| 3 | [03-data-model.md](03-data-model.md) | ERD, DDL, indexes, the constraints that prevent bad data |
| 4 | [04-api-contract.md](04-api-contract.md) | REST endpoints, WebSocket protocol, error codes, examples |
| 5 | [05-engine-design.md](05-engine-design.md) | The 4-method engine contract, Ludo state machine, rule table, test matrix |
| 6 | [06-ux-flows.md](06-ux-flows.md) | Screens, flows, wireframes, empty/error states |
| 7 | [07-nfr-and-ops.md](07-nfr-and-ops.md) | Performance budgets, security, scaling, failure modes, deploy |
| 8 | [08-adr.md](08-adr.md) | The 9 decisions, with what we rejected and why |
| — | [diagrams/](diagrams/) | Mermaid sources: `architecture`, `components`, `deployment`, `erd`, `ludo-turn-sequence`, `fantasy-squad-sequence` |
| — | [preview.html](preview.html) | Static clickable mockup of the five screens that decide whether this feels real |

## Diagram rendering — status

`gstack-diagram` could not render on this machine: `gstack-render` reported
`ENGINE=browse` then `browse newtab failed: Server failed to start within 15s`
(no Aside, no gstack headless browser on Windows). Nothing was fabricated in its
place.

Every diagram therefore ships as **mermaid source**, which:

- renders natively on GitHub (this repo's README views)
- imports into <https://mermaid.live> for a PNG/SVG in one click
- imports into excalidraw.com via *File → Open* for hand editing

When a browser is available (`./setup` in the gstack checkout builds the
fallback engine), the `.mmd` files render to `.svg`/`.png`/`.excalidraw` with one
`gstack-render` call each — the sources are already in the right place.

## What this pack is not

- Not a pitch deck. No market sizing, no competitors, no revenue projections.
- Not final. It is the design we build against; changes go through
  [08-adr.md](08-adr.md), not silent edits.
- Not the schedule. The dated 7-week plan is
  [../PLAN.md](../PLAN.md); this pack says *what* and *why*, PLAN says *when*.
