/**
 * Theme toggle: light/dark with persistence.
 * - Uses data-theme attribute on <html>
 * - Persists to localStorage 'theme'
 * - Defaults to the dark operational theme
 */
function applyTheme(theme) {
	const root = document.documentElement;
	root.setAttribute('data-theme', theme);
	const input = document.getElementById('theme-toggle');
	if (input && input.type === 'checkbox') {
		// Checked = dark mode (ON)
		input.checked = (theme === 'dark');
		input.setAttribute('aria-checked', input.checked ? 'true' : 'false');
		input.parentElement?.setAttribute('title', theme === 'dark' ? 'Switch to light mode' : 'Switch to dark mode');
		input.parentElement?.setAttribute('aria-label', theme === 'dark' ? 'Switch to light mode' : 'Switch to dark mode');
	}
	// Update label highlight state
	document.querySelectorAll('.theme-toggle-wrap').forEach(function(wrap){
		if (theme === 'dark') wrap.classList.add('is-dark');
		else wrap.classList.remove('is-dark');
	});
	// Switch logo based on theme
	const logo = document.getElementById('navbar-logo');
	if (logo) {
		logo.src = theme === 'dark'
			? '/static/images/mUNiverse_Logo-removebg-preview.png'
			: '/static/images/mUNiverse_Logo_Light-removebg.png';
	}
	// Switch hero logo based on theme (for non-authenticated homepage)
	const heroLogo = document.getElementById('home-hero-logo');
	if (heroLogo) {
		heroLogo.src = theme === 'dark'
			? '/static/images/mUNiverse_Logo-removebg-preview.png'
			: '/static/images/mUNiverse_Logo_Light-removebg.png';
	}
}

function initThemeToggle() {
	let theme = localStorage.getItem('theme');
	if (!theme) {
		// Default to the dark operational theme.
		theme = 'dark';
	}
	applyTheme(theme);
	try { localStorage.setItem('theme', theme); } catch (_) {}

	const input = document.getElementById('theme-toggle');
	if (input) {
		input.addEventListener('change', () => {
			const next = input.checked ? 'dark' : 'light';
			applyTheme(next);
			try { localStorage.setItem('theme', next); } catch (_) {}
		});
	}
}

// Start polling when the page loads
document.addEventListener('DOMContentLoaded', function() {
	// Initialize theme toggle and apply saved/OS theme
	initThemeToggle();
	// Initialize mobile menu
	initMobileMenu();
});

/**
 * Mobile Navigation Menu v2.0
 * Handles hamburger toggle and mobile dropdown accordion behavior
 */
function initMobileMenu() {
	const hamburger = document.querySelector('.hamburger');
	const navMenu = document.querySelector('.nav-menu');
	const dropdowns = document.querySelectorAll('.navbar .dropdown');

	if (!hamburger || !navMenu) return;

	// Toggle mobile menu on hamburger click
	hamburger.addEventListener('click', function(e) {
		e.stopPropagation();
		hamburger.classList.toggle('active');
		navMenu.classList.toggle('active');
		
		const isExpanded = navMenu.classList.contains('active');
		hamburger.setAttribute('aria-expanded', isExpanded);
		
		if (isExpanded) {
			document.body.style.overflow = 'hidden';
		} else {
			document.body.style.overflow = '';
		}
	});

	// Stop ALL clicks inside nav menu from bubbling
	navMenu.addEventListener('click', function(e) {
		e.stopPropagation();
		e.stopImmediatePropagation();
		
		if (window.innerWidth <= 1024) {
			const isDropdownLink = e.target.closest('.dropdown-content a');
			const isRegularLink = e.target.tagName === 'A' && !e.target.closest('.dropdown');
			
			if (isDropdownLink || isRegularLink) {
				hamburger.classList.remove('active');
				navMenu.classList.remove('active');
				hamburger.setAttribute('aria-expanded', 'false');
				document.body.style.overflow = '';
			}
		}
	});

	// Dropdown accordion
	dropdowns.forEach(dropdown => {
		const btn = dropdown.querySelector('.dropbtn');
		if (!btn) return;

		   btn.addEventListener('click', function(e) {
			   if (window.innerWidth <= 1024) {
				   e.preventDefault();
				   e.stopPropagation();
				   dropdowns.forEach(other => {
					   if (other !== dropdown) {
						   other.classList.remove('active');
					   }
				   });
				   dropdown.classList.toggle('active');
			   }
		   });
	});

	// Close on outside click
	document.addEventListener('click', function(e) {
		if (window.innerWidth <= 1024 && navMenu.classList.contains('active')) {
			const isClickInsideNav = navMenu.contains(e.target);
			const isClickOnHamburger = hamburger.contains(e.target);
			
			if (!isClickInsideNav && !isClickOnHamburger) {
				hamburger.classList.remove('active');
				navMenu.classList.remove('active');
				hamburger.setAttribute('aria-expanded', 'false');
				document.body.style.overflow = '';
			}
		}
	});

	// Close mobile menu when resizing to desktop
	window.addEventListener('resize', function() {
		if (window.innerWidth > 1024) {
			hamburger.classList.remove('active');
			navMenu.classList.remove('active');
			hamburger.setAttribute('aria-expanded', 'false');
			document.body.style.overflow = '';
			
			// Close all dropdowns
			dropdowns.forEach(dropdown => {
				dropdown.classList.remove('active');
			});
		}
	});
}