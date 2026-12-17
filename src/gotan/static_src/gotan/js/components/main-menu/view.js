import { AbstractView } from 'abstracts';

class MenuView extends AbstractView {
    events() {
        return {
            'click [data-toggle-menu]': 'toggleMenu',
            'click [data-close]': 'onClose',
        };
    }

    onClose() {
        this.closeMenu();
    }

    openMenu() {
        this.$el.toggleClass('modalview animate');
    }

    toggleMenu() {
        if (this.$el.hasClass('modalview')) {
            this.closeMenu();
        } else {
            this.openMenu();
        }
    }

    closeMenu() {
        this.$el.toggleClass('animate');
        setTimeout(() => {
            this.$el.toggleClass('modalview');
        }, 350); // The delay here should match with the transition duration in the CSS.
    }
}

export default MenuView;
