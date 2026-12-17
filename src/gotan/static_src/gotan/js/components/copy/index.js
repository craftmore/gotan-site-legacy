import { AbstractComponent } from 'abstracts';
import CopyView from 'components/copy/view';

class CopyComponent extends AbstractComponent {
    get loadViews() {
        return [CopyView];
    }
}

export default CopyComponent;
