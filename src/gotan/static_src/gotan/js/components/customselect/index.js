import { AbstractComponent } from 'abstracts';
import CustomSelectView from 'components/customselect/view';

class CustomSelectComponent extends AbstractComponent {
    get loadViews() {
        return [CustomSelectView];
    }
}

export default CustomSelectComponent;
