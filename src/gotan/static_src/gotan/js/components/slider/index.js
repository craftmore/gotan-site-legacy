import { AbstractComponent } from 'abstracts';
import SliderView from 'components/slider/view';

class SliderComponent extends AbstractComponent {
    get loadViews() {
        return [SliderView];
    }
}

export default SliderComponent;
