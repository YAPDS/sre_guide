const menus = [...document.querySelectorAll('.dropdown')];
const side = document.querySelector('#side');
const toggle = document.querySelector('#open-menu');
const dialog = document.querySelector('#finder');
const field = dialog.querySelector('input');
const filter = dialog.querySelector('select');
const results = dialog.querySelector('.results');
let pages;

const commentThread = document.querySelector('#comment-thread');
if (commentThread) {
  const commentToggle = document.querySelector('#comment-toggle');
  const commentLoading = document.querySelector('#comment-loading');
  const commentError = document.querySelector('#comment-error');
  const commentScript = commentThread.querySelector('script');
  let commentTimeout;
  const finishCommentLoading = failed => {
    clearTimeout(commentTimeout);
    commentLoading.hidden = true;
    commentError.hidden = !failed;
  };
  commentScript.addEventListener('error', () => finishCommentLoading(true));
  addEventListener('message', event => {
    if (event.origin !== 'https://utteranc.es' || event.data?.type !== 'resize' || !(event.data.height > 0)) return;
    const frame = commentThread.querySelector('.utterances-frame');
    if (frame && event.source === frame.contentWindow) finishCommentLoading(false);
  });
  const setCommentsOpen = open => {
    commentThread.hidden = !open;
    commentToggle.setAttribute('aria-expanded', open);
    if (open && !commentLoading.hidden) {
      commentTimeout ??= setTimeout(() => finishCommentLoading(true), 15000);
    }
  };
  commentToggle.addEventListener('click', () => setCommentsOpen(commentThread.hidden));
  document.querySelector('#comment-jump').addEventListener('click', event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    setCommentsOpen(true);
    requestAnimationFrame(() => commentToggle.focus({preventScroll:true}));
  });
  const openCommentLink = () => {
    if (location.hash === '#comments') setCommentsOpen(true);
  };
  addEventListener('hashchange', openCommentLink);
  openCommentLink();
  if (new URLSearchParams(location.search).has('utterances')) setCommentsOpen(true);
}

function showSide(open) {
  if (!side) return;
  side.classList.toggle('open', open);
  toggle.setAttribute('aria-expanded', open);
  if (open) revealCurrent();
}
function revealCurrent() {
  const active = side?.querySelector('[aria-current]');
  if (active) side.scrollTop = active.offsetTop - side.clientHeight / 3;
}
const languages = document.querySelectorAll('.dropdown a[lang]');
languages.forEach(a => a.addEventListener('click', () => {a.hash = location.hash;}));
toggle?.addEventListener('click', () => showSide(!side.classList.contains('open')));
revealCurrent();
document.addEventListener('click', e => {
  for (const menu of menus) if (!menu.contains(e.target)) menu.open = false;
  if (!side?.contains(e.target) && e.target !== toggle) showSide(false);
});
document.querySelectorAll('.chapters').forEach(section => {
  const button = section.querySelector('.expand');
  const groups = [...section.querySelectorAll('details')];
  const expanded = () => groups.every(g => g.open);
  const update = () => button.textContent = expanded() ? button.dataset.less : button.dataset.all;
  groups.forEach(g => g.addEventListener('toggle', update));
  button.onclick = () => {
    const open = !expanded();
    groups.forEach(g => g.open = open);
  };
  update();
});

async function search() {
  dialog.showModal();
  field.focus();
  field.select();
  if (!pages) {
    try {
      const response = await fetch(dialog.dataset.url);
      if (!response.ok) throw Error(response.status);
      pages = (await response.json()).map(p => ({...p, match:p.body.toLowerCase()}));
    } catch {
      results.textContent = dialog.dataset.failed;
      return;
    }
  }
  renderResults();
}
function renderResults() {
  if (!pages) return;
  const query = field.value.trim().toLowerCase();
  const matches = [];
  for (const page of pages) {
    if (filter.value && filter.value !== page.book) continue;
    const titleHit = page.title.toLowerCase().includes(query);
    const start = page.match.indexOf(query);
    if (titleHit || start >= 0) matches.push({page,start,titleHit});
  }
  matches.sort((a,b) => b.titleHit - a.titleHit);
  results.replaceChildren();
  for (const {page,start} of matches.slice(0,40)) {
    const link = document.createElement('a');
    link.href = page.url;
    link.textContent = page.title;
    const preview = document.createElement('small');
    const from = Math.max(0,start-45);
    preview.textContent = (from ? '…' : '') + page.body.slice(from,from+145);
    link.append(preview);
    results.append(link);
  }
  if (!matches.length) results.textContent = dialog.dataset.empty;
  results.scrollTop = 0;
}
document.querySelector('#search').onclick = search;
dialog.querySelector('button').onclick = () => dialog.close();
field.oninput = filter.onchange = renderResults;
field.onkeydown = e => {
  if (e.key === 'Enter') results.querySelector('a')?.click();
  if (e.key === 'ArrowDown') { e.preventDefault(); results.querySelector('a')?.focus(); }
};
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') {
    showSide(false);
    menus.forEach(m => m.open=false);
  }
  if (e.key === '/' && !dialog.open && !e.metaKey && !e.ctrlKey) {
    e.preventDefault();
    search();
  }
});
const anchors = [...document.querySelectorAll('.toc a')];
const headings = anchors.map(a => document.getElementById(decodeURIComponent(a.hash.slice(1))));
if (anchors.length) {
  let previous;
  function highlight() {
    let current = 0;
    headings.forEach((el,i) => { if (el && el.getBoundingClientRect().top < 135) current=i; });
    if (current === previous) return;
    anchors[previous]?.classList.remove('active');
    anchors[current].classList.add('active');
    previous = current;
  }
  addEventListener('scroll', highlight, {passive:true});
  highlight();
}
