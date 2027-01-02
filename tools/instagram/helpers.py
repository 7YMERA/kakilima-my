"""Shared builders for Apple emoji graphics, mandatory boxed vertical Reference slides,
site-styled Visit CTA slides, and the full-bleed KakiLima promotional end-card."""


def ae(code: str, size: int = 38, alt: str = "") -> str:
    """Render an authentic Apple emoji PNG inline (never Linux Noto fallback)."""
    return (
        f'<img src="/tools/instagram/emoji/{code}.png" alt="{alt}" '
        f'style="display:inline-block;width:{size}px;height:{size}px;'
        f'vertical-align:-0.16em;margin:0 2px;object-fit:contain;" />'
    )


def make_reference_slide(topic_label: str, sources: list[tuple[str, str]], note: str = "") -> dict:
    """Mandatory N-2 slide: References & Sources in individual stacked boxes.
    Format per owner spec: yellow source/topic title on top, line break beneath,
    details continuing directly below under the yellow title inside its own box.
    """
    n = len(sources)
    if n >= 7:
        gap, pad, title_sz, desc_sz = "10px", "10px 20px", "19px", "17px"
    elif n == 6:
        gap, pad, title_sz, desc_sz = "11px", "12px 22px", "20px", "18px"
    else:
        gap, pad, title_sz, desc_sz = "14px", "16px 24px", "22px", "19.5px"

    boxes_html = "\n".join(
        f"""<div style="background:#14191f;border:2px solid rgba(255,255,255,0.16);border-left:6px solid var(--lane-moto);border-radius:14px;padding:{pad};flex:1;display:flex;flex-direction:column;justify-content:center;gap:4px;">
          <div style="font-family:var(--font-display);font-weight:900;font-size:{title_sz};color:var(--lane-moto);line-height:1.15;">{org}</div>
          <div style="font-size:{desc_sz};line-height:1.32;color:#e6eef7;font-weight:500;">{detail}</div>
        </div>"""
        for org, detail in sources
    )
    extra = (
        f'<div class="source-box" style="margin-top:0;">{note}</div>'
        if note
        else '<div class="source-box" style="margin-top:0;">Every clickable URL &amp; full calculation is linked live on kakilima-my.vercel.app. Projections &amp; examples are labelled as such.</div>'
    )
    return {
        "name": "references",
        "theme": "t-asphalt",
        "lockup": "References & Sources",
        "pill": topic_label,
        "alt": f"Reference page with individually boxed sources (yellow title on top, details below) listing all primary studies, government figures, and news articles cited in this {topic_label} post.",
        "html": f"""
          <div>
            <div class="study-chip"><b>CHECK THE RECEIPTS</b> · Public Sources &amp; Peer-Reviewed Studies</div>
            <h2 class="h-lg" style="color:#fff;margin-top:10px;">References <span class="accent-yellow">&amp; primary sources</span></h2>
            <p class="copy light-sub" style="margin-top:4px;">Don’t take my word for it — every number in this post comes from public data or published research:</p>
          </div>
          <div class="motion" style="display:flex;flex-direction:column;gap:{gap};flex:1;min-height:0;">
            {boxes_html}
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
    """Mandatory N-1 slide styled in KakiLima's exact site palette & signage."""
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
        "alt": f"Closing CTA slide in KakiLima's highway-blue and yellow site theme reading 'Visit {page_name} at {clean_url} for more' with 3D previews.",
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
            <div class="{cols_cls} motion" style="gap:14px;flex:1;">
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


def make_promo_slide() -> dict:
    """Mandatory final slide (N/N): Full-bleed minimalist KakiLima promotional end-card (1080x1350, 4:5).
    Mirrors the clean centered yellow Mind The Train end-card & KakiLima trailer end-card — pure logo,
    bold wordmark, website badge, tagline, and independent disclaimer, with zero header/footer chrome.
    """
    return {
        "name": "promo-kakilima",
        "theme": "t-yellow",
        "full_bleed": True,
        "lockup": "KakiLima",
        "pill": "Promotional End-Card",
        "alt": "Full-bleed KakiLima yellow promotional poster in 4:5 Instagram ratio featuring the centered KakiLima lane logo, bold KakiLima wordmark, cobalt road-sign badge reading kakilima-my.vercel.app, tagline 'Streets Malaysia could have. Dreamed up by Alif Najmi.', and independent concepts disclaimer.",
        "html": """
          <div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:96px 76px 68px;text-align:center;">
            <div style="height:24px;"></div>

            <div style="display:flex;flex-direction:column;align-items:center;">
              <img src="/public/img/logo.svg" alt="KakiLima logo" style="width:176px;height:176px;border-radius:36px;display:block;box-shadow:0 14px 36px rgba(20,25,31,0.18);" />

              <h1 style="font-family:var(--font-display);font-weight:900;font-size:152px;line-height:0.92;letter-spacing:-0.045em;color:#14191f;margin-top:44px;">
                KakiLima
              </h1>

              <div style="margin-top:34px;background:var(--lane-bus);color:#ffffff;padding:18px 40px;border-radius:18px;font-family:var(--font-display);font-weight:900;font-size:40px;letter-spacing:-0.01em;box-shadow:inset 0 0 0 4px var(--lane-bus), inset 0 0 0 8px #ffffff, 0 10px 26px rgba(20,25,31,0.16);">
                kakilima-my.vercel.app
              </div>

              <p style="margin-top:34px;font-family:var(--font-display);font-weight:800;font-size:31px;line-height:1.3;color:#14191f;">
                Streets Malaysia could have. Dreamed up by Alif Najmi.
              </p>
              <p style="margin-top:10px;font-family:var(--font-sans);font-weight:700;font-size:23px;line-height:1.35;color:rgba(20,25,31,0.78);">
                Lintas dengan selamat dan tak harapkan nasib.
              </p>
            </div>

            <div style="display:flex;flex-direction:column;align-items:center;gap:14px;width:100%;">
              <div style="width:160px;height:6px;border-radius:99px;display:grid;grid-template-columns:3.5fr 3.3fr 2fr 2fr;overflow:hidden;box-shadow:0 0 0 2px rgba(20,25,31,0.14);">
                <span style="background:var(--lane-bus);"></span>
                <span style="background:#14191f;"></span>
                <span style="background:var(--lane-bike);"></span>
                <span style="background:#ffffff;"></span>
              </div>
              <p style="font-family:var(--font-sans);font-weight:600;font-size:19px;line-height:1.45;color:rgba(20,25,31,0.82);max-width:860px;">
                Independent concepts, not Prasarana, MRT Corp, KTMB, DBKL or government projects.<br />
                Personal manifesto with public sources &amp; 3D scenes · Nothing gets torn down.
              </p>
            </div>
          </div>
          <div class="lane-ribbon" style="height:16px;"><span></span><span></span><span></span><span></span></div>
        """,
    }
