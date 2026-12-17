import { AbstractComponent } from 'abstracts';
import { StateModel } from 'components/main-menu/models';
import MainMenuView from 'components/main-menu/views/mainMenu';

class MenuComponent extends AbstractComponent {
    get model() {
        return new StateModel();
    }

    get loadViews() {
        return [MainMenuView];
    }
}

export default MenuComponent;
