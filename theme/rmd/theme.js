/* Current menu item, and the arrows and "Read more" on the reviews. */
document.querySelectorAll('.rmd-header .wp-block-navigation a, .rmd-foot nav a').forEach(function (a) {
	if (new URL(a.href).pathname === location.pathname) {
		(a.closest('li') || a).classList.add('is-current');
	}
});
document.querySelectorAll('.rmd-reviews').forEach(function (row) {
	var wrap = document.createElement('div');
	wrap.className = 'rmd-carousel';
	row.parentNode.insertBefore(wrap, row);
	wrap.appendChild(row);
	var arrows = [['prev', '\u2039', -1, 'Previous reviews'], ['next', '\u203a', 1, 'More reviews']].map(function (d) {
		var b = document.createElement('button');
		b.type = 'button';
		b.className = 'rmd-arrow ' + d[0];
		b.textContent = d[1];
		b.setAttribute('aria-label', d[3]);
		b.onclick = function () { row.scrollBy({ left: d[2] * row.firstElementChild.offsetWidth, behavior: 'smooth' }); };
		wrap.appendChild(b);
		return b;
	});
	function update() {
		arrows[0].disabled = row.scrollLeft < 5;
		arrows[1].disabled = row.scrollLeft + row.clientWidth > row.scrollWidth - 5;
	}
	row.addEventListener('scroll', update, { passive: true });
	update();
	row.querySelectorAll('.rmd-quote').forEach(function (q) {
		if (q.scrollHeight <= q.clientHeight + 1) return;
		var more = document.createElement('button');
		more.type = 'button';
		more.className = 'rmd-more';
		more.textContent = 'Read more';
		more.onclick = function () {
			more.textContent = q.parentNode.classList.toggle('is-open') ? 'Hide' : 'Read more';
		};
		q.after(more);
	});
});
