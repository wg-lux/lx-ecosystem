---
title: "<% tp.file.title %>"
date: <% tp.date.now("YYYY-MM-DD") %>
ecosystem_release: <% tp.user.ecosystem_release() %>
audience: []
instructors: []
status: planned
tags:
  - workshop
---

| | |
|---|---|
| Date | <% tp.date.now("YYYY-MM-DD") %> |
| Audience | clinicians / researchers / developers |
| Ecosystem release | `<% tp.user.ecosystem_release() %>` |
| Duration | |

## Learning goals

After this workshop participants can:

1. ...

## Prerequisites

- Laptop with Nix and devenv, see [[getting-started]]

## Setup (before the workshop)

```bash
git clone https://github.com/wg-lux/lx-ecosystem.git
cd lx-ecosystem
git checkout <% tp.user.ecosystem_release() %>
git submodule update --init --depth 1 components/<needed-component>
```

## Agenda

| Time | Topic | Material |
|---|---|---|
| | | |

## Exercises

Put exercises and **synthetic** data next to this note, in a folder with the
same name. Never use patient data.

## Feedback

[Workshop feedback form](https://github.com/wg-lux/lx-ecosystem/issues/new?template=workshop-feedback.yml)
