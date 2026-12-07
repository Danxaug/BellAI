// Progress bar de lectura
window.addEventListener('scroll', () => {
    const bar = document.getElementById('readingProgress');
    if (!bar) return;
    const s = document.body.scrollTop || document.documentElement.scrollTop;
    const h = document.documentElement.scrollHeight - document.documentElement.clientHeight;
    const pct = (s / h) * 100;
    bar.style.setProperty('--progress', pct + '%');
});

// Efecto decode del titulo (usa clase CSS en lugar de style inline)
(function decodeTitle() {
    const el = document.getElementById('articleTitle');
    if (!el) return;
    const final = el.getAttribute('data-text') || el.textContent;
    const chars = '!<>-_\\/[]{}=+*^?#01';
    let frame = 0;
    const queue = final.split('').map((c) => ({
        from: '', to: c,
        start: Math.floor(Math.random() * 20),
        end: Math.floor(Math.random() * 40) + 20,
        char: ''
    }));
    function update() {
        let out = ''; let done = 0;
        for (const q of queue) {
            if (frame >= q.end) { done++; out += q.to; }
            else if (frame >= q.start) {
                if (Math.random() < 0.28 || !q.char) q.char = chars[Math.floor(Math.random() * chars.length)];
                out += '<span class="decode-char">' + q.char + '</span>';
            } else { out += ''; }
        }
        el.innerHTML = out;
        if (done < queue.length) { frame++; requestAnimationFrame(update); }
        else { el.textContent = final; }
    }
    update();
})();