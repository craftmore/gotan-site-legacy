import $ from 'jquery';
import { AbstractView } from 'abstracts';

class MenuView extends AbstractView {
    ui = {
        navigationDropdownXs: '[data-menu-dropdown-xs]',
        openMenu: '[data-open-menu]',
        closeMenu: '[data-close]',
        mainNav: '[data-main-nav]',
    };

    events = {
        'click [data-open-menu]': 'openMenu',
        'click [data-menu-item-button]': 'onMenuButtonClick',
        'click [data-menu-item-back-button]': 'onMenuBackButtonClick',
        'click [data-close]': 'closeMobileMenu',
        'click [close-language]': 'toggleLanguageMenu',
    };

    initialize() {
        this.listenTo(this.model, 'menuMobileOpen', (model) => this.onMenuOpenChange(model));
    }

    openMenu() {
        $('body, html').addClass('no-scroll');
        $(this.ui.mainNav).addClass('l-navigation-primary--open');
        this.model.setMenuMobileOpen(true);
    }

    closeMobileMenu() {
        $('.language-dropdown').addClass('n-visible');
        $('body, html').removeClass('no-scroll');
        $(this.ui.mainNav).removeClass('l-navigation-primary--open');
        this.model.resetDropdowns();
        $('.js-mobile-nav-toggle').toggleClass('u-invisible');
        $(this.ui.navigationDropdownXs).removeClass('u-visible');
        $('.language-dropdown').addClass('language-closed');
    }

    onMenuButtonClick(e) {
        let target;
        if (e.target.dataset.target) {
            ({ target } = e.target.dataset);
        } else {
            ({ target } = e.target.parentNode.dataset);
        }

        if (target) {
            $(`#${target}`).addClass('l-navigation-dropdown-xs--show');
        }
    }

    onMenuBackButtonClick(e) {
        let target;

        if (e.target.dataset.target) {
            ({ target } = e.target.dataset);
        } else {
            ({ target } = e.target.parentNode.dataset);
        }

        if (target) {
            $(`#${target}`).removeClass('l-navigation-dropdown-xs--show');
        }
    }

    onMenuOpenChange() {
        $('.js-mobile-nav-toggle').toggleClass('u-invisible');
        $(this.ui.navigationDropdownXs).toggleClass('u-visible');
    }

    toggleLanguageMenu() {
        $('.language-dropdown').removeClass('n-visible');
        $('.language-dropdown').toggleClass('language-closed');
    }
}

export default MenuView;
