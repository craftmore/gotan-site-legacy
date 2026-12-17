import { AbstractView } from 'abstracts';
import $ from 'jquery';

class TabsView extends AbstractView {
    ui = {
        openTab: '[data-tab]',
        pane: '[data-pane]',
    };

    events = {
        'click [data-tab]': 'openTab',
    };

    _removeActive() {
        $(this.ui.pane).removeClass('c-product-detail__pane--active');
        $(this.ui.openTab).removeClass('c-product-detail__tab--active');
    }

    openTab(event) {
        event.preventDefault();
        this._removeActive();

        $(event.currentTarget).addClass('c-product-detail__tab--active');
        $(this.ui.pane).each((idx, el) => {
            $(el).hide();
            if (el.id === $(event.currentTarget).data('tab')) {
                $(el).fadeIn();
            }
        });
    }
}

export default TabsView;
