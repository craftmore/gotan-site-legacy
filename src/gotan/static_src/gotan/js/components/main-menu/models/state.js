import { Model } from 'backbone';

class StateModel extends Model {
    get defaults() {
        return {
            menuOpen: false,
            menuMobileOpen: false,
            lastOpenItem: null,
        };
    }

    setMenuOpen(val, lastOpenItem) {
        this.set({
            menuOpen: val,
            lastOpenItem,
        });

        this.trigger('menuOpen', this);
    }

    setMenuMobileOpen(val) {
        this.set({
            menuMobileOpen: val,
        });

        this.trigger('menuMobileOpen', this);
    }

    resetDropdowns() {
        this.set({
            menuOpen: false,
            menuMobileOpen: false,
            lastOpenItem: null,
        }, { silent: true });
    }
}

export default StateModel;
