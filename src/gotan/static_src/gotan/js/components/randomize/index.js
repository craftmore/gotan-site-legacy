import { AbstractComponent } from 'abstracts';
import RandomizeView from 'components/randomize/view';

class RandomizeComponent extends AbstractComponent {
    get loadViews() {
        return [RandomizeView];
    }
}

export default RandomizeComponent;
