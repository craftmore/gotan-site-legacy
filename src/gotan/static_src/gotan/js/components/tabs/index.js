import { AbstractComponent } from 'abstracts';
import TabsView from 'components/tabs/view';

class TabsComponent extends AbstractComponent {
    get loadViews() {
        return [TabsView];
    }
}

export default TabsComponent;
