(() => {
    const list = document.querySelector('#answer-list');
    if (!list || typeof Centrifuge === 'undefined') return;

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
        if (document.getElementById(id)) return;
        const notice = document.querySelector('#new-answer');
        if (list.dataset.page !== '1') {
            notice.hidden = false;
            return;
        }

        try {
            const response = await fetch(data.url, {cache: 'no-store', mode: 'same-origin'});
            if (!response.ok) throw new Error('Ответ недоступен');
            const html = new DOMParser().parseFromString(await response.text(), 'text/html');
            const answer = html.getElementById(id);
            if (!answer || document.getElementById(id)) return;

            list.querySelector('#no-answers')?.remove();
            list.prepend(answer);
            const count = document.querySelector('#answer-count');
            count.textContent = Number(count.textContent) + 1;
        } catch {
            notice.hidden = false;
        }
    });
    subscription.subscribe();
    connection.connect();
})();
