# Judaism museum

The ground work, design and prototype of `judaism.islam.museum`: **Judaism in Time, a museum of Judaism**. Its sister is
[islam.museum](https://islam.museum).

**State:** step 1, the design. Nothing is public yet.

- A visitor enters through time: this week, the month, the year and its readings.
- No community is the standard. Each is to speak first about itself; most of those places are still empty, and marked.
- Hard questions get named voices and no verdict. Established crimes are stated as facts.
- **AI agents built this. No person has checked this.**
- Records name their source and licence. Books, scans and pictures are not kept here.
- Shared parts of the four museums of religions: [religions-engine](https://github.com/amado2k5/religions-engine).

## Run the prototype

It needs Node, and `religions-engine` in the folder beside this one:

```bash
node prototype/build.mjs && node prototype/serve.mjs
```

Open <http://localhost:4102/>. No page asks another host for anything. Pictures lie outside git; `prototype/content/pictures.json` lists
their makers, addresses and licences. `prototype/placeholders.json` lists what is missing, with the reason.

## Documents

| | |
|---|---|
| The idea | [01-concept.md](docs/engineering/01-concept.md) |
| Seven visitors, and where they get stuck | [02-journeys.md](docs/engineering/02-journeys.md) |
| Page types, moves, time, the map | [03-structure.md](docs/engineering/03-structure.md) |
| The look | [04-design-system.md](docs/engineering/04-design-system.md), [site/design.json](site/design.json) |
| Hard subjects | [05-editorial-frames.md](docs/engineering/05-editorial-frames.md) |
| Names, care, the divine name | [06-names-and-care.md](docs/engineering/06-names-and-care.md) |
| The sources, their terms and the gaps | [08-sources.md](docs/engineering/08-sources.md) |
| Decisions | [decisions.md](docs/engineering/decisions.md) |

Every placeholder of the prototype, page by page: [07-placeholders.md](docs/engineering/07-placeholders.md).
