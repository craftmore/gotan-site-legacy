// import $ from 'jquery';
import { AbstractComponent } from 'abstracts';
import { FilterView } from './views';

class FilterComponent extends AbstractComponent {
    get loadViews() {
        return [
            FilterView,
        ];
    }
}

export default FilterComponent;
