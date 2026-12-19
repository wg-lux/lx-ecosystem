---
title: Documentation Docker Compose example
component: luxnix
source: https://github.com/wg-lux/luxnix/blob/8ef0d4d40b4120738f1ac6bbeb8a07224e1cd858/docs/docker-compose.md
generated: true
---

Preserved from `docs/docker-compose.yml` for reference; this is not runnable as
is. Before using it for a local preview, verify the mount path, root MkDocs
configuration, and required plugins. The image and volume mapping are unchanged.

```yaml
services:
  docs:
    image: squidfunk/mkdocs-material:9.5.31
    volumes:
      - ./:docs
    ports:
      - 8000:8000
```
