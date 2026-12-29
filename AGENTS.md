# KakiLima — Non-Negotiable Repo Rules

> [!CAUTION]
> **STERN PRIVACY REMINDER — DO NOT VIOLATE UNDER ANY CIRCUMSTANCES**
>
> - **NEVER mention "Section 13" or "Seksyen 13"** anywhere in website copy, 3D scenes, bus/station signs, alt text, metadata, README, social posts, Instagram slides, or captions.
> - **ALWAYS refer to the location ONLY as "Shah Alam" or the commute as "Shah Alam to KL".**
> - **NEVER mention the author's age** (use calendar years only).
> - **NEVER name employers, clients, colleagues, exact home addresses, bus route numbers tied to home, or the hypermarket brand** from Goal 3.
> - Before committing or publishing any new copy, slide, or page, run:
>   ```bash
>   git grep -inE "section[[:space:]]*13|seksyen[[:space:]]*13" -- app/ components/ content/ src/ instagram-post-stories/ tools/ README.md
>   ```
>   It must return **zero** user-facing matches.

## Other Project Guardrails

- See [`docs/DEVELOPING.md`](docs/DEVELOPING.md) for commands, style tokens (`Overpass` + `Atkinson Hyperlegible Next`, no purple/magenta), and architecture.
- Every statistic needs a linked public source; every projection or estimate must clearly label itself as one.
- Keep existing highways open; reallocate road space rather than proposing demolitions.
