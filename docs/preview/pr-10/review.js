'use strict';
const modes = ['current', 'proposed', 'compare'];
const $ = id => document.getElementById(id);
let release;
let md;
function route() {
    const [id, mode, filter] = location.hash.slice(1).split('/').filter(Boolean);
    return { doc: release.documents.find(d => d.id === id) || release.documents[0], mode: modes.includes(mode) ? mode : 'compare', only: filter === 'changes' };
}
function url(id, mode, only) { return `#/${id}/${mode}${mode === 'compare' && only ? '/changes' : ''}`; }
function render() {
    const {doc, mode, only} = route();
    $('document-title').textContent = doc.title;
    document.title = `${doc.title} — Draft review`;
    $('documents').replaceChildren(...release.documents.map(d => {
        const a = document.createElement('a');
        const title = document.createElement('span');
        title.className = 'nav-title';
        title.textContent = d.title;
        const added = d.changes.filter(c => c.kind === 'added').length;
        const removed = d.changes.filter(c => c.kind === 'removed').length;
        const counts = document.createElement('span');
        counts.className = 'nav-counts';
        counts.setAttribute('aria-label', `${added} added and ${removed} removed comparison blocks`);
        counts.title = 'Number of highlighted comparison blocks (not lines or words)';
        for (const [kind, value, sign] of [['added', added, '+'], ['removed', removed, '−']]) {
            const count = document.createElement('span');
            count.className = `nav-count ${kind}`;
            count.textContent = `${sign}${value}`;
            count.setAttribute('aria-hidden', 'true');
            counts.append(count);
        }
        a.append(title, counts);
        a.href = url(d.id, mode, only);
        if (d.id === doc.id) a.setAttribute('aria-current', 'page');
        return a;
    }));
    document.querySelectorAll('[data-mode]').forEach(button => {
        button.setAttribute('aria-pressed', String(button.dataset.mode === mode));
        button.onclick = () => { location.hash = url(doc.id, button.dataset.mode, only); };
    });
    $('filter').hidden = mode !== 'compare';
    $('only-changes').checked = only;
    $('only-changes').onchange = e => { location.hash = url(doc.id, mode, e.target.checked); };
    const content = $('content');
    content.replaceChildren();
    if (mode !== 'compare') {
        $('context').textContent = mode === 'current' ? 'Complete baseline document (pinned to the release source revision).' : 'Complete proposed document — not in effect.';
        content.innerHTML = md.render(doc[mode]);
        return;
    }
    $('context').textContent = 'Red = removed; green = added. Comparison is by Markdown block; changed tables are shown in full.';
    for (const change of doc.changes) {
        if (only && change.kind === 'same') continue;
        const section = document.createElement('section');
        if (change.kind !== 'same') {
            section.className = `diff ${change.kind}`;
            const label = document.createElement('div');
            label.className = 'diff-label';
            label.textContent = change.kind === 'added' ? '+ Added' : '− Removed';
            section.append(label);
        }
        const body = document.createElement('div');
        body.className = 'diff-body';
        body.innerHTML = md.render(change.text);
        section.append(body);
        content.append(section);
    }
}
async function initialize() {
    try {
        if (!window.markdownit) throw new Error('Markdown renderer unavailable');
        md = window.markdownit({html: false});
        const response = await fetch('release.json', {cache: 'no-cache'});
        if (!response.ok) throw new Error('Snapshot unavailable');
        release = await response.json();
        if (release.status !== 'draft' || !release.documents.length) throw new Error('Invalid draft snapshot');
        for (const [label, sha] of Object.entries(release.sources)) {
            const a = document.createElement('a');
            a.href = `https://github.com/desktop-commander/legal/commit/${sha}`;
            a.textContent = `${label}: ${sha.slice(0, 12)}`;
            $('sources').append(a);
        }
        window.addEventListener('hashchange', render);
        render();
    } catch (error) {
        $('document-title').textContent = 'Review unavailable';
        $('content').textContent = 'Could not load the proposed legal documents. Refresh or consult the linked pull requests.';
        console.error(error);
    }
}
initialize();
