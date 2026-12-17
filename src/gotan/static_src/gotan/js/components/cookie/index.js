import { AbstractComponent } from 'abstracts';
import CookieView from 'components/cookie/view';

class CookieComponent extends AbstractComponent {
    get loadViews() {
        return [CookieView];
    }
}

export default CookieComponent;
