import { AbstractView } from 'abstracts';
import { customUpload } from 'utils/customupload';

class UploadView extends AbstractView {
    initialize() {
        customUpload();
    }
}

export default UploadView;
