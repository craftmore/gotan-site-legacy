import { AbstractComponent } from 'abstracts';
import StickyView from 'components/sticky/view';

class StickyComponent extends AbstractComponent {
    get loadViews() {
        return [StickyView];
    }
}

export default StickyComponent;
