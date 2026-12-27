function register_table_head(table) {
    const box = table.parentElement;
    const strip = document.createElement('div');
    strip.className = 'table-head';
    strip.tabIndex = -1;
    strip.setAttribute('aria-hidden', 'true');

    function copy_head() {
        const copy = table.cloneNode();
        copy.removeAttribute('id');
        copy.append(table.tHead.cloneNode(true), document.createElement('tbody'));
        copy.style.width = `${table.getBoundingClientRect().width}px`;
        const cells = table.tHead.rows[0].cells;
        Array.from(copy.tHead.rows[0].cells).forEach((cell, i) => {
            cell.style.width = `${cells[i].getBoundingClientRect().width}px`;
        });
        const controls = table.tHead.querySelectorAll('a, [tabindex]');
        copy.querySelectorAll('a, [tabindex]').forEach((control, i) => {
            control.tabIndex = -1;
            control.classList.toggle('focus', controls[i].matches(':focus-visible'));
        });
        strip.replaceChildren(copy);
        strip.scrollLeft = box.scrollLeft;
    }

    const followed = new Map();

    function follow(from, to) {
        from.addEventListener('scroll', () => {
            if (from.scrollLeft === followed.get(from))
                return;
            followed.delete(from);
            to.scrollLeft = from.scrollLeft;
            followed.set(to, to.scrollLeft);
        });
    }

    follow(box, strip);
    follow(strip, box);

    strip.addEventListener('click', event => {
        const cell = event.target.closest('th');
        if (cell && !event.target.closest('a'))
            $(table.tHead.rows[0].cells[cell.cellIndex]).trigger('sort');
    });

    copy_head();
    box.before(strip);
    const resizes = new ResizeObserver(copy_head);
    for (const cell of table.tHead.rows[0].cells)
        resizes.observe(cell, {box: 'border-box'});
    new MutationObserver(copy_head).observe(table.tHead, {attributes: true, childList: true, subtree: true});
    table.tHead.addEventListener('focusin', copy_head);
    table.tHead.addEventListener('focusout', copy_head);
}
