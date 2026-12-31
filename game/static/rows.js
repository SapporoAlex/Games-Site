// Arrow buttons for the sideways-scrolling rows on the home page.
document.querySelectorAll('.row-frame').forEach(frame => {
    const track = frame.querySelector('.row-track');
    const left = frame.querySelector('.row-arrow--left');
    const right = frame.querySelector('.row-arrow--right');

    function refresh() {
        left.hidden = track.scrollLeft < 5;
        right.hidden = track.scrollLeft + track.clientWidth > track.scrollWidth - 5;
    }

    left.addEventListener('click', () => track.scrollBy({ left: -track.clientWidth * 0.8, behavior: 'smooth' }));
    right.addEventListener('click', () => track.scrollBy({ left: track.clientWidth * 0.8, behavior: 'smooth' }));
    track.addEventListener('scroll', refresh, { passive: true });
    window.addEventListener('resize', refresh);
    window.addEventListener('load', refresh);
    refresh();
});
