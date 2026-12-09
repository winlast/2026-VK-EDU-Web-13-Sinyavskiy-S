(() => {
    const form = document.querySelector('[data-suggestions-url]');
    if (!form) return;

    const input = form.elements.q;
    const list = form.querySelector('#search-suggestions');
    let timer;
    let pending;

    function clear() {
        clearTimeout(timer);
        pending?.abort();
        list.replaceChildren();
        list.hidden = true;
    }

    async function suggest(term) {
        const url = new URL(form.dataset.suggestionsUrl, location.origin);
        url.searchParams.set('q', term);
        const controller = new AbortController();
        pending = controller;
        try {
            const response = await fetch(url, {signal: controller.signal});
            if (!response.ok) return;
            const data = await response.json();
            if (controller.signal.aborted) return;

            for (const question of data.questions) {
                const row = document.createElement('li');
                row.className = 'list-group-item p-0';
                const link = document.createElement('a');
                link.className = 'd-block px-3 py-2';
                link.href = question.url;
                link.textContent = question.title;
                row.append(link);
                list.append(row);
            }
            list.hidden = !list.childElementCount;
        } catch (error) {
            if (error.name !== 'AbortError') list.hidden = true;
        }
    }

    input.addEventListener('input', () => {
        clear();
        const term = input.value.trim();
        if (term.length >= 2) timer = setTimeout(() => suggest(term), 300);
    });
    form.addEventListener('keydown', event => {
        if (event.key === 'Escape') clear();
    });
    document.addEventListener('click', event => {
        if (!form.contains(event.target)) clear();
    });
})();
