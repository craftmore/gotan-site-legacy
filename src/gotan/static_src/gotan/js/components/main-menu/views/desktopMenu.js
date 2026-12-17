import { AbstractView } from 'abstracts';
import $ from 'jquery';

class MenuView extends AbstractView {
    events() {
        return {
            'click [data-toggle-menu]': 'toggleMenu',
            'click [data-close]': 'onClose',
            'click [close-language]': 'toggleLanguageMenu',
        };
    }

    onClose() {
        this.closeMenu();
    }

    openMenu() {
        $('.l-header__nav').css({ display: 'block' });
        this.$el.toggleClass('modalview');

        setTimeout(() => {
            this.$el.toggleClass('animate');
        }, 25);
    }

    toggleMenu() {
        if (this.$el.hasClass('modalview')) {
            this.closeMenu();
        } else {
            this.openMenu();
        }
    }

    closeMenu() {
        $('.l-header__nav').css({ display: 'none' });
        this.$el.toggleClass('animate');

        setTimeout(() => {
            this.$el.toggleClass('modalview');
        }, 400); // The delay here should match with the transition duration in the CSS.
    }

    toggleLanguageMenu() {
        $('.language-dropdown').toggleClass('language-closed');
    }
}

export default MenuView;
