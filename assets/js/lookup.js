// Treat input as plain text. Search both languages without sending queries to a server.
(() => {
  const box = document.querySelector('.lookup');
  const input = box.querySelector('input');
  const hits = box.querySelector('#hits');
  const status = box.querySelector('[role=status]');
  const msg = box.dataset;
  const normalize = s => s.normalize('NFKC').toLowerCase();
  const lang = document.documentElement.lang;
  let index, pending;
  async function search() {
    const query = normalize(input.value).trim();
    hits.replaceChildren();
    if (!query) { status.textContent = msg.scope; return; }
    if (!index) {
      status.textContent = msg.loading;
      try {
        pending ||= fetch(msg.index).then(r => {
          if (!r.ok) throw Error(r.status);
          return r.json();
        }).then(data => data.map(item => ({
          ...item, fields: [item.title,item.tags,item.topics,item.text].map(normalize)
        })));
        index = await pending;
      } catch {
        pending = null;
        if (input.value.trim()) status.textContent = msg.error;
        return;
      }
      if (query !== normalize(input.value).trim()) return;
    }
    const terms = query.split(/\s+/);
    const matches = [];
    for (const item of index) {
      const weights = terms.map(term => item.fields.findIndex(f => f.includes(term)));
      if (weights.includes(-1)) continue;
      const score = weights.reduce((n, i) => n + [10,6,4,1][i], item.lang === lang ? 1 : 0);
      matches.push({ item, score });
    }
    status.textContent = matches.length ? (lang === 'zh' ? '找到 ' + matches.length + ' 项' :
      matches.length + (matches.length === 1 ? ' result' : ' results')) : msg.empty;
    const fragment = document.createDocumentFragment();
    for (const {item} of matches.sort((a,b) => b.score - a.score)) {
      const link = document.createElement('a');
      link.href = item.url;
      link.lang = item.lang;
      const title = document.createElement('strong');
      title.textContent = item.title;
      link.append(title);
      const paragraph = document.createElement('p');
      const start = Math.max(0, item.fields[3].indexOf(terms[0]) - 30);
      paragraph.textContent = (start ? '…' : '') + item.text.slice(start,start+135)
        + (start+135 < item.text.length ? '…' : '');
      link.append(paragraph);
      fragment.append(link);
    }
    hits.replaceChildren(fragment);
  }
  input.addEventListener('input', search);
  window.addEventListener('pageshow', search);
})();
