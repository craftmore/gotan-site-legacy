import { AbstractComponent } from 'abstracts';
import TimelineView from 'components/timeline/view';

class TimelineComponent extends AbstractComponent {
    get loadViews() {
        return [TimelineView];
    }
}

export default TimelineComponent;
