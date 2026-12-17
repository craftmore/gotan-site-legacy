import { AbstractComponent } from 'abstracts';
import UploadView from 'components/upload/view';

class UploadComponent extends AbstractComponent {
    get loadViews() {
        return [UploadView];
    }
}

export default UploadComponent;
