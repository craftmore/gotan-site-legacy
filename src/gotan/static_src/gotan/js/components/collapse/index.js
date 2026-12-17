import { AbstractComponent } from 'abstracts';
import CollapseView from 'components/collapse/view';

class CollapseComponent extends AbstractComponent {
    get loadViews() {
        return [CollapseView];
    }
}

export default CollapseComponent;
