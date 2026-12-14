"""The shared Export modal (v1.24.11+) on the penguins example, light and dark, 2x.

Needs `depictio local up --examples penguins` with DEPICTIO_STATIC_EXPORT_ENABLED and
DEPICTIO_NOTEBOOK_EXPORT_ENABLED set to true:

    BASE_URL=http://127.0.0.1:8168 python dev/capture_export_modal.py

Writes docs/images/features/offline-exports/static_export_window_{light,dark}.webp.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import capture_guides as cg  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "docs" / "images" / "features" / "offline-exports"
DASH = "/dashboard/6824cb3b89d2b72169309738"

with sync_playwright() as p:
    browser = p.chromium.launch()
    for theme in ("light", "dark"):
        ctx = browser.new_context(viewport=cg.VIEWPORT, device_scale_factor=2)
        ctx.add_init_script(cg.SETUP % theme + "try{localStorage.setItem('depictio.coach.v1', JSON.stringify({welcomeSeen:true,tipsOff:true,chapters:{}}));localStorage.setItem('depictio-dock-intro-seen','1')}catch(e){}")
        page = ctx.new_page()
        cg.goto(page, DASH, settle=8000)
        page.get_by_role("button", name="Settings", exact=True).first.click()
        page.wait_for_timeout(1500)
        cg.dialog(page).get_by_text("Export", exact=True).first.click()
        page.wait_for_timeout(1500)
        page.get_by_text("Export dashboard…").click()
        page.wait_for_timeout(6000)
        target = cg.modal(page)
        try:
            cg.save(target.screenshot(), OUT / f"static_export_window_{theme}.webp")
        except ValueError:
            pass  # saved; only its relative-path print fails outside docs/images
        ctx.close()
    browser.close()
