(() => {
    const list = document.querySelector('#answer-list');
    if (!list || typeof Centrifuge === 'undefined') return;

    const pageSize = Number(list.dataset.pageSize);
    const count = document.querySelector('#answer-count');
    const pagination = document.querySelector('#answer-pagination');
    const inserted = new Set();

    async function readHtml(url) {
        const response = await fetch(url, {cache: 'no-store', mode: 'same-origin'});
        if (!response.ok) throw new Error('Ответы недоступны');
        return new DOMParser().parseFromString(await response.text(), 'text/html');
    }

    const endpoint = new URL(list.dataset.websocketUrl, location.href);
    if (endpoint.protocol === 'http:') endpoint.protocol = 'ws:';
    if (endpoint.protocol === 'https:') endpoint.protocol = 'wss:';
    const connection = new Centrifuge(endpoint.href, {
        getToken: async () => {
            const response = await fetch(list.dataset.tokenUrl, {cache: 'no-store'});
            if (!response.ok) throw new Error('Не удалось подключить обновления');
            return (await response.json()).token;
        },
    });
    const subscription = connection.newSubscription(list.dataset.channel);
    subscription.on('publication', async ({data}) => {
        if (!Number.isInteger(data.answer_id)) return;
        const id = 'answer-' + data.answer_id;
        if (inserted.has(id) || document.getElementById(id)) return;
        const notice = document.querySelector('#new-answer');
        if (list.dataset.page !== '1') {
            notice.hidden = false;
            return;
        }

        try {
            const html = await readHtml(data.url);
            const answer = html.getElementById(id);
            if (!answer || inserted.has(id) || document.getElementById(id)) return;

            list.querySelector('#no-answers')?.remove();
            list.prepend(answer);
            inserted.add(id);
            const total = Number(count.textContent) + 1;
            count.textContent = total;
            for (const extra of [...list.children].slice(pageSize)) extra.remove();

            if (Math.ceil(total / pageSize) > Number(pagination.dataset.pages)) {
                const page = await readHtml(location.href);
                const fresh = page.getElementById('answer-pagination');
                if (fresh && Number(fresh.dataset.pages) > Number(pagination.dataset.pages)) {
                    pagination.replaceChildren(...fresh.childNodes);
                    pagination.dataset.pages = fresh.dataset.pages;
                }
            }
        } catch {
            notice.hidden = false;
        }
    });
    subscription.subscribe();
    connection.connect();
})();
