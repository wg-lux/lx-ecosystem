---
title: "Workshops"
---

One note per workshop in this folder, named `YYYY-MM-topic`. Exercises and
synthetic data go into a folder of the same name next to it.

## Workshops

_None yet._ Each workshop note carries `date`, `audience`, `status` and the
`ecosystem_release` it uses.

## Creating a workshop

1. Create a new note in `workshops/`. Templater applies the
   workshop template (`templates/workshop.md`) and fills in the current
   ecosystem release.
2. Participants check out that release, so the material keeps working when
   components move on.
3. Run the material once from a clean machine (or a fresh devenv shell).
4. Use only synthetic or formally released data, never patient data.
5. At the end, point participants to the
   [workshop feedback form](https://github.com/wg-lux/lx-ecosystem/issues/new?template=workshop-feedback.yml).
