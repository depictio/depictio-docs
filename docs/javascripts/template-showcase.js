/* Template pages embed the template's live dashboard from
   showcases.depictio.embl.org. Templates with several showcase runs (viralrecon
   Illumina and Nanopore, the variantbenchmarking categories) get one button per
   run; a click repoints the iframe and the Open link.

   The version dropdown (template-version.js) can name a dashboard per version
   with data-showcase on an <option>, as a full URL or a bare dashboard id. The
   frame, the Open link and the label follow the selected version. A version
   without one keeps the dashboard on screen and the label says which version
   that dashboard shows. Pages without data-showcase are left untouched.

   navigation.instant is on, so the wiring runs on every page swap through
   document$ rather than once on DOMContentLoaded.

   When the showcase server cannot be reached, the frame gives way to the
   page's first dashboard screenshot. The probe fetches the viewer's 1 KB index
   page in no-cors mode: any HTTP answer resolves (opaque), a dead host rejects.
   It used to load the 320 KB favicon, which could miss the timeout on a slow
   link and flip a live showcase to the screenshot. */
const PROBE_TIMEOUT_MS = 12000;
const SHOWCASE_BASE = 'https://showcases.depictio.embl.org/dashboard/';
const LABEL = 'Live showcase';

// data-showcase is a full URL or a dashboard id.
const showcaseUrl = (value) => (/^https?:\/\//.test(value) ? value : SHOWCASE_BASE + value);

function probeShowcase(src) {
  const ctrl = new AbortController();
  const timer = setTimeout(() => ctrl.abort(), PROBE_TIMEOUT_MS);
  return fetch(new URL('/dashboard/', src).href, { mode: 'no-cors', cache: 'no-store', signal: ctrl.signal })
    .then(() => true, () => false)
    .finally(() => clearTimeout(timer));
}

function showScreenshot(box, frame) {
  const shots = [...document.querySelectorAll('.tpl-shot img')];
  const light = shots.find((img) => img.getAttribute('src').endsWith('#only-light'));
  const dark = shots.find((img) => img.getAttribute('src').endsWith('#only-dark'));
  const picks = light || dark ? [light, dark].filter(Boolean) : shots.slice(0, 1);
  if (!picks.length) return;
  const fallback = document.createElement('div');
  fallback.className = 'tpl-showcase-fallback';
  picks.forEach((img) => {
    const copy = img.cloneNode();
    copy.removeAttribute('loading');
    fallback.appendChild(copy);
  });
  frame.replaceWith(fallback);
  box.classList.add('is-offline');
  box.querySelector('.tpl-showcase-label').textContent = 'Showcase offline, screenshot';
}

// Keeps the frame, the Open link and the label in step with the version select.
function followVersion(box, frame, open, select) {
  const options = Array.from(select.options).filter((opt) => opt.dataset.showcase);
  if (!options.length) return;
  const label = box.querySelector('.tpl-showcase-label');
  const name = (box.querySelector('.tpl-showcase-meta')?.textContent || '')
    .split(',')[0]
    .trim()
    .split('/')
    .pop();
  const urlOf = (opt) => showcaseUrl(opt.dataset.showcase);

  // The version whose dashboard is on screen, if the frame shows one of them
  // (a scenario picked with the run buttons is none).
  const shownVersion = () => options.find((opt) => urlOf(opt) === frame.src)?.value;

  const update = () => {
    if (box.classList.contains('is-offline')) return;
    const opt = select.selectedOptions[0];
    if (opt?.dataset.showcase) {
      const src = urlOf(opt);
      if (frame.src !== src) {
        frame.src = src;
        // A pinned dashboard replaces any scenario picked with the run buttons.
        box.querySelectorAll('.tpl-showcase-run').forEach((b) => b.classList.remove('is-active'));
      }
      open.href = src;
      label.textContent = `${LABEL} \u00b7 ${name} ${opt.value}`;
    } else {
      const shown = shownVersion();
      label.textContent = shown ? `${LABEL} \u00b7 shows ${shown}` : LABEL;
    }
  };

  select.addEventListener('change', update);
  update();
}

function initTemplateShowcase() {
  const select = document.querySelector('.tpl-version-select');
  document.querySelectorAll('.tpl-showcase').forEach((box) => {
    const frame = box.querySelector('.tpl-showcase-frame');
    const open = box.querySelector('.tpl-showcase-open');
    if (select) followVersion(box, frame, open, select);
    // After followVersion: the probe must use the src in effect now.
    probeShowcase(frame.src).then((ok) => ok || showScreenshot(box, frame));
    box.querySelectorAll('.tpl-showcase-run').forEach((btn) => {
      btn.addEventListener('click', () => {
        box.querySelectorAll('.tpl-showcase-run').forEach((b) => b.classList.remove('is-active'));
        btn.classList.add('is-active');
        frame.src = btn.dataset.src;
        open.href = btn.dataset.src;
        // The label named a version's dashboard; the scenario is another one.
        if (!box.classList.contains('is-offline')) {
          box.querySelector('.tpl-showcase-label').textContent = LABEL;
        }
      });
    });
  });
}

if (typeof document$ !== 'undefined') {
  document$.subscribe(initTemplateShowcase);
} else {
  document.addEventListener('DOMContentLoaded', initTemplateShowcase);
}
