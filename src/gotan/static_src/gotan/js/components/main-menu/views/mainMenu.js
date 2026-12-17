import { AbstractView } from 'abstracts';

import {
    VIEWPORT_CHANGED,
} from 'constants';

import { Radio } from 'utils/radio';
import { DesktopMenuView, MobileMenuView } from './index';

class MainMenuView extends AbstractView {
    initialize() {
        this.listenTo(Radio.viewport, VIEWPORT_CHANGED, this.applyViews);
    }

    applyViews(event, stateModel) {
        if (this.menuView) {
            this.menuView.destroy();
        }

        // Then reattach necessary views
        if (stateModel.get('active') === 'xs' || stateModel.get('active') === 'sm' || stateModel.get('active') === 'md') {
            this.menuView = new MobileMenuView({ el: this.el, model: this.model });
        } else {
            this.menuView = new DesktopMenuView({ el: this.el, model: this.model });
        }
    }
}

export default MainMenuView;
