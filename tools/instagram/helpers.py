"""Shared builders for Apple emoji graphics, mandatory Reference slides, and site-styled Visit CTA slides."""


def ae(code: str, size: int = 38, alt: str = "") -> str:
    """Render an authentic Apple emoji PNG inline (never Linux Noto fallback)."""
    return (
        f'<img src="/tools/instagram/emoji/{code}.png" alt="{alt}" '
        f'style="display:inline-block;width:{size}px;height:{size}px;'
        f'vertical-align:-0.16em;margin:0 2px;object-fit:contain;" />'
    )


def make_reference_slide(topic_label: str, sources: list[tuple[str, str]], note: str = "") -> dict:
    """Mandatory N-1 slide: References & Sources so readers can verify every single claim."""
    compact = len(sources) > 6
    row_pad = "10px 0" if compact else "13px 0"
    org_size = "18px" if compact else "20px"
    desc_size = "17px" if compact else "19px"
    rows_html = "\n".join(
        f"""<div style="display:grid;grid-template-columns:240px 1fr;gap:14px;padding:{row_pad};border-top:1.5px solid rgba(255,255,255,0.14);align-items:baseline;">
          <strong style="font-family:var(--font-display);font-weight:900;font-size:{org_size};color:var(--lane-moto);">{org}</strong>
          <span style="font-size:{desc_size};line-height:1.32;color:#e4ecf4;">{detail}</span>
        </div>"""
        for org, detail in sources
    )
    extra = (
        f'<div class="source-box" style="margin-top:auto;">{note}</div>'
        if note
        else '<div class="source-box" style="margin-top:auto;">Every clickable URL &amp; full calculation is linked live on kakilima-my.vercel.app. Projections &amp; examples are labelled as such.</div>'
    )
    return {
        "name": "references",
        "theme": "t-asphalt",
        "lockup": "References & Sources",
        "pill": topic_label,
        "alt": f"Reference page listing all primary studies, government figures, and news articles cited in this {topic_label} post.",
        "html": f"""
          <div>
            <div class="study-chip"><b>CHECK THE RECEIPTS</b> · Public Sources &amp; Peer-Reviewed Studies</div>
            <h2 class="h-lg" style="color:#fff;margin-top:12px;">References <span class="accent-yellow">&amp; primary sources</span></h2>
            <p class="copy light-sub" style="margin-top:4px;">Don’t take my word for it — every number in this post comes from public data or published research:</p>
          </div>
          <div style="background:#14191f;border-radius:18px;padding:10px 26px;border:2px solid rgba(255,255,255,0.14);flex:1;display:flex;flex-direction:column;justify-content:center;">
            {rows_html}
          </div>
          {extra}
        """,
    }


def make_visit_slide(
    page_name: str,
    url_path: str,
    headline: str,
    blurb: str,
    cards: list[tuple[str, str, str]],
    flap_text: str = "VISIT KAKILIMA",
    theme: str = "t-blue",
) -> dict:
    """Mandatory final slide (N/N) styled in KakiLima's exact site palette & signage."""
    clean_url = f"kakilima-my.vercel.app{url_path}"
    padded = (flap_text.upper() + "              ")[:14]
    flaps = "".join(f"<span>{'&nbsp;' if ch == ' ' else ch}</span>" for ch in padded)
    cols_cls = "grid-2" if len(cards) == 2 else "grid-3"
    card_html = "\n".join(
        f"""<div style="background:#20252b;border-radius:14px;overflow:hidden;display:flex;flex-direction:column;">
          <img src="{img}" alt="{title}" style="width:100%;flex:1;min-height:175px;object-fit:cover;display:block;" />
          <div style="padding:12px 14px;">
            <div style="font-family:var(--font-display);font-weight:900;font-size:21px;color:var(--lane-moto);">{title}</div>
            <div style="font-size:16px;color:#cfd8e3;margin-top:2px;line-height:1.3;">{sub}</div>
          </div>
        </div>"""
        for img, title, sub in cards
    )
    return {
        "name": "visit-more",
        "theme": theme,
        "lockup": "KakiLima",
        "pill": "Visit For More",
        "alt": f"Closing slide in KakiLima's highway-blue and yellow site theme reading 'Visit {page_name} at {clean_url} for more' with 3D previews.",
        "html": f"""
          <div class="road-sign-yellow" style="padding:30px 36px;">
            <div style="font-family:var(--font-display);font-weight:900;font-size:20px;text-transform:uppercase;letter-spacing:0.06em;">
              VISIT {page_name.upper()} FOR MORE
            </div>
            <h2 class="h-lg" style="margin-top:8px;">{headline}</h2>
            <p style="margin-top:10px;font-size:23px;font-weight:700;line-height:1.35;">{blurb}</p>
          </div>
          <div class="card-dark" style="padding:22px 26px;flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:14px;">
            <div class="flaps">{flaps}</div>
            <div class="{cols_cls}" style="gap:14px;flex:1;">
              {card_html}
            </div>
            <div style="display:flex;justify-content:space-between;align-items:center;gap:16px;border-top:2px solid rgba(255,255,255,0.14);padding-top:14px;">
              <div>
                <div style="font-size:17px;font-weight:700;color:var(--lane-moto);text-transform:uppercase;letter-spacing:0.05em;">Visit {page_name} for more →</div>
                <div style="font-family:var(--font-display);font-weight:900;font-size:30px;color:#fff;margin-top:2px;">{clean_url}</div>
              </div>
              <span style="background:var(--lane-moto);color:#14191f;padding:13px 20px;border-radius:12px;font-family:var(--font-display);font-weight:900;font-size:21px;white-space:nowrap;">SAVE &amp; SHARE ★</span>
            </div>
          </div>
        """,
    }
