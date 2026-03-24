(function ($) {
    "use strict";

    // ================================
    // Preloader
    // ================================
    $(window).on('load', function () {
        // Add 'loaded' class to hide preloader
        $('#js-preloader').addClass('loaded');
    });

    // ================================
    // Header background on scroll
    // ================================
    $(window).scroll(function () {
        var scroll = $(window).scrollTop();
        var box = $('.header-text').height();
        var header = $('header').height();

        if (scroll >= box - header) {
            $("header").addClass("background-header");
        } else {
            $("header").removeClass("background-header");
        }
    });

    // ================================
    // Reload on window resize for responsive fix
    // ================================
    var width = $(window).width();
    $(window).resize(function () {
        if (width > 767 && $(window).width() < 767) {
            location.reload();
        } else if (width < 767 && $(window).width() > 767) {
            location.reload();
        }
    });

    // ================================
    // Isotope for course/event filtering
    // ================================
    const elem = document.querySelector('.event_box');
    const filtersElem = document.querySelector('.event_filter');

    if (elem) {
        const rdn_events_list = new Isotope(elem, {
            itemSelector: '.event_outer',
            layoutMode: 'masonry'
        });

        if (filtersElem) {
            filtersElem.addEventListener('click', function (event) {
                if (!event.target.matches('a')) return;
                const filterValue = event.target.getAttribute('data-filter');
                rdn_events_list.arrange({ filter: filterValue });

                filtersElem.querySelector('.is_active').classList.remove('is_active');
                event.target.classList.add('is_active');
                event.preventDefault();
            });
        }
    }

    // ================================
    // Owl Carousel for banner
    // ================================
    $('.owl-banner').owlCarousel({
        center: true,
        items: 1,
        loop: true,
        nav: true,
        navText: ['<i class="fa fa-angle-left"></i>', '<i class="fa fa-angle-right"></i>'],
        margin: 30,
        responsive: {
            992: { items: 1 },
            1200: { items: 1 }
        }
    });

    // ================================
    // Owl Carousel for testimonials
    // ================================
    $('.owl-testimonials').owlCarousel({
        center: true,
        items: 1,
        loop: true,
        nav: true,
        navText: ['<i class="fa fa-angle-left"></i>', '<i class="fa fa-angle-right"></i>'],
        margin: 30,
        responsive: {
            992: { items: 1 },
            1200: { items: 1 }
        }
    });

    // ================================
    // Mobile menu toggle
    // ================================
    if ($('.menu-trigger').length) {
        $(".menu-trigger").on('click', function () {
            $(this).toggleClass('active');
            $('.header-area .nav').slideToggle(200);
        });
    }

    // ================================
    // Smooth scroll for nav links
    // ================================
    $('.scroll-to-section a[href^="#"]').on('click', function (e) {
        e.preventDefault();
        var target = this.hash;
        target = $(target);
        if (target.length) {
            $('html, body').stop().animate({
                scrollTop: target.offset().top - 79
            }, 500);
        }

        // Close mobile menu after click
        if ($(window).width() < 767) {
            $('.menu-trigger').removeClass('active');
            $('.header-area .nav').slideUp(200);
        }
    });

    // ================================
    // Menu active on scroll
    // ================================
    $(document).on("scroll", function () {
        var scrollPos = $(document).scrollTop();
        $('.nav a').each(function () {
            var currLink = $(this);
            var refElement = $(currLink.attr("href"));
            if (refElement.position().top <= scrollPos && refElement.position().top + refElement.height() > scrollPos) {
                $('.nav a').removeClass("active");
                currLink.addClass("active");
            } else {
                currLink.removeClass("active");
            }
        });
    });

    // ================================
    // Dropdown menu for mobile
    // ================================
    const dropdownOpener = $('.main-nav ul.nav .has-sub > a');
    if (dropdownOpener.length) {
        dropdownOpener.each(function () {
            var _this = $(this);
            _this.on('tap click', function (e) {
                var thisItemParent = _this.parent('li'),
                    thisItemParentSiblingsWithDrop = thisItemParent.siblings('.has-sub');

                if (thisItemParent.hasClass('has-sub')) {
                    var submenu = thisItemParent.find('> ul.sub-menu');
                    if (submenu.is(':visible')) {
                        submenu.slideUp(450);
                        thisItemParent.removeClass('is-open-sub');
                    } else {
                        thisItemParent.addClass('is-open-sub');
                        thisItemParentSiblingsWithDrop.removeClass('is-open-sub').find('.sub-menu').slideUp(250);
                        submenu.slideDown(250);
                    }
                }
                e.preventDefault();
            });
        });
    }

})(jQuery);