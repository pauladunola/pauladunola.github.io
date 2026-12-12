/* Progressive enhancement: all publications are readable without JavaScript. */
const tools = document.getElementById('publication-tools');
if (tools) {
  const search = document.getElementById('publication-search');
  const year = document.getElementById('publication-year');
  const groups = [...document.querySelectorAll('[data-publication-group]')];
  const count = document.getElementById('publication-count');
  const empty = document.getElementById('no-publications');
  const normal = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  function filter() {
    const words = normal(search.value).trim().split(/\s+/).filter(Boolean);
    let total = 0;
    for (const group of groups) {
      let n = 0;
      for (const paper of group.querySelectorAll('.paper')) {
        const visible = (!year.value || paper.dataset.year === year.value) && words.every(w => normal(paper.textContent).includes(w));
        paper.hidden = !visible;
        if (visible) n++;
      }
      group.hidden = n === 0;
      total += n;
    }
    empty.hidden = total > 0;
    count.textContent = `${total} publication${total === 1 ? '' : 's'}`;
  }
  search.addEventListener('input', filter);
  year.addEventListener('change', filter);
  tools.addEventListener('submit', event => event.preventDefault());
  document.getElementById('clear-search').addEventListener('click', () => {
    search.value = ''; year.value = ''; filter(); search.focus();
  });
  tools.hidden = false;
  filter();
}
