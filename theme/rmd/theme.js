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
/* Phone menu: logo, phone box and Facebook as on the old site, and Services folded until tapped. */
(function () {
	var box = document.querySelector('.rmd-header .wp-block-navigation__responsive-container-content');
	if (!box) return;
	var logo = document.querySelector('.rmd-header .rmd-logo').cloneNode(true);
	var call = document.createElement('a');
	call.className = 'rmd-menu-phone';
	call.href = 'tel:361-212-7252';
	call.textContent = '(361) 212-7252';
	var fb = document.querySelector('.rmd-fb').cloneNode(true);
	logo.classList.add('rmd-menu-extra');
	call.classList.add('rmd-menu-extra');
	fb.classList.add('rmd-menu-extra');
	box.prepend(logo, call);
	box.append(fb);
	var sub = box.querySelector('.wp-block-navigation-submenu');
	if (!sub) return;
	var toggle = document.createElement('button');
	toggle.type = 'button';
	toggle.className = 'rmd-fold rmd-menu-extra';
	toggle.textContent = '\u25be';
	toggle.setAttribute('aria-label', 'Show services');
	toggle.setAttribute('aria-expanded', 'false');
	toggle.onclick = function () { toggle.setAttribute('aria-expanded', sub.classList.toggle('is-unfolded')); };
	sub.querySelector('a').after(toggle);
})();

/* The header stays at the top once you scroll to it, a little shorter, as on the old site. */
(function () {
	var header = document.querySelector('.rmd-header');
	if (!header) return;
	var holder = document.createElement('div');
	header.parentNode.insertBefore(holder, header);
	function stick() {
		var stuck = holder.getBoundingClientRect().top < 0;
		if (stuck && !header.classList.contains('is-stuck')) holder.style.height = header.offsetHeight + 'px';
		if (!stuck) holder.style.height = '';
		header.classList.toggle('is-stuck', stuck);
	}
	window.addEventListener('scroll', stick, { passive: true });
	stick();
})();
