import { AbstractComponent } from 'abstracts';
import ScrolltoView from 'components/scrollto/view';

class ScrolltoComponent extends AbstractComponent {
    get loadViews() {
        return [ScrolltoView];
    }
}

export default ScrolltoComponent;
