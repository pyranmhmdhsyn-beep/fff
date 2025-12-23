/**
* Template Name: Logis
* Template URL: https://bootstrapmade.com/logis-bootstrap-logistics-website-template/
* Updated: Aug 07 2024 with Bootstrap v5.3.3
* Author: BootstrapMade.com
* License: https://bootstrapmade.com/license/
*/

(function() {
  "use strict";

  /**
   * Apply .scrolled class to the body as the page is scrolled down
   */
  function toggleScrolled() {
    const selectBody = document.querySelector('body');
    const selectHeader = document.querySelector('#header');
    if (!selectHeader.classList.contains('scroll-up-sticky') && !selectHeader.classList.contains('sticky-top') && !selectHeader.classList.contains('fixed-top')) return;
    window.scrollY > 100 ? selectBody.classList.add('scrolled') : selectBody.classList.remove('scrolled');
  }

  document.addEventListener('scroll', toggleScrolled);
  window.addEventListener('load', toggleScrolled);

  /**
   * Mobile nav toggle
   */
  const mobileNavToggleBtn = document.querySelector('.mobile-nav-toggle');

  function mobileNavToogle() {
    document.querySelector('body').classList.toggle('mobile-nav-active');
    mobileNavToggleBtn.classList.toggle('bi-list');
    mobileNavToggleBtn.classList.toggle('bi-x');
  }
  mobileNavToggleBtn.addEventListener('click', mobileNavToogle);

  /**
   * Hide mobile nav on same-page/hash links
   */
  document.querySelectorAll('#navmenu a').forEach(navmenu => {
    navmenu.addEventListener('click', () => {
      if (document.querySelector('.mobile-nav-active')) {
        mobileNavToogle();
      }
    });

  });

  /**
   * Toggle mobile nav dropdowns
   */
  document.querySelectorAll('.navmenu .toggle-dropdown').forEach(navmenu => {
    navmenu.addEventListener('click', function(e) {
      e.preventDefault();
      this.parentNode.classList.toggle('active');
      this.parentNode.nextElementSibling.classList.toggle('dropdown-active');
      e.stopImmediatePropagation();
    });
  });

  /**
   * Preloader
   */
  const preloader = document.querySelector('#preloader');
  if (preloader) {
    window.addEventListener('load', () => {
      preloader.remove();
    });
  }

  /**
   * Scroll top button
   */
  let scrollTop = document.querySelector('.scroll-top');

  function toggleScrollTop() {
    if (scrollTop) {
      window.scrollY > 100 ? scrollTop.classList.add('active') : scrollTop.classList.remove('active');
    }
  }
  scrollTop.addEventListener('click', (e) => {
    e.preventDefault();
    window.scrollTo({
      top: 0,
      behavior: 'smooth'
    });
  });

  window.addEventListener('load', toggleScrollTop);
  document.addEventListener('scroll', toggleScrollTop);

  /**
   * Animation on scroll function and init
   */
  function aosInit() {
    AOS.init({
      duration: 600,
      easing: 'ease-in-out',
      once: true,
      mirror: false
    });
  }
  window.addEventListener('load', aosInit);

  /**
   * Initiate Pure Counter
   */
  new PureCounter();

  /**
   * Initiate glightbox
   */
  const glightbox = GLightbox({
    selector: '.glightbox'
  });

  /**
   * Init swiper sliders
   */
  function initSwiper() {
    document.querySelectorAll(".init-swiper").forEach(function(swiperElement) {
      let config = JSON.parse(
        swiperElement.querySelector(".swiper-config").innerHTML.trim()
      );

      if (swiperElement.classList.contains("swiper-tab")) {
        initSwiperWithCustomPagination(swiperElement, config);
      } else {
        new Swiper(swiperElement, config);
      }
    });
  }

  window.addEventListener("load", initSwiper);

  /**
   * Frequently Asked Questions Toggle
   */
  document.querySelectorAll('.faq-item h3, .faq-item .faq-toggle').forEach((faqItem) => {
    faqItem.addEventListener('click', () => {
      faqItem.parentNode.classList.toggle('faq-active');
    });
  });

})();








// تابع کنترل منوی موبایل
function toggleMobileMenu() {
    const navmenu = document.getElementById('navmenu');
    const overlay = document.getElementById('mobileNavOverlay');
    const toggleBtn = document.querySelector('.mobile-nav-toggle');
    const body = document.body;
    
    if (navmenu.classList.contains('active')) {
        // بستن منو
        navmenu.classList.remove('active');
        overlay.classList.remove('active');
        body.classList.remove('menu-open');
        
        // تغییر آیکون به سه خط
        if (toggleBtn) {
            toggleBtn.innerHTML = '<i class="bi bi-list"></i>';
        }
    } else {
        // باز کردن منو
        navmenu.classList.add('active');
        overlay.classList.add('active');
        body.classList.add('menu-open');
        
        // تغییر آیکون به ضربدر
        if (toggleBtn) {
            toggleBtn.innerHTML = '<i class="bi bi-x-lg"></i>';
        }
    }
}

// بستن منو هنگام کلیک روی لینک‌ها
document.addEventListener('DOMContentLoaded', function() {
    const navLinks = document.querySelectorAll('.navmenu a');
    navLinks.forEach(link => {
        link.addEventListener('click', function() {
            if (window.innerWidth < 1200) {
                setTimeout(() => {
                    toggleMobileMenu();
                }, 300);
            }
        });
    });
});

// بستن منو با کلید ESC
document.addEventListener('keydown', function(event) {
    if (event.key === 'Escape') {
        const navmenu = document.getElementById('navmenu');
        if (navmenu && navmenu.classList.contains('active')) {
            toggleMobileMenu();
        }
    }
});

// بستن منو هنگام تغییر سایز صفحه
window.addEventListener('resize', function() {
    const navmenu = document.getElementById('navmenu');
    const overlay = document.getElementById('mobileNavOverlay');
    const toggleBtn = document.querySelector('.mobile-nav-toggle');
    const body = document.body;
    
    if (window.innerWidth >= 1200) {
        // در دسکتاپ منو را ببند
        if (navmenu && navmenu.classList.contains('active')) {
            navmenu.classList.remove('active');
            if (overlay) overlay.classList.remove('active');
            if (body) body.classList.remove('menu-open');
            if (toggleBtn) toggleBtn.innerHTML = '<i class="bi bi-list"></i>';
        }
    }
});

// اضافه کردن کلاس scrolled هنگام اسکرول
window.addEventListener('scroll', function() {
    const header = document.getElementById('header');
    if (window.scrollY > 50) {
        header.classList.add('scrolled');
    } else {
        header.classList.remove('scrolled');
    }
});

// اطمینان از نمایش دکمه در موبایل
window.addEventListener('load', function() {
    const toggleBtn = document.querySelector('.mobile-nav-toggle');
    if (toggleBtn && window.innerWidth < 1200) {
        toggleBtn.style.display = 'flex';
        toggleBtn.style.visibility = 'visible';
        toggleBtn.style.opacity = '1';
    }
});