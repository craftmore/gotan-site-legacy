import { AbstractView } from 'abstracts';
import { customSelect } from 'utils/customselect';

class CustomSelectView extends AbstractView {
    initialize() {
        customSelect();
    }
}

export default CustomSelectView;
