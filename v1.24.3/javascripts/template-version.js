/* Template pages ship one generated reference partial per pipeline version.
   Rendering them as tabs put every version's headings in the table of contents
   three times over; a dropdown at the top of the page keeps one block visible
   and hides the table-of-contents entries belonging to the others, so the
   contents match what is on screen.

   The selected version is carried by the URL as ?version=<value>, read on load
   and rewritten on every change, so a link shares the version. The value is
   checked against the dropdown's own options; an unknown one is ignored.
   template-showcase.js follows the same select for the live dashboard.

   navigation.instant is on, so the wiring runs on every page swap through
   document$ rather than once on DOMContentLoaded. */
const VERSION_PARAM = 'version';
const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
// ISO date (YYYY-MM-DD) to "4 Nov 2026", without a Date object so the zone cannot shift the day.
const formatDate = (iso) => {
  const [y, m, d] = iso.split('-').map(Number);
  return `${d} ${MONTHS[m - 1]} ${y}`;
};

function initTemplateVersionPicker() {
  const select = document.querySelector('.tpl-version-select');
  if (!select) return;
  const blocks = Array.from(document.querySelectorAll('.tpl-version-block'));
  if (!blocks.length) return;

  // Heading ids per block, resolved once: the partials are large and the
  // selection changes far more often than the page is built.
  const headingIds = new Map(
    blocks.map((block) => [
      block,
      Array.from(block.querySelectorAll('[id]')).map((el) => el.id),
    ]),
  );

  // The table of contents is rendered twice, once for the sidebar and once for
  // the drawer, so every id matches two entries. navigation.instant also
  // rewrites the hrefs to absolute URLs, hence matching on `hash`.
  const tocItems = (id) =>
    Array.from(document.querySelectorAll('.md-nav--secondary a'))
      .filter((link) => link.hash === `#${id}`)
      .map((link) => link.closest('.md-nav__item'))
      .filter(Boolean);

  const badge = document.querySelector('.tpl-version-badge');
  const latest = select.closest('.tpl-version-pick')?.dataset.latest;

  // The picker selects the pipeline version; the template's own revision
  // (template.version) comes from the generated partial of that version.
  const pick = select.closest('.tpl-version-pick');
  let rev = pick?.querySelector('.tpl-template-rev');
  if (pick && !rev) {
    rev = document.createElement('span');
    rev.className = 'tpl-template-rev';
    rev.title = "The template's own revision, not the pipeline's";
    pick.appendChild(rev);
  }
  let upd = pick?.querySelector('.tpl-template-upd');
  if (pick && !upd) {
    upd = document.createElement('span');
    upd.className = 'tpl-template-upd';
    upd.title = 'Last change to this template in the depictio repository';
    pick.appendChild(upd);
  }

  const apply = () => {
    if (badge) badge.hidden = select.value !== latest;
    blocks.forEach((block) => {
      const hidden = block.dataset.version !== select.value;
      block.hidden = hidden;
      const meta = block.querySelector('[data-template-version]');
      const version = meta?.dataset.templateVersion;
      const updated = meta?.dataset.templateUpdated;
      if (!hidden && rev) {
        rev.textContent = version ? `Template ${version}` : '';
        rev.hidden = !version;
      }
      if (!hidden && upd) {
        upd.textContent = updated ? `Updated ${formatDate(updated)}` : '';
        upd.hidden = !updated;
      }
      headingIds.get(block).forEach((id) => {
        tocItems(id).forEach((item) => {
          item.hidden = hidden;
        });
      });
    });
  };

  // Pre-select the version named by the URL. Runs before template-showcase.js
  // reads the select (scripts subscribe to document$ in mkdocs.yml order).
  const wanted = new URLSearchParams(location.search).get(VERSION_PARAM);
  if (wanted && Array.from(select.options).some((opt) => opt.value === wanted)) {
    select.value = wanted;
  }

  select.addEventListener('change', () => {
    apply();
    // replaceState, never location.search: no reload and no history entry.
    // The hash is kept so a table-of-contents anchor survives.
    const url = new URL(location.href);
    url.searchParams.set(VERSION_PARAM, select.value);
    history.replaceState(history.state, '', url);
  });
  apply();
}

if (typeof document$ !== 'undefined') {
  document$.subscribe(initTemplateVersionPicker);
} else {
  document.addEventListener('DOMContentLoaded', initTemplateVersionPicker);
}
